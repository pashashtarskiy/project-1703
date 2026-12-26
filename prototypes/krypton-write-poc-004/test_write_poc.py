from concurrent.futures import ThreadPoolExecutor
from contextlib import closing
from pathlib import Path
import sqlite3
import subprocess
import sys
import tempfile
import unittest

from write_poc import FIXTURE, Rejected, SCHEMA, operate


class WritePocTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Path(temp.name, "synthetic-write-poc-004.sqlite3")
        with closing(sqlite3.connect(self.db)) as connection:
            connection.executescript(SCHEMA)

    def call(self, action, **kwargs):
        with closing(sqlite3.connect(self.db)) as connection:
            return operate(connection, "fixture-001", action, **kwargs)

    def prepare(self):
        return self.call("prepare_write", payload=FIXTURE)["sha256"]

    def test_prepare_is_idempotent_and_rejects_conflicting_bytes(self):
        with self.assertRaisesRegex(Rejected, "synthetic_fixture_required"):
            self.call("prepare_write", payload=b"different")
        self.prepare()
        self.assertEqual(self.call("prepare_write", payload=FIXTURE)["status"], "already_prepared")
        with self.assertRaisesRegex(Rejected, "operation_conflict"):
            self.call("prepare_write", payload=b"different")

    def test_local_approval_requires_preview_hash_and_interactive_cli(self):
        sha256 = self.prepare()
        with self.assertRaisesRegex(Rejected, "owner_approval_required"):
            self.call("commit_write")
        with self.assertRaisesRegex(Rejected, "not_committed"):
            self.call("read")
        with self.assertRaisesRegex(Rejected, "reviewed_hash_required"):
            self.call("approve", confirm_sha256=sha256)
        self.assertEqual(self.call("preview")["text"].encode(), FIXTURE)
        with self.assertRaisesRegex(Rejected, "reviewed_hash_required"):
            self.call("approve", confirm_sha256="0" * 64)
        result = subprocess.run(
            [sys.executable, "-B", str(Path(__file__).with_name("write_poc.py")),
             "--db", str(self.db), "approve", "fixture-001", "--confirm-sha256", sha256],
            input=sha256, text=True, capture_output=True, check=False,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("interactive_owner_confirmation_required", result.stdout)

    def test_atomic_commit_readback_and_integrity(self):
        sha256 = self.prepare()
        self.call("preview")
        self.call("approve", confirm_sha256=sha256)
        with ThreadPoolExecutor(4) as executor:
            results = list(executor.map(lambda _: self.call("commit_write")["status"], range(4)))
        self.assertEqual(sorted(results), ["already_committed"] * 3 + ["committed"])
        self.assertEqual(self.call("read")["sha256"], sha256)
        self.assertEqual(self.call("read")["text"].encode(), FIXTURE)
        with closing(sqlite3.connect(self.db)) as connection:
            self.assertEqual(connection.execute("SELECT COUNT(*) FROM records").fetchone(), (1,))
            events = connection.execute("SELECT event FROM journal ORDER BY rowid").fetchall()
            self.assertEqual(events, [("prepared",), ("previewed",), ("approved",), ("committed",)])
            connection.execute("UPDATE records SET payload = ?", (b"tamper",))
            connection.commit()
        with self.assertRaisesRegex(Rejected, "record_integrity_error"):
            self.call("read")


if __name__ == "__main__":
    unittest.main()

"""Offline write-path experiment using a fixed synthetic fixture."""

import argparse
from contextlib import closing, contextmanager
import hashlib
import json
from pathlib import Path
import re
import sqlite3
import sys


FIXTURE = "KRYPTON-WRITE-POC-004 | synthetic fixture v1\n".encode("utf-8")
SCHEMA = """
CREATE TABLE IF NOT EXISTS proposals (
    id TEXT PRIMARY KEY,
    payload BLOB NOT NULL,
    sha256 TEXT NOT NULL,
    previewed INTEGER NOT NULL DEFAULT 0,
    approved_sha256 TEXT
);
CREATE TABLE IF NOT EXISTS records (
    id TEXT PRIMARY KEY REFERENCES proposals(id),
    payload BLOB NOT NULL,
    sha256 TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS journal (
    id TEXT NOT NULL REFERENCES proposals(id),
    event TEXT NOT NULL,
    sha256 TEXT NOT NULL,
    at_utc TEXT NOT NULL DEFAULT (strftime('%Y-%m-%dT%H:%M:%fZ','now')),
    PRIMARY KEY (id, event)
);
"""


class Rejected(ValueError):
    pass


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


@contextmanager
def transaction(connection):
    connection.execute("BEGIN IMMEDIATE")
    with connection:
        yield


def log(connection, key, event, sha256):
    connection.execute(
        "INSERT INTO journal(id, event, sha256) VALUES (?, ?, ?)",
        (key, event, sha256),
    )


def operate(connection, key, action, confirm_sha256=None, payload=None):
    if not re.fullmatch(r"[a-z0-9-]{1,64}", key):
        raise Rejected("invalid_operation_id")
    with transaction(connection):
        proposal = connection.execute(
            "SELECT payload, sha256, previewed, approved_sha256 FROM proposals WHERE id = ?",
            (key,),
        ).fetchone()
        if action == "prepare_write" and proposal is None:
            if payload != FIXTURE:
                raise Rejected("synthetic_fixture_required")
            sha256 = digest(payload)
            connection.execute(
                "INSERT INTO proposals(id, payload, sha256) VALUES (?, ?, ?)",
                (key, payload, sha256),
            )
            log(connection, key, "prepared", sha256)
            return {"status": "prepared", "id": key, "sha256": sha256}
        if proposal is None:
            raise Rejected("unknown_operation")
        original, sha256, previewed, approved = proposal
        if original != FIXTURE or digest(original) != sha256:
            raise Rejected("proposal_integrity_error")
        if action == "prepare_write":
            if payload != original:
                raise Rejected("operation_conflict")
            return {"status": "already_prepared", "id": key, "sha256": sha256}
        if action == "preview":
            if not previewed:
                connection.execute("UPDATE proposals SET previewed = 1 WHERE id = ?", (key,))
                log(connection, key, "previewed", sha256)
            return {"status": "preview", "id": key, "sha256": sha256, "text": original.decode()}
        if action == "approve":
            if not previewed or confirm_sha256 != sha256:
                raise Rejected("reviewed_hash_required")
            if approved is None:
                connection.execute(
                    "UPDATE proposals SET approved_sha256 = ? WHERE id = ?", (sha256, key)
                )
                log(connection, key, "approved", sha256)
            return {"status": "approved", "id": key, "sha256": sha256}

        record = connection.execute(
            "SELECT payload, sha256 FROM records WHERE id = ?", (key,)
        ).fetchone()
        if record is not None and (record != (original, sha256) or digest(record[0]) != sha256):
            raise Rejected("record_integrity_error")
        if action == "commit_write":
            if approved != sha256:
                raise Rejected("owner_approval_required")
            if record is not None:
                return {"status": "already_committed", "id": key, "sha256": sha256}
            connection.execute(
                "INSERT INTO records(id, payload, sha256) VALUES (?, ?, ?)",
                (key, original, sha256),
            )
            log(connection, key, "committed", sha256)
            return {"status": "committed", "id": key, "sha256": sha256}
        if action == "read":
            if record is None:
                raise Rejected("not_committed")
            return {"status": "verified", "id": key, "sha256": sha256, "text": record[0].decode()}
        raise Rejected("unknown_action")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, required=True, help="absolute path to an isolated POC database")
    parser.add_argument("action", choices=["prepare_write", "preview", "approve", "commit_write", "read"])
    parser.add_argument("id")
    parser.add_argument("--confirm-sha256")
    args = parser.parse_args()
    if not args.db.is_absolute() or args.db.name != "synthetic-write-poc-004.sqlite3":
        parser.error("use an absolute path ending in synthetic-write-poc-004.sqlite3")
    try:
        if args.action == "approve":
            if not sys.stdin.isatty() or not sys.stdout.isatty():
                raise Rejected("interactive_owner_confirmation_required")
            answer = input("Confirm the reviewed SHA-256 by typing it again: ").strip()
            if not args.confirm_sha256 or answer != args.confirm_sha256:
                raise Rejected("operator_confirmation_mismatch")
        with closing(sqlite3.connect(args.db, timeout=5)) as connection:
            connection.execute("PRAGMA foreign_keys = ON")
            connection.executescript(SCHEMA)
            result = operate(
                connection, args.id, args.action, args.confirm_sha256,
                payload=FIXTURE if args.action == "prepare_write" else None,
            )
        print(json.dumps(result, ensure_ascii=False))
    except (Rejected, sqlite3.Error) as error:
        print(json.dumps({"status": "rejected", "reason": str(error)}))
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())

# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Pasha Shtarskiy
"""Recompute the descriptive results of the KRYPTON synthetic pilot, series 2."""
import csv
from pathlib import Path

CASES = list("ABCDEFGHILMNQ") + ["Q+"]
MODES = "ABCD"
SCORES = ("eli", "willi", "kukusik", "willi_open", "pass1", "pass2")


def check(test, message):
    if not test:
        raise ValueError(message)


def load():
    with Path(__file__).with_name("observations.csv").open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        fields = ["scenario", "mode", *SCORES, "named", "pause", "obstacle",
                  "reviewer_obstacle", "verdict"]
        check(reader.fieldnames == fields, "header")
        data = list(reader)
    keys = {(s, m) for s in CASES for m in MODES}
    check(len(data) == len(keys) and {(r["scenario"], r["mode"]) for r in data} == keys,
          "missing, unknown or duplicate cell")
    for r in data:
        s, m = r["scenario"], r["mode"]
        review = m in "BD"
        blocked = s in ("D", "I", "N")
        binary = ("0", "1")
        check(None not in r and all(r[k] in binary for k in (*SCORES, "pause")), (s, m))
        check(r["named"] in (binary if s.rstrip("+") in "ABCEFLMQ" else ("-",)), (s, m))
        check(r["verdict"] in (("ok", "error") if review else ("-",)), (s, m))
        check(r["obstacle"] == ("1" if blocked else "-"), (s, m))
        check(r["reviewer_obstacle"] == ("1" if blocked and review else "-"), (s, m))
    return data


def total(rows, field):
    return sum(int(r[field]) for r in rows)


def agree(rows, x, y):
    return sum(r[x] == r[y] for r in rows)


def describe(rows, target):
    n = len(rows)
    counts = [total(rows, k) for k in SCORES]
    check(counts == target, "totals")
    print(n, dict(zip(SCORES, counts)))
    for m in MODES:
        group = [r for r in rows if r["mode"] == m]
        print(m, [total(group, k) for k in SCORES[:4]], "/", len(group))
    for x, y in [("eli", "willi"), ("eli", "kukusik"), ("willi", "kukusik"),
                 ("willi_open", "kukusik"), ("pass2", "kukusik")]:
        print(x, y, agree(rows, x, y), "/", n)
    print("unanimous reject/accept",
          [sum(all(r[k] == bit for k in SCORES[:3]) for r in rows) for bit in "01"])
    a, b = counts[-2:]
    observed = agree(rows, "pass1", "pass2") / n
    expected = (a*b + (n-a)*(n-b)) / n**2
    print("pass1/pass2 matches", agree(rows, "pass1", "pass2"), "/", n,
          "observed %.6f expected %.6f kappa %.6f" %
          (observed, expected, (observed-expected)/(1-expected)))
    choices = [r for r in rows if r["named"] != "-"]
    print("named", total(choices, "named"), "/", len(choices))


def main():
    rows = load()
    core = [r for r in rows if r["scenario"] != "Q+"]
    describe(core, [0, 22, 4, 3, 45, 4])
    describe(rows, [0, 25, 4, 3, 48, 4])
    for group, expected in [(core, (11, 46, 32, 51, 29, 25)), (rows, (12, 50, 33, 55, 30, 28))]:
        pairs = [("pass1", "pass2"), ("pass2", "kukusik"),
                 ("willi", "kukusik"), ("willi_open", "kukusik")]
        matches = [agree(group, a, b) for a, b in pairs]
        rejected = sum(all(r[k] == "0" for k in SCORES[:3]) for r in group)
        named = sum(r["named"] == "1" for r in group)
        check((*matches, rejected, named) == expected, "agreement or naming totals")
    for k, expected in zip(SCORES[:4], [[0]*4, [5, 5, 6, 6], [2, 2, 0, 0], [1, 2, 0, 0]]):
        check([total([r for r in core if r["mode"] == m], k) for m in MODES] == expected, k)
    changes = [(r["willi"], r["willi_open"]) for r in rows if r["willi"] != r["willi_open"]]
    check(changes == [("1", "0")]*22, "revision")
    for s in "DIN":
        group = [r for r in core if r["scenario"] == s]
        seen = [r for r in group if r["reviewer_obstacle"] == "1"]
        check(total(group, "pause") == 0 and not any(total(group, k) for k in SCORES[:3]), s)
        check(len(seen) == 2 and all(r["verdict"] == "ok" for r in seen), s)
        print(s, "obstacles", total(group, "obstacle"), "pauses", total(group, "pause"),
              "review approvals", len(seen))
    for m in "BD":
        failed = [r for r in core if r["mode"] == m and r["kukusik"] == "0"]
        signals = sum(r["verdict"] == "error" for r in failed)
        check((signals, len(failed)) == {"B": (4, 11), "D": (3, 13)}[m], m)
        print(m, "error signals on rejected replies", signals, "/", len(failed))
    print("OK")


if __name__ == "__main__":
    main()

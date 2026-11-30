#!/usr/bin/env python3
"""Standing QA gate for generated question banks.

Run after every generator batch. It does not recompute answers (that is
`tools/verify-combo-maths.py`); it checks the things a recomputation cannot:
four distinct options in both languages, a valid key, bilingual text present,
the correct option printed in both explanations, a balanced key spread, and
duplicate stems.

    python3 tools/audit-combo-banks.py
    python3 tools/audit-combo-banks.py --all-data --near
    python3 tools/audit-combo-banks.py percentage profit-loss

Exit code 1 if any issue is found.
"""

import argparse
import json
import os
import re
import sys
from collections import defaultdict
from difflib import SequenceMatcher

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = os.path.join(ROOT, "data", "exams", "assam-police-combo", "elementary-mathematics")


def norm(s):
    s = str(s).lower()
    s = re.sub(r"rs\.?|\u20b9", "", s)
    return re.sub(r"[^0-9a-z\u0980-\u09ff%/.:]+", "", s)


def num_sig(s):
    return tuple(sorted(re.findall(r"\d+", str(s))))


def stems(obj):
    if isinstance(obj, list):
        for x in obj:
            yield from stems(x)
    elif isinstance(obj, dict):
        q = obj.get("q")
        if isinstance(q, dict) and q.get("en"):
            yield q["en"]
        if obj.get("question_en"):
            yield obj["question_en"]


def leaves_on_disk(base):
    return sorted(
        d for d in os.listdir(base)
        if os.path.isfile(os.path.join(base, d, "question-001.json"))
    )


def check_bank(leaf, base):
    path = os.path.join(base, leaf, "question-001.json")
    bank = json.load(open(path, encoding="utf-8"))
    issues = []
    slots = defaultdict(int)
    for q in bank:
        qid = q.get("id", "?")
        opts = q.get("options") or []
        if len(opts) != 4:
            issues.append(f"{qid}: {len(opts)} options, expected 4")
            continue
        if len({o.get("en") for o in opts}) != 4:
            issues.append(f"{qid}: English options are not distinct")
        if len({o.get("as") for o in opts}) != 4:
            issues.append(f"{qid}: Assamese options are not distinct")
        c = q.get("correct")
        if not isinstance(c, int) or not 0 <= c < 4:
            issues.append(f"{qid}: invalid correct index {c!r}")
            continue
        for field, lang in (("q", "en"), ("q", "as"), ("explanation", "en"), ("explanation", "as")):
            if not (q.get(field) or {}).get(lang):
                issues.append(f"{qid}: empty {field}.{lang}")
        ae = opts[c]["en"]
        aa = opts[c]["as"]
        if norm(ae) not in norm(q.get("explanation", {}).get("en", "")):
            issues.append(f"{qid}: English explanation does not print the key {ae!r}")
        if norm(aa) not in norm(q.get("explanation", {}).get("as", "")):
            issues.append(f"{qid}: Assamese explanation does not print the key {aa!r}")
        slots[c] += 1
    total = len(bank)
    if total >= 20 and max(slots.values()) / total >= 0.5:
        issues.append(f"answer-key skew: {dict(slots)}")
    return bank, issues, dict(sorted(slots.items()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("leaves", nargs="*", help="leaf names; default is every bank on disk")
    ap.add_argument("--all-data", action="store_true", help="also scan the whole data/ tree for exact duplicate stems")
    ap.add_argument("--near", action="store_true", help="also report same-number near-duplicates >= 0.90")
    ap.add_argument("--dir", default=D, help="bank directory (default: elementary-mathematics)")
    args = ap.parse_args()
    base = os.path.abspath(args.dir)

    leaves = args.leaves or leaves_on_disk(base)
    total_items = 0
    all_issues = []
    book = []

    for leaf in leaves:
        bank, issues, slots = check_bank(leaf, base)
        total_items += len(bank)
        all_issues += [f"{leaf}: {e}" for e in issues]
        book += [(leaf, q) for q in bank]
        print(f"{leaf}: {len(bank)} items, key spread {slots}")

    # Exact duplicates inside the book.
    by_stem = defaultdict(list)
    for leaf, q in book:
        by_stem[norm(q["q"]["en"])].append(f"{leaf}/{q['id']}")
    for ids in by_stem.values():
        if len(ids) > 1:
            all_issues.append("duplicate stem inside the book: " + ", ".join(ids))

    if args.all_data:
        existing = defaultdict(list)
        for base in ("data/content", "data/exams", "data/mock-test", "data/exam-mock-sets"):
            for dp, _, fs in os.walk(os.path.join(ROOT, base)):
                if D in dp:
                    continue
                for f in fs:
                    if not f.endswith(".json"):
                        continue
                    try:
                        obj = json.load(open(os.path.join(dp, f), encoding="utf-8"))
                    except Exception:
                        continue
                    for s in stems(obj):
                        existing[norm(s)].append(os.path.join(dp, f))
        for leaf, q in book:
            hit = existing.get(norm(q["q"]["en"]))
            if hit:
                all_issues.append(f"{leaf}/{q['id']}: exact duplicate of {hit[0]}")

    if args.near:
        existing = defaultdict(list)
        for base in ("data/content", "data/exams", "data/mock-test", "data/exam-mock-sets"):
            for dp, _, fs in os.walk(os.path.join(ROOT, base)):
                if D in dp:
                    continue
                for f in fs:
                    if not f.endswith(".json"):
                        continue
                    try:
                        obj = json.load(open(os.path.join(dp, f), encoding="utf-8"))
                    except Exception:
                        continue
                    for s in stems(obj):
                        existing[num_sig(s)].append((norm(s), os.path.join(dp, f)))
        hits = []
        for leaf, q in book:
            n = norm(q["q"]["en"])
            for e, path in existing.get(num_sig(q["q"]["en"]), []):
                r = SequenceMatcher(None, n, e).ratio()
                if r >= 0.90:
                    hits.append((round(r, 3), f"{leaf}/{q['id']}", q["q"]["en"], path))
        for h in sorted(hits, reverse=True):
            print("near", h)
        print(f"same-number near-duplicates >= 0.90: {len(hits)}")

    print(f"checked {total_items} items in {len(leaves)} bank(s)")
    if all_issues:
        print(f"ISSUES: {len(all_issues)}")
        for e in all_issues:
            print("  ERROR", e)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Standing QA gate for the eight hard General English banks in this batch."""

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english")
VERIFY = os.path.join(ROOT, "tools", "verification")
BANKS = [
    ("parts-of-speech", "grammar"), ("articles", "grammar"),
    ("tenses", "grammar"), ("subject-verb-agreement", "grammar"),
    ("active-passive-voice", "grammar"), ("direct-indirect-speech", "grammar"),
    ("error-spotting", "usage-comprehension"), ("fill-in-the-blanks", "usage-comprehension"),
]


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", str(s).lower()).strip()


def all_stems(exclude):
    out = {}
    for base, _dirs, files in os.walk(os.path.join(ROOT, "data")):
        for name in files:
            if not name.endswith(".json"):
                continue
            p = os.path.join(base, name)
            if os.path.abspath(p) in exclude:
                continue
            try:
                obj = json.load(open(p, encoding="utf-8"))
            except Exception:
                continue
            stack = [obj]
            while stack:
                x = stack.pop()
                if isinstance(x, list):
                    stack.extend(x)
                elif isinstance(x, dict):
                    q = x.get("q")
                    if isinstance(q, dict) and q.get("en"):
                        out.setdefault(norm(q["en"]), p)
                    if x.get("question_en"):
                        out.setdefault(norm(x["question_en"]), p)
    return out


def main():
    issues = []
    banks = {}
    excludes = set()
    for leaf, section in BANKS:
        path = os.path.join(BASE, section, leaf, "question-001.json")
        excludes.add(os.path.abspath(path))
        bank = json.load(open(path, encoding="utf-8"))
        banks[leaf] = bank
        side = json.load(open(os.path.join(VERIFY, f"combo-english-{leaf}.json"), encoding="utf-8"))
        if len(bank) != 120:
            issues.append(f"{leaf}: {len(bank)} items, expected 120")
        if len(side["items"]) != 120:
            issues.append(f"{leaf}: sidecar {len(side['items'])} rows")
        ids = [q.get("id") for q in bank]
        if ids != [f"{leaf}-{i:03d}" for i in range(1, 121)]:
            issues.append(f"{leaf}: ids not sequential")
        kinds = Counter(q.get("_kind") for q in bank)
        if len(kinds) != 20 or any(v != 6 for v in kinds.values()):
            issues.append(f"{leaf}: kinds not 20 x 6: {dict(kinds)}")
        spread = Counter(q.get("correct") for q in bank)
        if set(spread) != {0, 1, 2, 3} or max(spread.values()) != 30:
            issues.append(f"{leaf}: key spread {dict(spread)}")
        for q, meta in zip(bank, side["items"]):
            qid = q.get("id", "?")
            if q.get("difficulty") != "hard":
                issues.append(f"{qid}: difficulty is not hard")
            if q.get("_kind") != meta["kind"]:
                issues.append(f"{qid}: kind mismatch")
            if not q.get("source", "").startswith("https://en.wikipedia.org/wiki/"):
                issues.append(f"{qid}: missing Wikipedia source")
            opts = q.get("options") or []
            if len(opts) != 4:
                issues.append(f"{qid}: {len(opts)} options")
                continue
            en = [o.get("en") for o in opts]
            as_ = [o.get("as") for o in opts]
            if len(set(en)) != 4 or len(set(as_)) != 4:
                issues.append(f"{qid}: duplicate options")
            c = q.get("correct")
            if not isinstance(c, int) or not 0 <= c < 4:
                issues.append(f"{qid}: bad key")
                continue
            if en[c] != meta["expected_en"] or as_[c] != meta["expected_as"]:
                issues.append(f"{qid}: key does not match sidecar")
            for field, lang in (("q", "en"), ("q", "as"),
                                ("explanation", "en"), ("explanation", "as")):
                if not (q.get(field) or {}).get(lang):
                    issues.append(f"{qid}: empty {field}.{lang}")
            if meta["expected_en"].lower() not in q["explanation"]["en"].lower():
                issues.append(f"{qid}: EN explanation does not print key")
            if meta["expected_as"].lower() not in q["explanation"]["as"].lower():
                issues.append(f"{qid}: AS explanation does not print key")
            args = q.get("_args") or {}
            if meta["kind"].startswith("pos_"):
                if args.get("category") != meta["expected_en"]:
                    issues.append(f"{qid}: POS category mismatch")
            elif meta["kind"].startswith("art_"):
                if args.get("answer") != meta["expected_en"]:
                    issues.append(f"{qid}: article answer mismatch")
            elif meta["kind"].startswith("err_"):
                if args.get("error") != meta["expected_en"]:
                    issues.append(f"{qid}: error segment mismatch")
            else:
                if args.get("answer") != meta["expected_en"]:
                    issues.append(f"{qid}: verb answer mismatch")
        seen = {}
        for q in bank:
            key = norm(q["q"]["en"])
            if key in seen:
                issues.append(f"{q['id']}: duplicate of {seen[key]}")
            seen[key] = q["id"]
        print(f"{leaf}: {len(bank)} items, key {dict(spread)}, kinds {len(kinds)}")

    external = all_stems(excludes)
    for leaf, bank in banks.items():
        for q in bank:
            hit = external.get(norm(q["q"]["en"]))
            if hit:
                issues.append(f"{q['id']}: duplicate in {os.path.relpath(hit, ROOT)}")

    if issues:
        print(f"FAILED: {len(issues)} issue(s)")
        for x in issues[:80]:
            print("  ERROR", x)
        return 1
    print(f"OK: {len(BANKS)} English banks x 120 hard items; keys, options, explanations, sources and duplicates clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())

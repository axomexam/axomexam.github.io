#!/usr/bin/env python3
"""Standing QA gate for the five Assam Police Combo grammar banks."""

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAVES = ["articles", "tenses", "subject-verb-agreement", "active-passive-voice", "direct-indirect-speech"]
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar")


def norm(s):
    s = str(s).lower()
    return re.sub(r"[^0-9a-z\u0980-\u09ff%/.:]+", "", s)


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


def all_stems(exclude):
    out = {}
    for base, _dirs, files in os.walk(os.path.join(ROOT, "data")):
        for name in files:
            if not name.endswith(".json"):
                continue
            p = os.path.join(base, name)
            if os.path.abspath(p) == os.path.abspath(exclude):
                continue
            try:
                obj = json.load(open(p, encoding="utf-8"))
            except Exception:
                continue
            for s in stems(obj):
                out.setdefault(norm(s), p)
    return out


def main():
    issues = []
    external = None
    for leaf in LEAVES:
        bank_path = os.path.join(DATA, leaf, "question-001.json")
        side_path = os.path.join(ROOT, "tools", "verification", f"combo-grammar-{leaf}.json")
        bank = json.load(open(bank_path, encoding="utf-8"))
        side = json.load(open(side_path, encoding="utf-8"))
        if len(bank) != 150:
            issues.append(f"{leaf}: {len(bank)} items, expected 150")
        if len(side) != len(bank):
            issues.append(f"{leaf}: sidecar {len(side)} rows")
        ids = [q.get("id") for q in bank]
        if ids != [f"{leaf}-{i:03d}" for i in range(1, len(bank) + 1)]:
            issues.append(f"{leaf}: ids not sequential")
        seen = {}
        for q, meta in zip(bank, side):
            qid = q.get("id", "?")
            opts = q.get("options") or []
            if len(opts) != 4:
                issues.append(f"{qid}: {len(opts)} options")
                continue
            en = [o.get("en") for o in opts]
            as_ = [o.get("as") for o in opts]
            if len(set(en)) != 4:
                issues.append(f"{qid}: English options not distinct")
            if len(set(as_)) != 4:
                issues.append(f"{qid}: Assamese options not distinct")
            c = q.get("correct")
            if not isinstance(c, int) or not 0 <= c < 4:
                issues.append(f"{qid}: bad correct index")
                continue
            if en[c] != meta["expected_en"]:
                issues.append(f"{qid}: key EN {en[c]!r} != expected {meta['expected_en']!r}")
            if as_[c] != meta["expected_as"]:
                issues.append(f"{qid}: key AS {as_[c]!r} != expected {meta['expected_as']!r}")
            for field, lang in (("q", "en"), ("q", "as"), ("explanation", "en"), ("explanation", "as")):
                if not (q.get(field) or {}).get(lang):
                    issues.append(f"{qid}: empty {field}.{lang}")
            if meta["expected_en"].lower() not in q["explanation"]["en"].lower():
                issues.append(f"{qid}: EN explanation does not print {meta['expected_en']!r}")
            if meta["expected_as"].lower() not in q["explanation"]["as"].lower():
                issues.append(f"{qid}: AS explanation does not print {meta['expected_as']!r}")
            key = norm(q["q"]["en"])
            if key in seen:
                issues.append(f"{qid}: exact duplicate of {seen[key]}")
            seen[key] = qid
        spread = Counter(q["correct"] for q in bank)
        if max(spread.values()) - min(spread.values()) > 1:
            issues.append(f"{leaf}: key spread skewed: {dict(spread)}")
        if external is None:
            external = {}
            for base, _dirs, files in os.walk(os.path.join(ROOT, "data")):
                for name in files:
                    if not name.endswith(".json"):
                        continue
                    p = os.path.join(base, name)
                    if os.path.abspath(p) in {os.path.abspath(os.path.join(DATA, x, "question-001.json")) for x in LEAVES}:
                        continue
                    try:
                        obj = json.load(open(p, encoding="utf-8"))
                    except Exception:
                        continue
                    for s in stems(obj):
                        external.setdefault(norm(s), p)
        for q in bank:
            hit = external.get(norm(q["q"]["en"]))
            if hit:
                issues.append(f"{q['id']}: exact duplicate in {os.path.relpath(hit, ROOT)}")
        print(f"{leaf}: {len(bank)} items, key {dict(spread)}")

    if issues:
        print(f"FAILED: {len(issues)} issue(s)")
        for x in issues[:80]:
            print("  ERROR", x)
        return 1
    print("OK: 5 banks x 150 items; keys, options, explanations and duplicates all clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())

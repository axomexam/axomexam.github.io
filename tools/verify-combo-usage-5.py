#!/usr/bin/env python3
"""Independent QA gate for the five Usage & Comprehension banks."""

import json
import os
import re
import sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "usage-comprehension")
LEAVES = ["error-spotting", "fill-in-the-blanks", "reading-comprehension",
          "sentence-improvement", "sentence-rearrangement"]
TARGET = 200


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def words(s):
    return Counter(re.findall(r"[a-z0-9]+", str(s).lower()))


def check(leaf):
    path = os.path.join(DATA, leaf, "question-001.json")
    bank = json.load(open(path, encoding="utf-8"))
    errors = []
    if len(bank) != TARGET:
        errors.append(f"count {len(bank)} != {TARGET}")
    ids = [q.get("id") for q in bank]
    if len(set(ids)) != len(ids):
        errors.append("duplicate ids")
    keys = Counter()
    stems = Counter()
    for n, q in enumerate(bank, 1):
        qid = q.get("id", f"#{n}")
        if qid != f"{leaf}-{n:03d}":
            errors.append(f"{qid}: bad id")
        qq = q.get("q", {})
        if not qq.get("en") or not qq.get("as"):
            errors.append(f"{qid}: missing bilingual question")
            continue
        stems[norm(qq["en"])] += 1
        opts = q.get("options", [])
        if len(opts) != 4:
            errors.append(f"{qid}: {len(opts)} options")
            continue
        if not all(o.get("en") and o.get("as") for o in opts):
            errors.append(f"{qid}: empty option")
        if len({norm(o["en"]) for o in opts}) != 4:
            errors.append(f"{qid}: duplicate English option")
        if len({o["as"].strip().lower() for o in opts}) != 4:
            errors.append(f"{qid}: duplicate Assamese option")
        k = q.get("correct")
        if not isinstance(k, int) or not 0 <= k < 4:
            errors.append(f"{qid}: bad key")
            continue
        keys[k] += 1
        exp = q.get("explanation", {})
        if not exp.get("en") or not exp.get("as"):
            errors.append(f"{qid}: missing bilingual explanation")
            continue
        if re.search(r"option\s*[A-D]|বিকল্প\s*[A-D]", exp["en"] + exp["as"], re.I):
            errors.append(f"{qid}: option-letter reference")
        if opts[k]["en"].lower() not in exp["en"].lower():
            errors.append(f"{qid}: English explanation misses key")
        if opts[k]["as"].lower() not in exp["as"].lower():
            errors.append(f"{qid}: Assamese explanation misses key")

        if leaf == "error-spotting":
            m = re.match(r"Find the error in the sentence: '(.+)'$", qq["en"])
            if not m:
                errors.append(f"{qid}: wrong stem format")
            elif opts[k]["en"].lower() not in m.group(1).lower():
                errors.append(f"{qid}: key not in sentence")
            if "The error is" not in exp["en"]:
                errors.append(f"{qid}: error label missing")
        elif leaf == "fill-in-the-blanks":
            if qq["en"].count("___") != 1:
                errors.append(f"{qid}: blank count")
        elif leaf == "reading-comprehension":
            if not qq["en"].startswith("Read the passage:") or "Question:" not in qq["en"]:
                errors.append(f"{qid}: reading stem format")
        elif leaf == "sentence-improvement":
            if not qq["en"].startswith("Improve the sentence: '"):
                errors.append(f"{qid}: improvement stem format")
        elif leaf == "sentence-rearrangement":
            if not qq["en"].startswith("Arrange the words into a meaningful sentence:"):
                errors.append(f"{qid}: rearrangement stem format")
            if any(not o["en"].rstrip().endswith((".", "?")) for o in opts):
                errors.append(f"{qid}: option punctuation")
            ws = [words(o["en"]) for o in opts]
            if any(w != ws[0] for w in ws[1:]):
                errors.append(f"{qid}: options are not the same word set")
    for stem, c in stems.items():
        if c > 1:
            errors.append(f"duplicate stem x{c}: {stem[:70]}")
    for i in range(4):
        if keys[i] != TARGET // 4:
            errors.append(f"key {i} count {keys[i]}")
    return errors


def main():
    total = 0
    bad = False
    for leaf in LEAVES:
        errs = check(leaf)
        total += 1
        if errs:
            bad = True
            print(f"FAIL {leaf}: {len(errs)} issue(s)")
            for e in errs[:12]:
                print("  -", e)
        else:
            print(f"OK   {leaf}: 200 items, 4 options, balanced keys, bilingual QA")
    if bad:
        sys.exit(1)
    print(f"OK: {total} usage-comprehension banks x {TARGET} = {total * TARGET} bilingual items")


if __name__ == "__main__":
    main()

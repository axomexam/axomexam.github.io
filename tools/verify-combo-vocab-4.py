#!/usr/bin/env python3
"""Verify the four 150-item vocabulary banks."""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data")
BASE = os.path.join(DATA, "exams", "assam-police-combo", "general-english", "vocabulary")
LEAVES = ["spelling-correction", "synonyms-antonyms", "idioms-phrases", "one-word-substitution"]
EXPECTED = {"spelling-correction": 150, "synonyms-antonyms": 401, "idioms-phrases": 401, "one-word-substitution": 401}


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", str(s).lower())


def main():
    errors = []
    external = {}
    for dirpath, _, files in os.walk(DATA):
        if "question-001.json" not in files:
            continue
        path = os.path.join(dirpath, "question-001.json")
        if not path.startswith(os.path.join(DATA, "exams", "assam-police-combo")):
            continue
        try:
            items = json.load(open(path, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(items, list):
            continue
        for q in items:
            if isinstance(q, dict) and "q" in q:
                external.setdefault(norm(q["q"].get("en", "")), []).append(path)

    for leaf in LEAVES:
        path = os.path.join(BASE, leaf, "question-001.json")
        bank = json.load(open(path, encoding="utf-8"))
        if len(bank) != EXPECTED[leaf]:
            errors.append(f"{leaf}: expected {EXPECTED[leaf]} items, got {len(bank)}")
        keys = {0: 0, 1: 0, 2: 0, 3: 0}
        seen = set()
        for q in bank:
            qid = q.get("id", "?")
            if not q.get("q", {}).get("en") or not q.get("q", {}).get("as"):
                errors.append(f"{qid}: missing bilingual question")
            if not q.get("explanation", {}).get("en") or not q.get("explanation", {}).get("as"):
                errors.append(f"{qid}: missing bilingual explanation")
            opts = q.get("options", [])
            if len(opts) != 4:
                errors.append(f"{qid}: expected 4 options, got {len(opts)}")
                continue
            ens = [o.get("en", "") for o in opts]
            ass = [o.get("as", "") for o in opts]
            if len(set(ens)) != 4:
                errors.append(f"{qid}: duplicate English options {ens}")
            if len(set(ass)) != 4:
                errors.append(f"{qid}: duplicate Assamese options {ass}")
            k = q.get("correct")
            if k not in keys:
                errors.append(f"{qid}: invalid key {k}")
                continue
            keys[k] += 1
            if opts[k]["en"] not in q["explanation"]["en"]:
                errors.append(f"{qid}: EN explanation does not print the key")
            if opts[k]["as"] not in q["explanation"]["as"]:
                errors.append(f"{qid}: AS explanation does not print the key")
            for lang in ("en", "as"):
                text = q["explanation"][lang]
                if re.search(r"option\s*\(?[A-D]\)?|বিকল্প\s*[A-D]", text, re.I):
                    errors.append(f"{qid}: {lang} explanation references an option letter")
            key = norm(q["q"]["en"])
            if key in seen:
                errors.append(f"{qid}: exact duplicate stem inside {leaf}")
            seen.add(key)
            others = [p for p in external.get(key, []) if not p.startswith(os.path.join(BASE, leaf))]
            if others:
                errors.append(f"{qid}: exact duplicate in {others[0]}")
        if max(keys.values()) - min(keys.values()) > 1:
            errors.append(f"{leaf}: key spread too wide {keys}")
        print(f"{leaf}: {len(bank)} items, key {keys}")

    if errors:
        print("FAILED:", len(errors), "issue(s)")
        for e in errors[:40]:
            print("  ERROR", e)
        sys.exit(1)
    print("OK: spelling 150 + three 400+ banks; options, keys, explanations and duplicates clean")


if __name__ == "__main__":
    main()

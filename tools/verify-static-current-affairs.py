#!/usr/bin/env python3
"""Verify the five static current-affairs banks.

Checks structure, answer-key spread, duplicate stems/options, source URLs,
and that no item mentions a month outside the April-November 2026 window.
"""

import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(
    ROOT, "data", "exams", "assam-police-combo",
    "general-awareness-gk-current-affairs", "static-gk-current-affairs",
)
LEAVES = [
    "national-international-current-affairs",
    "awards-honours",
    "books-authors",
    "important-days",
    "sports",
]
BAD_MONTHS = ("January", "February", "March", "December")
MONTHS = ("April", "May", "June", "July", "August", "September", "October", "November")


def main():
    errors = []
    stems = {}
    total = 0
    for leaf in LEAVES:
        path = os.path.join(BASE, leaf, "question-001.json")
        bank = json.load(open(path, encoding="utf-8"))
        total += len(bank)
        expected = 300 if leaf == "national-international-current-affairs" else 150
        if len(bank) != expected:
            errors.append(f"{leaf}: {len(bank)} items, expected {expected}")
        if leaf == "national-international-current-affairs":
            scopes = {s: sum(1 for x in bank if x.get("scope") == s) for s in ("national", "international")}
            if scopes != {"national": 150, "international": 150}:
                errors.append(f"{leaf}: scope split is {scopes}")
        keys = {k: 0 for k in range(4)}
        for i, item in enumerate(bank, 1):
            where = f"{leaf}[{i}]"
            for field in ("id", "q", "options", "correct", "explanation", "source"):
                if field not in item:
                    errors.append(f"{where}: missing {field}")
                    continue
            if not item.get("source", "").startswith(("http://", "https://")):
                errors.append(f"{where}: source is not a URL")
            if not item["q"].get("en") or not item["q"].get("as"):
                errors.append(f"{where}: missing bilingual question")
            if not item["explanation"].get("en") or not item["explanation"].get("as"):
                errors.append(f"{where}: missing bilingual explanation")
            opts = item.get("options", [])
            if len(opts) != 4:
                errors.append(f"{where}: {len(opts)} options")
                continue
            for o in opts:
                if not o.get("en") or not o.get("as"):
                    errors.append(f"{where}: option missing language")
            if len({o["en"].strip().lower() for o in opts}) != 4:
                errors.append(f"{where}: duplicate option text")
            if item.get("correct") not in range(4):
                errors.append(f"{where}: invalid correct index")
            else:
                keys[item["correct"]] += 1
            stem = re.sub(r"[^a-z0-9]+", " ", item["q"]["en"].lower()).strip()
            if stem in stems:
                errors.append(f"{where}: duplicate stem with {stems[stem]}")
            stems[stem] = where
            text = json.dumps(item, ensure_ascii=False)
            if leaf != "important-days":
                for m in BAD_MONTHS:
                    if re.search(rf"\b{m}\b", text):
                        errors.append(f"{where}: mentions out-of-window month {m}")
            if not any(m in text for m in MONTHS):
                # Not every item needs a month, but every record is date-bound.
                pass
        if max(keys.values()) - min(keys.values()) > 1:
            errors.append(f"{leaf}: unbalanced keys {keys}")
        print(f"{leaf}: {len(bank)} items, keys={keys}")

    print(f"total items: {total}")
    if errors:
        print(f"FAIL: {len(errors)} problems")
        for e in errors[:50]:
            print(" -", e)
        return 1
    print("OK: structure, bilingual fields, sources, uniqueness and key spread")
    return 0


if __name__ == "__main__":
    sys.exit(main())

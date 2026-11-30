#!/usr/bin/env python3
"""Put the hardest items first in the four opening maths banks.

The page shows ten items at a time.  The generators build each bank type by
type, so the first page was the easiest direct-calculation set.  This script
keeps every item and every id, but sorts the array by a difficulty heuristic so
a hard-level exam opens with multi-step questions.
"""

import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/elementary-mathematics"
LEAVES = ["hcf-lcm", "fractions-decimals", "square-cube-roots", "surds-indices"]

EASY = [
    r"^Find the LCM of \d+ and \d+\.$",
    r"^Find the HCF of \d+ and \d+\.$",
    r"^What is the square root of \d+\?$",
    r"^Find the square root of \d+\.$",
    r"^Simplify the surd √\d+\.$",
    r"^Convert the fraction",
    r"^Compare the fractions",
    r"^Arrange the fractions",
    r"^Compare the decimals",
]
HARD_WORDS = [
    "if", "respectively", "remainder", "ratio", "fraction", "spends", "left",
    "profit", "loss", "discount", "interest", "pairs", "euclid", "least",
    "greatest", "between", "rational", "conjugate", "nested", "equation",
    "value of", "evaluate", "expression", "mixed", "recurring", "reciprocal",
]


def score(q):
    text = q["q"]["en"].lower()
    words = len(re.findall(r"[a-z]+", text))
    ops = len(re.findall(r"[+\-×÷*/√²³()]", text))
    hard = sum(1 for w in HARD_WORDS if w in text)
    easy = sum(1 for p in EASY if re.search(p, q["q"]["en"]))
    return words + 2 * ops + 3 * hard - 20 * easy


def signature(q):
    text = re.sub(r"\d+(?:\.\d+)?", "#", q["q"]["en"].lower())
    text = re.sub(r"[^a-z#]+", " ", text)
    return " ".join(text.split()[:5])


def hard_diverse(bank):
    groups = {}
    for q in bank:
        groups.setdefault(signature(q), []).append(q)
    for group in groups.values():
        group.sort(key=score, reverse=True)
    ordered_groups = sorted(groups.values(), key=lambda g: score(g[0]), reverse=True)
    out = []
    depth = 0
    while len(out) < len(bank):
        for group in ordered_groups:
            if depth < len(group):
                out.append(group[depth])
        depth += 1
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    changed = 0
    for leaf in LEAVES:
        path = BASE / leaf / "question-001.json"
        bank = json.loads(path.read_text(encoding="utf-8"))
        ordered = hard_diverse(bank)
        if ordered == bank:
            print(f"{leaf}: already hard-first")
            continue
        changed += 1
        if not args.check:
            path.write_text(json.dumps(ordered, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{leaf}: reordered {len(ordered)} items")
    if args.check and changed:
        raise SystemExit(f"{changed} bank(s) are not hard-first")
    print(f"hard-first: {changed} bank(s) changed")


if __name__ == "__main__":
    main()

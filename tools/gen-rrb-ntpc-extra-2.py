#!/usr/bin/env python3
"""Build the authored banks and full paper sets 16-18 for RRB NTPC.

The three modules under tools/rrb-ntpc-extra2/ hold the hand-authored papers
(30 mathematics, 30 reasoning and 40 general-awareness items per paper). This
script

 1. rebalances the option order of every item so the key is spread across A-D,
 2. writes data/exam-mock-sets/extra/rrb-ntpc/<section>/question-002.json,
 3. writes data/exam-mock-sets/rrb-ntpc/set-<n>.json for each paper that is
    complete in all three sections, and
 4. rewrites the set manifest (index.json) with the new count.

Only complete papers become a set, so the banks can grow a paper at a time.
Existing sets are never touched: this script owns set-16 onwards only.

Usage:
    python3 tools/gen-rrb-ntpc-extra-2.py            # write
    python3 tools/gen-rrb-ntpc-extra-2.py --check    # report drift, write nothing
"""

import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools", "rrb-ntpc-extra2"))

import mathematics as math_items
import reasoning as reason_items
import general_awareness as ga_items  # noqa: E402

def _more(module):
    """Later papers live in their own modules, one file per paper."""
    try:
        mod = __import__(module)
    except ImportError:
        return []
    return getattr(mod, "ITEMS", [])

MATH = list(math_items.ITEMS) + _more("p2_math") + _more("p3_math")
REAS = list(reason_items.ITEMS) + _more("p2_reas") + _more("p3_reas")
GA = list(ga_items.ITEMS) + _more("p2_ga") + _more("p3_ga")

CHECK = "--check" in sys.argv

BANK = os.path.join(ROOT, "data", "exam-mock-sets", "extra", "rrb-ntpc")
SETS = os.path.join(ROOT, "data", "exam-mock-sets", "rrb-ntpc")
FIRST_SET = 16
PER_PAPER = {"mathematics": 30, "reasoning": 30, "general-awareness": 40}
SECTIONS = {
    "mathematics": (MATH, "math"),
    "reasoning": (REAS, "reas"),
    "general-awareness": (GA, "ga"),
}
BLUEPRINT = {
    "durationMinutes": 90,
    "totalMarks": 100,
    "marksPerQuestion": 1,
    "negativeMarking": 0.33,
    "sections": [
        {"id": "mathematics", "questions": 30,
         "label": {"en": "Section A: Mathematics", "as": "শাখা A: গণিত"}},
        {"id": "reasoning", "questions": 30,
         "label": {"en": "Section B: General Intelligence & Reasoning",
                   "as": "শাখা B: সাধাৰণ বুদ্ধিমত্তা আৰু যুক্তি"}},
        {"id": "general-awareness", "questions": 40,
         "label": {"en": "Section C: General Awareness", "as": "শাখা C: সাধাৰণ জ্ঞান"}},
    ],
}

# A fixed permutation keeps the key spread over A-D without a visible cycle.
PERM = [2, 0, 3, 1]


def rebalance(opts, ans, seed):
    """Return (options, correct) with the right option moved to a spread slot."""
    correct_opt = opts[ans]
    others = [o for i, o in enumerate(opts) if i != ans]
    rot = seed % len(others)
    others = others[rot:] + others[:rot]
    target = PERM[seed % len(PERM)]
    out = []
    it = iter(others)
    for slot in range(4):
        out.append(correct_opt if slot == target else next(it))
    return out, target


def build_item(item, ident, seed):
    opts, correct = rebalance(item["opts"], item["ans"], seed)
    out = {
        "id": ident,
        "q": {"en": item["en"], "as": item["as_"]},
        "options": [{"en": e, "as": a} for e, a in opts],
        "correct": correct,
        "explanation": {"en": item["exp_en"], "as": item["exp_as"]},
    }
    if item.get("src"):
        out["source"] = item["src"]
    return out


def validate(ident, item):
    problems = []
    if len(item["opts"]) != 4:
        problems.append("options != 4")
    texts = [o[0].strip().lower() for o in item["opts"]]
    if len(set(texts)) != 4:
        problems.append("duplicate option text")
    if not item["as_"].strip():
        problems.append("empty Assamese stem")
    if not all(a.strip() for _, a in item["opts"]):
        problems.append("empty Assamese option")
    if len(item["exp_en"]) < 90:
        problems.append("EN explanation under 90 chars")
    if len(item["exp_as"]) < 70:
        problems.append("AS explanation under 70 chars")
    if not any("\u0980" <= c <= "\u09ff" for c in item["exp_as"]):
        problems.append("AS explanation has no Assamese script")
    return ["%s: %s" % (ident, p) for p in problems]


def write(path, payload):
    body = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    prev = open(path, encoding="utf8").read() if os.path.exists(path) else None
    if prev == body:
        return False
    if not CHECK:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf8") as fh:
            fh.write(body)
    return True


def main():
    errors = []
    banks = {}
    for section, (items, short) in SECTIONS.items():
        built = []
        for i, item in enumerate(items, 1):
            ident = "rrb-ntpc-x2-%s-%03d" % (short, i)
            errors.extend(validate(ident, item))
            built.append(build_item(item, ident, i - 1 + {"math": 1, "reas": 2, "ga": 3}[short]))
        banks[section] = built

    changed = 0
    for section, built in banks.items():
        changed += write(os.path.join(BANK, section, "question-002.json"), built)

    papers = min(len(banks[s]) // PER_PAPER[s] for s in PER_PAPER)
    made = []
    for p in range(papers):
        n = FIRST_SET + p
        questions = []
        for section in ("mathematics", "reasoning", "general-awareness"):
            start = p * PER_PAPER[section]
            questions.extend(banks[section][start:start + PER_PAPER[section]])
        # Deal the paper out section by section, then interleave the way the
        # real paper reads: take every 4th item from each section in turn.
        mixed = []
        buckets = {}
        for q in questions:
            key = q["id"].rsplit("-", 2)[1]
            buckets.setdefault(key, []).append(q)
        order = ["math", "reas", "ga"]
        while any(buckets.values()):
            for key in order:
                if buckets.get(key):
                    mixed.append(buckets[key].pop(0))
        payload = {
            "setNumber": n,
            "title": "Full Paper Set %d" % n,
            "exam": "rrb-ntpc",
            "blueprint": BLUEPRINT,
            "questions": mixed,
        }
        changed += write(os.path.join(SETS, "set-%d.json" % n), payload)
        made.append(n)

    manifest = {
        "exam": "rrb-ntpc",
        "count": FIRST_SET - 1 + len(made),
        "questions": 100,
        "sets": list(range(1, FIRST_SET + len(made))),
    }
    changed += write(os.path.join(SETS, "index.json"), manifest)

    print("[%s] RRB NTPC authored papers" % ("check" if CHECK else "write"))
    for section, built in banks.items():
        spread = {}
        for q in built:
            spread[q["correct"]] = spread.get(q["correct"], 0) + 1
        print("  %-18s %3d items | key spread %s" % (section, len(built), dict(sorted(spread.items()))))
    print("  complete papers: %s" % (made or "none"))
    print("  manifest count: %d" % manifest["count"])
    print("  files changed: %d" % changed)
    if errors:
        print("\nVALIDATION FAILED (%d)" % len(errors))
        for e in errors:
            print("  " + e)
        return 1
    print("  validation: ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())

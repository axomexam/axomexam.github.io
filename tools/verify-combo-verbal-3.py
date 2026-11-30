#!/usr/bin/env python3
"""Independently re-check the three remaining Assam Police Combo banks.

The generator stores a rule tag and the numbers/directions used.  This
verifier rebuilds every answer from those tags and compares it with the
stored key.  It also checks option distinctness, key balance and duplicate
stems.
"""

import json
import math
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning")
VERIFY = os.path.join(ROOT, "tools", "verification")
LEAVES = ["blood-relations", "direction-sense", "ranking-ordering"]

RIGHT = {"north": "east", "east": "south", "south": "west", "west": "north"}
ORDER = ["north", "east", "south", "west"]


def rotate(d, degrees, cw=True):
    steps = (degrees // 90) * (1 if cw else -1)
    return ORDER[(ORDER.index(d) + steps) % 4]


def expected(kind, args):
    if kind == "br_parent":
        return "father" if args["g"] == "father" else "mother"
    if kind == "br_grandparent":
        return "grandfather" if args["g"] == "father" else "grandmother"
    if kind == "br_sibling":
        return "brother" if args["g"] == "son" else "sister"
    if kind == "br_uncle":
        return "uncle" if args["g"] == "brother" else "aunt"
    if kind == "br_nephew":
        return "nephew" if args["g"] == "son" else "niece"
    if kind == "br_cousin":
        return "cousin"
    if kind == "br_grandchild":
        return "grandson" if args["g"] == "son" else "granddaughter"
    if kind == "br_inlaw":
        return {
            "son": "son-in-law",
            "daughter": "daughter-in-law",
            "father": "father-in-law",
            "mother": "mother-in-law",
        }[args["t"]]
    if kind == "br_complex":
        if args["t"] == "parent":
            return args["g"]
        return args["g"]
    if kind == "br_complex2":
        if args["t"] == "cousin":
            return "cousin"
        return "uncle" if args["g"] == "father" else "aunt"

    if kind == "dir_sum":
        return f"{args['x'] + args['y']} km"
    if kind == "dir_diff":
        return f"{args['x'] - args['y']} km"
    if kind == "dir_pyth":
        return f"{math.isqrt(args['x'] ** 2 + args['y'] ** 2)} km"
    if kind == "dir_turn":
        return RIGHT[args["d"]] if args["side"] == "right" else ORDER[(ORDER.index(args["d"]) - 1) % 4]
    if kind == "dir_three_dist":
        return f"{args['y']} km"
    if kind == "dir_three_dir":
        return RIGHT[args["d"]]
    if kind == "dir_shadow":
        return "west" if args["sunrise"] else "east"
    if kind == "dir_turns":
        return rotate(rotate(args["d"], args["a1"], args["cw1"]), args["a2"], args["cw2"])
    if kind == "dir_net":
        return "0 km" if args["mode"] == "closed" else f"{abs(args['x'] - args['y'])} km"

    if kind == "rank_total":
        return str(args["top"] + args["bottom"] - 1)
    if kind == "rank_top":
        return str(args["total"] - args["bottom"] + 1)
    if kind == "rank_bottom":
        return str(args["total"] - args["top"] + 1)
    if kind == "rank_between":
        return str(abs(args["t2"] - args["t1"]) - 1)
    if kind == "rank_swap_top":
        return str(args["t2"])
    if kind == "rank_leave":
        return str(args["top"] - args["k"])
    if kind == "rank_below":
        return str(args["top"] + args["k"])
    if kind == "rank_middle":
        return str((args["total"] + 1) // 2)
    if kind == "rank_row_total":
        return str(args["left"] + args["right"] - 1)
    if kind == "rank_swap_bottom":
        return str(args["total"] - args["t2"] + 1)

    raise ValueError(f"unknown verify kind {kind}")


def check_bank(leaf):
    path = os.path.join(DATA, leaf, "question-001.json")
    bank = json.load(open(path, encoding="utf-8"))
    manifest = json.load(open(os.path.join(VERIFY, f"combo-verbal-{leaf}.json"), encoding="utf-8"))
    issues = []
    if len(bank) != 100:
        issues.append(f"expected 100 items, got {len(bank)}")
    if len(manifest["items"]) != len(bank):
        issues.append("manifest length mismatch")

    seen = set()
    keys = Counter()
    for i, (q, m) in enumerate(zip(bank, manifest["items"]), 1):
        if q["id"] != m["id"]:
            issues.append(f"{q['id']}: manifest id {m['id']}")
        stem = re.sub(r"\s+", " ", q["q"]["en"].strip().lower())
        if stem in seen:
            issues.append(f"{q['id']}: duplicate stem")
        seen.add(stem)
        opts = [o["en"] for o in q["options"]]
        if len(opts) != 4 or len(set(opts)) != 4:
            issues.append(f"{q['id']}: options not four distinct: {opts}")
        if q["correct"] not in range(4):
            issues.append(f"{q['id']}: bad correct index")
            continue
        keys[q["correct"]] += 1
        answer = opts[q["correct"]]
        want = expected(m["kind"], m["args"])
        if answer != want:
            issues.append(f"{q['id']}: key {answer!r} != expected {want!r} ({m['kind']} {m['args']})")
        if len(q["explanation"]["en"].split()) < 6:
            issues.append(f"{q['id']}: short explanation")
        if not q["q"]["as"] or not q["explanation"]["as"]:
            issues.append(f"{q['id']}: missing Assamese")
    for k in range(4):
        if keys[k] != 25:
            issues.append(f"key {k}: {keys[k]} (need 25)")
    return issues


def main():
    failed = False
    for leaf in LEAVES:
        issues = check_bank(leaf)
        if issues:
            failed = True
            print(f"FAIL {leaf}")
            for issue in issues[:20]:
                print("  -", issue)
        else:
            print(f"OK   {leaf}: 100 items, 4 options, balanced keys, answers recomputed")
    if failed:
        raise SystemExit(1)
    print("OK: 3 banks x 100 = 300 bilingual items")


if __name__ == "__main__":
    main()

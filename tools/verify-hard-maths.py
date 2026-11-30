#!/usr/bin/env python3
"""Recompute every hard maths key from its manifest and compare with the bank."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/exams/assam-police-combo/elementary-mathematics"
VERIFY = ROOT / "tools/verification"

from gen_hard_maths_four import HCF_KINDS
from hard_maths_frac import FRAC_KINDS
from hard_maths_roots import ROOT_KINDS
from hard_maths_surds import SURD_KINDS

ALL_KINDS = {
    "hcf-lcm": HCF_KINDS,
    "fractions-decimals": FRAC_KINDS,
    "square-cube-roots": ROOT_KINDS,
    "surds-indices": SURD_KINDS,
}


def main(leaves):
    bad = 0
    for leaf in leaves:
        bank = json.loads((DATA / leaf / "question-001.json").read_text(encoding="utf-8"))
        manifest = json.loads((VERIFY / f"combo-maths-{leaf}.json").read_text(encoding="utf-8"))
        by_id = {q["id"]: q for q in bank}
        for entry in manifest["items"]:
            q = by_id[entry["id"]]
            builder, _ = ALL_KINDS[leaf][entry["kind"]]
            data = builder(*entry["args"])
            expected = str(data["ans"])
            actual = q["options"][q["correct"]]["en"]
            if actual != expected:
                print(f"ERROR {leaf}/{entry['id']}: stored {actual!r} != recomputed {expected!r}")
                bad += 1
            if len(q["options"]) != 4 or len({o["en"] for o in q["options"]}) != 4:
                print(f"ERROR {leaf}/{entry['id']}: options are not four distinct values")
                bad += 1
            if not q["q"]["en"] or not q["q"]["as"] or not q["explanation"]["en"] or not q["explanation"]["as"]:
                print(f"ERROR {leaf}/{entry['id']}: missing bilingual text")
                bad += 1
        keys = [q["correct"] for q in bank]
        if max(keys.count(i) for i in range(4)) - min(keys.count(i) for i in range(4)) > 2:
            print(f"ERROR {leaf}: key spread is skewed {[keys.count(i) for i in range(4)]}")
            bad += 1
        print(f"{leaf}: {len(bank)} items checked")
    if bad:
        print(f"FAILED: {bad} issue(s)")
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    leaves = sys.argv[1:] or ["hcf-lcm", "fractions-decimals", "square-cube-roots", "surds-indices"]
    raise SystemExit(main(leaves))

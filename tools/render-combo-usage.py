#!/usr/bin/env python3
"""Render the 200-question Usage & Comprehension banks into the static pages."""

import importlib.util
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("render_combo_qa", os.path.join(HERE, "render-combo-qa.py"))
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)

ROOT = base.ROOT
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "usage-comprehension")
LEAVES = ["error-spotting", "fill-in-the-blanks", "reading-comprehension",
          "sentence-improvement", "sentence-rearrangement"]


def main():
    changed = 0
    for leaf in LEAVES:
        bank = json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))
        en_page = os.path.join(ROOT, "exams", "assam-police-combo", "general-english", "usage-comprehension", leaf, "index.html")
        as_page = os.path.join(ROOT, "as", "exams", "assam-police-combo", "general-english", "usage-comprehension", leaf, "index.html")
        c1 = base.rewrite(en_page, base.en_block(bank))
        c2 = base.rewrite(as_page, base.as_block(bank))
        changed += int(c1) + int(c2)
        print(f"{leaf}: {len(bank)} questions, en {'changed' if c1 else 'clean'}, as {'changed' if c2 else 'clean'}")
    print(("drift: " if base.CHECK else "changed: ") + str(changed))


if __name__ == "__main__":
    main()

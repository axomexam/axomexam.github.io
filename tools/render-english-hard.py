#!/usr/bin/env python3
"""Render the eight hard General English banks into EN and AS pages."""

import json
import os
import runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANKS = [
    ("parts-of-speech", "grammar"), ("articles", "grammar"),
    ("tenses", "grammar"), ("subject-verb-agreement", "grammar"),
    ("active-passive-voice", "grammar"), ("direct-indirect-speech", "grammar"),
    ("error-spotting", "usage-comprehension"), ("fill-in-the-blanks", "usage-comprehension"),
]
r = runpy.run_path(os.path.join(ROOT, "tools", "render-combo-qa.py"), run_name="render_mod")
r["CHECK"] = False
for leaf, section in BANKS:
    bank = json.load(open(os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", section, leaf, "question-001.json"), encoding="utf-8"))
    en_page = os.path.join(ROOT, "exams", "assam-police-combo", "general-english", section, leaf, "index.html")
    as_page = os.path.join(ROOT, "as", "exams", "assam-police-combo", "general-english", section, leaf, "index.html")
    c1 = r["rewrite"](en_page, r["en_block"](bank))
    c2 = r["rewrite"](as_page, r["as_block"](bank))
    for path in (en_page, as_page):
        h = open(path, encoding="utf-8").read()
        for old in ("410 practice questions", "150 practice questions", "200 practice questions"):
            h = h.replace(old, "120 practice questions")
        h = h.replace("150 Questions with Answers", "120 Questions with Answers")
        h = h.replace("200 Questions with Answers", "120 Questions with Answers")
        h = h.replace("৪১০ টা অনুশীলন প্ৰশ্ন", "১২০ টা অনুশীলন প্ৰশ্ন")
        h = h.replace("২০০ টা অনুশীলন প্ৰশ্ন", "১২০ টা অনুশীলন প্ৰশ্ন")
        h = h.replace("১৫০ টা অনুশীলন প্ৰশ্ন", "১২০ টা অনুশীলন প্ৰশ্ন")
        h = h.replace("410 টা অনুশীলন প্ৰশ্ন", "১২০ টা অনুশীলন প্ৰশ্ন")
        open(path, "w", encoding="utf-8").write(h)
    print(leaf, len(bank), "en", c1, "as", c2)

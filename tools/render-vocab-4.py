#!/usr/bin/env python3
"""Render the four 150-item vocabulary banks into their EN and AS pages."""

import json
import os
import runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEAVES = ["spelling-correction", "synonyms-antonyms", "idioms-phrases", "one-word-substitution"]
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "vocabulary")

r = runpy.run_path(os.path.join(ROOT, "tools", "render-combo-qa.py"), run_name="render_mod")
r["CHECK"] = False
for leaf in LEAVES:
    bank = json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))
    en_page = os.path.join(ROOT, "exams", "assam-police-combo", "general-english", "vocabulary", leaf, "index.html")
    as_page = os.path.join(ROOT, "as", "exams", "assam-police-combo", "general-english", "vocabulary", leaf, "index.html")
    c1 = r["rewrite"](en_page, r["en_block"](bank))
    c2 = r["rewrite"](as_page, r["as_block"](bank))
    label_en = "150 practice questions" if leaf == "spelling-correction" else "400+ practice questions"
    label_as = "১৫০ টা অনুশীলন প্ৰশ্ন" if leaf == "spelling-correction" else "৪০০+ টা অনুশীলন প্ৰশ্ন"
    short_as = "১৫০ টা প্ৰশ্ন" if leaf == "spelling-correction" else "৪০০+ টা প্ৰশ্ন"
    for path in (en_page, as_page):
        h = open(path, encoding="utf-8").read()
        h = h.replace("sample question with answer and explanation", label_en + " with answers and explanations")
        h = h.replace("Every sample question is given", "Every question is given")
        h = h.replace("নমুনা প্ৰশ্ন।", label_as + "।")
        h = h.replace("প্ৰতিটো নমুনা প্ৰশ্ন", "প্ৰতিটো প্ৰশ্ন")
        for old in ("150 practice questions", "400+ practice questions"):
            h = h.replace(old, label_en)
        for old in ("১৫০ টা অনুশীলন প্ৰশ্ন", "৪০০+ টা অনুশীলন প্ৰশ্ন"):
            h = h.replace(old, label_as)
        for old in ("১৫০ টা প্ৰশ্ন", "৪০০+ টা প্ৰশ্ন"):
            h = h.replace(old, short_as)
        open(path, "w", encoding="utf-8").write(h)
    print(leaf, len(bank), "en", c1, "as", c2)

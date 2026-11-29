#!/usr/bin/env python3
"""Render the 410-item parts-of-speech block into the EN and AS pages."""

import json
import os
import runpy

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BANK = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar", "parts-of-speech", "question-001.json")
EN_PAGE = os.path.join(ROOT, "exams", "assam-police-combo", "general-english", "grammar", "parts-of-speech", "index.html")
AS_PAGE = os.path.join(ROOT, "as", "exams", "assam-police-combo", "general-english", "grammar", "parts-of-speech", "index.html")

r = runpy.run_path(os.path.join(ROOT, "tools", "render-combo-qa.py"), run_name="render_mod")
r["CHECK"] = False
bank = json.load(open(BANK, encoding="utf-8"))
print("en changed", r["rewrite"](EN_PAGE, r["en_block"](bank)))
print("as changed", r["rewrite"](AS_PAGE, r["as_block"](bank)))

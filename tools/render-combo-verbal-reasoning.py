#!/usr/bin/env python3
"""Rebuild the static (crawler / no-JS) question block on the three new
Assam Police Combo verbal-reasoning topic pages and their Assamese twins.

The markup keeps the same class names as the copied book pages, so the
existing stylesheet continues to control the layout.

Usage:
    python3 tools/render-combo-verbal-reasoning.py
    python3 tools/render-combo-verbal-reasoning.py --check
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning")
CHECK = "--check" in sys.argv
LEAVES = ["clock-calendar", "mathematical-operations", "word-formation-dictionary"]
AS_DIGITS = str.maketrans("0123456789", "0123456789")
AS_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]
SECTION_RE = re.compile(r'<section class="section qs19"><!-- axo-static-qa -->.*?</section>', re.S)


def esc(s):
    return html.escape(str(s), quote=False)


def as_num(n):
    return str(n).translate(AS_DIGITS)


def en_block(questions):
    out = ['<section class="section qs19"><!-- axo-static-qa --><div class="qa-list qs21">']
    out.append(f'<h2 class="qs22">{len(questions)} Questions with Answers</h2>')
    for i, q in enumerate(questions, 1):
        opts = q["options"]
        out.append('<div class="qa-item qs4">')
        out.append(f'<div class="qs5" lang="en">Q{i}. {esc(q["q"]["en"])}</div>')
        out.append(f'<div class="qs10" lang="as">{esc(q["q"]["as"])}</div>')
        out.append('<div class="qs8">')
        for j, o in enumerate(opts):
            out.append(f'<div class="qs1" lang="en">({EN_LETTERS[j]}) {esc(o["en"])} <span class="qs2" lang="as">{esc(o["as"])}</span></div>')
        out.append('</div>')
        c = q["correct"]
        out.append(f'<div class="qs6" lang="en"><strong>Answer:</strong> <span>{EN_LETTERS[c]}) {esc(opts[c]["en"])}</span></div>')
        out.append(f'<div class="qs9" lang="as">{EN_LETTERS[c]}) {esc(opts[c]["as"])}</div>')
        out.append(f'<div class="qs7" lang="en"><strong>Explanation:</strong> {esc(q["explanation"]["en"])}</div>')
        out.append(f'<div class="qs9" lang="as">{esc(q["explanation"]["as"])}</div>')
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def as_block(questions):
    out = ['<section class="section qs19"><!-- axo-static-qa --><div class="qa-list qs21">']
    out.append(f'<h2 class="qs22">{as_num(len(questions))} টা প্ৰশ্ন আৰু উত্তৰ</h2>')
    for i, q in enumerate(questions, 1):
        opts = q["options"]
        out.append('<div class="qa-item qs4">')
        out.append(f'<div class="qs5" lang="as">{as_num(i)}. {esc(q["q"]["as"])}</div>')
        out.append('<div class="qs8">')
        for j, o in enumerate(opts):
            out.append(f'<div class="qs1" lang="as">({EN_LETTERS[j]}) {esc(o["as"])} <span class="qs3" lang="en">({esc(o["en"])})</span></div>')
        out.append('</div>')
        c = q["correct"]
        out.append(f'<div class="qs6" lang="as"><strong>উত্তৰ:</strong> <span>{EN_LETTERS[c]}) {esc(opts[c]["as"])}</span></div>')
        out.append(f'<div class="qs7" lang="as"><strong>ব্যাখ্যা:</strong> {esc(q["explanation"]["as"])}</div>')
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def main():
    changed = 0
    for leaf in LEAVES:
        bank = json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))
        for lang, page, render in (
            ("en", os.path.join(ROOT, "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning", leaf, "index.html"), en_block),
            ("as", os.path.join(ROOT, "as", "exams", "assam-police-combo", "logical-reasoning", "verbal-reasoning", leaf, "index.html"), as_block),
        ):
            with open(page, encoding="utf-8") as fh:
                source = fh.read()
            if not SECTION_RE.search(source):
                raise SystemExit(f"no static QA section in {page}")
            rendered = SECTION_RE.sub(lambda _: render(bank), source, count=1)
            if rendered != source:
                changed += 1
                if not CHECK:
                    with open(page, "w", encoding="utf-8") as fh:
                        fh.write(rendered)
            print(f"{leaf} {lang} {len(bank)} {'drift' if rendered != source else 'ok'}")
    print(f"render-combo-verbal-reasoning: {changed} page(s) {'would change' if CHECK else 'updated'}")


if __name__ == "__main__":
    main()

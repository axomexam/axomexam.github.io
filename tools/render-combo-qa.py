#!/usr/bin/env python3
"""Rebuild the static (crawler / no-JS) question block on the four Assam
Police Combo Elementary Mathematics topic pages and their Assamese twins.

The runtime replaces #app with its own cards, so this block is only what a
crawler or a no-JS reader sees. The markup is byte-for-byte the pattern the
book already used: same section wrapper, same inline styles, same order of
English and Assamese lines, only more items.

Usage:
    python3 tools/render-combo-qa.py            # write
    python3 tools/render-combo-qa.py --check    # report drift only
"""

import argparse
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "elementary-mathematics")
CHECK = "--check" in sys.argv
LEAVES = ["hcf-lcm", "fractions-decimals", "square-cube-roots", "surds-indices",
          "percentage", "profit-loss", "discount", "simple-compound-interest",
          "ratio-proportion", "partnership", "mixture-alligation", "work-wages", "pipes-cisterns", "time-speed-distance", "problems-on-ages", "area-perimeter-2d", "surface-area-volume-3d", "boats-streams", "algebra-data-interpretation"]
AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
AS_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]
SECTION_OPEN = '<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->'
SECTION_RE = re.compile(r'<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->.*?</section>', re.S)


def esc(s):
    return html.escape(str(s), quote=False)


def as_num(n):
    return str(n).translate(AS_DIGITS)


def en_block(questions):
    out = [SECTION_OPEN, '<div class="qa-list" style="max-width:860px; margin:0 auto;">']
    out.append(f'<h2 style="font-size:1.15rem; margin-bottom:18px;">{len(questions)} Questions with Answers</h2>')
    for i, q in enumerate(questions, 1):
        opts = q["options"]
        out.append('<div class="qa-item" style="margin-bottom:22px;">')
        out.append(f'<div lang="en" style="font-weight:800; font-size:1.02rem; line-height:1.5; margin-bottom:6px;">Q{i}. {esc(q["q"]["en"])}</div>')
        out.append(f'<div lang="as" style="color:#64748b; font-size:0.9rem; line-height:1.6; margin-bottom:8px;">{esc(q["q"]["as"])}</div>')
        out.append('<div style="margin-top:8px; color:#334155;">')
        for j, o in enumerate(opts):
            out.append(f'<div lang="en" style="margin:2px 0;">({EN_LETTERS[j]}) {esc(o["en"])} <span lang="as" style="color:#64748b;">{esc(o["as"])}</span></div>')
        out.append('</div>')
        c = q["correct"]
        out.append(f'<div lang="en" style="margin-top:8px;"><strong>Answer:</strong> <span>{EN_LETTERS[c]}) {esc(opts[c]["en"])}</span></div>')
        out.append(f'<div lang="as" style="color:#64748b; font-size:0.9rem;">{EN_LETTERS[c]}) {esc(opts[c]["as"])}</div>')
        out.append(f'<div lang="en" style="margin-top:6px; font-size:0.9rem; color:#64748b;"><strong>Explanation:</strong> {esc(q["explanation"]["en"])}</div>')
        out.append(f'<div lang="as" style="font-size:0.9rem; color:#64748b;">{esc(q["explanation"]["as"])}</div>')
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def as_block(questions):
    out = [SECTION_OPEN, '<div class="qa-list" style="max-width:860px; margin:0 auto;">']
    out.append(f'<h2 style="font-size:1.15rem; margin-bottom:18px;">উত্তৰসহ {as_num(len(questions))} টা প্ৰশ্ন</h2>')
    for i, q in enumerate(questions, 1):
        opts = q["options"]
        out.append('<div class="qa-item" style="margin-bottom:22px;">')
        out.append(f'<div lang="as" style="font-weight:800; font-size:1.02rem; line-height:1.5; margin-bottom:6px;">প্ৰশ্ন {as_num(i)}. {esc(q["q"]["as"])}</div>')
        out.append(f'<div lang="en" style="color:#64748b; font-size:0.9rem; line-height:1.6; margin-bottom:8px;">{esc(q["q"]["en"])}</div>')
        out.append('<div style="margin-top:8px; color:#334155;">')
        for j, o in enumerate(opts):
            out.append(f'<div lang="as" style="margin:2px 0;">({AS_LETTERS[j]}) {esc(o["as"])}</div>')
        out.append('</div>')
        c = q["correct"]
        out.append(f'<div lang="as" style="margin-top:8px;"><strong>উত্তৰ:</strong> <span>{AS_LETTERS[c]}) {esc(opts[c]["as"])}</span></div>')
        out.append(f'<div lang="as" style="margin-top:6px; font-size:0.9rem; color:#64748b;"><strong>ব্যাখ্যা:</strong> {esc(q["explanation"]["as"])}</div>')
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def rewrite(path, block):
    with open(path, encoding="utf-8") as f:
        old = f.read()
    if not SECTION_RE.search(old):
        raise SystemExit(f"no static QA section in {path}")
    new = SECTION_RE.sub(lambda _m: block, old, count=1)
    if new == old:
        return False
    if not CHECK:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
    return True


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=DATA)
    ap.add_argument("--page-base", default="exams/assam-police-combo/elementary-mathematics")
    ap.add_argument("--leaves", nargs="*", default=LEAVES)
    ap.add_argument("--check", action="store_true")
    args = ap.parse_args()
    global CHECK
    CHECK = args.check
    changed = 0
    for leaf in args.leaves:
        bank = json.load(open(os.path.join(args.dir, leaf, "question-001.json"), encoding="utf-8"))
        en_page = os.path.join(ROOT, args.page_base, leaf, "index.html")
        as_page = os.path.join(ROOT, "as", args.page_base, leaf, "index.html")
        c1 = rewrite(en_page, en_block(bank))
        c2 = rewrite(as_page, as_block(bank))
        changed += int(c1) + int(c2)
        print(f"{leaf}: {len(bank)} questions, en {'changed' if c1 else 'clean'}, as {'changed' if c2 else 'clean'}")
    print(("drift: " if CHECK else "changed: ") + str(changed))


if __name__ == "__main__":
    main()

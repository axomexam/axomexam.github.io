#!/usr/bin/env python3
"""Render the 211-question Assam History bank into the English and Assamese
Assam Police Combo parent pages.

The page is a hub, so the static block is inserted immediately before </main>,
after the sub-category cards.  Re-running the script is idempotent.
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(
    ROOT, "data", "exams", "assam-police-combo",
    "assam-history-geography-polity-economy", "assam-history", "question-001.json",
)
EN_PAGE = os.path.join(
    ROOT, "exams", "assam-police-combo",
    "assam-history-geography-polity-economy", "assam-history", "index.html",
)
AS_PAGE = os.path.join(
    ROOT, "as", "exams", "assam-police-combo",
    "assam-history-geography-polity-economy", "assam-history", "index.html",
)
CHECK = "--check" in sys.argv
AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
AS_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]
SECTION_OPEN = '<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->'
SECTION_RE = re.compile(r'<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->.*?</section>', re.S)


def esc(value):
    return html.escape(str(value), quote=False)


def as_num(n):
    return str(n).translate(AS_DIGITS)


def source_link(url, lang):
    label = "Wikipedia source" if lang == "en" else "ৱিকিপিডিয়া উৎস"
    return (f'<div style="font-size:0.78rem; color:#94a3b8; margin-top:2px;">'
            f'<a href="{esc(url)}" rel="noopener" target="_blank">{label}</a></div>')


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
        out.append(source_link(q["source"], "en"))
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
        out.append(source_link(q["source"], "as"))
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def rewrite(path, block):
    with open(path, encoding="utf-8") as f:
        old = f.read()
    new = re.sub(r'<meta name="robots" content="noindex, follow" /> />',
                 '<meta name="robots" content="index, follow" />', old, count=1)
    if SECTION_RE.search(new):
        new = SECTION_RE.sub(lambda _m: block, new, count=1)
    else:
        if "  </main>" not in new:
            raise SystemExit(f"no </main> in {path}")
        new = new.replace("  </main>", "    " + block + "\n  </main>", 1)
    if new == old:
        return False
    if not CHECK:
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
    return True


def main():
    bank = json.load(open(DATA, encoding="utf-8"))
    c1 = rewrite(EN_PAGE, en_block(bank))
    c2 = rewrite(AS_PAGE, as_block(bank))
    print(f"assam-history: {len(bank)} questions, en {'changed' if c1 else 'clean'}, as {'changed' if c2 else 'clean'}")


if __name__ == "__main__":
    main()

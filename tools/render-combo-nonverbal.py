#!/usr/bin/env python3
"""Rebuild the static question block on the six Assam Police Combo
non-verbal-reasoning topic pages and their Assamese twins.

The runtime renders `fig` and picture options itself. This script only keeps
the crawler / no-JS copy in step with `question-001.json`, including inline SVG.

Usage:
    python3 tools/render-combo-nonverbal.py
    python3 tools/render-combo-nonverbal.py --check
"""

import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "logical-reasoning", "non-verbal-reasoning")
CHECK = "--check" in sys.argv
LEAVES = [
    "mirror-water-images",
    "paper-folding-cutting",
    "figure-matrix",
    "embedded-figures",
    "counting-figures",
    "cubes-dice",
    "figure-analogy",
    "figure-classification",
    "figure-series",
    "pattern-completion",
]
AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")
AS_LETTERS = ["ক", "খ", "গ", "ঘ"]
EN_LETTERS = ["A", "B", "C", "D"]
SECTION_RE = re.compile(r'<section class="section[^"]*"[^>]*><!-- axo-static-qa -->.*?</section>', re.S)


def esc(s):
    return html.escape(str(s), quote=False)


def as_num(n):
    return str(n).translate(AS_DIGITS)


def option_text(opt):
    if not isinstance(opt, dict):
        return str(opt)
    return opt.get("en") or opt.get("text") or ""


def option_text_as(opt):
    if not isinstance(opt, dict):
        return str(opt)
    return opt.get("as") or opt.get("text") or ""


def option_html(opt):
    if isinstance(opt, dict) and opt.get("fig"):
        caption = option_text(opt)
        cap = f'<div style="font-size:0.82rem; color:#475569; text-align:center; margin-top:2px;">{esc(caption)}</div>' if caption else ""
        return f'<div style="display:inline-block; width:96px; vertical-align:top;">{opt["fig"]}{cap}</div>'
    return esc(option_text(opt))


def option_html_as(opt):
    if isinstance(opt, dict) and opt.get("fig"):
        caption = option_text_as(opt)
        cap = f'<div style="font-size:0.82rem; color:#475569; text-align:center; margin-top:2px;">{esc(caption)}</div>' if caption else ""
        return f'<div style="display:inline-block; width:96px; vertical-align:top;">{opt["fig"]}{cap}</div>'
    return esc(option_text_as(opt))


def answer_label(q):
    c = q["correct"]
    opt = q["options"][c]
    text = option_text(opt)
    return f"{EN_LETTERS[c]}) {esc(text)}" if text else f"Option {EN_LETTERS[c]}"


def answer_label_as(q):
    c = q["correct"]
    opt = q["options"][c]
    text = option_text_as(opt)
    return f"{AS_LETTERS[c]}) {esc(text)}" if text else f"বিকল্প {AS_LETTERS[c]}"


def block(questions, lang):
    out = ['<section class="section" style="padding-bottom:40px;"><!-- axo-static-qa -->']
    out.append('<div class="qa-list" style="max-width:860px; margin:0 auto;">')
    if lang == "en":
        out.append(f'<h2 style="font-size:1.15rem; margin-bottom:18px;">{len(questions)} Questions with Answers</h2>')
    else:
        out.append(f'<h2 style="font-size:1.15rem; margin-bottom:18px;">উত্তৰসহ {as_num(len(questions))} টা প্ৰশ্ন</h2>')
    for i, q in enumerate(questions, 1):
        out.append('<div class="qa-item" style="margin-bottom:22px;">')
        if lang == "en":
            out.append(f'<div lang="en" style="font-weight:800; font-size:1.02rem; line-height:1.5; margin-bottom:6px;">Q{i}. {esc(q["q"]["en"])}</div>')
            out.append(f'<div lang="as" style="color:#64748b; font-size:0.9rem; line-height:1.6; margin-bottom:8px;">{esc(q["q"]["as"])}</div>')
        else:
            out.append(f'<div lang="as" style="font-weight:800; font-size:1.02rem; line-height:1.5; margin-bottom:6px;">প্ৰশ্ন {as_num(i)}. {esc(q["q"]["as"])}</div>')
            out.append(f'<div lang="en" style="color:#64748b; font-size:0.9rem; line-height:1.6; margin-bottom:8px;">{esc(q["q"]["en"])}</div>')
        if q.get("fig"):
            out.append(f'<div class="nv-media">{q["fig"]}</div>')
        out.append('<div style="margin-top:8px; color:#334155;">')
        for j, o in enumerate(q["options"]):
            if lang == "en":
                out.append(f'<div lang="en" style="margin:4px 0;">({EN_LETTERS[j]}) {option_html(o)}</div>')
            else:
                out.append(f'<div lang="as" style="margin:4px 0;">({AS_LETTERS[j]}) {option_html_as(o)}</div>')
        out.append('</div>')
        if lang == "en":
            out.append(f'<div lang="en" style="margin-top:8px;"><strong>Answer:</strong> <span>{answer_label(q)}</span></div>')
            out.append(f'<div lang="as" style="color:#64748b; font-size:0.9rem;">{answer_label_as(q)}</div>')
            out.append(f'<div lang="en" style="margin-top:6px; font-size:0.9rem; color:#64748b;"><strong>Explanation:</strong> {esc(q["explanation"]["en"])}</div>')
            out.append(f'<div lang="as" style="font-size:0.9rem; color:#64748b;">{esc(q["explanation"]["as"])}</div>')
        else:
            out.append(f'<div lang="as" style="margin-top:8px;"><strong>উত্তৰ:</strong> <span>{answer_label_as(q)}</span></div>')
            out.append(f'<div lang="en" style="color:#64748b; font-size:0.9rem;">{answer_label(q)}</div>')
            out.append(f'<div lang="as" style="margin-top:6px; font-size:0.9rem; color:#64748b;"><strong>ব্যাখ্যা:</strong> {esc(q["explanation"]["as"])}</div>')
            out.append(f'<div lang="en" style="font-size:0.9rem; color:#64748b;">{esc(q["explanation"]["en"])}</div>')
        out.append('</div>')
    out.append('</div></section>')
    return "".join(out)


def main():
    changed = 0
    for leaf in LEAVES:
        with open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8") as fh:
            questions = json.load(fh)
        for lang, page in (("en", os.path.join(ROOT, "exams", "assam-police-combo", "logical-reasoning", "non-verbal-reasoning", leaf, "index.html")),
                           ("as", os.path.join(ROOT, "as", "exams", "assam-police-combo", "logical-reasoning", "non-verbal-reasoning", leaf, "index.html"))):
            with open(page, encoding="utf-8") as fh:
                source = fh.read()
            rendered = SECTION_RE.sub(lambda _: block(questions, lang), source, count=1)
            if rendered != source:
                changed += 1
                if not CHECK:
                    with open(page, "w", encoding="utf-8") as fh:
                        fh.write(rendered)
            print(f"{leaf} {lang} {len(questions)} {'drift' if rendered != source else 'ok'}")
    print(f"render-combo-nonverbal: {changed} page(s) {'would change' if CHECK else 'updated'}")


if __name__ == "__main__":
    main()

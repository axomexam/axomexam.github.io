#!/usr/bin/env python3
"""Inject per-question explanations into topic pages.

Reads data/topic-explanations/<path>.json, where <path> mirrors the topic page
minus the trailing index.html and where each key is the 1-based question number:

    {"1": {"en": "...", "as": "..."}, "2": {...}}

Writes the explanation straight after the answer of that question, in both the
English page and its /as/ twin, and restores the "plain-language explanation"
sentence once every question on the page carries one.

Idempotent: a question that already has an explanation is left alone.
`--check` reports what would change without writing.
"""
import html
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "topic-explanations")
CHECK = "--check" in sys.argv

EN_WEAK = ("and each one is followed by the answer, while the notes above "
           "explain the concepts the questions test.")
EN_STRONG = ("and each one is followed by the answer and a plain-language "
             "explanation.")
AS_WEAK = ("প্ৰতিটো প্ৰশ্ন দ্বিভাষিক আৰু প্ৰতিটো প্ৰশ্নৰ উত্তৰ দিয়া হৈছে; ওপৰৰ "
           "টোকাত প্ৰশ্নই পৰীক্ষা কৰা ধাৰণাসমূহ ব্যাখ্যা কৰা হৈছে।")
AS_STRONG = "প্ৰতিটো প্ৰশ্ন দ্বিভাষিক আৰু প্ৰতিটো উত্তৰ চমুকৈ ব্যাখ্যা কৰা হৈছে।"

ANSWER_RE = re.compile(
    r'<div class="qs6"[^>]*>.*?<div class="qs9" lang="as">.*?</div>', re.S)
EN_PLAIN_ANSWER_RE = re.compile(
    r'<div class="qs6"[^>]*>.*?</div>', re.S)
AS_ONLY_RE = re.compile(
    r'<div class="qs6"[^>]*>\s*<strong>উত্তৰ:</strong>.*?</span>\s*</div>', re.S)
EN_EXPL_RE = re.compile(
    r'<div class="qs7"[^>]*>\s*<strong>Explanation:</strong>.*?</div>\s*'
    r'<div class="qs9"[^>]*>.*?</div>', re.S)
AS_EXPL_RE = re.compile(
    r'(<div class="qs6"[^>]*>\s*<strong>উত্তৰ:</strong>.*?</span>\s*</div>)\s*'
    r'<div class="qs9"[^>]*>.*?</div>', re.S)


def split_items(doc):
    parts = doc.split('<div class="qa-item')
    return parts[0], parts[1:]


def inject(doc, mapping):
    """Put exactly the explanation the data file asks for after each answer.
    Any block an earlier run left behind is removed first, so the tool is
    idempotent and repairs its own output."""
    head, items = split_items(doc)
    done = missed = 0
    for idx, chunk in enumerate(items, 1):
        entry = mapping.get(str(idx))
        if not entry:
            missed += 1
            continue
        clean = AS_EXPL_RE.sub(r"\1", EN_EXPL_RE.sub("", chunk))
        # The two page shapes differ: the English page answers in qs6 + qs9 and
        # explains in qs7 + qs9, the Assamese twin answers in qs6 alone.
        if 'lang="en"' in clean:
            m = ANSWER_RE.search(clean) or EN_PLAIN_ANSWER_RE.search(clean)
            block = ('<div class="qs7" lang="en"><strong>Explanation:</strong> '
                     f'{html.escape(entry["en"], quote=False)}</div>'
                     f'<div class="qs9" lang="as">{html.escape(entry["as"], quote=False)}</div>')
        else:
            m = AS_ONLY_RE.search(clean)
            block = f'<div class="qs9" lang="as">{html.escape(entry["as"], quote=False)}</div>'
        if not m:
            missed += 1
            continue
        items[idx - 1] = clean[:m.end()] + block + clean[m.end():]
        done += 1
    doc = head + "".join('<div class="qa-item' + c for c in items)
    if done == len(items) and missed == 0 and items:
        doc = doc.replace(EN_WEAK, EN_STRONG).replace(AS_WEAK, AS_STRONG)
    return doc, done


def targets():
    for base, _, files in os.walk(DATA):
        for name in files:
            if not name.endswith(".json"):
                continue
            rel = os.path.relpath(os.path.join(base, name), DATA)
            page = os.path.join("topic", rel[:-5], "index.html")
            yield page, os.path.join(base, name)


def strip_explanations(doc):
    return AS_EXPL_RE.sub(r"\1", EN_EXPL_RE.sub("", doc))


def same_apart_from_explanations(old, new):
    """True when the only difference between the two documents is the
    explanation blocks (and the sentence that introduces them)."""
    def normalise(doc):
        doc = strip_explanations(doc)
        return doc.replace(EN_STRONG, EN_WEAK).replace(AS_STRONG, AS_WEAK)
    return normalise(old) == normalise(new)


changed = total = 0
for page, datafile in sorted(targets()):
    mapping = json.load(open(datafile, encoding="utf-8"))
    for path in (page, os.path.join("as", page)):
        full = os.path.join(ROOT, path)
        if not os.path.exists(full):
            continue
        doc = open(full, encoding="utf-8").read()
        new, done = inject(doc, mapping)
        if not done and new == doc:
            continue
        if not same_apart_from_explanations(doc, new):
            raise SystemExit(f"refusing to write {path}: text outside the "
                             "explanation blocks would change")
        total += done
        changed += 1
        print(f"{'would update' if CHECK else 'updated'}: {path} (+{done})")
        if not CHECK:
            open(full, "w", encoding="utf-8").write(new)

print(f"{'Drift' if CHECK else 'Applied'}: {changed} file(s), {total} explanation(s)")

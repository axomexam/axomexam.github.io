#!/usr/bin/env python3
"""rrb-ntpc order and ranking: explanations from the row numbers, one option text fix."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/order-ranking/question-001.json'
BASE = '/tmp/b1347.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-rank-1347.json'), encoding='utf8'))

NAMES = {'Hari': 'হৰি', 'Divya': 'দিৱ্যা', 'Ira': 'ইৰা', 'Farid': 'ফৰিদ', 'Bina': 'বিনা',
         'Jay': 'জয়', 'Amit': 'অমিত', 'Gita': 'গীতা', 'Esha': 'এশা', 'Chetan': 'চেতন'}


def asify(text):
    if any('\u0980' <= ch <= '\u09ff' for ch in text):
        return text
    out = text
    for en, asw in NAMES.items():
        out = out.replace(en, asw)
    return out


qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    fact_en, cl_en, fact_as, cl_as = EXPL[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {cl_en} Check: {fact_en}',
        'as': f'{fact_as} {cl_as} পৰীক্ষা: {fact_as}'.translate(D),
    }
    q['q']['as'] = asify(q['q']['as'])
    for o in q['options']:
        o['as'] = asify(o['as'])
    if i == 22:
        for o in q['options']:
            if o['as'] == o['en']:
                o['as'] = f'{o["en"]} জন'
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:8])

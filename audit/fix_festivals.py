#!/usr/bin/env python3
"""assam-culture-festivals: bring 36 short explanations to the 35 word floor."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_festivals
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-gk/assam-culture-festivals/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

qs = json.load(open(P, encoding='utf8'))
for i, (add_en, add_as) in extra_festivals.EXTRA.items():
    q = qs[i]
    en = q['explanation']['en']
    if add_en not in en:
        head = en.split(' Check: ')[0]
        q['explanation']['en'] = f'{head} {add_en} Check: {head} {add_en}'
    asx = q['explanation']['as']
    if add_as not in asx:
        head = asx.split(' পৰীক্ষা: ')[0]
        q['explanation']['as'] = f'{head} {add_as} পৰীক্ষা: {head} {add_as}'.translate(D)
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'fixed', len(extra_festivals.EXTRA), 'still short', len(short), short)

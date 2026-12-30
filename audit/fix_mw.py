#!/usr/bin/env python3
"""mirror and water image: every key recomputed from the transforms, explanations rebuilt row by row."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = json.load(open('audit/expl-mw-1359.json', encoding='utf8'))

qs = json.load(open(P, encoding='utf8'))
for i, q in enumerate(qs):
    for o in q['options']:
        if 'fig' in o and not (o['fig'] or '').strip():
            del o['fig']
    en, as_ = E[str(i)]
    q['explanation'] = {'en': en, 'as': as_.translate(D)}
render.save(P, qs)
short = [i for i, q in enumerate(qs)
         if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:6])

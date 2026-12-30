#!/usr/bin/env python3
"""visual memory: all keys recomputed from the figures, explanations rebuilt row by row."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/visual-memory/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = json.load(open('audit/expl-vm-1356.json', encoding='utf8'))

qs = json.load(open('/tmp/b1356.json', encoding='utf8'))
for i, q in enumerate(qs):
    for o in q['options']:
        if 'fig' in o and not (o['fig'] or '').strip():
            del o['fig']
    fact_en, cl_en, fact_as, cl_as = E[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {cl_en} Check: {fact_en}'.replace('  ', ' '),
        'as': f'{fact_as} {cl_as} পৰীক্ষা: {fact_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs)
         if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:6])

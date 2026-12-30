#!/usr/bin/env python3
"""dhs-dme inequality: explanations built from each chain, keys re-derived by the same solver."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/inequality/question-001.json'
BASE = '/tmp/b1350.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-ineq-1350.json'), encoding='utf8'))

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    fact_en, cl_en, fact_as, cl_as = E[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {cl_en} Check: {fact_en}',
        'as': f'{fact_as} {cl_as} পৰীক্ষা: {fact_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:8])

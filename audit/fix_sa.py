#!/usr/bin/env python3
"""statement and assumptions: keys confirmed by the necessity test, explanations rebuilt in both languages."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-assumptions/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = json.load(open('audit/expl-sa-1357.json', encoding='utf8'))

qs = json.load(open('/tmp/b1357.json', encoding='utf8'))
for i, q in enumerate(qs):
    fact_en, chk_en, fact_as, chk_as = E[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {chk_en}',
        'as': f'{fact_as} {chk_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs)
         if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:6])

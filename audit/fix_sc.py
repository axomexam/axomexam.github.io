#!/usr/bin/env python3
"""statement and conclusions: every key recomputed from the two numbers, explanations rebuilt."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-conclusions/question-001.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
E = json.load(open('audit/expl-sc-1358.json', encoding='utf8'))

qs = json.load(open('/tmp/b1358.json', encoding='utf8'))
for i, q in enumerate(qs):
    en, as_ = E[str(i)]
    q['explanation'] = {'en': en, 'as': as_.translate(D)}
render.save(P, qs)
short = [i for i, q in enumerate(qs)
         if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:6])

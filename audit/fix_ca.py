#!/usr/bin/env python3
"""rrb-ntpc statement and course of action: word floor."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_ca_a
import extra_ca_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/statement-course-of-action/question-001.json'
BASE = '/tmp/b1342.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXTRA = {}
for m in (extra_ca_a, extra_ca_b):
    EXTRA.update(m.EXTRA)
CLAUSE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clause-ca-1342.json'), encoding='utf8'))

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    key_en = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    fact_en = f'{q["q"]["en"].strip()} {key_en}.'
    fact_as = f'{q["q"]["as"].strip()} {key_as}।'
    clause_en, clause_as = CLAUSE[str(i)]
    q['explanation'] = {
        'en': f'{fact_en} {add_en} {clause_en} Check: {fact_en} {add_en}',
        'as': f'{fact_as} {add_as} {clause_as} পৰীক্ষা: {fact_as} {add_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'extra', len(EXTRA), 'short', len(short), short[:8])

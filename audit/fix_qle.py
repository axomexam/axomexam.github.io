#!/usr/bin/env python3
"""rrb-ntpc quadratic and linear equations: explanations and Assamese options."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/mathematics/quadratic-linear-equations/question-001.json'
BASE = '/tmp/b1343.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-qle-1343.json'), encoding='utf8'))

WORDS = [
    ('real and equal', 'বাস্তৱ আৰু সমান'),
    ('real and distinct', 'বাস্তৱ আৰু ভিন্ন'),
    ('imaginary', 'অবাস্তৱ'),
    ('rational', 'পৰিমেয়'),
    (' only', ' কেৱল'),
    (' and ', ' আৰু '),
]

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    work_en, clause_en, work_as, clause_as = EXPL[str(i)]
    for o in q['options']:
        if o['as'] == o['en']:
            t = o['en']
            for a, b in WORDS:
                t = t.replace(a, b)
            o['as'] = t.translate(D)
    q['explanation'] = {
        'en': f'{work_en} {clause_en} Check: {work_en}',
        'as': f'{work_as} {clause_as} পৰীক্ষা: {work_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'short', len(short), short[:8])

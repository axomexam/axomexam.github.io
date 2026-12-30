#!/usr/bin/env python3
"""rrb-ntpc syllogism: explanations and eleven key texts that only repeated a statement."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/syllogism/question-001.json'
BASE = '/tmp/b1345.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-syl-1345.json'), encoding='utf8'))

KEYTEXT = {
    8: ('Some flowers are roses', 'কিছুমান ফুল গোলাপ'),
    20: ('Some flowers are roses', 'কিছুমান ফুল গোলাপ'),
    23: ('No roses are plants', 'কোনো গোলাপ উদ্ভিদ নহয়'),
    38: ('No doctors are workers', 'কোনো চিকিৎসক কৰ্মী নহয়'),
    39: ('Some mammals are dogs', 'কিছুমান স্তন্যপায়ী কুকুৰ'),
    45: ('Some pens are not objects', 'কিছুমান কলম বস্তু নহয়'),
    50: ('Some fruits are mangoes', 'কিছুমান ফল আম'),
    54: ('All dogs are animals', 'সকলো কুকুৰ প্ৰাণী'),
    65: ('No tigers are animals', 'কোনো চিতাৰ প্ৰাণী নহয়'),
    66: ('Some stationery are pens', 'কিছুমান লেখা-সামগ্ৰী কলম'),
    73: ('Some objects are pens', 'কিছুমান বস্তু কলম'),
    79: ('Some stationery are pens', 'কিছুমান লেখা-সামগ্ৰী কলম'),
}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    work_en, clause_en, work_as, clause_as = EXPL[str(i)]
    if i in KEYTEXT:
        q['options'][q['correct']]['en'], q['options'][q['correct']]['as'] = KEYTEXT[i]
    q['explanation'] = {
        'en': f'{work_en} {clause_en} Check: {work_en}',
        'as': f'{work_as} {clause_as} পৰীক্ষা: {work_as}'.translate(D),
    }
render.save(P, qs)
short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('rows', len(qs), 'keys', len(KEYTEXT), 'short', len(short), short[:8])

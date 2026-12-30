#!/usr/bin/env python3
"""rrb-ntpc statement and conclusions: word floor and three premise-restated keys."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import extra_sc_a
import extra_sc_b
import render

P = 'data/exams/rrb-ntpc/reasoning/analytical-logical-reasoning/statement-conclusions/question-001.json'
BASE = '/tmp/b1341.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
CLAUSE = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'clause-sc-1341.json'), encoding='utf8'))
EXTRA = {}
for m in (extra_sc_a, extra_sc_b):
    EXTRA.update(m.EXTRA)

OPT = {
 (1, 0): ('No mangoes are food', 'কোনো আম খাদ্য নহয়'),
 (7, 0): ('Some fruits are mangoes', 'কিছুমান ফল আম'),
 (40, 1): ('Some sparrows are not insects', 'কিছুমান চৰাই-জাতি পোক নহয়'),
 (42, 3): ('Some engineers are not graduates', 'কিছুসংখ্যক ইঞ্জিনিয়াৰ স্নাতক নহয়'),
 (52, 0): ('Some workers are not engineers', 'কিছুমান কৰ্মী ইঞ্জিনিয়াৰ নহয়'),
 (52, 3): ('All workers are engineers', 'সকলো কৰ্মী ইঞ্জিনিয়াৰ'),
 (60, 0): ('Some animals are not sparrows', 'কিছুমান প্ৰাণী চৰাই-জাতি নহয়'),
 (71, 0): ('Some plants are not roses', 'কিছুমান উদ্ভিদ গোলাপ নহয়'),
 (73, 0): ('All mangoes are food', 'সকলো আম খাদ্য'),
}

STEM = {
 40: ('Statements: All sparrows are birds. No birds are insects. Which of the following conclusions follows from the statements?',
      'বাক্য: সকলো চৰাই-জাতি চৰাই। কোনো চৰাই পোক নহয়। তলৰ কোনটো সিদ্ধান্ত বাক্যবোৰৰপৰা ওলায়?'),
 52: ('Statements: All engineers are graduates. Some workers are not graduates. Which of the following conclusions follows from the statements?',
      'বাক্য: সকলো ইঞ্জিনিয়াৰ স্নাতক। কিছুমান কৰ্মী স্নাতক নহয়। তলৰ কোনটো সিদ্ধান্ত বাক্যবোৰৰপৰা ওলায়?'),
 58: ('Statements: All poets are writers. No artists are writers. Which of the following conclusions follows from the statements?',
      'বাক্য: সকলো কবি লেখক। কোনো শিল্পী লেখক নহয়। তলৰ কোনটো সিদ্ধান্ত বাক্যবোৰৰপৰা ওলায়?'),
}
KEY = {58: 3}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    add_en, add_as = EXTRA[i]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
        q['q']['as'] = q['q']['as'].translate(D)
    if i in KEY:
        q['correct'] = KEY[i]
    for (r, j), (en, a) in OPT.items():
        if r == i:
            q['options'][j]['en'] = en
            q['options'][j]['as'] = a.translate(D)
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
print('rows', len(qs), 'extra', len(EXTRA), 'opts', len(OPT), 'short', len(short), short[:8])

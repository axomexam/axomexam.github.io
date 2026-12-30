#!/usr/bin/env python3
"""rrb-ntpc race and circular track: explanations and Assamese options."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/mathematics/race-circular-track/question-001.json'
BASE = '/tmp/b1344.json'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
EXPL = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'expl-race-1344.json'), encoding='utf8'))

WORDS = [
    (' m/s', ' মি/ছ'),
    (' km', ' কিমি'),
    (' minutes', ' মিনিট'),
    (' times', ' বাৰ'),
    (' s', ' ছেকেণ্ড'),
    (' m', ' মি'),
]

STEM = {
 52: ('The speeds of A and B are in the ratio 4 : 3. In a 400 m race, A gives B a start of 70 m. A wins by:',
      'A আৰু B ৰ গতিৰ অনুপাত 4 : 3। 400 মি.ৰ দৌৰত A এ B ক 70 মি.ৰ আগ ধৰি দিয়ে। A এ জিকে:'),
}

qs = json.load(open(BASE, encoding='utf8'))
for i, q in enumerate(qs):
    work_en, clause_en, work_as, clause_as = EXPL[str(i)]
    if i in STEM:
        q['q']['en'], q['q']['as'] = STEM[i]
    if i == 52:
        q['correct'] = [j for j, o in enumerate(q['options']) if o['en'] == '30 m'][0]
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

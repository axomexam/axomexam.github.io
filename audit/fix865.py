"""Batch 865: rewrite the percentage explanations and spread the key positions."""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data865 import EXPL

P = 'data/exams/assam-police/elementary-mathematics/percentage/question-001.json'
d = json.load(open(P, encoding='utf8'))
assert len(d) == len(EXPL), (len(d), len(EXPL))

rng = random.Random(1865)
order = ['A', 'B', 'C', 'D']
slots = [i % 4 for i in range(len(d))]
rng.shuffle(slots)
for q, (en, as_), slot in zip(d, EXPL, slots):
    q['explanation'] = {'en': en, 'as': as_}
    others = [i for i in range(4) if i != q['correct']]
    right = q['options'][q['correct']]
    rest = [q['options'][i] for i in others]
    rng.shuffle(rest)
    opts = rest[:slot] + [right] + rest[slot:]
    q['options'] = opts
    q['correct'] = slot

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print('min words', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))
print('distinct', len({q['explanation']['en'] for q in d}))
print('garbled', [i for i, q in enumerate(d) if ' of ×' in q['explanation']['en']])

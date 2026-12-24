"""Batch 866: rewrite the polity explanations and spread the key positions."""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data866 import EXPL

P = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'indian-polity-constitution/question-001.json')
d = json.load(open(P, encoding='utf8'))
assert len(d) == len(EXPL), (len(d), len(EXPL))

rng = random.Random(1866)
slots = [i % 4 for i in range(len(d))]
rng.shuffle(slots)
for q, (en, as_), slot in zip(d, EXPL, slots):
    q['explanation'] = {'en': en, 'as': as_}
    right = q['options'][q['correct']]
    rest = [o for j, o in enumerate(q['options']) if j != q['correct']]
    rng.shuffle(rest)
    q['options'] = rest[:slot] + [right] + rest[slot:]
    q['correct'] = slot

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print('min words', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))
print('distinct', len({q['explanation']['en'] for q in d}))

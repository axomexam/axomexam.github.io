"""Batch 858: drawing-inferences bank, 50 rows.

Findings: the passage and all four options were English inside the Assamese field for all 50 rows, every
explanation was a one-line restatement, and two rows offered a "inference" that merely repeated the passage
(11 practice time, 21 festival without fireworks).
"""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data858a import ROWS_A
from data858b import ROWS_B

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/drawing-inferences/question-001.json'
d = json.load(open(P, encoding='utf8'))
rows = ROWS_A + ROWS_B
assert len(rows) == len(d) == 50, (len(rows), len(d))

rng = random.Random(858)
for i, (q, (p_en, p_as, o_en, o_as, key, why_en, why_as)) in enumerate(zip(d, rows)):
    assert key in o_en and len(o_en) == 4 and len(o_as) == 4
    pair = dict(zip(o_en, o_as))
    others = [x for x in o_en if x != key]
    rng.shuffle(others)
    t = i % 4
    final = others[:t] + [key] + others[t:]
    q['q'] = {'en': f"Passage: {p_en}\nWhich inference follows?",
              'as': f"অনুচ্ছেদ: {p_as}\nকোনটো সিদ্ধান্ত ওলায়?"}
    q['options'] = [{'en': x, 'as': pair[x]} for x in final]
    q['correct'] = t
    q['explanation'] = {'en': why_en, 'as': why_as}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))

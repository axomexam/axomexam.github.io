"""Batch 864: write the statement-course-of-action bank from the curated rows."""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data864 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-course-of-action/question-001.json'
d = json.load(open(P, encoding='utf8'))

LABEL = {'both': ('Both I and II follow', 'I আৰু II দুয়োটা গ্ৰহণযোগ্য'),
         'onlyI': ('Only course of action I follows', 'কেৱল কাৰ্যপন্থা I গ্ৰহণযোগ্য'),
         'onlyII': ('Only course of action II follows', 'কেৱল কাৰ্যপন্থা II গ্ৰহণযোগ্য'),
         'neither': ('Neither I nor II follows', 'I বা II কোনোটোৱেই গ্ৰহণযোগ্য নহয়')}
ALL = ['both', 'onlyI', 'onlyII', 'neither']

RULE_EN = ("A course of action is accepted only when it is a practical step that the body named in it can take, "
           "and when it deals with the stated problem in proportion to it.")
RULE_AS = ("কাৰ্যপন্থা তেতিয়াহে গ্ৰহণযোগ্য যেতিয়া সেয়া উল্লেখ কৰা সংস্থাই ল'ব পৰা বাস্তৱ পদক্ষেপ, আৰু সমস্যাটোৰ "
           "লগত সমানুপাতিকভাৱে মোকাবিলা কৰে।")

rng = random.Random(1864)
slot = {'both': 0, 'onlyI': 1, 'onlyII': 2, 'neither': 3}
for q, r in zip(d, ROWS):
    prob_en, prob_as, c1_en, c1_as, v1, why1_en, why1_as, c2_en, c2_as, v2, why2_en, why2_as = r
    kind = ('both' if v1 == 'S' and v2 == 'S' else 'onlyI' if v1 == 'S' else
            'onlyII' if v2 == 'S' else 'neither')

    q['q'] = {'en': f"Problem: {prob_en}\nCourses of action: I. {c1_en} II. {c2_en}",
              'as': f"সমস্যা: {prob_as}\nকাৰ্যপন্থা: I. {c1_as} II. {c2_as}"}

    others = [k for k in ALL if k != kind]
    rng.shuffle(others)
    pos = slot[kind] % 4
    slot[kind] += 1
    final = others[:pos] + [kind] + others[pos:]
    q['options'] = [{'en': LABEL[k][0], 'as': LABEL[k][1]} for k in final]
    q['correct'] = final.index(kind)

    v1_txt = 'is a practical step that meets the problem' if v1 == 'S' else 'does not meet the problem'
    v2_txt = 'is a practical step that meets the problem' if v2 == 'S' else 'does not meet the problem'
    v1_astxt = 'সমস্যাৰ লগত খাপ খোৱা বাস্তৱ পদক্ষেপ' if v1 == 'S' else 'সমস্যাৰ সমাধান নহয়'
    v2_astxt = 'সমস্যাৰ লগত খাপ খোৱা বাস্তৱ পদক্ষেপ' if v2 == 'S' else 'সমস্যাৰ সমাধান নহয়'

    q['explanation'] = {
        'en': (f"The problem is that {prob_en[0].lower() + prob_en[1:-1]}. Course I {v1_txt}, because {why1_en}. "
               f"Course II {v2_txt}, because {why2_en}. {RULE_EN} So the answer is \"{LABEL[kind][0]}\"."),
        'as': (f"সমস্যাটো হ'ল — {prob_as} কাৰ্যপন্থা I {v1_astxt}, কাৰণ {why1_as}। কাৰ্যপন্থা II {v2_astxt}, কাৰণ "
               f"{why2_as}। {RULE_AS} গতিকে উত্তৰটো \"{LABEL[kind][1]}\"।"),
    }

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(('both' if r[4] == 'S' and r[9] == 'S' else 'onlyI' if r[4] == 'S' else
               'onlyII' if r[9] == 'S' else 'neither') for r in ROWS))
print('min words', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))
print('distinct expl', len({q['explanation']['en'] for q in d}))

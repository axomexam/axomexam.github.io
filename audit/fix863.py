"""Batch 863: write the statement-conclusions bank from the checked rows."""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from data863 import TERMS, WHY, CONVENTION_EN, CONVENTION_AS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-conclusions/question-001.json'
d = json.load(open(P, encoding='utf8'))
rows = json.load(open('audit/rows863.json', encoding='utf8'))

LABEL = {'both': ('Both I and II follow', 'I আৰু II দুয়োটা গ্ৰহণযোগ্য'),
         'onlyI': ('Only conclusion I follows', 'কেৱল সিদ্ধান্ত I ওলায়'),
         'onlyII': ('Only conclusion II follows', 'কেৱল সিদ্ধান্ত II ওলায়'),
         'neither': ('Neither I nor II follows', 'I বা II কোনোটোৱেই গ্ৰহণযোগ্য নহয়')}
ALL_OPTS = ['both', 'onlyI', 'onlyII', 'neither']


def art(word):
    return 'an' if word[0] in 'aeiou' else 'a'


def sent(kind, x, y):
    if kind == 'all':
        return f"All {x[1]} are {y[1]}.", f"সকলো {x[2]} {y[2]}।"
    if kind == 'no':
        return (f"No {x[0]} is {art(y[0])} {y[0]}.", f"কোনো {x[2]} {y[2]} নহয়।")
    if kind == 'some':
        return f"Some {x[1]} are {y[1]}.", f"কিছু {x[2]} {y[2]}।"
    return f"Some {x[1]} are not {y[1]}.", f"কিছু {x[2]} {y[2]} নহয়।"


rng = random.Random(1863)
slot = {'onlyI': 1, 'onlyII': 2, 'both': 0, 'neither': 3}
for q, r in zip(d, rows):
    t = [tuple(x) for x in r['terms']]          # t[0]=A, t[1]=B, t[2]=C
    p1, p2 = r['prem']
    c1, c2 = r['cons']
    kind, shape = r['kind'], r['shape']

    s1_en, s1_as = sent(p1[0], t[p1[1]], t[p1[2]])
    s2_en, s2_as = sent(p2[0], t[p2[1]], t[p2[2]])
    k1_en, k1_as = sent(c1[0], t[c1[1]], t[c1[2]])
    k2_en, k2_as = sent(c2[0], t[c2[1]], t[c2[2]])

    why = WHY[shape]
    sub_en = {'A': t[0][1], 'B': t[1][1], 'C': t[2][1],
              'a': t[0][0], 'b': t[1][0], 'c': t[2][0]}
    sub_as = {'A': t[0][2], 'B': t[1][2], 'C': t[2][2]}
    w1_en = why[0].format(**sub_en).replace('a a ', 'a ').replace('an a ', 'an ')
    w2_en = why[1].format(**sub_en)
    w1_as = why[2].format(**sub_as)
    w2_as = why[3].format(**sub_as)

    q['q'] = {'en': f"Statement: {s1_en} {s2_en}\nConclusions: I. {k1_en} II. {k2_en}",
              'as': f"বিবৃতি: {s1_as} {s2_as}\nসিদ্ধান্ত: I. {k1_as} II. {k2_as}"}

    others = [k for k in ALL_OPTS if k != kind]
    rng.shuffle(others)
    pos = slot[kind] % 4
    slot[kind] += 1
    final = others[:pos] + [kind] + others[pos:]
    q['options'] = [{'en': LABEL[k][0], 'as': LABEL[k][1]} for k in final]
    q['correct'] = final.index(kind)

    def art_fix(t):
        return re.sub(r'\ba ([aeiou])', r'an \1', t)

    q['explanation'] = {
        'en': art_fix(f"Premise one says {s1_en.rstrip('.')}, and premise two says {s2_en.rstrip('.')}. "
                      f"Conclusion I: {w1_en}. Conclusion II: {w2_en}. {CONVENTION_EN} So the answer is "
                      f"\"{LABEL[kind][0]}\"."),
        'as': (f"প্ৰথম ভিত্তি: {s1_as.rstrip('।')}, দ্বিতীয় ভিত্তি: {s2_as.rstrip('।')}. সিদ্ধান্ত I: {w1_as}। "
               f"সিদ্ধান্ত II: {w2_as}। {CONVENTION_AS} গতিকে উত্তৰটো \"{LABEL[kind][1]}\"।"),
    }

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(r['kind'] for r in rows))
print('min words', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))
print('distinct expl', len({q['explanation']['en'] for q in d}))
for q in d[:2]:
    print(q['q']['en'].replace('\n', ' / '))
    print('  ', q['explanation']['en'][:200])

"""Batch 862: statement-assumptions bank, 50 rows.

Findings: all 50 Assamese stems carried the English statement and assumptions, 49 of 50 keys were "Assumption I
is implicit" because the second assumption was always an extreme claim, and 40 explanations were below the
length floor.

The bank is rebuilt from a curated table: every assumption carries a verdict and the reason for it, the four
answer types are spread, and the key position rotates per answer type so the letter never answers the row.
"""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data862 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-assumptions/question-001.json'
d = json.load(open(P, encoding='utf8'))

OPT = {
    'onlyI': ('Assumption I is implicit', 'অনুমান I অন্তৰ্নিহিত'),
    'onlyII': ('Assumption II is implicit', 'অনুমান II অন্তৰ্নিহিত'),
    'both': ('Both I and II are implicit', 'I আৰু II দুয়োটা অন্তৰ্নিহিত'),
    'neither': ('Neither I nor II is implicit', 'I বা II কোনোটোৱেই অন্তৰ্নিহিত নহয়'),
}
ALL_OPTS = ['onlyI', 'onlyII', 'both', 'neither']

TEST_EN = ("An assumption is implicit when the statement cannot be acted on without taking it for granted; a "
           "claim that is merely possible, exaggerated or beside the point is not implicit.")
TEST_AS = ("অনুমান তেতিয়াহে অন্তৰ্নিহিত হয় যেতিয়া সেই কথাটো ধৰি নলৈ বিবৃতিটোৰ ওপৰত কাম কৰিব নোৱাৰি; কেৱল "
           "সম্ভৱপৰ, অতিশয়োক্ত বা অসম্পৰ্কিত দাবী অন্তৰ্নিহিত নহয়।")


def verdict(s1, s2):
    return {(True, True): 'both', (True, False): 'onlyI', (False, True): 'onlyII',
            (False, False): 'neither'}[(s1 == 'S', s2 == 'S')]


def explain(kind, n1_en, n1_as, n2_en, n2_as):
    if kind == 'both':
        en = (f"{TEST_EN} Assumption I is implicit because {n1_en}, and assumption II is implicit because "
              f"{n2_en}. The decision rests on both, so both are implicit.")
        as_ = (f"{TEST_AS} অনুমান I অন্তৰ্নিহিত কাৰণ {n1_as}, আৰু অনুমান II অন্তৰ্নিহিত কাৰণ {n2_as}। সিদ্ধান্তই "
               f"দুটোৰে ওপৰত নিৰ্ভৰ কৰে, গতিকে দুয়োটা অন্তৰ্নিহিত।")
    elif kind == 'onlyI':
        en = (f"{TEST_EN} Assumption I is implicit because {n1_en}. Assumption II is not implicit because "
              f"{n2_en}. So only assumption I is implicit.")
        as_ = (f"{TEST_AS} অনুমান I অন্তৰ্নিহিত কাৰণ {n1_as}। অনুমান II অন্তৰ্নিহিত নহয় কাৰণ {n2_as}। গতিকে "
               f"কেৱল অনুমান I অন্তৰ্নিহিত।")
    elif kind == 'onlyII':
        en = (f"{TEST_EN} Assumption I is not implicit because {n1_en}. Assumption II is implicit because "
              f"{n2_en}. So only assumption II is implicit.")
        as_ = (f"{TEST_AS} অনুমান I অন্তৰ্নিহিত নহয় কাৰণ {n1_as}। অনুমান II অন্তৰ্নিহিত কাৰণ {n2_as}। গতিকে "
               f"কেৱল অনুমান II অন্তৰ্নিহিত।")
    else:
        en = (f"{TEST_EN} Neither meets it: assumption I only claims that {n1_en}, and assumption II only claims "
              f"that {n2_en}. The statement stands without either, so neither is implicit.")
        as_ = (f"{TEST_AS} দুয়োটা এই চৰ্ত পূৰণ নকৰে: অনুমান I এ কেৱল দাবী কৰে যে {n1_as}, আৰু অনুমান II এ কেৱল "
               f"দাবী কৰে যে {n2_as}। কোনোটো নোহোৱাকৈও বিবৃতিটো ৰয়, গতিকে কোনোটোৱেই অন্তৰ্নিহিত নহয়।")
    return en, as_


rng = random.Random(862)
slot = {'onlyI': 1, 'onlyII': 2, 'both': 0, 'neither': 3}
for i, (q, row) in enumerate(zip(d, ROWS)):
    (st_en, st_as, a1_en, a1_as, s1, n1_en, n1_as, a2_en, a2_as, s2, n2_en, n2_as) = row
    kind = verdict(s1, s2)

    q.pop('type', None)
    q['q'] = {'en': f"Statement: {st_en}\nAssumptions: I. {a1_en} II. {a2_en}",
              'as': f"বিবৃতি: {st_as}\nঅনুমান: I. {a1_as} II. {a2_as}"}

    others = [k for k in ALL_OPTS if k != kind]
    rng.shuffle(others)
    pos = slot[kind] % 4
    slot[kind] += 1
    final = others[:pos] + [kind] + others[pos:]
    q['options'] = [{'en': OPT[k][0], 'as': OPT[k][1]} for k in final]
    q['correct'] = final.index(kind)
    en, as_ = explain(kind, n1_en, n1_as, n2_en, n2_as)
    q['explanation'] = {'en': en, 'as': as_}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(verdict(r[4], r[9]) for r in ROWS))
print('distinct expl:', len({q['explanation']['en'] for q in d}))
print('min exp words:', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))

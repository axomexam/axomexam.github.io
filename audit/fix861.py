"""Batch 861: statement-arguments bank, 53 rows.

Findings: all 53 Assamese stems were the English text, all 52 explanations were one-line notes below the length
floor, 47 of 53 keys were "Only argument I is strong" because argument II was always a personal opinion, and
three keys (29, 30, 39) called a substantive second argument weak.

The bank is rebuilt from a curated table: every statement carries two arguments whose strength is decided by the
standard test, the four answer types are spread evenly, and each explanation states the test, judges both
arguments and names the answer.
"""
import json
import random
import sys

sys.path.insert(0, 'audit')
from data861 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-arguments/question-001.json'
d = json.load(open(P, encoding='utf8'))

OPT = {
    'both': ('Both I and II are strong', 'I আৰু II দুয়োটা সবল'),
    'onlyI': ('Only argument I is strong', 'কেৱল যুক্তি I সবল'),
    'onlyII': ('Only argument II is strong', 'কেৱল যুক্তি II সবল'),
    'neither': ('Neither I nor II is strong', 'I বা II কোনোটোৱেই সবল নহয়'),
}
ALL_OPTS = ['both', 'onlyI', 'onlyII', 'neither']

TEST_EN = ("An argument is strong when it bears directly on the question asked and rests on a reason that "
           "concerns the public, not the speaker's own taste, memory or convenience.")
TEST_AS = ("যুক্তি তেতিয়াহে সবল হয় যেতিয়া সি সোধা প্ৰশ্নৰ লগত পোনপটীয়াকৈ জড়িত আৰু তাৰ কাৰণ ৰাইজৰ স্বাৰ্থৰ, "
           "কওঁতাজনৰ নিজৰ ৰুচি, স্মৃতি বা সুবিধাৰ নহয়।")

rng = random.Random(861)


def verdict(s1, s2):
    if s1 == 'S' and s2 == 'S':
        return 'both'
    if s1 == 'S':
        return 'onlyI'
    if s2 == 'S':
        return 'onlyII'
    return 'neither'


def explain(kind, s1, n1_en, n1_as, s2, n2_en, n2_as):
    if kind == 'both':
        en = (f"{TEST_EN} Argument I is strong because {n1_en}, and argument II is strong because {n2_en}. Both "
              f"sides therefore offer a reason that belongs to the public debate, so both arguments stand.")
        as_ = (f"{TEST_AS} যুক্তি I সবল কাৰণ {n1_as}, আৰু যুক্তি II সবল কাৰণ {n2_as}। গতিকে দুয়োফালেই ৰাজহুৱা "
               f"বিতৰ্কৰ কাৰণ আছে, সেয়ে দুয়োটা যুক্তিয়েই সবল।")
    elif kind == 'onlyI':
        en = (f"{TEST_EN} Argument I is strong because {n1_en}. Argument II is weak because {n2_en}, which does "
              f"not answer the question that was asked. So only argument I is strong.")
        as_ = (f"{TEST_AS} যুক্তি I সবল কাৰণ {n1_as}। যুক্তি II দুৰ্বল কাৰণ {n2_as}, যিয়ে সোধা প্ৰশ্নৰ উত্তৰ "
               f"নিদিয়ে। গতিকে কেৱল যুক্তি I সবল।")
    elif kind == 'onlyII':
        en = (f"{TEST_EN} Argument I is weak because {n1_en}, which does not answer the question that was asked. "
              f"Argument II is strong because {n2_en}. So only argument II is strong.")
        as_ = (f"{TEST_AS} যুক্তি I দুৰ্বল কাৰণ {n1_as}, যিয়ে সোধা প্ৰশ্নৰ উত্তৰ নিদিয়ে। যুক্তি II সবল কাৰণ "
               f"{n2_as}। গতিকে কেৱল যুক্তি II সবল।")
    else:
        en = (f"{TEST_EN} Neither argument meets it: argument I only says that {n1_en}, and argument II only "
              f"says that {n2_en}. Both stay at personal impression, so neither is strong.")
        as_ = (f"{TEST_AS} দুয়োটা যুক্তিয়েই এই চৰ্ত পূৰণ নকৰে: যুক্তি I এ কেৱল কয় যে {n1_as}, আৰু যুক্তি II এ "
               f"কেৱল কয় যে {n2_as}। দুয়োটা ব্যক্তিগত ধাৰণাত ৰৈ যায়, গতিকে কোনোটোৱেই সবল নহয়।")
    return en, as_


slot = {'both': 0, 'onlyI': 1, 'onlyII': 2, 'neither': 3}
for i, (q, row) in enumerate(zip(d, ROWS)):
    (st_en, st_as, a1_en, a1_as, s1, n1_en, n1_as, a2_en, a2_as, s2, n2_en, n2_as) = row
    kind = verdict(s1, s2)
    key_en, key_as = OPT[kind]

    q.pop('type', None)
    q['q'] = {
        'en': f"Statement: {st_en}\nArguments: I. {a1_en} II. {a2_en}",
        'as': f"বিবৃতি: {st_as}\nযুক্তি: I. {a1_as} II. {a2_as}",
    }
    others = [k for k in ALL_OPTS if k != kind]
    rng.shuffle(others)
    # the answer type must not sit at a fixed letter
    pos = slot[kind] % 4
    slot[kind] += 1
    final = others[:pos] + [kind] + others[pos:]
    q['options'] = [{'en': OPT[k][0], 'as': OPT[k][1]} for k in final]
    q['correct'] = final.index(kind)
    q['explanation'] = {'en': explain(kind, s1, n1_en, n1_as, s2, n2_en, n2_as)[0],
                        'as': explain(kind, s1, n1_en, n1_as, s2, n2_en, n2_as)[1]}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(verdict(r[4], r[9]) for r in ROWS))
print('min exp words:', min(len(q['explanation']['en'].split()) for q in d),
      min(len(q['explanation']['as'].split()) for q in d))
print('min exp chars:', min(len(q['explanation']['en']) for q in d),
      min(len(q['explanation']['as']) for q in d))

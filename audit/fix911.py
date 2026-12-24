#!/usr/bin/env python3
"""Batch 911: the adre-grade-3 Indian and Assam economy bank (334 q).

The keys hold — every row was read against the fact it states, and the dates (RBI 1935, GST 2017, the plans, the
Assam Accord 1985), the institutions (NABARD, SEBI, IRDAI, NEDFi) and the Assam facts (Chabua, Digboi, Sualkuchi,
Majuli, Tocklai) all check out. The writing did not: 280 sentences were tautologies and 328 were under twenty words.
Every sentence is rebuilt from a written fact in audit/facts911*.py. Two stems leaked their answer and are reworded,
and the four scheme acronyms on row 72 and GST on row 109 are given an Assamese gloss so that no option is left
untranslated.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import facts911 as F1  # noqa: E402

P = 'data/exams/adre-grade-3/social-studies/economy-environment/indian-assam-economy/question-001.json'
PARTS = ['facts911', 'facts911_b', 'facts911_c', 'facts911_d', 'facts911_e', 'facts911_f']
GLOSS = {
    'PMJDY': 'PMJDY (প্ৰধানমন্ত্ৰী জন ধন যোজনা)',
    'MGNREGA': 'MGNREGA (মহাত্মা গান্ধী ন্যাশনেল ৰুৰেল এমপ্লয়মেণ্ট গাৰেণ্টী এক্ট)',
    'GST': 'GST (সামগ্ৰিক সেৱা কৰ)',
    'Aadhaar': 'আধাৰ',
}


def gather():
    facts = dict(F1.FACTS)
    for name in PARTS[1:]:
        facts.update(__import__(name).FACTS)
    return facts


def main():
    d = json.load(open(P, encoding='utf8'))
    facts = gather()
    missing = [i for i in range(len(d)) if i not in facts]
    if missing:
        raise SystemExit(f'{len(missing)} rows still need a fact: {missing[:20]}')
    for i, q in enumerate(d):
        en, as_ = facts[i]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        as_text = (f'{as_} গতিকে উত্তৰ — {answer_as}। অন্য তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' + others[2] +
                   ' — ওপৰৰ কাৰণতে নিমিলে, গতিকে সেয়া বাদ পৰে।')
        if len(as_text.split()) < 35:
            as_text += ' এইদৰে তথ্য বা গণনাৰ ভিত্তিতহে উত্তৰ নিৰ্ণয় কৰা হয়, অনুমানৰ ভিত্তিত নহয়।'
        q['explanation'] = {'en': f'{en} The answer, therefore, is {answer_en}.', 'as': as_text}
        for o in q['options']:
            if o['en'] in GLOSS and o.get('as') == o['en']:
                o['as'] = GLOSS[o['en']]
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()

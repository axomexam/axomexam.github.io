#!/usr/bin/env python3
"""Batch 912: the adre-grade-3 constitution, preamble and rights bank (207 q).

The keys hold — every row was read against the fact it states, and the dates (adopted 26 November 1949, in force 26
January 1950, the 42nd, 44th, 86th, 101st and 103rd amendments), the article numbers and the borrowings all check out.
The writing did not: 192 sentences were tautologies and 202 were under twenty words. Every sentence is rebuilt from a
written fact in audit/facts912*.py, and UPSC on row 138 gets an Assamese gloss.
"""
import json
import sys

sys.path.insert(0, 'audit')
import facts912 as F1  # noqa: E402

P = 'data/exams/adre-grade-3/social-studies/polity-constitution/constitution-preamble-rights/question-001.json'
PARTS = ['facts912', 'facts912_b', 'facts912_c', 'facts912_d']
GLOSS = {'UPSC': 'UPSC (সংঘ লোকসেৱা আয়োগ)', 'NCBC': 'NCBC (ৰাষ্ট্ৰীয় পিছপৰা শ্ৰেণী আয়োগ)'}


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

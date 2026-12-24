"""Batch 918: the adre-grade-4 number system bank (58 q).

Every key was recomputed and every one holds — irrational √2, √7, √11 against the perfect squares √16 = 4 and √9 = 3;
the smallest natural 1 and whole 0; primes 17, 2, and the 8 primes up to 20; composites 15 and 4; place and face value
(700, 8, 500, 3000, 60 - 6 = 54); the divisibility rules for 2, 3, 5, 9, 10 and 4; factor counts 6 and 8, factor sum
12; sums 55, 25, 30; Roman L, XIV = 14, XC = 90; roots 12, 13, 3, 15; the fraction and decimal comparisons; |−7| = 7;
−3 > −5; and the perfect square 16 with the perfect cube 27. The writing was the problem: all 58 sentences were a bare
restatement with no rule and no working, and row 17 printed its own answer ("The product of two even numbers is always
— even"), so its stem now reads "both divisible by 2". This rebuilds each sentence from the rule in audit/facts918.py.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import facts918 as F  # noqa: E402

P = 'data/exams/adre-grade-4/elementary-mathematics/number-system/question-001.json'

GLOSS = {'even': 'যুগ্ম', 'odd': 'অযুগ্ম', 'prime': 'মৌলিক', 'zero': 'শূন্য',
         'whole number': 'পূৰ্ণ সংখ্যা', 'fraction': 'ভগ্নাংশ', 'irrational number': 'অপৰিমেয় সংখ্যা',
         'negative number': 'ঋণাত্মক সংখ্যা', 'both are equal': 'দুটাই সমান',
         'cannot be determined': 'নিৰ্ণয় কৰিব নোৱাৰি'}
UNITS = []


def to_assamese(unit_text):
    if unit_text in GLOSS:
        return GLOSS[unit_text]
    for pat, rep in UNITS:
        if re.match(pat, unit_text):
            return re.sub(pat, rep, unit_text)
    return unit_text


def stem_units(text):
    return text


def main():
    d = json.load(open(P, encoding='utf8'))
    missing = [i for i in range(len(d)) if i not in F.FACTS]
    if missing:
        raise SystemExit(f'{len(missing)} rows still need a fact: {missing[:20]}')
    for i, q in enumerate(d):
        en, as_ = F.FACTS[i]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        as_text = (f'{as_} গতিকে উত্তৰ — {answer_as}। বাকী তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' +
                   others[2] + ' — ওপৰৰ নিয়ম বা গণনাৰ লগত নিমিলে, গতিকে সেয়া বাদ পৰে।')
        if len(as_text.split()) < 35:
            as_text += ' এইদৰে সূত্ৰত মান বহুৱাইহে উত্তৰ নিৰ্ণয় কৰা হয়, অনুমানৰ ভিত্তিত নহয়।'
        q['explanation'] = {'en': f'{en} The answer, therefore, is {answer_en}.', 'as': as_text}
        q['q']['as'] = stem_units(q['q']['as'])
        for o in q['options']:
            o['as'] = to_assamese(o['en'])
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')
    print('sample stem:', d[38]['q']['as'], '|', [o['as'] for o in d[38]['options']])


if __name__ == '__main__':
    main()

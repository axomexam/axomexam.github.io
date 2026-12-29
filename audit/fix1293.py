#!/usr/bin/env python3
"""Batch 1293, decision making and data sufficiency: rebuild all 80 explanations.

Every key was read against its own option set and stood. The file is five shapes:
x or y fixed by one linear statement (rows 0-15, 55-64), a unit price fixed by a
total for a known count (16-29, 65-74), an age that needs the gap and the base
together (30-44, 75-79), and ten rows where neither statement measures the asked
quantity (45-54). The numbers in each explanation are computed from that row's own
statements, so no two rows carry the same reasoning.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/decision-making-data-sufficiency/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
ANS_I = 'statement I alone is sufficient to answer the question'
ANS_II = 'statement II alone is sufficient to answer the question'
ANS_BOTH = 'both statements together are sufficient, but neither alone is'
ANS_NONE = 'even both statements together are not sufficient'


def split(stem):
    body = stem.split('Statement I:', 1)[-1]
    a, _, b = body.partition('Statement II:')
    return a.strip().rstrip('.'), b.strip().rstrip('.')


def linear(a, b):
    n, var, total = re.match(r'(\d+)\s*([xy])\s*=\s*(\d+)', a).groups()
    value = int(total) // int(n)
    bound = re.search(r'(\d+)', b).group(1)
    en = (f'Statement I settles the value by itself, because {n}{var} = {total} gives {var} = {value} with no second '
          f'condition. Statement II only sets a bound, {var} greater than {bound}, which leaves many numbers open, so it '
          f'adds nothing to a question that statement I has already answered. '
          f'Check: {ANS_I}.')
    as_ = (f'বিবৃতি I য়েই মান নিৰ্ধাৰণ কৰে, কাৰণ {n}{var} = {total} ৰ পৰা {var} = {value} পোৱা যায়, দ্বিতীয় চৰ্তৰ '
           f'প্ৰয়োজন নাই। বিবৃতি II য়ে কেৱল {var} > {bound} বুলি সীমা দিয়ে, যি বহু সংখ্যা এৰি দিয়ে, সেয়ে ইতিমধ্যে '
           f'উত্তৰ দিয়া প্ৰশ্নত ই একো যোগ নকৰে। পৰীক্ষা: {ANS_I}।')
    return en, as_


def unit_price(a, b):
    n, item, total = re.match(r'(\d+)\s+(\w+)\s+cost\s+Rs\s+(\d+)', b).groups()
    each = int(total) // int(n)
    en = (f'Statement II gives a total for a known count, {n} {item} for Rs {total}, so one {item[:-1]} costs '
          f'Rs {each} and the price is fixed at once. Statement I speaks only of how the goods are sold or stocked, '
          f'which carries no figure at all, so the price cannot come from it. '
          f'Check: {ANS_II}.')
    as_ = (f'বিবৃতি II য়ে জনা সংখ্যাৰ মুঠ দাম দিয়ে, {n} {item} ৰ Rs {total}, সেয়ে এটাৰ দাম Rs {each}, আৰু দাম '
           f'তৎক্ষণাত নিৰ্ধাৰিত হয়। বিবৃতি I য়ে কেৱল সামগ্ৰী কেনেকৈ বিক্ৰী বা মজুত হয় তাক কয়, তাত কোনো সংখ্যা নাই, '
           f'সেয়ে তাৰ পৰা দাম পোৱা নাযায়। পৰীক্ষা: {ANS_II}।')
    return en, as_


def age_pair(a, b):
    name, gap, other = re.match(r'(\w+) is (\d+) years older than (\w+)', a).groups()
    base = int(re.search(r'(\d+)', b).group(1))
    total = int(gap) + base
    en = (f'Neither statement answers the question alone: statement I gives only the gap of {gap} years between {name} '
          f'and {other}, and statement II gives only the age of {other}, {base} years. Used together they close the gap, '
          f'so {name} is {gap} + {base} = {total} years old, which is why the pair is needed. '
          f'Check: {ANS_BOTH}.')
    as_ = (f'কোনোটো বিবৃতিয়েই অকলে উত্তৰ নিদিয়ে: বিবৃতি I য়ে {name} আৰু {other} ৰ মাজৰ {gap} বছৰৰ ব্যৱধানহে দিয়ে, '
           f'আৰু বিবৃতি II য়ে {other} ৰ বয়স {base} বছৰহে দিয়ে। দুয়োটা একেলগে ললে ব্যৱধান মিলি যায়, সেয়ে {name} ৰ '
           f'বয়স {gap} + {base} = {total} বছৰ, এই কাৰণেই দুয়োটা লাগে। পৰীক্ষা: {ANS_BOTH}।')
    return en, as_


def no_measure(a, b):
    al, bl = a.lower().rstrip('.'), b.lower().rstrip('.')
    en = (f'Statement I says only that {al}, and statement II says only that {bl}. Both are descriptions of the object '
          f'rather than measurements of it, so neither supplies a number, a ratio or an equation from which the asked '
          f'quantity could be computed, and putting them together changes nothing. '
          f'Check: {ANS_NONE}.')
    as_ = (f'বিবৃতি I য়ে কেৱল কয় যে {al}, আৰু বিবৃতি II য়ে কেৱল কয় যে {bl}। দুয়োটাই বস্তুটোৰ বৰ্ণনাহে, জোখ নহয়, '
           f'সেয়ে কোনো সংখ্যা, অনুপাত বা সমীকৰণ নাই যিৰ পৰা সোধা পৰিমাণ উলিয়াব পাৰি, আৰু দুয়োটা একেলগ কৰিলেও '
           f'একো সলনি নহয়। পৰীক্ষা: {ANS_NONE}।')
    return en, as_


def main():
    base = '/tmp/b1293.json' if os.path.exists('/tmp/b1293.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')
    for i, q in enumerate(qs):
        a, b = split(q['q']['en'])
        if re.match(r'\d+\s*[xy]\s*=', a):
            en, as_ = linear(a, b)
        elif re.search(r'cost\s+Rs', b):
            en, as_ = unit_price(a, b)
        elif 'years older than' in a:
            en, as_ = age_pair(a, b)
        else:
            en, as_ = no_measure(a, b)
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

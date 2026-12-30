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


def linear(a, b, v):
    n, var, total = re.match(r'(\d+)\s*([xy])\s*=\s*(\d+)', a).groups()
    value = int(total) // int(n)
    bound = re.search(r'(\d+)', b).group(1)
    frames = [
     (f'Statement I settles the value by itself, because {n}{var} = {total} gives {var} = {value} with no second '
      f'condition. Statement II only sets a bound, {var} greater than {bound}, which leaves many numbers open.'),
     (f'One line is enough here: {n}{var} = {total}, so {var} = {value}. The bound in statement II, {var} greater than '
      f'{bound}, narrows nothing, since a whole range of numbers sits above it.'),
     (f'The value is fixed by statement I alone: {n}{var} = {total} gives {var} = {value}. Statement II adds only the '
      f'inequality {var} greater than {bound}, and an inequality cannot pick one number out of many.'),
    ]
    en = f'{frames[v]} Check: {ANS_I}.'
    aframes = [
     (f'বিবৃতি I য়েই মান নিৰ্ধাৰণ কৰে, কাৰণ {n}{var} = {total} ৰ পৰা {var} = {value} পোৱা যায়, দ্বিতীয় চৰ্তৰ '
      f'প্ৰয়োজন নাই। বিবৃতি II য়ে কেৱল {var} > {bound} বুলি সীমা দিয়ে, যি বহু সংখ্যা এৰি দিয়ে।'),
     (f'এশাৰীয়েই যথেষ্ট: {n}{var} = {total}, সেয়ে {var} = {value}। বিবৃতি II ৰ {var} > {bound} সীমাই একো ঠেক '
      f'নকৰে, কাৰণ তাৰ ওপৰত বহু সংখ্যা আছে।'),
     (f'মান বিবৃতি I য়েই নিৰ্ধাৰণ কৰে: {n}{var} = {total} ৰ পৰা {var} = {value}। বিবৃতি II য়ে কেৱল {var} > {bound} '
      f'অসমতা দিয়ে, আৰু অসমতাই বহুৰ পৰা এটা সংখ্যা বাছি নিদিয়ে।'),
    ]
    as_ = f'{aframes[v]} পৰীক্ষা: {ANS_I}।'
    return en, as_


def unit_price(a, b, v):
    n, item, total = re.match(r'(\d+)\s+(\w+)\s+cost\s+Rs\s+(\d+)', b).groups()
    each = int(total) // int(n)
    frames = [
     (f'Statement II gives a total for a known count, {n} {item} for Rs {total}, so one {item[:-1]} costs Rs {each} '
      f'and the price is fixed at once. Statement I speaks only of how the goods are sold or stocked, which carries '
      f'no figure at all.'),
     (f'The price falls out of statement II alone: Rs {total} buys {n} {item}, which puts one at Rs {each}. Statement '
      f'I says only how the goods are sold or stocked, so it cannot give a price.'),
     (f'A total for a known count settles the unit price: {n} {item} for Rs {total} means Rs {each} each. The first '
      f'statement is about stocking, not money, and adds nothing to the sum.'),
    ]
    en = f'{frames[v]} Check: {ANS_II}.'
    aframes = [
     (f'বিবৃতি II য়ে জনা সংখ্যাৰ মুঠ দাম দিয়ে, {n} {item} ৰ Rs {total}, সেয়ে এটাৰ দাম Rs {each}। বিবৃতি I য়ে '
      f'কেৱল সামগ্ৰী কেনেকৈ বিক্ৰী বা মজুত হয় তাক কয়, তাত সংখ্যা নাই।'),
     (f'দাম কেৱল বিবৃতি II ৰ পৰাই ওলায়: Rs {total} ৰে {n} {item} পোৱা যায়, সেয়ে এটাৰ দাম Rs {each}।'),
     (f'জনা সংখ্যাৰ মুঠ দামেই একক দাম ঠিক কৰে: {n} {item} ৰ Rs {total} অৰ্থাৎ এটা Rs {each}।'),
    ]
    as_ = f'{aframes[v]} পৰীক্ষা: {ANS_II}।'
    return en, as_


def age_pair(a, b, v):
    name, gap, other = re.match(r'(\w+) is (\d+) years older than (\w+)', a).groups()
    base = int(re.search(r'(\d+)', b).group(1))
    total = int(gap) + base
    frames = [
     (f'Neither statement answers the question alone: statement I gives only the gap of {gap} years between {name} and '
      f'{other}, and statement II gives only the age of {other}, {base} years. Used together they close the gap, so '
      f'{name} is {gap} + {base} = {total} years old.'),
     (f'The two statements have to be read together: I carries the {gap} year gap and II carries the {base} years of '
      f'{other}, so {name} is {gap} + {base} = {total}. Either one alone leaves the age unknown.'),
     (f'Split the question and the answer appears: the gap sits in statement I, {gap} years, and the base in statement '
      f'II, {base} years. Only their sum, {total}, answers it, so neither statement will do on its own.'),
    ]
    en = f'{frames[v]} Check: {ANS_BOTH}.'
    aframes = [
     (f'কোনোটো বিবৃতিয়েই অকলে উত্তৰ নিদিয়ে: বিবৃতি I য়ে {name} আৰু {other} ৰ মাজৰ {gap} বছৰৰ ব্যৱধানহে দিয়ে, আৰু '
      f'বিবৃতি II য়ে {other} ৰ বয়স {base} বছৰহে দিয়ে। দুয়োটা ললে {name} ৰ বয়স {gap} + {base} = {total}।'),
     (f'দুয়োটা একেলগে পঢ়িব লাগে: ব্যৱধান বিবৃতি I ত, {gap} বছৰ, আৰু ভিত্তি বিবৃতি II ত, {base} বছৰ।'),
     (f'প্ৰশ্ন ভাগ কৰিলে উত্তৰ ওলায়: ব্যৱধান {gap} বছৰ আৰু ভিত্তি {base} বছৰ, যোগফল {total} য়েই উত্তৰ।'),
    ]
    as_ = f'{aframes[v]} পৰীক্ষা: {ANS_BOTH}।'
    return en, as_


def no_measure(a, b, v):
    al, bl = a.lower().rstrip('.'), b.lower().rstrip('.')
    frames = [
     (f'Statement I says only that {al}, and statement II says only that {bl}. Both are descriptions of the object '
      f'rather than measurements of it, so neither supplies a number, a ratio or an equation for the asked quantity.'),
     (f'Neither statement measures anything: I only says that {al}, II only says that {bl}. With no number, ratio or '
      f'equation in either, the asked quantity cannot be computed even from both.'),
     (f'Read the two together and nothing changes: {al} and {bl} are descriptions. The question needs a measurement, '
      f'and neither statement gives one.'),
    ]
    en = f'{frames[v]} Check: {ANS_NONE}.'
    aframes = [
     (f'বিবৃতি I য়ে কেৱল কয় যে {al}, আৰু বিবৃতি II য়ে কেৱল কয় যে {bl}। দুয়োটাই বৰ্ণনাহে, জোখ নহয়, সেয়ে সোধা '
      f'পৰিমাণৰ বাবে কোনো সংখ্যা বা সমীকৰণ নাই।'),
     (f'কোনোটোৱেই জোখ দিয়া নাই: I য়ে কেৱল কয় যে {al}, II য়ে কেৱল কয় যে {bl}।'),
     (f'দুয়োটা একেলগ কৰিলেও একো নসলনি: {al} আৰু {bl} বৰ্ণনা। প্ৰশ্নত জোখ লাগে, আৰু কোনোটোৱেই জোখ নিদিয়ে।'),
    ]
    as_ = f'{aframes[v]} পৰীক্ষা: {ANS_NONE}।'
    return en, as_


def main():
    base = '/tmp/b1293.json' if os.path.exists('/tmp/b1293.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')
    for i, q in enumerate(qs):
        a, b = split(q['q']['en'])
        if re.match(r'\d+\s*[xy]\s*=', a):
            en, as_ = linear(a, b, i % 3)
        elif re.search(r'cost\s+Rs', b):
            en, as_ = unit_price(a, b, i % 3)
        elif 'years older than' in a:
            en, as_ = age_pair(a, b, i % 3)
        else:
            en, as_ = no_measure(a, b, i % 3)
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

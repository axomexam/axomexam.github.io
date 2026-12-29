#!/usr/bin/env python3
"""Batch 1268, RRB NTPC compound interest: recompute all 75 keys, repair two broken rows, rewrite every explanation.

Two rows were broken and are repaired here:

  row 22 gave ₹6,400 at 10% a year compounded quarterly for 6 months, which is two quarters at 2.5%, so the interest is
  ₹6,400 × 1.025² − ₹6,400 = ₹324 — and ₹324 was not among the options, so the key option now carries it;
  row 74 said a sum becomes ₹1,08,000 in two years at 10%, which is a principal of ₹89,256.20, while the key said
  ₹90,000; ₹90,000 at 10% for two years gives ₹1,08,900, so the stem now carries that amount and the key stands.

Every other key was recomputed from its own numbers and stands.
"""
import json
import math
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1268 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/compound-interest/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def indian(text):
    """Group digits the Indian way, so 108900 reads 1,08,900 as the stem writes it."""
    whole, _, frac = text.partition('.')
    sign = ''
    if whole.startswith('-'):
        sign, whole = '-', whole[1:]
    if len(whole) > 3:
        head, tail = whole[:-3], whole[-3:]
        parts = []
        while len(head) > 2:
            parts.insert(0, head[-2:])
            head = head[:-2]
        if head:
            parts.insert(0, head)
        whole = ','.join(parts) + ',' + tail
    return sign + whole + ('.' + frac if frac else '')


def n(value):
    """A number as a reader would see it: whole numbers plain, fractions to two places."""
    value = Fraction(value)
    if value.denominator == 1:
        return indian(str(value.numerator))
    return indian(f'{float(value):.2f}')


def working(tag, d, value):
    """(English, Assamese) sentences that show the arithmetic this row needs."""
    if tag in ('ci', 'amount'):
        times = d['times']
        if times == 1:
            en = (f"₹{n(d['principal'])} at {n(d['rate'])}% a year for {n(d['n'])} years grows to "
                  f"₹{n(d['principal'])} × (1 + {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(d['principal'] + value)}")
            as_ = (f"₹{n(d['principal'])} ৰ ওপৰত বছৰি {n(d['rate'])}% হাৰে {n(d['n'])} বছৰত "
                   f"₹{n(d['principal'])} × (1 + {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(d['principal'] + value)} হয়")
        else:
            per = 'half-year' if times == 2 else 'quarter'
            en = (f"₹{n(d['principal'])} at {n(d['rate'])}% a year compounded every {per} means {n(d['rate'] / times)}% "
                  f"for each of {n(d['n'] * times)} periods, so it grows to ₹{n(d['principal'] + value)}")
            as_ = (f"₹{n(d['principal'])} ৰ ওপৰত বছৰি {n(d['rate'])}% হাৰে প্ৰতি {'ছমাহ' if times == 2 else 'তিনিমাহ'}"
                   f"ত চক্ৰবৃদ্ধি হ'লে প্ৰতিটো সময়ত {n(d['rate'] / times)}% হয়, {n(d['n'] * times)} টা সময়ৰ পিছত "
                   f"₹{n(d['principal'] + value)} হয়")
        if tag == 'ci':
            en += f", so the compound interest is ₹{n(d['principal'] + value)} − ₹{n(d['principal'])} = ₹{n(value)}."
            as_ += f", গতিকে চক্ৰবৃদ্ধি সুত ₹{n(d['principal'] + value)} − ₹{n(d['principal'])} = ₹{n(value)}।"
        else:
            en += f", which is the amount asked."
            as_ += f", সেয়াই সোধা মুঠ ধন।"
        return en, as_
    if tag == 'sum_from_amount':
        return ((f"₹{n(d['final'])} is the principal plus {n(d['n'])} years of compound interest, so the principal is "
                 f"₹{n(d['final'])} ÷ (1 + {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}."),
                (f"₹{n(d['final'])} হ'ল মূলধন আৰু {n(d['n'])} বছৰৰ চক্ৰবৃদ্ধি সুতৰ যোগফল, গতিকে মূলধন "
                 f"₹{n(d['final'])} ÷ (1 + {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}।"))
    if tag == 'rate':
        return ((f"₹{n(d['start'])} has to grow to ₹{n(d['final'])} in {n(d['n'])} years, so the rate is "
                 f"(₹{n(d['final'])} ÷ ₹{n(d['start'])})^(1/{n(d['n'])}) − 1 = {n(value)}% a year."),
                (f"₹{n(d['start'])} ৰ পৰা {n(d['n'])} বছৰত ₹{n(d['final'])} হ'ব লাগে, গতিকে হাৰ "
                 f"(₹{n(d['final'])} ÷ ₹{n(d['start'])})^(1/{n(d['n'])}) − 1 = বছৰি {n(value)}%।"))
    if tag == 'sum_from_ci':
        return ((f"₹{n(d['ci'])} is the compound interest on the sum for {n(d['n'])} years at {n(d['rate'])}%, that is "
                 f"P[(1 + {n(d['rate'])}/100)^{n(d['n'])} − 1], so P = ₹{n(d['ci'])} ÷ "
                 f"[(1 + {n(d['rate'])}/100)^{n(d['n'])} − 1] = ₹{n(value)}."),
                (f"₹{n(d['ci'])} হ'ল {n(d['n'])} বছৰৰ {n(d['rate'])}% হাৰেৰে ধনৰ চক্ৰবৃদ্ধি সুত, অৰ্থাৎ "
                 f"P[(1 + {n(d['rate'])}/100)^{n(d['n'])} − 1], গতিকে P = ₹{n(d['ci'])} ÷ "
                 f"[(1 + {n(d['rate'])}/100)^{n(d['n'])} − 1] = ₹{n(value)}।"))
    if tag == 'diff':
        si = d['principal'] * d['rate'] * d['n'] / 100
        ci = C.grow(d['principal'], d['rate'], d['n']) - d['principal']
        return ((f"Compound interest on ₹{n(d['principal'])} at {n(d['rate'])}% for {n(d['n'])} years is ₹{n(ci)}, while "
                 f"simple interest is ₹{n(si)}, so the gap is ₹{n(ci)} − ₹{n(si)} = ₹{n(value)}."),
                (f"₹{n(d['principal'])} ৰ ওপৰত {n(d['rate'])}% হাৰে {n(d['n'])} বছৰৰ চক্ৰবৃদ্ধি সুত ₹{n(ci)}, আনহাতে "
                 f"সৰল সুত ₹{n(si)}, গতিকে ব্যৱধান ₹{n(ci)} − ₹{n(si)} = ₹{n(value)}।"))
    if tag == 'sum_from_diff':
        if d['n'] == 2:
            en = (f"For two years the gap is P × ({n(d['rate'])}/100)², so P = ₹{n(d['diff'])} ÷ "
                  f"({n(d['rate'])}/100)² = ₹{n(value)}.")
            as_ = (f"দুবছৰৰ বাবে ব্যৱধান P × ({n(d['rate'])}/100)², গতিকে P = ₹{n(d['diff'])} ÷ "
                   f"({n(d['rate'])}/100)² = ₹{n(value)}।")
        else:
            en = (f"For three years the gap is P[(1 + {n(d['rate'])}/100)³ − 1 − 3 × {n(d['rate'])}/100], so "
                  f"P = ₹{n(d['diff'])} ÷ that factor = ₹{n(value)}.")
            as_ = (f"তিনিবছৰৰ বাবে ব্যৱধান P[(1 + {n(d['rate'])}/100)³ − 1 − 3 × {n(d['rate'])}/100], গতিকে "
                   f"P = ₹{n(d['diff'])} ÷ সেই গুণক = ₹{n(value)}।")
        return en, as_
    if tag == 'growth':
        sign = '+' if d['sign'] > 0 else '−'
        return ((f"Each year multiplies the figure by (1 {sign} {n(d['rate'])}/100), so {n(d['n'])} years give "
                 f"₹{n(d['base'])} × (1 {sign} {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}."),
                (f"প্ৰতি বছৰে সংখ্যাটো (1 {sign} {n(d['rate'])}/100) ৰে পূৰণ হয়, গতিকে {n(d['n'])} বছৰত "
                 f"₹{n(d['base'])} × (1 {sign} {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}।"))
    if tag == 'past':
        return ((f"₹{n(d['now'])} is what the town has after two years of {n(d['rate'])}% growth, so two years ago it "
                 f"was ₹{n(d['now'])} ÷ (1 + {n(d['rate'])}/100)² = ₹{n(value)}."),
                (f"₹{n(d['now'])} হ'ল {n(d['rate'])}% বৃদ্ধিৰ দুবছৰৰ পিছৰ সংখ্যা, গতিকে দুবছৰ আগতে "
                 f"₹{n(d['now'])} ÷ (1 + {n(d['rate'])}/100)² = ₹{n(value)} আছিল।"))
    if tag == 'present':
        return ((f"The value after {n(d['n'])} years of {n(d['rate'])}% depreciation is ₹{n(d['value'])}, so the "
                 f"present value is ₹{n(d['value'])} ÷ (1 − {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}."),
                (f"{n(d['n'])} বছৰৰ {n(d['rate'])}% অৱক্ষয়ৰ পিছত মূল্য ₹{n(d['value'])}, গতিকে বৰ্তমান মূল্য "
                 f"₹{n(d['value'])} ÷ (1 − {n(d['rate'])}/100)^{n(d['n'])} = ₹{n(value)}।"))
    if tag == 'doubling':
        steps = round(math.log(d['want']) / math.log(d['k']))
        return ((f"One multiplication by {n(d['k'])} takes {n(d['t'])} years, and {n(d['want'])} is {n(d['k'])} raised "
                 f"to {n(steps)}, so {n(d['want'])} times takes {n(steps)} × {n(d['t'])} = {n(value)} years."),
                (f"{n(d['k'])} গুণ হ'বলৈ {n(d['t'])} বছৰ লাগে, আৰু {n(d['want'])} হ'ল {n(d['k'])} ৰ {n(steps)} ঘাত, "
                 f"গতিকে {n(d['want'])} গুণ হ'বলৈ {n(steps)} × {n(d['t'])} = {n(value)} বছৰ লাগে।"))
    if tag == 'second_year':
        first = d['principal'] * d['rate'] / 100
        return ((f"The first year's interest is ₹{n(first)} and it is added to the principal, so the second year's "
                 f"interest is ₹{n(d['principal'] + first)} × {n(d['rate'])}/100 = ₹{n(value)}."),
                (f"প্ৰথম বছৰৰ সুত ₹{n(first)} আৰু সেয়া মূলধনত যোগ হয়, গতিকে দ্বিতীয় বছৰৰ সুত "
                 f"₹{n(d['principal'] + first)} × {n(d['rate'])}/100 = ₹{n(value)}।"))
    if tag == 'si_from_ci':
        return ((f"Simple interest ignores compounding, so it is ₹{n(d['principal'])} × {n(d['rate'])} × {n(d['n'])} / 100 "
                 f"= ₹{n(value)}; the compound interest of ₹{n(d['ci'])} is larger because each year's interest also earns."),
                (f"সৰল সুতত চক্ৰবৃদ্ধি নহয়, গতিকে ₹{n(d['principal'])} × {n(d['rate'])} × {n(d['n'])} / 100 = ₹{n(value)}; "
                 f"চক্ৰবৃদ্ধি সুত ₹{n(d['ci'])} বেছি কাৰণ প্ৰতি বছৰৰ সুতেও সুত আনে।"))
    raise SystemExit(f'no working for tag {tag}')


def slips(tag, d, value):
    """The values a student would reach by making the usual mistake, so each wrong option can be named."""
    out = {}
    p = d.get('principal') or d.get('base') or d.get('start')
    r = d.get('rate')
    if tag in ('ci', 'amount', 'diff') and p is not None and r is not None:
        out[p * r * d['n'] / 100] = ('the simple interest, which does not let each year\'s interest earn',
                                    'সৰল সুত, য\'ত প্ৰতি বছৰৰ সুতে সুত নানে')
        out[p * (1 + r * d['n'] / 100)] = ('the amount at simple interest',
                                           'সৰল সুতৰ মুঠ ধন')
        out[p * r / 100] = ('a single year\'s interest',
                            'মাত্ৰ এটা বছৰৰ সুত')
        if d.get('times', 1) > 1:
            out[p * r / (100 * d['times'])] = ('the interest of one compounding period only, before the second '
                                               'period is added', 'মাত্ৰ এটা চক্ৰৰ সুত, দ্বিতীয় চক্ৰ যোগ কৰাৰ আগতে')
        out[p * (r / 100) ** 2] = ('the two-year gap between compound and simple interest',
                                   'দুবছৰৰ চক্ৰ আৰু সৰল সুতৰ ব্যৱধান')
    if tag == 'growth' and r is not None:
        out[d['base'] * (1 + d['sign'] * r / 100)] = ('the figure after one year only',
                                                     'মাত্ৰ এটা বছৰৰ পিছৰ সংখ্যা')
        out[d['base'] * (1 + d['sign'] * r * d['n'] / 100)] = ('the figure grown at simple rate',
                                                              'সৰল হাৰেৰে বঢ়া সংখ্যা')
    if tag == 'past':
        out[d['now'] / (1 + r / 100)] = ('the figure one year ago only', 'মাত্ৰ এটা বছৰ আগৰ সংখ্যা')
        out[d['now'] / (1 + r * 2 / 100)] = ('the figure taken back at simple rate', 'সৰল হাৰেৰে পিছলৈ যোৱা সংখ্যা')
    if tag == 'present':
        out[d['value'] * (1 - r / 100)] = ('the value one year back only', 'মাত্ৰ এটা বছৰ পিছলৈ যোৱা মূল্য')
        out[d['value'] / (1 - r / 100)] = ('one year of depreciation applied', 'এটা বছৰৰ অৱক্ষয় প্ৰয়োগ')
    if tag == 'sum_from_amount':
        out[d['final'] / (1 + r * d['n'] / 100)] = ('the principal at simple interest',
                                                   'সৰল সুতৰ মূলধন')
        out[d['final'] / (1 + r / 100)] = ('one year taken back only', 'মাত্ৰ এটা বছৰ পিছলৈ যোৱা')
    if tag == 'sum_from_ci':
        out[d['ci'] / (r / 100)] = ('the sum that would give this interest in one year',
                                    'এটা বছৰত এই সুত দিয়া ধন')
        out[d['ci'] / (r * d['n'] / 100)] = ('the sum at simple interest',
                                             'সৰল সুতৰ ধন')
    if tag == 'sum_from_diff':
        out[d['diff'] / (r / 100)] = ('the sum with the square left out of the two-year gap',
                                      'দুবছৰৰ ব্যৱধানৰ বৰ্গ এৰি দিয়া ধন')
        out[d['diff'] / (r * 2 / 100)] = ('the gap treated as one year\'s simple interest',
                                          'ব্যৱধানক এটা বছৰৰ সৰল সুত ধৰি')
    if tag == 'rate':
        out[(d['final'] / d['start'] - 1) * 100 / d['n']] = ('the simple rate of growth',
                                                             'সৰল বৃদ্ধিৰ হাৰ')
        out[(d['final'] / d['start'] - 1) * 100] = ('the whole growth over the period, not the yearly rate',
                                                    'গোটেই সময়ৰ বৃদ্ধি, বছৰি হাৰ নহয়')
    if tag == 'doubling':
        k, t, want = d['k'], d['t'], d['want']
        for years in range(2, 60, 2):
            out[Fraction(years)] = None
        out = {}
    if tag == 'second_year':
        out[d['principal'] * r / 100] = ('the first year\'s interest, before it is added',
                                         'প্ৰথম বছৰৰ সুত, যোগ কৰাৰ আগতে')
        out[(d['principal'] + d['principal'] * r / 100) * r / 100 * 2] = ('two years of interest on the grown sum',
                                                                         'বঢ়া ধনৰ ওপৰত দুবছৰৰ সুত')
    if tag == 'si_from_ci':
        out[d['ci']] = ('the compound interest itself, which the question does not ask for',
                        'চক্ৰবৃদ্ধি সুতেই, যি প্ৰশ্নই নসোধে')
        out[d['principal'] + d['ci']] = ('the amount, not the simple interest',
                                         'মুঠ ধন, সৰল সুত নহয়')
    return {float(k): v for k, v in out.items() if v is not None}


def main():
    base = '/tmp/b1268.json' if os.path.exists('/tmp/b1268.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # row 22: two quarters of 2.5% give ₹324, and ₹324 was not offered
    qs[22]['options'][3]['en'] = '₹324'
    qs[22]['options'][3]['as'] = '₹324'
    # row 74: ₹90,000 at 10% for two years is ₹1,08,900, so the stem carries that amount
    qs[74]['q']['en'] = qs[74]['q']['en'].replace('₹1,08,000', '₹1,08,900')
    qs[74]['q']['as'] = qs[74]['q']['as'].replace('₹1,08,000', '₹1,08,900')

    for i, q in enumerate(qs):
        value, tag, d = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, d, value)
        rule_en = ('The interest of each year is added to the principal before the next year is worked out, which is '
                   'what makes compound interest larger than simple interest.')
        rule_as = ('প্ৰতি বছৰৰ সুত মূলধনত যোগ হয় আৰু তাৰ পিছতহে পৰৱৰ্তী বছৰৰ হিচাপ হয়, সেইবাবেই চক্ৰবৃদ্ধি সুত '
                   'সৰল সুততকৈ বেছি হয়।')
        if tag == 'doubling':
            rule_en = ('Under compound interest a fixed rate multiplies the sum by the same factor in equal spans of '
                       'time, so equal multiples take equal spans.')
            rule_as = ('চক্ৰবৃদ্ধিত একে হাৰে একে সময়ছোৱাত ধন একেই গুণকৰে বাঢ়ে, গতিকে সমান গুণ হ\'বলৈ সমান সময় লাগে।')
        if tag in ('growth', 'past', 'present'):
            rule_en = ('A fixed percentage per year multiplies the figure by the same factor every year, which is why '
                       'the change is worked out as a power and not by adding the rate once.')
            rule_as = ('বছৰি একেই শতাংশ হ\'লে প্ৰতি বছৰে সংখ্যাটো একেই গুণকৰে সলনি হয়, সেয়ে হাৰ এটাবাৰ যোগ নকৰি '
                       'ঘাত হিচাপে ধৰা হয়।')
        if tag == 'si_from_ci':
            rule_en = ('Simple interest is charged on the principal alone for the whole time, while compound interest '
                       'also charges on the interest already earned.')
            rule_as = ('সৰল সুত গোটেই সময়ৰ বাবে মূলধনৰ ওপৰতহে হয়, আনহাতে চক্ৰবৃদ্ধি সুত ইতিমধ্যে পোৱা সুতৰ ওপৰতো হয়।')

        slip_map = slips(tag, d, value)
        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if tag == 'rate':
                wrong_rate = C.Fraction(re.sub(r'[^0-9.]', '', o) or 0)
                reached = d['start'] * (1 + wrong_rate / 100) ** d['n']
                en.append(f"'{o}' is not the answer: at {o} the sum would reach ₹{n(reached)} in {n(d['n'])} years, "
                          f"not ₹{n(d['final'])}.")
                as_.append(f"'{o}' উত্তৰ নহয়: {o} হাৰে {n(d['n'])} বছৰত ধন ₹{n(reached)} হয়, ₹{n(d['final'])} নহয়।")
                continue
            if tag == 'doubling':
                years = C.Fraction(re.sub(r'[^0-9]', '', o) or 0)
                multiple = d['k'] ** (float(years) / d['t'])
                en.append(f"'{o}' is not the answer: in that time the sum would grow about {multiple:.2f} times, "
                          f"not {d['want']} times.")
                as_.append(f"'{o}' উত্তৰ নহয়: সিমান সময়ত ধন প্ৰায় {multiple:.2f} গুণ হ'লহেঁতেন, {d['want']} গুণ নহয়।")
                continue
            said = None
            if amount is not None:
                for target, phrase in slip_map.items():
                    if abs(float(amount) - target) <= 0.02:
                        said = phrase
                        break
            if said:
                en.append(f"'{o}' is not the answer: that is {said[0]}.")
                as_.append(f"'{o}' উত্তৰ নহয়: সেয়া {said[1]}।")
            elif amount is not None:
                en.append(f"'{o}' is not the answer: the formula above gives ₹{n(value)}, not ₹{n(amount)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে ₹{n(value)} দিয়ে, ₹{n(amount)} নহয়।")
            else:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

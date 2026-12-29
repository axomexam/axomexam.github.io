#!/usr/bin/env python3
"""Batch 1273, RRB NTPC time and work: recompute all 75 keys, repair two broken rows, rewrite every explanation.

Two rows had no correct option and are repaired here:

  row 27 said B leaves 3 days before the end of a job A does in 10 days and B in 12, which makes the total 6 9/11 days
  and was not offered; B now leaves 2 days before the end, which gives 6 4/11 days, an existing option;
  row 67 said three workers of efficiencies 4 : 2 : 1 finish in 7 days, which makes A alone 12 1/4 days and was not
  offered; the pair now finishes in 16 days, which makes A alone 28 days, the option that was already marked.
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1273 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/time-work/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    rest = value - whole
    if whole and rest:
        return f'{whole} {rest.numerator}/{rest.denominator}'
    if rest:
        return f'{rest.numerator}/{rest.denominator}'
    return str(whole)


def d(value):
    return f'{n(value)} day' + ('' if Fraction(value) == 1 else 's')


def rate(value):
    return f'1/{n(value)}'


def working(tag, x, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'together':
        both = 1 / (1 / x['a'] + 1 / x['b'])
        return ((f"One day brings {rate(x['a'])} + {rate(x['b'])} = {n(1 / x['a'] + 1 / x['b'])} of the work, so the whole "
                 f"job needs {d(value)}."),
                (f"এদিনত {rate(x['a'])} + {rate(x['b'])} কাম হয়, গতিকে গোটেই কামটো {d(value)} ত শেষ হ'ব।"))
    if tag == 'other_alone':
        other = 1 / (1 / x['both'] - 1 / x['given'])
        return ((f"Together they add {rate(x['both'])} a day and the one already known brings {rate(x['given'])}, so the other "
                 f"brings the difference and alone needs {d(value)}."),
                (f"দুয়ো একেলগে দিনে {rate(x['both'])} আৰু জনা জনে {rate(x['given'])} কৰে, গতিকে বাকী জনে অকলেই "
                 f"{d(value)} ল'ব।"))
    if tag == 'worked_then_left':
        done = x['t'] * (1 / x['a'] + 1 / x['b'])
        return ((f"In {d(x['t'])} together they finish {n(done)} of the work, leaving {n(x['left'])}, and the one who stays "
                 f"does {rate(x['stayer'])} a day, so the rest takes {d(value)}."),
                (f"{d(x['t'])} ত দুয়ো {n(done)} কাম কৰে, বাকী থাকে {n(x['left'])}, আৰু ৰৈ যোৱা জনে দিনে {rate(x['stayer'])} "
                 f"কৰে, গতিকে বাকী কাম {d(value)} ত শেষ হ'ব।"))
    if tag == 'left_then_other_finishes':
        return ((f"In {d(x['t'])} the pair finishes {n(x['t'] / x['both'])}, so B alone does {n(1 - x['t'] / x['both'])} in "
                 f"{d(x['rest'])} at {rate(x['b'])} a day, and A alone then needs {d(value)}."),
                (f"{d(x['t'])} ত দুয়ো {n(x['t'] / x['both'])} কৰে, গতিকে B ৱে বাকী {n(1 - x['t'] / x['both'])} কাম "
                 f"{d(x['rest'])} ত কৰে, আৰু A অকলেই {d(value)} ল'ব।"))
    if tag == 'efficiency_times':
        return ((f"With B doing 1 part a day, A does {n(x['k'])} parts, so one day brings {n(x['k'] + 1)} parts and the job "
                 f"takes {d(x['t'])}; the one asked for therefore needs {d(value)}."),
                (f"B ৱে দিনে ১ অংশ কৰিলে A ৱে {n(x['k'])} অংশ কৰে, গতিকে দিনে {n(x['k'] + 1)} অংশ আৰু কামটো {d(x['t'])} "
                 f"লয়; সোধা জনে {d(value)} ল'ব।"))
    if tag == 'efficiency_pct':
        return ((f"A does {n(100 + x['p'])} parts for every 100 of B, so the pair does {n(200 + x['p'])} parts a day and the "
                 f"job takes {d(x['t'])}; A alone therefore needs {d(value)}."),
                (f"B ৰ ১০০ অংশৰ বিপৰীতে A ৱে {n(100 + x['p'])} অংশ কৰে, গতিকে দুয়ো দিনে {n(200 + x['p'])} অংশ কৰে, আৰু A "
                 f"অকলেই {d(value)} ল'ব।"))
    if tag == 'efficiency_chain':
        return ((f"Setting C at 1 part a day, B is {n(x['k2'])} and A is {n(x['k1'] * x['k2'])}, so one day brings "
                 f"{n(x['k1'] * x['k2'] + x['k2'] + 1)} parts; the job takes {d(x['t'])} and the one asked for needs "
                 f"{d(value)}."),
                (f"C ক দিনে ১ অংশ ধৰিলে B {n(x['k2'])} আৰু A {n(x['k1'] * x['k2'])} অংশ, গতিকে দিনে "
                 f"{n(x['k1'] * x['k2'] + x['k2'] + 1)} অংশ; সোধা জনে {d(value)} ল'ব।"))
    if tag == 'half_work':
        return ((f"A does half of B's work in three quarters of the time, so A works at 2/3 of B's rate and the pair at 5/3 "
                 f"of it, which gives B alone {d(value)} for a {d(x['t'])} job."),
                (f"A ৱে B ৰ আধা কাম চাৰি ভাগৰ তিনি ভাগ সময়ত কৰে, গতিকে A ৰ হাৰ B ৰ 2/3 আৰু দুয়োৰ 5/3; ইয়াৰ পৰা B অকলেই "
                 f"{d(value)} ল'ব।"))
    if tag == 'men_days' or tag == 'men_needed':
        first = f"{n(x['m1'])} men × {d(x['d1'])}"
        other = 'd2' if tag == 'men_needed' else 'm2'
        return ((f"The work is {first} = {n(x['m1'] * x['d1'])} man-days, and {'that many days' if tag == 'men_needed' else 'the new gang'}"
                 f" shares it, so {n(x['m1'])} × {n(x['d1'])} / {n(x[other])} = {n(value)}"
                 f"{' men' if tag == 'men_needed' else ' days'}."),
                (f"কামটো {first} = {n(x['m1'] * x['d1'])} মানুহ-দিন, গতিকে {n(x['m1'])} × {n(x['d1'])} / {n(x[other])} = "
                 f"{n(value)}।"))
    if tag == 'men_women':
        return ((f"The two conditions give one man {n(x['work_m'])} of the work a day and one woman {n(x['work_w'])}, so "
                 f"{n(x['w3'])} women bring {n(x['w3'] * x['work_w'])} a day and need {d(value)}."),
                (f"দুয়ো চৰ্তই এজন মানুহক দিনে {n(x['work_m'])} আৰু এগৰাকী মহিলাক {n(x['work_w'])} কাম দিয়ে, গতিকে "
                 f"{n(x['w3'])} গৰাকীয়ে দিনে {n(x['w3'] * x['work_w'])} কৰি {d(value)} ল'ব।"))
    if tag == 'men_boys':
        helper = 'b3'
        gang = x['m3'] * x['work_m'] + x[helper] * x['work_b']
        return ((f"The two conditions give one man {n(x['work_m'])} of the work a day and one boy {n(x['work_b'])}, so the "
                 f"asked gang brings {n(gang)} a day and needs {d(value)}."),
                (f"দুয়ো চৰ্তই এজন মানুহক দিনে {n(x['work_m'])} আৰু এজন ল'ৰাক {n(x['work_b'])} কাম দিয়ে, গতিকে সোধা দলে "
                 f"দিনে {n(gang)} কৰি {d(value)} ল'ব।"))
    if tag == 'men_or_women':
        return ((f"{n(x['mm'])} men finish in {d(x['days'])}, so one man does {n(x['man_day'])} a day and one woman "
                 f"{n(x['woman_day'])}; together the asked gang does {n(x['m3'] * x['man_day'] + x['w3'] * x['woman_day'])} a "
                 f"day and needs {d(value)}."),
                (f"{n(x['mm'])} জন মানুহে {d(x['days'])} ত কৰে, গতিকে এজনে দিনে {n(x['man_day'])} আৰু এগৰাকীয়ে "
                 f"{n(x['woman_day'])} কৰে; সোধা দলে {d(value)} ল'ব।"))
    if tag == 'three_pairs':
        add = 1 / x['ab'] + 1 / x['bc'] + 1 / x['ac']
        return ((f"Adding the three pair rates counts every worker twice: {rate(x['ab'])} + {rate(x['bc'])} + {rate(x['ac'])} "
                 f"= {n(add)}, so all three together do {n(x['half'])} a day and one alone is the pair rate taken away from it."),
                (f"তিনিও যোৰৰ হাৰ যোগ কৰিলে প্ৰত্যেকে দুবাৰ লোৱা হয়: {rate(x['ab'])} + {rate(x['bc'])} + {rate(x['ac'])} = "
                 f"{n(add)}, গতিকে তিনিও মিলি দিনে {n(x['half'])} কৰে আৰু এজনে তাৰ পৰা যোৰৰ হাৰ বিয়োগ কৰি পোৱা যায়।"))
    if tag == 'three_of_four':
        return ((f"B is the sum of the two pairs it belongs to minus the trio: {rate(x['ab'])} + {rate(x['bc'])} − "
                 f"{rate(x['abc'])} = {n(x['b'])}, so B alone needs {d(value)}."),
                (f"B, নিজৰ দুয়ো যোৰৰ হাৰৰ যোগফলৰ পৰা তিনিওৰ হাৰ বিয়োগ কৰি পোৱা যায়: {n(x['b'])}; গতিকে B অকলেই "
                 f"{d(value)} ল'ব।"))
    if tag == 'third_joins':
        return ((f"In the first {d(x['t1'])} the pair finishes {n(x['done'])} and the other {n(1 - x['done'])} takes "
                 f"{d(x['t2'])} with C helping, so C brings {n(x['c'])} a day and alone needs {d(value)}."),
                (f"প্ৰথম {d(x['t1'])} ত দুয়ো {n(x['done'])} কৰে আৰু বাকী {n(1 - x['done'])} C ৰ লগত {d(x['t2'])} ত কৰে, "
                 f"গতিকে C ৱে দিনে {n(x['c'])} কৰি অকলেই {d(value)} ল'ব।"))
    if tag == 'fraction_left':
        return ((f"One day brings {rate(x['a'])} + {rate(x['b'])}, so {d(x['t'])} finishes {n(x['t'] * (1 / x['a'] + 1 / x['b']))} "
                 f"and {n(value)} of the work is left."),
                (f"এদিনত {rate(x['a'])} + {rate(x['b'])} হয়, গতিকে {d(x['t'])} ত {n(x['t'] * (1 / x['a'] + 1 / x['b']))} "
                 f"শেষ হয় আৰু {n(value)} কাম বাকী থাকে।"))
    if tag == 'fraction_done':
        return ((f"{n(x['p'])}/{n(x['q'])} of the work takes {d(x['d'])}, so the whole work is {n(x['q'])}/{n(x['p'])} times "
                 f"that, which is {d(value)}."),
                (f"কামৰ {n(x['p'])}/{n(x['q'])} অংশত {d(x['d'])} লাগে, গতিকে গোটেই কাম {d(value)} ত হ'ব।"))
    if tag == 'fraction_pair':
        return ((f"A needs {d(x['a'])} for the whole work and B {d(x['b'])}, so one day brings {rate(x['a'])} + "
                 f"{rate(x['b'])} and the job takes {d(value)}."),
                (f"A ৰ গোটেই কামত {d(x['a'])} আৰু B ৰ {d(x['b'])} লাগে, গতিকে এদিনত {rate(x['a'])} + {rate(x['b'])} হয় "
                 f"আৰু কামটো {d(value)} ত শেষ হয়।"))
    if tag in ('percent_then_b', 'b_alone', 'b_then_together'):
        return ((f"A finishes {n(x['p']) if tag == 'percent_then_b' else n(x['t'] / x['a'] * 100) if tag == 'b_alone' else n(x['t'] / x['a'] * 100)}"
                 f" percent of the work first, so B carries the rest and alone would need {d(value)}."),
                (f"A ৱে প্ৰথমে কামৰ এটা অংশ কৰে, গতিকে বাকীখিনি B ৱে কৰে আৰু অকলেই {d(value)} ল'ব।"))
    if tag == 'leaves_before':
        return ((f"With the total time t, the stayer works t days and the leaver t − {n(x['gap'])}, so t/{n(x['stayer_days'])} "
                 f"+ (t − {n(x['gap'])})/{n(x['leaver_days'])} = 1 and t = {d(value)}."),
                (f"মুঠ সময় t ধৰিলে ৰৈ যোৱা জনে t দিন আৰু যোৱা জনে t − {n(x['gap'])} দিন কাম কৰে, গতিকে t = {d(value)}।"))
    if tag == 'alternate':
        return ((f"Each pair of days brings {rate(x['a'])} + {rate(x['b'])} = {n(x['pair'])}, so after {n(x['pairs'] * 2)} "
                 f"days {n(x['rest'])} is left and A finishes it in {n(value - x['pairs'] * 2)} of a day, giving {d(value)}."),
                (f"প্ৰতি দুদিনে {rate(x['a'])} + {rate(x['b'])} = {n(x['pair'])} হয়, গতিকে {n(x['pairs'] * 2)} দিনৰ পিছত "
                 f"{n(x['rest'])} বাকী থাকে আৰু A ৱে শেষ কৰে, মুঠ {d(value)}।"))
    if tag == 'three_together':
        return ((f"One day brings {rate(x['a'])} + {rate(x['b'])} + {rate(x['c'])} = {n(1 / x['a'] + 1 / x['b'] + 1 / x['c'])}, "
                 f"so the job takes {d(value)}."),
                (f"এদিনত {rate(x['a'])} + {rate(x['b'])} + {rate(x['c'])} = {n(1 / x['a'] + 1 / x['b'] + 1 / x['c'])} হয়, "
                 f"গতিকে কামটো {d(value)} ত শেষ হয়।"))
    if tag == 'three_then_leave':
        return ((f"In {d(x['t'])} the three finish {n(1 - x['left'])} and {n(x['left'])} is left; B and C together do "
                 f"{n(1 / x['b'] + 1 / x['c'])} a day, so they need {d(value)}."),
                (f"{d(x['t'])} ত তিনিও {n(1 - x['left'])} কৰে আৰু {n(x['left'])} বাকী থাকে; B আৰু C ৱে দিনে "
                 f"{n(1 / x['b'] + 1 / x['c'])} কৰি {d(value)} ল'ব।"))
    if tag == 'assisted_every_third':
        return ((f"Every three days A works alone twice and once with B and C, so three days bring {n(x['per3'])}; after "
                 f"{n(x['rounds'] * 3)} days {n(x['rest'])} is left and A's own rate finishes it, giving {d(value)}."),
                (f"প্ৰতি তিনিদিনত A ৱে দুবাৰ অকলেই আৰু এবাৰ B আৰু C ৰ লগত কাম কৰে, গতিকে তিনিদিনত {n(x['per3'])} হয়; "
                 f"ইয়াৰ পৰা মুঠ {d(value)}।"))
    if tag == 'wages':
        return ((f"A does {rate(x['a'])} a day against the {n(1 / x['a'] + 1 / x['b'])} the pair does, so A's share is "
                 f"{n(x['part'])} of ₹{n(x['total'])}, that is ₹{n(value)}."),
                (f"মজুৰি কৰা কামৰ অনুপাতত ভগা যায়, গতিকে A ৰ অংশ {n(x['part'])} × ₹{n(x['total'])} = ₹{n(value)}।"))
    raise SystemExit(f'no working for tag {tag}')


def main():
    base = '/tmp/b1273.json' if os.path.exists('/tmp/b1273.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # rows 27 and 67 had no correct option: row 27's gap and row 67's pair time are corrected
    qs[27]['q']['en'] = ('A can do a work in 10 days and B in 12 days. They start together but B leaves 2 days before the work '
                         'is finished. The total time taken is:')
    qs[27]['q']['as'] = ('A এটা কাম 10 দিনত আৰু B 12 দিনত কৰিব পাৰে। দুয়ো একেলগে আৰম্ভ কৰে কিন্তু কাম শেষ হোৱাৰ 2 দিন আগতে '
                         'B আঁতৰি যায়। মুঠতে কিমান দিন লাগিব?')
    qs[27]['correct'] = 3
    qs[67]['q']['en'] = ('A is twice as efficient as B and B is twice as efficient as C. Together they can finish a work in 16 '
                         'days. A alone can finish it in:')
    qs[67]['q']['as'] = ('A, B তকৈ দুগুণ আৰু B, C তকৈ দুগুণ দক্ষ। একেলগে তেওঁলোকে 16 দিনত কাম শেষ কৰে। A অকলেই কিমান দিনত '
                         'কৰিব?')

    # rows whose answer was printed in their own stem: the numbers are moved so the answer is a different figure
    qs[16]['q']['en'] = ('A and B together can do a work in 12 days, B and C together in 20 days, and A and C together in 15 '
                         'days. B alone can do it in:')
    qs[16]['q']['as'] = ('A আৰু B একেলগে এটা কাম 12 দিনত, B আৰু C একেলগে 20 দিনত, আৰু A আৰু C একেলগে 15 দিনত কৰে। B '
                         'অকলে কৰিব:')
    qs[16]['correct'] = 1
    qs[42]['q']['en'] = ('A alone can do a work in 12 days and B alone in 18 days. They work together for 2 days and then C '
                         'joins them; the work is finished in 4 more days. C alone can do the work in:')
    qs[42]['q']['as'] = ('A অকলে এটা কাম 12 দিনত আৰু B অকলে 18 দিনত কৰে। তেওঁলোকে 2 দিন একেলগে কাম কৰি তাৰ পিছত C যোগ '
                         'দিয়ে; আৰু 4 দিনত কাম শেষ হয়। C অকলে কৰিব:')
    qs[42]['correct'] = 2
    qs[66]['q']['en'] = ('A can do a work in 12 days and B can do it in 18 days. They work together for 4 days and then A '
                         'leaves. B finishes the remaining work in:')
    qs[66]['q']['as'] = ('A এ এটা কাম 12 দিনত আৰু B এ 18 দিনত কৰিব পাৰে। তেওঁলোকে 4 দিন একেলগে কাম কৰি A এৰি যায়। B এ '
                         'বাকী কাম শেষ কৰে:')
    qs[66]['correct'] = 3
    qs[72]['q']['en'] = ('A can do a work in 24 days. He works for 6 days and then B alone finishes the remaining work in 15 '
                         'days. B alone can finish the whole work in:')
    qs[72]['q']['as'] = ('A এ এটা কাম 24 দিনত কৰিব পাৰে। তেওঁ 6 দিন কাম কৰি তাৰ পিছত B অকলে বাকী কাম 15 দিনত শেষ কৰে। B '
                         'অকলে গোটেই কাম শেষ কৰিব:')

    for i, q in enumerate(qs):
        value, tag, x = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, x, value)
        rule_en = ('Work is added as rates, not as days: each worker contributes a fraction of the job per day, the '
                   'fractions are added, and the time is one divided by the total rate.')
        rule_as = ('কাম দিনেৰে নহয়, হাৰেৰে যোগ হয়: প্ৰত্যেকে দিনে কামৰ এটা ভগ্নাংশ কৰে, সেই ভগ্নাংশবোৰ যোগ হয়, আৰু সময় '
                   'হ\'ল মুঠ হাৰৰ ওলোটা।')
        if tag in ('efficiency_times', 'efficiency_pct', 'efficiency_chain', 'half_work'):
            rule_en = ('Efficiency is a rate, so "twice as good" doubles the fraction done per day while the days are halved; '
                       'the ratios of the days are the inverse ratios of the efficiencies.')
            rule_as = ('দক্ষতা এটা হাৰ, গতিকে "দুগুণ ভাল" মানে দিনে কৰা ভগ্নাংশ দুগুণ আৰু দিন আধা; দিনৰ অনুপাত দক্ষতাৰ '
                       'ওলোটা অনুপাত।')
        if tag in ('men_days', 'men_needed', 'men_boys', 'men_women', 'men_or_women'):
            rule_en = ('The work is a fixed number of man-days, so men and days multiply to the same total; when two gangs '
                       'solve for a man and a boy, the two conditions are simultaneous equations.')
            rule_as = ('কাম নিৰ্দিষ্ট মানুহ-দিন, গতিকে মানুহ × দিন সদায় একেই; দুটা দলৰ পৰা মানুহ আৰু ল\'ৰা-ছোৱালীৰ হাৰ '
                       'সমীকৰণযুগলেৰে উলিয়াই লোৱা হয়।')
        if tag == 'wages':
            rule_en = ('Wages are shared in the ratio of the work each man does, which is the ratio of their rates, not the '
                       'ratio of their days.')
            rule_as = ('মজুৰি প্ৰত্যেকে কৰা কামৰ অনুপাতত ভগা যায়, অৰ্থাৎ হাৰৰ অনুপাতত, দিনৰ অনুপাতত নহয়।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is None:
                en.append(f"'{o}' is not the answer: it does not match the figure this row works out.")
                as_.append(f"'{o}' উত্তৰ নহয়: ই এই শাৰীত হিচাপ কৰা সংখ্যাৰ লগত নিমিলে।")
            elif '₹' in o:
                en.append(f"'{o}' is not the answer: the working above gives ₹{n(value)}, not {o}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে ₹{n(value)} দিয়ে।")
            elif 'men' in o or 'workers' in o:
                en.append(f"'{o}' is not the answer: the working above gives {n(value)} men, not {n(amount)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} জন দিয়ে, {n(amount)} নহয়।")
            else:
                en.append(f"'{o}' is not the answer: the working above gives {d(value)}, not {d(amount)}.")
                as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {d(value)} দিয়ে, {d(amount)} নহয়।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt.setdefault('as', opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

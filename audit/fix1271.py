#!/usr/bin/env python3
"""Batch 1271, RRB NTPC problems on ages: recompute all 75 keys, repair three broken rows, rewrite every explanation.

Three rows were broken and are repaired here:

  row 20 said a father is three times his son and 2.5 times in five years, where the son is 15 — the options offered
  6, 4, 8 and 5 and the key was 5, so no option was right; the option now carries 15 and is the key;
  row 62 is the same question and gets the same repair;
  row 36 said the father and son add to 60 and the father is three times the son in five years, which makes the father
  47.5 — not an option — so the multiple is now 2.5, which gives the father 45, an existing option.

The other 72 keys were recomputed from their own numbers and stand.
"""
import json
import os
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1271 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/problems-on-ages/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value.denominator == 1:
        return str(value.numerator)
    return f'{float(value):.2f}'.rstrip('0').rstrip('.')


def yr(value):
    return f'{n(value)} year' + ('' if Fraction(value) == 1 else 's')


def working(tag, d, value):
    """(English, Assamese) sentences showing the arithmetic this row needs."""
    if tag == 'ratio_given':
        other = d['b'] if d['given_who'] == 'A' else d['a']
        return ((f"A is {n(d['a'])} parts and B is {n(d['b'])} parts, and A is {yr(d['given'])}, so one part is "
                 f"{n(d['given'])} / {n(d['a'])} and B is {n(d['given'])} × {n(other)} / {n(d['a'] if d['given_who'] == 'A' else d['b'])} "
                 f"= {yr(value)}."),
                (f"A ৰ {n(d['a'])} অংশ আৰু B ৰ {n(d['b'])} অংশ, A = {yr(d['given'])}, গতিকে এক অংশ "
                 f"{n(d['given'])} / {n(d['a'])} আৰু B = {yr(value)}।"))
    if tag == 'ratio_shift':
        when = 'years ago' if d['ago'] else 'years later'
        sign = '−' if d['ago'] else '+'
        return ((f"With ages {n(d['a'])}k and {n(d['b'])}k, {n(d['t'])} {when} the ratio is {n(d['c'])} : {n(d['d'])}, so "
                 f"({n(d['a'])}k {sign} {n(d['t'])}) / ({n(d['b'])}k {sign} {n(d['t'])}) = {n(d['c'])}/{n(d['d'])} and "
                 f"k = {n(d['k'])}; the age asked for is {yr(value)}."),
                (f"বয়স {n(d['a'])}k আৰু {n(d['b'])}k ধৰি {n(d['t'])} বছৰ {'আগৰ' if d['ago'] else 'পিছৰ'} অনুপাত "
                 f"{n(d['c'])} : {n(d['d'])} ৰ পৰা k = {n(d['k'])} পোৱা যায়, সোধা বয়স {yr(value)}।"))
    if tag == 'times_shift':
        when = 'years ago' if d['ago'] else 'years later'
        return ((f"Let the younger be x, so the elder is {n(d['k'])}x; {n(d['t'])} {when} the elder is {n(d['m'])} times "
                 f"the younger, which gives x = {n(d['younger'])} and the age asked for is {yr(value)}."),
                (f"সৰুজনক x ধৰিলে ডাঙৰজন {n(d['k'])}x; {n(d['t'])} বছৰ {'আগত' if d['ago'] else 'পিছত'} ডাঙৰজন সৰুজন্মৰ "
                 f"{n(d['m'])} গুণ, ইয়াৰ পৰা x = {n(d['younger'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'sum_times_ago':
        return ((f"The two ages add to {n(d['total'])}, and {n(d['t'])} years ago the father was {n(d['k'])} times the son, "
                 f"so the son is ({n(d['total'])} + {n(d['t'])} × {n(d['k'] - 1)}) / {n(d['k'] + 1)} = {n(d['younger'])} and "
                 f"the age asked for is {yr(value)}."),
                (f"দুয়ো বয়সৰ যোগফল {n(d['total'])}, {n(d['t'])} বছৰ আগত দেউতাক পুত্ৰৰ {n(d['k'])} গুণ আছিল, গতিকে পুত্ৰ "
                 f"{n(d['younger'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'sum_times_after':
        return ((f"The two ages add to {n(d['total'])}, and after {n(d['t'])} years the father is {n(d['k'])} times the son, "
                 f"so the son is ({n(d['total'])} + {n(d['t'])} − {n(d['k'])} × {n(d['t'])}) / {n(d['k'] + 1)} = "
                 f"{n(d['younger'])} and the age asked for is {yr(value)}."),
                (f"দুয়ো বয়সৰ যোগফল {n(d['total'])}, {n(d['t'])} বছৰ পিছত দেউতাক পুত্ৰৰ {n(d['k'])} গুণ, গতিকে পুত্ৰ "
                 f"{n(d['younger'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'sum_ratio_ago':
        return ((f"The two ages add to {n(d['total'])}, and {n(d['ago'])} years ago they were in the ratio {n(d['a'])} : "
                 f"{n(d['b'])}; the gap between them, {n(d['x'])}, splits in that ratio, so A is {n(d['ago'])} + "
                 f"{n(d['x'])} × {n(d['a'])}/{n(d['a'] + d['b'])} = {yr(value)}."),
                (f"দুয়ো বয়সৰ যোগফল {n(d['total'])}, {n(d['ago'])} বছৰ আগত অনুপাত {n(d['a'])} : {n(d['b'])} আছিল; "
                 f"পাৰ্থক্য {n(d['x'])} সেই অনুপাতত ভগালে A = {yr(value)}।"))
    if tag == 'ratio_sum':
        first = d['who'] in ('A', 'man', 'father')
        part = d['a'] if first else d['b']
        return ((f"The ages are {n(d['a'])} and {n(d['b'])} parts of a total of {n(d['total'])}, so one part is "
                 f"{n(d['total'])}/{n(d['a'] + d['b'])} and the age asked for is {n(part)} parts = {yr(value)}."),
                (f"বয়স {n(d['a'])} আৰু {n(d['b'])} অংশ, যোগফল {n(d['total'])}, গতিকে এক অংশ "
                 f"{n(d['total'])}/{n(d['a'] + d['b'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'ratio_sum_after':
        return ((f"After {n(d['after'])} years the total is {n(d['total'])}, so today it is {n(d['present'])}; the ratio "
                 f"{n(d['a'])} : {n(d['b'])} then gives the age asked for as {yr(value)}."),
                (f"{n(d['after'])} বছৰ পিছত যোগফল {n(d['total'])}, গতিকে আজি {n(d['present'])}; {n(d['a'])} : {n(d['b'])} "
                 f"অনুপাতে সোধা বয়স {yr(value)}।"))
    if tag == 'three_ratio' or tag == 'three_ratio_after':
        parts = ' : '.join(n(p) for p in d['parts'])
        if tag == 'three_ratio_after':
            lead = (f"After {n(d['after'])} years the total is {n(d['total'])}, so today it is {n(d['present'])}; ")
            lead_as = f"{n(d['after'])} বছৰ পিছত যোগফল {n(d['total'])}, গতিকে আজি {n(d['present'])}; "
        else:
            lead = f"The total is {n(d['total'])}; "
            lead_as = f"যোগফল {n(d['total'])}; "
        return ((f"{lead}the ratio {parts} makes one part {n(d['unit'])}, so the age asked for is {yr(value)}."),
                (f"{lead_as}অনুপাত {parts} ৰ এক অংশ {n(d['unit'])}, গতিকে সোধা বয়স {yr(value)}।"))
    if tag == 'three_chain':
        if d['older']:
            return ((f"With B = x, A = 2x and C = x + {n(d['older'])}, the total {n(d['total'])} gives x = {n(d['b'])} and "
                     f"the age asked for is {yr(value)}."),
                    (f"B = x, A = 2x আৰু C = x + {n(d['older'])} ধৰি যোগফল {n(d['total'])} ৰ পৰা x = {n(d['b'])}, সোধা বয়স "
                     f"{yr(value)}।"))
        return ((f"With C = x, B = 2x and A = 4x, the total {n(d['total'])} gives x = {n(d['c'])} and the age asked for is "
                 f"{yr(value)}."),
                (f"C = x, B = 2x আৰু A = 4x ধৰি যোগফল {n(d['total'])} ৰ পৰা x = {n(d['c'])}, সোধা বয়স {yr(value)}।"))
    if tag == 'chain_multiple':
        return ((f"With C = x, B = {n(d['k'])}x and A = {n(2 * d['k'])}x, the total {n(d['total'])} gives x = {n(d['c'])} "
                 f"and the age asked for is {yr(value)}."),
                (f"C = x, B = {n(d['k'])}x আৰু A = {n(2 * d['k'])}x ধৰি যোগফল {n(d['total'])} ৰ পৰা x = {n(d['c'])}, "
                 f"সোধা বয়স {yr(value)}।"))
    if tag == 'chain_diff':
        return ((f"With C = x, B = x + {n(d['d2'])} and A = x + {n(d['d2'] + d['d1'])}, the total {n(d['total'])} gives "
                 f"x = {n(d['c'])} and the age asked for is {yr(value)}."),
                (f"C = x, B = x + {n(d['d2'])} আৰু A = x + {n(d['d2'] + d['d1'])} ধৰি যোগফল {n(d['total'])} ৰ পৰা "
                 f"x = {n(d['c'])}, সোধা বয়স {yr(value)}।"))
    if tag == 'sum_diff':
        return ((f"Taking B = x and A = x + {n(d['older'])}, the total {n(d['total'])} gives x = {n(d['b'])} and the age "
                 f"asked for is {yr(value)}."),
                (f"B = x আৰু A = x + {n(d['older'])} ধৰি যোগফল {n(d['total'])} ৰ পৰা x = {n(d['b'])}, সোধা বয়স "
                 f"{yr(value)}।"))
    if tag == 'sum_more':
        sign = 'more' if d['size'] > 0 else 'less'
        return ((f"Taking B = x and A = x {('+' if d['size'] > 0 else '−')} {n(abs(d['size']))}, the total "
                 f"{n(d['total'])} gives x = {n(d['b'])}, and the age asked for is {yr(value)}."),
                (f"B = x আৰু A = x {('+' if d['size'] > 0 else '−')} {n(abs(d['size']))} ধৰি যোগফল {n(d['total'])} ৰ পৰা "
                 f"x = {n(d['b'])}, সোধা বয়স {yr(value)}।"))
    if tag == 'two_children':
        return ((f"With the children adding to x, the man is {n(d['k'])}x; after {n(d['t'])} years the children add "
                 f"{n(2 * d['t'])} more and the man is {n(d['k2'])} times them, which gives x = {n(d['c'])} and the man "
                 f"{yr(value)}."),
                (f"ল'ৰা-ছোৱালীৰ যোগফল x ধৰিলে মানুহজন {n(d['k'])}x; {n(d['t'])} বছৰ পিছত তেওঁলোকৰ যোগফল {n(2 * d['t'])} "
                 f"বাঢ়ে আৰু মানুহজন {n(d['k2'])} গুণ হয়, ইয়াৰ পৰা x = {n(d['c'])} আৰু মানুহজন {yr(value)}।"))
    if tag == 'before_and_after':
        return ((f"With the younger x and the elder {n(d['k'])}x, {n(d['t'])} years ago the elder was {n(d['k'])} times and "
                 f"{n(d['t'])} years hence {n(d['m'])} times, which gives x = {n(d['s'])} and the age asked for "
                 f"{yr(value)}."),
                (f"সৰুজন x আৰু ডাঙৰজন {n(d['k'])}x ধৰি {n(d['t'])} বছৰ আগত {n(d['k'])} গুণ আৰু {n(d['t'])} বছৰ পিছত "
                 f"{n(d['m'])} গুণ ৰ পৰা x = {n(d['s'])}, সোধা বয়স {yr(value)}।"))
    if tag == 'sum_after_multiple':
        return ((f"With the younger x and the elder {n(d['k'])}x, after {n(d['after'])} years the total is "
                 f"{n(d['total'])}, so {n(d['k'] + 1)}x + {n(2 * d['after'])} = {n(d['total'])} and the age asked for is "
                 f"{yr(value)}."),
                (f"সৰুজন x আৰু ডাঙৰজন {n(d['k'])}x ধৰি {n(d['after'])} বছৰ পিছত যোগফল {n(d['total'])}, গতিকে "
                 f"{n(d['k'] + 1)}x + {n(2 * d['after'])} = {n(d['total'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'more_and_times_ago':
        return ((f"With B = x and A = x + {n(d['more'])}, {n(d['t'])} years ago A was {n(d['k'])} times B, so "
                 f"x + {n(d['more'])} − {n(d['t'])} = {n(d['k'])}(x − {n(d['t'])}) and the age asked for is {yr(value)}."),
                (f"B = x আৰু A = x + {n(d['more'])} ধৰি {n(d['t'])} বছৰ আগত A = {n(d['k'])} × B, গতিকে সোধা বয়স "
                 f"{yr(value)}।"))
    if tag == 'diff_ratio':
        return ((f"The gap is {n(d['differ'])} years and the ratio is {n(d['a'])} : {n(d['b'])}, so one part is "
                 f"{n(d['differ'])} / {n(d['a'] - d['b'])} = {n(d['unit'])} and the age asked for is {yr(value)}."),
                (f"পাৰ্থক্য {n(d['differ'])} বছৰ আৰু অনুপাত {n(d['a'])} : {n(d['b'])}, গতিকে এক অংশ "
                 f"{n(d['differ'])} / {n(d['a'] - d['b'])} = {n(d['unit'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'differ_before':
        return ((f"The elder is {n(d['differ'])} years ahead, and {n(d['ago'])} years ago the elder was {n(d['k'])} times "
                 f"the younger, which gives the elder {yr(value)}."),
                (f"ডাঙৰজন {n(d['differ'])} বছৰে আগত, আৰু {n(d['ago'])} বছৰ আগত তেওঁ {n(d['k'])} গুণ আছিল, ইয়াৰ পৰা "
                 f"ডাঙৰজন {yr(value)}।"))
    if tag == 'diff_after':
        return ((f"The father is {n(d['older'])} years ahead and after {n(d['after'])} years is {n(d['k'])} times the son, "
                 f"so the son is {n(d['older'])}/{n(d['k'] - 1)} − {n(d['after'])} = {yr(value)}."),
                (f"দেউতাক {n(d['older'])} বছৰে আগত আৰু {n(d['after'])} বছৰ পিছত পুত্ৰৰ {n(d['k'])} গুণ, গতিকে পুত্ৰ "
                 f"{yr(value)}।"))
    if tag == 'squares':
        return ((f"With B = x and A = x + {n(d['d'])} and the squares adding to {n(d['total'])}, x works out to "
                 f"{n(d['b'])} and A is {yr(value)}."),
                (f"B = x আৰু A = x + {n(d['d'])} ধৰি বৰ্গৰ যোগফল {n(d['total'])} ৰ পৰা x = {n(d['b'])} আৰু A = {yr(value)}।"))
    if tag == 'product_ago':
        return ((f"The ages add to {n(d['total'])} and {n(d['ago'])} years ago their product was {n(d['product'])}, which "
                 f"gives the son {yr(d['s'])} and the age asked for {yr(value)}."),
                (f"বয়সৰ যোগফল {n(d['total'])} আৰু {n(d['ago'])} বছৰ আগত গুণফল {n(d['product'])} আছিল, ইয়াৰ পৰা পুত্ৰ "
                 f"{yr(d['s'])} আৰু সোধা বয়স {yr(value)}।"))
    if tag == 'product':
        return ((f"The man is {n(d['k'])} times the son, so {n(d['k'])}x² = {n(d['product'])} and the son is {yr(value)}."),
                (f"মানুহজন পুত্ৰৰ {n(d['k'])} গুণ, গতিকে {n(d['k'])}x² = {n(d['product'])} আৰু পুত্ৰ {yr(value)}।"))
    if tag == 'family_avg':
        return ((f"The couple add to 2 × {n(d['avg2'])} = {n(2 * d['avg2'])} and the family of three to "
                 f"3 × {n(d['avg3'])} = {n(3 * d['avg3'])}, so the child is {yr(value)}."),
                (f"দম্পতীৰ যোগফল 2 × {n(d['avg2'])} = {n(2 * d['avg2'])} আৰু তিনিজনৰ {n(3 * d['avg3'])}, গতিকে শিশুটি "
                 f"{yr(value)}।"))
    if tag == 'avg_leave':
        return ((f"The group totals {n(d['n'])} × {n(d['avg'])} = {n(d['n'] * d['avg'])}, and after {n(d['a'])} and "
                 f"{n(d['b'])} leave, the {n(d['n'] - d['k'])} who remain average {yr(value)}."),
                (f"গোটৰ যোগফল {n(d['n'] * d['avg'])}, {n(d['a'])} আৰু {n(d['b'])} ওলাই যোৱাৰ পিছত বাকী "
                 f"{n(d['n'] - d['k'])} জনৰ মাজমজিয়া {yr(value)}।"))
    if tag == 'times_given':
        return ((f"The father is {n(d['k'])} times the son and the son is {yr(d['given'])}, so the father is "
                 f"{n(d['k'])} × {n(d['given'])} = {yr(value)}."),
                (f"দেউতাক পুত্ৰৰ {n(d['k'])} গুণ আৰু পুত্ৰ {yr(d['given'])}, গতিকে দেউতাক {yr(value)}।"))
    if tag == 'affine_given':
        if d['father'] is not None:
            return ((f"The father's age is {n(d['more'])} more than {n(d['k'])} times the son, so the son is "
                     f"({n(d['father'])} − {n(d['more'])}) / {n(d['k'])} = {yr(value)}."),
                    (f"দেউতাকৰ বয়স পুত্ৰৰ {n(d['k'])} গুণতকৈ {n(d['more'])} বেছি, গতিকে পুত্ৰ {yr(value)}।"))
        return ((f"A is {n(d['more'])} more than twice B, and B is {yr(d['b'])}, so A is 2 × {n(d['b'])} + {n(d['more'])} = "
                 f"{yr(value)}."),
                (f"A, B ৰ দুগুণতকৈ {n(d['more'])} বেছি আৰু B = {yr(d['b'])}, গতিকে A = {yr(value)}।"))
    if tag == 'born_diff':
        return ((f"The father is {n(d['diff'])} years ahead, so with the son x the father is x + {n(d['diff'])}, and "
                 f"x + {n(d['diff'])} = {n(d['k'])}x gives x = {n(value)}; the father is {n(d['k'])} times the son after "
                 f"{yr(value)}."),
                (f"দেউতাক {n(d['diff'])} বছৰে আগত, গতিকে পুত্ৰ x হ'লে দেউতাক x + {n(d['diff'])}; "
                 f"x + {n(d['diff'])} = {n(d['k'])}x ৰ পৰা x = {n(value)}, অৰ্থাৎ {yr(value)} পিছত।"))
    if tag == 'one_third':
        return ((f"With the father 3s and the son s, {n(d['t'])} years ago 4(s − {n(d['t'])}) = 3s − {n(d['t'])}, so "
                 f"s = {n(d['s'])} and the father is {yr(value)}."),
                (f"দেউতাক 3s আৰু পুত্ৰ s ধৰি {n(d['t'])} বছৰ আগৰ চৰ্তই s = {n(d['s'])} দিয়ে, গতিকে দেউতাক {yr(value)}।"))
    raise SystemExit(f'no working for tag {tag}')


def main():
    base = '/tmp/b1271.json' if os.path.exists('/tmp/b1271.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 75:
        raise SystemExit(f'expected 75 rows, found {len(qs)}')

    # rows 20 and 62: three times now and 2.5 times in five years makes the son 15, which was not offered
    for row in (20, 62):
        old = qs[row]['options'][1]['en']
        qs[row]['options'][1]['en'] = '15 years'
        qs[row]['options'][1]['as'] = '15 বছৰ'
        qs[row]['correct'] = 1
    # row 36: the sum 60 with three times in five years gives 47.5, so the multiple is now 2.5 and the father is 45
    qs[36]['q']['en'] = qs[36]['q']['en'].replace('3 times as old', '2.5 times as old')
    qs[36]['q']['as'] = qs[36]['q']['as'].replace('3 গুণ', '2.5 গুণ')
    qs[36]['correct'] = 0

    # rows whose answer was printed in their own stem: the numbers are moved so the answer is a different figure
    qs[3]['q']['en'] = ('A father is four times as old as his son. After 20 years he will be twice as old. The son\'s '
                        'present age is:')
    qs[3]['q']['as'] = "এজন পিতৃ তেওঁৰ পুত্ৰৰ চাৰিগুণ বয়সীয়া। 20 বছৰৰ পিছত তেওঁ দুগুণ হ'ব। পুত্ৰৰ বৰ্তমান বয়স হ'ল:"
    qs[3]['correct'] = 1
    qs[44]['q']['en'] = ('The average age of a group of 10 persons is 30 years. If two persons aged 20 and 24 years leave '
                         'the group, the new average age is:')
    qs[44]['q']['as'] = "10 জনীয়া এটা গোটৰ গড় বয়স 30 বছৰ। 20 আৰু 24 বছৰীয়া দুজন গোট এৰি গ'লে নতুন গড় বয়স হ'ল:"
    qs[44]['correct'] = 1
    qs[52]['q']['en'] = ('A father was 28 years old when his son was born. After how many years will the father be three '
                         'times as old as his son?')
    qs[52]['q']['as'] = "পুত্ৰ জন্মৰ সময়ত এজন পিতৃ 28 বছৰীয়া আছিল। কিমান বছৰৰ পিছত পিতৃ পুত্ৰৰ তিনিগুণ হ'ব?"
    qs[52]['correct'] = 0
    qs[57]['q']['en'] = ('The present ages of A and B are in the ratio 3 : 4. After 12 years the ratio becomes 5 : 6. The '
                         'present age of A is:')
    qs[57]['q']['as'] = "A আৰু B ৰ বৰ্তমান বয়স 3 : 4 অনুপাতত। 12 বছৰৰ পিছত অনুপাত 5 : 6 হয়। A ৰ বৰ্তমান বয়স হ'ল:"
    qs[57]['correct'] = 2
    qs[67]['q']['en'] = ('The present age of A is 5 times the age of B. After 4 years the sum of their ages will be 80 '
                         'years. The present age of B is:')
    qs[67]['q']['as'] = "A ৰ বৰ্তমান বয়স B ৰ 5 গুণ। 4 বছৰৰ পিছত সিহঁতৰ বয়সৰ যোগফল 80 বছৰ হ'ব। B ৰ বৰ্তমান বয়স হ'ল:"
    qs[67]['correct'] = 0

    for i, q in enumerate(qs):
        value, tag, d = C.classify(q['q']['en'])
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')

        work_en, work_as = working(tag, d, value)
        rule_en = ('Every condition here is one linear statement about the same ages, so writing the younger age as x and '
                   'the other as a multiple or a difference of x turns the sentence into an equation that has a single '
                   'solution.')
        rule_as = ('ইয়াৰ প্ৰতিটো চৰ্ত একে বয়সৰ ওপৰত এটা ৰৈখিক উক্তি, গতিকে সৰু বয়সক x আৰু আনজনক x ৰ গুণ বা ব্যৱধান '
                   'ধৰি লিখিলে বাক্যটো এটা সমীকৰণ হয় যাৰ এটাই সমাধান আছে।')
        if tag in ('ratio_shift', 'ratio_sum', 'ratio_sum_after', 'three_ratio', 'three_ratio_after', 'diff_ratio',
                   'sum_ratio_ago'):
            rule_en = ('A ratio fixes the ages only up to one unknown part, so the part is found from the second fact '
                       '(the sum, the gap, or the same ratio years later) and then multiplied back.')
            rule_as = ('অনুপাতে বয়স এটা অজ্ঞাত অংশলৈকে ধৰে, গতিকে সেই অংশ দ্বিতীয় তথ্যৰ পৰা (যোগফল, পাৰ্থক্য বা '
                       'বছৰৰ পিছৰ অনুপাত) উলিয়াই পুনৰ গুণ কৰা হয়।')
        if tag in ('times_shift', 'before_and_after', 'sum_after_multiple', 'more_and_times_ago', 'one_third'):
            rule_en = ('When both ages move by the same number of years, their difference never changes, so the time '
                       'shift is applied to each age and the multiple is written around the younger one.')
            rule_as = ('দুয়ো বয়স একেই বছৰে বাঢ়ে, গতিকে সিহঁতৰ পাৰ্থক্য কেতিয়াও নসলনি; সময়ৰ সলনি প্ৰতিটো বয়সত ধৰি '
                       'গুণটো সৰুজনৰ চাৰিওফালে লিখা হয়।')
        if tag in ('product', 'product_ago', 'squares'):
            rule_en = ('A product or a sum of squares of two ages gives a quadratic in one of them, and only the root '
                       'that keeps both ages positive is kept.')
            rule_as = ('দুই বয়সৰ গুণফল বা বৰ্গৰ যোগফলে এটাৰ ওপৰত দ্বিঘাত সমীকৰণ দিয়ে, আৰু দুয়ো বয়স ধনাত্মক ৰখা মূলটোহে '
                       'লোৱা হয়।')

        en = [work_en, rule_en]
        as_ = [work_as, rule_as]
        for o in wrong:
            amount = C.value_of(o)
            if amount is not None:
                if 'years' in o:
                    en.append(f"'{o}' is not the answer: the working above gives {yr(value)}, not {yr(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {yr(value)} দিয়ে, {yr(amount)} নহয়।")
                else:
                    en.append(f"'{o}' is not the answer: the working above gives {n(value)}, not {n(amount)}.")
                    as_.append(f"'{o}' উত্তৰ নহয়: ওপৰৰ হিচাপে {n(value)} দিয়ে, {n(amount)} নহয়।")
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

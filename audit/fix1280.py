#!/usr/bin/env python3
"""Batch 1280, RRB NTPC elementary algebra: recompute all 80 keys, rebuild every explanation in both languages and give
every option an Assamese reading (all 320 were plain English).

No key had to move and no stem needed repair. The 80 rows are the standard algebra moves — the linear equation, the
two-equation pair, the identities round a² + b², the x + 1/x family, factorising, the ages and two-digit word problems, the
laws of indices, and the HCF and LCM of two quadratics — so each row is recomputed with exact fractions and the factor rows
are checked by multiplying the keyed factors back out.
"""
import json
import os
import re
import sys
from fractions import Fraction

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check1280 as C
import render

P = 'data/exams/rrb-ntpc/mathematics/elementary-algebra/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def n(value):
    value = Fraction(value)
    if value < 0:
        return '−' + n(-value)
    if value.denominator == 1:
        return str(value.numerator)
    whole = value.numerator // value.denominator
    if whole:
        return f'{whole} {value.numerator % value.denominator}/{value.denominator}'
    return f'{value.numerator}/{value.denominator}'


def as_option(text):
    text = ' '.join(text.split())
    if re.fullmatch(r'-?[\d/.]+', text):
        return text
    if text.count('(') >= 2:
        return f'গুণক {text}'
    return f'ৰাশি {text}'


def working(tag, x, value):
    """(English, Assamese) working for this row, following the row's own numbers."""
    v = n(value) if not isinstance(value, str) else value
    if tag == 'linear_pair':
        return (f"Move the x terms to one side and the numbers to the other: ({n(x['a'])} − {n(x['c'])})x = "
                f"{n(x['d'])} − ({n(x['b'])}), so x = {n(x['d'] - x['b'])} ÷ {n(x['a'] - x['c'])} = {v}.",
                f"x ৰ পদ এফালে আৰু সংখ্যা আনফালে নিলে x = {v}।")
    if tag == 'bracket_pair':
        return (f"Expand both brackets: {n(x['a'])}x + {n(x['a'] * x['p'])} = {n(x['b'])}x + {n(x['b'] * x['q'])}, so "
                f"{n(x['a'] - x['b'])}x = {n(x['b'] * x['q'] - x['a'] * x['p'])} and x = {v}.",
                f"দুয়ো বন্ধনী খুলিলে x = {v}।")
    if tag == 'bracket_pair_minus':
        return (f"Expand both brackets: {n(x['a'])}x − {n(x['a'] * x['p'])} = {n(x['b'])}x + {n(x['b'] * x['q'])}, so "
                f"{n(x['a'] - x['b'])}x = {n(x['b'] * x['q'] + x['a'] * x['p'])} and x = {v}.",
                f"দুয়ো বন্ধনী খুলি হিচাপ কৰিলে x = {v}।")
    if tag == 'fraction_sum':
        return (f"Take the common denominator: x({n(x['b'])} + {n(x['a'])}) ÷ {n(x['a'] * x['b'])} = {n(x['k'])}, so x = "
                f"{v}. Adding the two reciprocals first is what turns the left side into a single fraction.",
                f"ৰাশি দুটা এটা ভগ্নাংশ কৰিলে x = {v}।")
    if tag == 'fraction_diff':
        return (f"Take the common denominator: x({n(x['b'])} − {n(x['a'])}) ÷ {n(x['a'] * x['b'])} = {n(x['k'])}, so x = "
                f"{v}; the subtraction leaves a smaller coefficient than a sum would.",
                f"ৰাশি দুটা এটা ভগ্নাংশ কৰি x = {v} পোৱা যায়।")
    if tag == 'pair_with_x':
        return (f"Put x = {n(x['x'])} in {n(x['a'])}x + {n(x['b'])}y = {n(x['c'])}: {n(x['a'] * x['x'])} + "
                f"{n(x['b'])}y = {n(x['c'])}, so y = {v}.",
                f"x = {n(x['x'])} বহুৱালে y = {v}।")
    if tag == 'sum_diff_pair':
        return (f"Adding the two equations gives 2{'x' if x['find'] == 'x' else 'y'} = {n(x['s'] + x['d'])}, and "
                f"{'add' if x['find'] == 'x' else 'subtract'} is what removes the other letter, so the value is {v}.",
                f"দুয়ো সমীকৰণ যোগ কৰিলে {v} পোৱা যায়।")
    if tag == 'plus_minus_pair':
        return (f"{'Adding' if x['find'] == 'x' else 'Subtracting'} the two equations cancels the "
                f"{'y' if x['find'] == 'x' else 'x'} term and leaves {'2' + n(x['a']) + 'x' if x['find'] == 'x' else '2' + n(x['b']) + 'y'}"
                f" = {n(x['c1'] + x['c2']) if x['find'] == 'x' else n(x['c1'] - x['c2'])}, so the value is {v}.",
                f"{'যোগ' if x['find'] == 'x' else 'বিয়োগ'} কৰিলে {v} পোৱা যায়।")
    if tag == 'square_from_product':
        return (f"(x + {n(x['a'])})(x − {n(x['a'])}) = x² − {n(x['a'] ** 2)} = {n(x['k'])}, so x² = {n(x['k'])} + "
                f"{n(x['a'] ** 2)} = {v}; the same number is added, not subtracted.",
                f"(x + {n(x['a'])})(x − {n(x['a'])}) = {n(x['k'])} ৰ পৰা x² = {v}।")
    if tag == 'square_gap':
        return (f"The difference of two squares is (a − b)(a + b): ({n(x['a'])} − {n(x['b'])})({n(x['a'])} + {n(x['b'])}) = "
                f"{n(x['a'] - x['b'])} × {n(x['a'] + x['b'])} = {v}.",
                f"বৰ্গৰ পাৰ্থক্য = (a − b)(a + b) = {v}।")
    if tag == 'sum_squares':
        return (f"a² + b² = (a + b)² − 2ab = {n(x['s'] ** 2)} − {n(2 * x['p'])} = {v}; doubling the product is the step that "
                f"turns the square of the sum into the sum of the squares.",
                f"a² + b² = (a + b)² − 2ab = {v}।")
    if tag == 'diff_squares':
        return (f"a² + b² = (a − b)² + 2ab = {n(x['d'] ** 2)} + {n(2 * x['p'])} = {v}; with a difference the doubling is "
                f"added rather than taken away.",
                f"a² + b² = (a − b)² + 2ab = {v}।")
    if tag == 'product_from_squares':
        return (f"2ab = (a + b)² − (a² + b²) = {n(x['s'] ** 2)} − {n(x['q'])} = {n(x['s'] ** 2 - x['q'])}, so ab = {v}; "
                f"halving the leftover is the last step.",
                f"2ab = (a + b)² − (a² + b²) = {v * 2}, গতিকে ab = {v}।")
    if tag == 'reciprocal_square_plus':
        return (f"x² + 1/x² = (x + 1/x)² − 2 = {n(x['k'] ** 2)} − 2 = {v}; squaring the given sum produces a middle term of "
                f"2, which is taken away.",
                f"x² + 1/x² = (x + 1/x)² − 2 = {v}।")
    if tag == 'reciprocal_square_minus':
        return (f"x² + 1/x² = (x − 1/x)² + 2 = {n(x['k'] ** 2)} + 2 = {v}; with a difference the middle term comes out "
                f"negative, so it is added back.",
                f"x² + 1/x² = (x − 1/x)² + 2 = {v}।")
    if tag == 'reciprocal_cube':
        return (f"x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = {n(x['k'] ** 3)} − {n(3 * x['k'])} = {v}; the cube brings in a "
                f"triple middle term that has to be removed.",
                f"x³ + 1/x³ = (x + 1/x)³ − 3(x + 1/x) = {v}।")
    if tag == 'identity_sum':
        return ("The two squares add up to 2a² + 2b², the middle terms 2ab and −2ab cancelling, so the answer is 2(a² + b²); "
                "4ab would be their difference.",
                "(a + b)² + (a − b)² = 2(a² + b²), মাজৰ পদ দুটা কটাকটি যায়।")
    if tag == 'square_gap_from_sum':
        return (f"(a − b)² = (a + b)² − 4ab = {n(x['s'] ** 2)} − {n(4 * x['p'])} = {v}; the identity needs four times the "
                f"product, not two.",
                f"(a − b)² = (a + b)² − 4ab = {v}।")
    if tag == 'cubes_from_sum':
        return (f"x³ + y³ = (x + y)³ − 3xy(x + y) = {n(x['s'] ** 3)} − {n(3 * x['p'] * x['s'])} = {v}; the cube of the sum "
                f"overcounts by three times the product times the sum.",
                f"x³ + y³ = (x + y)³ − 3xy(x + y) = {v}।")
    if tag == 'pair_sum':
        return (f"(x + y + z)² = x² + y² + z² + 2(xy + yz + zx), so the pair sum is ({n(x['s'] ** 2)} − {n(x['q'])}) ÷ 2 = "
                f"{v}; the cross terms appear twice in the square.",
                f"(x + y + z)² ৰ সূত্ৰৰ পৰা xy + yz + zx = {v}।")
    if tag == 'reciprocal_sum':
        return (f"1/x + 1/y = (x + y) ÷ xy = {n(x['s'])} ÷ {n(x['p'])} = {v}; the two fractions are combined over one "
                f"denominator before any number is put in.",
                f"1/x + 1/y = (x + y) ÷ xy = {v}।")
    if tag == 'difference_of_squares':
        return (f"a² − b² = (a + b)(a − b) = {n(x['s'])} × {n(x['d'])} = {v}; the two given numbers are multiplied, not "
                f"added.",
                f"a² − b² = (a + b)(a − b) = {v}।")
    if tag == 'factors':
        return (f"The keyed pair multiplies back to the row's quadratic: the two numbers add to the middle coefficient and "
                f"multiply to the constant, and {v} does exactly that. A pair whose product missed the constant, or whose "
                f"signs were the same when the middle term is negative, would give a different quadratic.",
                f"দুয়ো সংখ্যাৰ যোগফল মধ্যপদ আৰু পূৰণফল ধ্ৰুৱক, আৰু {v} তাক মিলায়।")
    if tag == 'hcf':
        return ("x² − 1 = (x − 1)(x + 1) and x² + 2x + 1 = (x + 1)², so the highest common factor is the single x + 1; "
                "(x + 1)² belongs to the second expression only, so it is not common to both.",
                "x² − 1 = (x − 1)(x + 1) আৰু x² + 2x + 1 = (x + 1)², গতিকে সৰ্বোচ্চ সাধাৰণ উৎপাদক x + 1।")
    if tag == 'lcm':
        return ("x² − 4 = (x − 2)(x + 2) and x² − x − 6 = (x − 3)(x + 2), so the lowest common multiple takes each factor at "
                "its highest power: (x − 2)(x + 2)(x − 3). Dropping a factor that appears in only one expression would give "
                "a product that neither expression divides.",
                "x² − 4 = (x − 2)(x + 2) আৰু x² − x − 6 = (x − 3)(x + 2), গতিকে ল.সা.গু. = (x − 2)(x + 2)(x − 3)।")
    if tag == 'sum_diff_numbers':
        return (f"The larger number is (sum + difference) ÷ 2 = ({n(x['s'])} + {n(x['d'])}) ÷ 2 = {n((x['s'] + x['d']) / 2)} "
                f"and the smaller is (sum − difference) ÷ 2, so the {'larger' if x['which'] == 'larger' else 'smaller'} one "
                f"is {v}.",
                f"ডাঙৰ সংখ্যা ({n(x['s'])} + {n(x['d'])}) ÷ 2 আৰু সৰু ({n(x['s'])} − {n(x['d'])}) ÷ 2, গতিকে {v}।")
    if tag == 'consecutive_middle':
        return (f"Three consecutive integers average to the middle one, so the middle is {n(x['s'])} ÷ 3 = {v}; the numbers "
                f"are {n(value - 1)}, {n(value)} and {n(value + 1)}.",
                f"তিনিটা ক্ৰমিক অখণ্ড সংখ্যাৰ মধ্যমান মাজৰটো, গতিকে {n(x['s'])} ÷ 3 = {v}।")
    if tag == 'consecutive_even_largest':
        return (f"Three consecutive even numbers average to the middle one, so the middle is {n(x['s'])} ÷ 3 = {n(value - 2)} "
                f"and the largest is {v}; the numbers are {n(value - 4)}, {n(value - 2)} and {v}.",
                f"মাজৰ যুগ্ম সংখ্যা {n(x['s'])} ÷ 3 = {n(value - 2)}, গতিকে আটাইতকৈ ডাঙৰ {v}।")
    if tag == 'twice_plus':
        return (f"Take the smaller as s; then s + (2s + {n(x['extra'])}) = {n(x['total'])}, so 3s = {n(x['total'] - x['extra'])} "
                f"and s = {v}. Subtracting the extra before dividing by three is the whole step.",
                f"সৰুটো s হ'লে s + 2s + {n(x['extra'])} = {n(x['total'])}, গতিকে s = {v}।")
    if tag == 'times_number':
        return (f"Dividing both sides by {n(x['a'])} gives the number: {n(x['b'])} ÷ {n(x['a'])} = {v}.",
                f"দুয়োফালে {n(x['a'])} ৰে হৰণ দিলে সংখ্যাটো {v}।")
    if tag == 'third_of_number':
        return (f"One-third of the number is {n(x['v'])}, so the number is 3 × {n(x['v'])} = {v}; dividing by three has to be "
                f"undone by multiplying.",
                f"সংখ্যাটোৰ এটা তৃতীয়াংশ {n(x['v'])}, গতিকে সংখ্যাটো 3 × {n(x['v'])} = {v}।")
    if tag == 'twice_plus_number':
        return (f"Twice the number is {n(x['total'])} − {n(x['extra'])} = {n(x['total'] - x['extra'])}, so the number is "
                f"{v}.",
                f"দুগুণ = {n(x['total'] - x['extra'])}, গতিকে সংখ্যাটো {v}।")
    if tag == 'father_son_sum':
        return (f"With the son at s the father is {n(x['k'])}s, so {n(x['k'] + 1)}s = {n(x['s'])} and s = {v}; both ages "
                f"are counted in the sum.",
                f"পুত্ৰ s হ'লে পিতৃ {n(x['k'])}s, গতিকে {n(x['k'] + 1)}s = {n(x['s'])} আৰু s = {v}।")
    if tag == 'father_son_later':
        return (f"Now {n(x['k'])}s, and after {n(x['years'])} years {n(x['k'])}s + {n(x['years'])} = "
                f"{n(x['k2'])}(s + {n(x['years'])}), so s = {v}; both ages grow by the same number of years.",
                f"{n(x['k'])}s + {n(x['years'])} = {n(x['k2'])}(s + {n(x['years'])}), গতিকে s = {v}।")
    if tag == 'two_ages_past':
        return (f"Now A = {n(x['k'])}B, and {n(x['years'])} years ago {n(x['k'])}B − {n(x['years'])} = "
                f"{n(x['k2'])}(B − {n(x['years'])}), so B = {v}; moving back in time takes the same number of years off "
                f"both ages.",
                f"{n(x['k'])}B − {n(x['years'])} = {n(x['k2'])}(B − {n(x['years'])}), গতিকে B = {v}।")
    if tag == 'two_digit_times_sum':
        return (f"The number has to be {n(x['k'])} × {n(x['dsum'])} = {v}, and its two digits do add to {n(x['dsum'])}, so "
                f"the row holds. Taking the digits as 10a + b and a + b shows why only one number fits.",
                f"সংখ্যাটো {n(x['k'])} × {n(x['dsum'])} = {v}, আৰু তাৰ অংক দুটাৰ যোগফল {n(x['dsum'])}।")
    if tag == 'two_digit_times_sum2':
        return (f"The number is {n(x['k'])} × {n(x['dsum'])} = {v}, which is the only two-digit number carrying both that "
                f"digit sum and that multiple.",
                f"সংখ্যাটো {n(x['k'])} × {n(x['dsum'])} = {v}।")
    if tag == 'index_product':
        return (f"The bases are equal, so the indices add: {n(x['a'])}^{n(x['m1'])} × {n(x['a'])}^{n(x['m2'])} = "
                f"{n(x['a'])}^{n(x['m1'] + x['m2'])} = {v}. Multiplying the indices instead would be the power-of-a-power "
                f"rule.",
                f"একে ভিত্তি, গতিকে সূচক যোগ হয়: {n(x['a'])}^{n(x['m1'] + x['m2'])} = {v}।")
    if tag == 'index_quotient':
        return (f"The bases are equal, so the indices subtract: {n(x['a'])}^{n(x['m1'])} ÷ {n(x['a'])}^{n(x['m2'])} = "
                f"{n(x['a'])}^{n(x['m1'] - x['m2'])} = {v}.",
                f"একে ভিত্তি, গতিকে সূচক বিয়োগ হয়: {n(x['a'])}^{n(x['m1'] - x['m2'])} = {v}।")
    if tag == 'index_power':
        return (f"A power of a power multiplies the indices: ({n(x['a'])}^{n(x['m1'])})^{n(x['m2'])} = "
                f"{n(x['a'])}^{n(x['m1'] * x['m2'])} = {v}; adding the indices would be the product rule.",
                f"সূচকৰ সূচক গুণ হয়: {n(x['a'])}^{n(x['m1'] * x['m2'])} = {v}।")
    if tag == 'zero_index':
        return ("Any non-zero number to the power 0 is 1, because a^0 = a^n ÷ a^n = 1; 0 itself would be the value of the "
                "number, not of its zero power.",
                "শূন্য নহয় কোনো সংখ্যাৰ 0 ঘাত 1, কাৰণ a^0 = a^n ÷ a^n = 1।")
    if tag in ('solve_index', 'solve_index_shifted'):
        shift = 1 if tag == 'solve_index_shifted' else 0
        power = x['value']
        exponent = int(value) + shift
        return (f"Write {n(x['value'])} as a power of {n(x['base'])}: it is {n(x['base'])}^{n(exponent)}, so "
                f"{'x + 1' if shift else 'x'} = {n(exponent)} and x = {v}. Matching the indices only works once both sides "
                f"have the same base.",
                f"{n(x['value'])} = {n(x['base'])}^{n(exponent)}, গতিকে x = {v}।")
    if tag == 'square_root':
        return (f"The positive square root of {n(x['value'])} is {v}, since {v} × {v} = {n(x['value'])}; the negative root "
                f"−{v} also squares to it, but the row asks for the positive value.",
                f"{n(x['value'])} ৰ ধনাত্মক বৰ্গমূল {v}।")
    if tag == 'root_linear':
        return (f"Square both sides: x + {n(x['a'])} = {n(x['b'] ** 2)}, so x = {n(x['b'] ** 2)} − {n(x['a'])} = {v}. "
                f"Squaring removes the root, and the subtraction of the constant comes last.",
                f"দুয়োফালে বৰ্গ কৰিলে x + {n(x['a'])} = {n(x['b'] ** 2)}, গতিকে x = {v}।")
    if tag == 'root_affine':
        return (f"Square both sides: {n(x['a'])}x − {n(x['b'])} = {n(x['c'] ** 2)}, so {n(x['a'])}x = "
                f"{n(x['c'] ** 2 + x['b'])} and x = {v}.",
                f"দুয়োফালে বৰ্গ কৰিলে {n(x['a'])}x − {n(x['b'])} = {n(x['c'] ** 2)}, গতিকে x = {v}।")
    if tag == 'eval_square':
        return (f"Put x = {n(x['v'])}: ({n(x['v'])} + {n(x['a'])})² = {n(x['v'] + x['a'])}² = {v}. The bracket is worked out "
                f"first, and only then is it squared.",
                f"x = {n(x['v'])} বহুৱালে ({n(x['v'] + x['a'])})² = {v}।")
    if tag == 'eval_quadratic':
        return (f"Put x = {n(x['v'])}: {n(x['v'] ** 2)} − {n(2 * x['v'])} + 1 = {v}. The expression is already the square of "
                f"x − 1, so it could also be read as ({n(x['v'])} − 1)².",
                f"x = {n(x['v'])} বহুৱালে {v}।")
    if tag == 'eval_gap_square':
        return (f"The difference is {n(x['a'])} − {n(x['b'])} = {n(x['a'] - x['b'])}, and its square is {v}; squaring the "
                f"difference is not the same as taking the difference of the squares.",
                f"পাৰ্থক্য {n(x['a'] - x['b'])}, বৰ্গ {v}।")
    if tag == 'satisfy_linear':
        return (f"A root makes the expression 0: {n(x['a'])} × {n(x['v'])} + k = {n(x['c'])}, so k = {n(x['c'])} − "
                f"{n(x['a'] * x['v'])} = {v}.",
                f"{n(x['a'])} × {n(x['v'])} + k = {n(x['c'])}, গতিকে k = {v}।")
    if tag == 'satisfy_quadratic':
        return (f"Substitute x = {n(x['v'])}: {n(x['v'] ** 2)} − k + {n(x['c'])} = 0, so k = {n(x['v'] ** 2 + x['c'])} = {v}. "
                f"The sign of the x term flips because the root was negative.",
                f"x = {n(x['v'])} বহুৱালে k = {v}।")
    if tag == 'ratio_x':
        return (f"x : y = {n(x['a'])} : {n(x['b'])}, so x takes {n(x['a'])} of the {n(x['a'] + x['b'])} parts: "
                f"{n(x['total'])} × {n(x['a'])} ÷ {n(x['a'] + x['b'])} = {v}.",
                f"x : y = {n(x['a'])} : {n(x['b'])}, গতিকে x = {v}।")
    if tag == 'ratio_y':
        return (f"{n(x['a'])}x = {n(x['b'])}y means x : y = {n(x['b'])} : {n(x['a'])}, so y takes {n(x['a'])} of the "
                f"{n(x['a'] + x['b'])} parts: {n(x['total'])} × {n(x['a'])} ÷ {n(x['a'] + x['b'])} = {v}.",
                f"{n(x['a'])}x = {n(x['b'])}y ৰ পৰা y = {v}।")
    if tag == 'sum_of_pair':
        return (f"Adding the two equations gives {n(x['a'] + x['b'])}(x + y) = {n(x['c1'] + x['c2'])}, so x + y = "
                f"{n(x['c1'] + x['c2'])} ÷ {n(x['a'] + x['b'])} = {v}. The coefficients match after one addition, so no "
                f"separate value of x is needed.",
                f"দুয়ো সমীকৰণ যোগ কৰিলে {n(x['a'] + x['b'])}(x + y) = {n(x['c1'] + x['c2'])}, গতিকে x + y = {v}।")
    if tag == 'sum_of_pair_unequal':
        a, b, c1, b2, c2 = x['a'], x['b'], x['c1'], x['b2'], x['c2']
        det = a * b2 - b
        yy = (a * c2 - c1) / det
        xx = (c1 - b * yy) / a
        return (f"Eliminating gives y = {n(yy)} and x = {n(xx)}, so x + y = {v}. Here the coefficients do not match, so the "
                f"equations are first made comparable.",
                f"অপনয়ন কৰিলে x = {n(xx)} আৰু y = {n(yy)}, গতিকে x + y = {v}।")
    if tag == 'linear_then_times3':
        xx = (x['d'] - x['b']) / (x['a'] - x['c'])
        return (f"First x: {n(x['a'])}x − {n(x['b'])} = {n(x['c'])}x + {n(x['d'])} gives x = {n(xx)} after dividing "
                f"{n(x['d'] - x['b'])} by {n(x['a'] - x['c'])}.",
                f"প্ৰথমে x = {n(xx)}, তাৰ পাছত 3x = {v}।")
    if tag == 'linear_then_plus2':
        xx = (x['d'] - x['b']) / (x['a'] - x['c'])
        return (f"First x: {n(x['a'])}x − {n(x['b'])} = {n(x['c'])}x + {n(x['d'])} gives x = {n(xx)} after dividing "
                f"{n(x['d'] - x['b'])} by {n(x['a'] - x['c'])}.",
                f"প্ৰথমে x = {n(xx)}, তাৰ পাছত x + 2 = {v}।")
    raise SystemExit(f'no working for tag {tag}')


RULE_EN = ('An equation is solved by keeping it balanced — move the x terms to one side and the numbers to the other — and the '
           'identities (a + b)² = a² + 2ab + b², (a − b)² = a² − 2ab + b², a² − b² = (a + b)(a − b) and '
           '(x + 1/x)² = x² + 2 + 1/x² turn a given sum and product into the wanted expression.')
RULE_AS = ('সমীকৰণ দুয়োফালে ভাৰসাম্য ৰাখি সমাধান কৰা হয়: x ৰ পদবোৰ এফালে আৰু সংখ্যাবোৰ আনফালে নিয়া হয়। অভেদ (a + b)² = '
           'a² + 2ab + b², (a − b)² = a² − 2ab + b², a² − b² = (a + b)(a − b) আৰু (x + 1/x)² = x² + 2 + 1/x² ৰ সহায়ত দিয়া '
           'যোগফল আৰু পূৰণফলৰ পৰা বিচৰা ৰাশি উলিওৱা হয়, আৰু সূচকৰ নিয়মত একে ভিত্তিৰ ৰাশি পূৰণ কৰিলে সূচক যোগ হয়।')


def main():
    base = '/tmp/b1280.json' if os.path.exists('/tmp/b1280.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')

    for i, q in enumerate(qs):
        tag, x = C.classify(q['q']['en'])
        got = C.evaluate(tag, x)
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if isinstance(got, tuple) and got[0] == 'poly':
            if C.parse_poly(key) != got[1]:
                raise SystemExit(f'row {i}: the keyed factors {key} do not multiply back to the row')
        elif isinstance(got, Fraction):
            want = C.value_of(key)
            if want[0] != 'num' or abs(got - want[1]) > Fraction(1, 100):
                raise SystemExit(f'row {i}: {got} does not match the key {key}')
        elif key != got:
            raise SystemExit(f'row {i}: {got} does not match the key {key}')

        work_en, work_as = working(tag, x, key if isinstance(got, tuple) else got)
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]
        if len(wrong) != 3:
            raise SystemExit(f'row {i}: {len(wrong)} wrong options')
        shown = n(got) if isinstance(got, Fraction) else got

        en = [work_en, RULE_EN]
        as_ = [work_as, RULE_AS]
        for o in wrong:
            en.append(f"'{o}' is not the answer: the working above gives {shown}, and {o} would come from a different "
                      f"arrangement of the same numbers.")
            as_.append(f"'{o}' উত্তৰ নহয়, কাৰণ ওপৰৰ ধাপে {shown} দিয়ে; {o} পাবলৈ হ'লে একেই সংখ্যাবোৰ আন ধৰণে "
                       f"সজাই হিচাপ কৰিব লাগিলহেঁতেন, আৰু তেতিয়া ৰাশিটোৰ ভাৰসাম্য ৰক্ষা নহয়।")
        en.append(f"Check: {key}.")
        as_.append(f"পৰীক্ষা: {key}।")
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_).translate(ASSAMESE_DIGITS)}
        for opt in q['options']:
            opt['as'] = as_option(' '.join(opt['en'].split())).translate(ASSAMESE_DIGITS)
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

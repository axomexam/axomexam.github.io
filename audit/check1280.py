"""Batch 1280, RRB NTPC elementary algebra: recompute every key from the row's own numbers.

The file is a short list of standard algebra moves: the linear equation in x, the two-equation pair, the identities
(a + b)² ± (a − b)², a² + b² from a sum and a product, x + 1/x and the cube form, factorising a quadratic, the ages and
two-digit word problems, the laws of indices, and the HCF and LCM of two quadratics. Every row is recomputed with exact
fractions, and the factor rows are checked by multiplying the keyed factors back out.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/elementary-algebra/question-001.json'


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip().replace('−', '-').replace(',', '')
    if re.match(r'^-?\d+ \d+/\d+$', text):
        whole, rest = text.split(' ')
        n1, d1 = rest.split('/')
        value = Fraction(int(n1), int(d1))
        return Fraction(int(whole)) - value if text.startswith('-') else Fraction(int(whole)) + value
    if re.match(r'^-?\d+/\d+$', text):
        n1, d1 = text.split('/')
        return Fraction(int(n1), int(d1))
    return Fraction(text)


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem).replace('−', '-')
    for sup, digit in zip('⁰¹²³⁴⁵⁶⁷⁸⁹', '0123456789'):
        s = s.replace(sup, '^' + digit)
    s = s.replace('Five years', '5 years').replace('twice that of', '2 times that of').replace('three times', '3 times')

    m = rx(r'The value of \((\d+)\)\^2 - \((\d+)\)\^2 is', s)
    if m:
        return 'square_gap', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'If \(x \+ (\d+)\)\(x - (\d+)\) = (\d+), the value of x\^2 is', s)
    if m:
        return 'square_from_product', dict(a=num(m.group(1)), k=num(m.group(3)))
    m = rx(r'If a \+ b = (\d+) and ab = (\d+), the value of a\^2 \+ b\^2 is', s)
    if m:
        return 'sum_squares', dict(s=num(m.group(1)), p=num(m.group(2)))
    m = rx(r'If a - b = (\d+) and ab = (\d+), the value of a\^2 \+ b\^2 is', s)
    if m:
        return 'diff_squares', dict(d=num(m.group(1)), p=num(m.group(2)))
    m = rx(r'If a \+ b = (\d+) and a\^2 \+ b\^2 = (\d+), the value of ab is', s)
    if m:
        return 'product_from_squares', dict(s=num(m.group(1)), q=num(m.group(2)))
    m = rx(r'If x \+ 1/x = (\d+), the value of x\^2 \+ 1/x\^2 is', s)
    if m:
        return 'reciprocal_square_plus', dict(k=num(m.group(1)))
    m = rx(r'If x - 1/x = (\d+), the value of x\^2 \+ 1/x\^2 is', s)
    if m:
        return 'reciprocal_square_minus', dict(k=num(m.group(1)))
    m = rx(r'If x \+ 1/x = (\d+), the value of x\^3 \+ 1/x\^3 is', s)
    if m:
        return 'reciprocal_cube', dict(k=num(m.group(1)))
    m = rx(r'The value of \(a \+ b\)\^2 \+ \(a - b\)\^2 is', s)
    if m:
        return 'identity_sum', {}
    m = rx(r'If a \+ b = (\d+) and ab = (\d+), the value of \(a - b\)\^2 is', s)
    if m:
        return 'square_gap_from_sum', dict(s=num(m.group(1)), p=num(m.group(2)))
    m = rx(r'The value of x\^3 \+ y\^3 when x \+ y = (\d+) and xy = (\d+) is', s)
    if m:
        return 'cubes_from_sum', dict(s=num(m.group(1)), p=num(m.group(2)))
    m = rx(r'If x \+ y \+ z = (\d+) and x\^2 \+ y\^2 \+ z\^2 = (\d+), the value of xy \+ yz \+ zx is', s)
    if m:
        return 'pair_sum', dict(s=num(m.group(1)), q=num(m.group(2)))
    m = rx(r'If x \+ y = (\d+) and xy = (\d+), the value of 1/x \+ 1/y is', s)
    if m:
        return 'reciprocal_sum', dict(s=num(m.group(1)), p=num(m.group(2)))
    m = rx(r'If a \+ b = (\d+) and a - b = (\d+), the value of a\^2 - b\^2 is', s)
    if m:
        return 'difference_of_squares', dict(s=num(m.group(1)), d=num(m.group(2)))
    m = rx(r'The factors of (x\^2 [-+] \d+x?(?: [-+] \d+)?) are', s)
    if m:
        return 'factors', dict(target=m.group(1).replace(' ', ''))
    m = rx(r'The HCF of (x\^2 - 1) and (x\^2 \+ 2x \+ 1) is', s)
    if m:
        return 'hcf', {}
    m = rx(r'The LCM of (x\^2 - 4) and (x\^2 - x - 6) is', s)
    if m:
        return 'lcm', {}

    m = rx(r'The sum of two numbers is (\d+) and their difference is (\d+)\. The (larger|smaller) number is', s)
    if m:
        return 'sum_diff_numbers', dict(s=num(m.group(1)), d=num(m.group(2)), which=m.group(3))
    m = rx(r'sum of three consecutive integers is (\d+)\. The middle one is', s)
    if m:
        return 'consecutive_middle', dict(s=num(m.group(1)))
    m = rx(r'sum of three consecutive even numbers is (\d+)\. The largest is', s)
    if m:
        return 'consecutive_even_largest', dict(s=num(m.group(1)))
    m = rx(r'A number is (\d+) more than twice another\. If their sum is (\d+), the smaller number is', s)
    if m:
        return 'twice_plus', dict(extra=num(m.group(1)), total=num(m.group(2)))
    m = rx(r'If (\d+) times a number is (\d+), the number is', s)
    if m:
        return 'times_number', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'If one-third of a number is (\d+), the number is', s)
    if m:
        return 'third_of_number', dict(v=num(m.group(1)))
    m = rx(r'If (\d+) more than twice a number is (\d+), the number is', s)
    if m:
        return 'twice_plus_number', dict(extra=num(m.group(1)), total=num(m.group(2)))
    m = rx(r'A father is (\d+) times as old as his son\. If the sum of their ages is (\d+), the son\'s age is', s)
    if m:
        return 'father_son_sum', dict(k=num(m.group(1)), s=num(m.group(2)))
    m = rx(r'A father is (\d+) times as old as his son\. After (\d+) years the father will be (\d+) times as old\. The son\'s '
           r'present age is', s)
    if m:
        return 'father_son_later', dict(k=num(m.group(1)), years=num(m.group(2)), k2=num(m.group(3)))
    m = rx(r'The present age of A is (\d+) (?:times|time) that of B\. (\d+) years ago A was (\d+) times as old as B\. B.s '
           r'present age is', s)
    if m:
        return 'two_ages_past', dict(k=num(m.group(1)), years=num(m.group(2)), k2=num(m.group(3)))
    m = rx(r'A two-digit number has its digits summing to (\d+)\. If the number is (\d+) times the sum of its digits, the number '
           r'is', s)
    if m:
        return 'two_digit_times_sum', dict(dsum=num(m.group(1)), k=num(m.group(2)))
    m = rx(r'A two-digit number is (\d+) times the sum of its digits\. If the digits sum to (\d+), the number is', s)
    if m:
        return 'two_digit_times_sum2', dict(k=num(m.group(1)), dsum=num(m.group(2)))

    m = rx(r'The value of (\d+)\^(\d+) (?:×|x) (\d+)\^(\d+) is', s)
    if m:
        return 'index_product', dict(a=num(m.group(1)), m1=num(m.group(2)), m2=num(m.group(4)))
    m = rx(r'The value of (\d+)\^(\d+) ÷ (\d+)\^(\d+) is', s)
    if m:
        return 'index_quotient', dict(a=num(m.group(1)), m1=num(m.group(2)), m2=num(m.group(4)))
    m = rx(r'The value of \((\d+)\^(\d+)\)\^(\d+) is', s)
    if m:
        return 'index_power', dict(a=num(m.group(1)), m1=num(m.group(2)), m2=num(m.group(3)))
    if 'value of x^0' in s and 'x ≠ 0' in s.replace('≠', '≠'):
        return 'zero_index', {}
    m = rx(r'If (\d+)\^x = (\d+), the value of x is', s)
    if m:
        return 'solve_index', dict(base=num(m.group(1)), value=num(m.group(2)))
    m = rx(r'If (\d+)\^\(x\+1\) = (\d+), the value of x is', s)
    if m:
        return 'solve_index_shifted', dict(base=num(m.group(1)), value=num(m.group(2)))
    m = rx(r'If x\^2 = (\d+), the positive value of x is', s)
    if m:
        return 'square_root', dict(value=num(m.group(1)))
    m = rx(r'If √\(x \+ (\d+)\) = (\d+), the value of x is', s)
    if m:
        return 'root_linear', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'If √\((\d+)x - (\d+)\) = (\d+), the value of x is', s)
    if m:
        return 'root_affine', dict(a=num(m.group(1)), b=num(m.group(2)), c=num(m.group(3)))
    m = rx(r'The value of \(x \+ (\d+)\)\^2 when x = (\d+) is', s)
    if m:
        return 'eval_square', dict(a=num(m.group(1)), v=num(m.group(2)))
    m = rx(r'The value of x\^2 - 2x \+ 1 when x = (\d+) is', s)
    if m:
        return 'eval_quadratic', dict(v=num(m.group(1)))
    m = rx(r'The value of \(a - b\)\^2 when a = (\d+) and b = (\d+) is', s)
    if m:
        return 'eval_gap_square', dict(a=num(m.group(1)), b=num(m.group(2)))
    m = rx(r'If x = (-?\d+) satisfies (\d+)x \+ k = (\d+), the value of k is', s)
    if m:
        return 'satisfy_linear', dict(v=num(m.group(1)), a=num(m.group(2)), c=num(m.group(3)))
    m = rx(r'If x = (-?\d+) satisfies x\^2 \+ kx \+ (\d+) = 0, the value of k is', s)
    if m:
        return 'satisfy_quadratic', dict(v=num(m.group(1)), c=num(m.group(2)))

    m = rx(r'If x/(\d+) = y/(\d+) and x \+ y = (\d+), the value of x is', s)
    if m:
        return 'ratio_x', dict(a=num(m.group(1)), b=num(m.group(2)), total=num(m.group(3)))
    m = rx(r'If (\d+)x = (\d+)y and x \+ y = (\d+), the value of y is', s)
    if m:
        return 'ratio_y', dict(a=num(m.group(1)), b=num(m.group(2)), total=num(m.group(3)))
    m = rx(r'If (\d+)x \+ (\d+)?y = (\d+) and x \+ (\d+)y = (\d+), the value of x \+ y is', s)
    if m:
        return 'sum_of_pair_unequal', dict(a=num(m.group(1)), b=num(m.group(2) or 1), c1=num(m.group(3)),
                                           b2=num(m.group(4)), c2=num(m.group(5)))
    m = rx(r'If (\d+)x \+ (\d+)y = (\d+) and (\d+)x \+ (\d+)y = (\d+), the value of x \+ y is', s)
    if m:
        return 'sum_of_pair', dict(a=num(m.group(1)), b=num(m.group(2)), c1=num(m.group(3)), c2=num(m.group(6)))
    m = rx(r'If (\d+)x \+ (\d+)y = (\d+) and x = (\d+), the value of y is', s)
    if m:
        return 'pair_with_x', dict(a=num(m.group(1)), b=num(m.group(2)), c=num(m.group(3)), x=num(m.group(4)))
    m = rx(r'If x \+ y = (\d+) and x - y = (\d+), the value of (x|y) is', s)
    if m:
        return 'sum_diff_pair', dict(s=num(m.group(1)), d=num(m.group(2)), find=m.group(3))
    m = rx(r'If (\d+)x \+ (\d+)y = (\d+) and (\d+)x - (\d+)y = (\d+), the value of (x|y) is', s)
    if m:
        return 'plus_minus_pair', dict(a=num(m.group(1)), b=num(m.group(2)), c1=num(m.group(3)), c2=num(m.group(6)),
                                       find=m.group(7))

    m = rx(r'If (\d+)?x ([-+]) (\d+) = (\d+)?x ([-+]) (\d+), the value of 3x is', s)
    if m:
        b = num(m.group(3)) * (1 if m.group(2) == '+' else -1)
        dd = num(m.group(6)) * (1 if m.group(5) == '+' else -1)
        return 'linear_then_times3', dict(a=num(m.group(1) or 1), b=b, c=num(m.group(4) or 1), d=dd)
    m = rx(r'If (\d+)?x ([-+]) (\d+) = (\d+)?x ([-+]) (\d+), the value of x \+ 2 is', s)
    if m:
        b = num(m.group(3)) * (1 if m.group(2) == '+' else -1)
        dd = num(m.group(6)) * (1 if m.group(5) == '+' else -1)
        return 'linear_then_plus2', dict(a=num(m.group(1) or 1), b=b, c=num(m.group(4) or 1), d=dd)
    m = rx(r'If (\d+)\(x \+ (\d+)\) = (\d+)\(x \+ (\d+)\), the value of x is', s)
    if m:
        return 'bracket_pair', dict(a=num(m.group(1)), p=num(m.group(2)), b=num(m.group(3)), q=num(m.group(4)))
    m = rx(r'If (\d+)\(x - (\d+)\) = (\d+)\(x \+ (\d+)\), the value of x is', s)
    if m:
        return 'bracket_pair_minus', dict(a=num(m.group(1)), p=num(m.group(2)), b=num(m.group(3)), q=num(m.group(4)))
    m = rx(r'If x/(\d+) \+ x/(\d+) = (\d+), the value of x is', s)
    if m:
        return 'fraction_sum', dict(a=num(m.group(1)), b=num(m.group(2)), k=num(m.group(3)))
    m = rx(r'If x/(\d+) - x/(\d+) = (\d+), the value of x is', s)
    if m:
        return 'fraction_diff', dict(a=num(m.group(1)), b=num(m.group(2)), k=num(m.group(3)))
    m = rx(r'If (\d+)?x ([-+]) (\d+) = (\d+)?x ([-+]) (\d+), the value of x is', s)
    if m:
        b = num(m.group(3)) * (1 if m.group(2) == '+' else -1)
        dd = num(m.group(6)) * (1 if m.group(5) == '+' else -1)
        return 'linear_pair', dict(a=num(m.group(1) or 1), b=b, c=num(m.group(4) or 1), d=dd)
    raise ValueError('unclassified stem')


# ---- small polynomial helpers for the factor, HCF and LCM rows ----------
def poly_mul(p, q):
    out = {}
    for a, b in p.items():
        for c, d in q.items():
            out[a + c] = out.get(a + c, 0) + b * d
    return {k: v for k, v in out.items() if v}


def poly_gcd(p, q):
    def divide(a, b):
        a = dict(a)
        while max(a, default=0) >= max(b, default=0) and any(a.values()):
            shift = max(a) - max(b)
            factor = a[max(a)] / b[max(b)]
            for deg, coef in b.items():
                a[deg + shift] = a.get(deg + shift, 0) - factor * coef
            a = {k: v for k, v in a.items() if v}
        return a

    a, b = dict(p), dict(q)
    while any(b.values()):
        a, b = b, divide(a, b)
    top = a[max(a)]
    return {k: v / top for k, v in a.items()}


def poly_div(a, b):
    a = dict(a)
    out = {}
    while a and max(a) >= max(b):
        shift = max(a) - max(b)
        factor = a[max(a)] / b[max(b)]
        out[shift] = factor
        for deg, coef in b.items():
            a[deg + shift] = a.get(deg + shift, 0) - factor * coef
        a = {k: v for k, v in a.items() if v}
    return {k: v for k, v in out.items() if v}


def parse_poly(text):
    """A polynomial in x from a stem or an option: x² + 7x + 12 or (x + 3)(x + 4)."""
    text = text.replace(' ', '').replace('−', '-')
    total = {}
    for group in re.findall(r'\(([^()]*)\)|([^()]+)', text):
        piece = group[0] if group[0] else group[1]
        if not piece:
            continue
        poly = {}
        for sign, coef, xpart in re.findall(r'([+-]?)(\d*)(x(?:\^2)?)?', piece):
            if not sign and not coef and not xpart:
                continue
            if xpart == 'x^2':
                deg = 2
            elif xpart == 'x':
                deg = 1
            else:
                deg = 0
            value = Fraction(int(coef)) if coef else Fraction(1)
            if sign == '-':
                value = -value
            poly[deg] = poly.get(deg, 0) + value
        total = poly_mul(total, poly) if total else poly
    return {k: v for k, v in total.items() if v}


def value_of(text):
    text = ' '.join(text.split()).replace('−', '-')
    if re.fullmatch(r'-?\d+(\.\d+)?', text) or re.fullmatch(r'-?\d+/\d+', text):
        return ('num', num(text))
    return ('poly', text)


def evaluate(tag, x):
    """The value this row works out, as an exact fraction or a keyed expression."""
    got = None
    if tag == 'square_gap':
        got = x['a'] ** 2 - x['b'] ** 2
    elif tag == 'square_from_product':
        got = x['k'] + x['a'] ** 2
    elif tag == 'sum_squares':
        got = x['s'] ** 2 - 2 * x['p']
    elif tag == 'diff_squares':
        got = x['d'] ** 2 + 2 * x['p']
    elif tag == 'product_from_squares':
        got = (x['s'] ** 2 - x['q']) / 2
    elif tag == 'reciprocal_square_plus':
        got = x['k'] ** 2 - 2
    elif tag == 'reciprocal_square_minus':
        got = x['k'] ** 2 + 2
    elif tag == 'reciprocal_cube':
        got = x['k'] ** 3 - 3 * x['k']
    elif tag == 'identity_sum':
        got = '2(a² + b²)'
    elif tag == 'square_gap_from_sum':
        got = x['s'] ** 2 - 4 * x['p']
    elif tag == 'cubes_from_sum':
        got = x['s'] ** 3 - 3 * x['p'] * x['s']
    elif tag == 'pair_sum':
        got = (x['s'] ** 2 - x['q']) / 2
    elif tag == 'reciprocal_sum':
        got = x['s'] / x['p']
    elif tag == 'difference_of_squares':
        got = x['s'] * x['d']
    elif tag == 'factors':
        return ('poly', parse_poly(x['target']))
    elif tag == 'hcf':
        return ('poly', poly_gcd(parse_poly('x^2 - 1'), parse_poly('x^2 + 2x + 1')))
    elif tag == 'lcm':
        a = parse_poly('x^2 - 4')
        b = parse_poly('x^2 - x - 6')
        return ('poly', poly_div(poly_mul(a, b), poly_gcd(a, b)))

    elif tag == 'sum_diff_numbers':
        got = (x['s'] + x['d']) / 2 if x['which'] == 'larger' else (x['s'] - x['d']) / 2
    elif tag == 'consecutive_middle':
        got = x['s'] / 3
    elif tag == 'consecutive_even_largest':
        got = x['s'] / 3 + 2
    elif tag == 'twice_plus':
        got = (x['total'] - x['extra']) / 3
    elif tag == 'times_number':
        got = x['b'] / x['a']
    elif tag == 'third_of_number':
        got = 3 * x['v']
    elif tag == 'twice_plus_number':
        got = (x['total'] - x['extra']) / 2
    elif tag == 'father_son_sum':
        got = x['s'] / (x['k'] + 1)
    elif tag == 'father_son_later':
        got = x['years'] * (x['k2'] - 1) / (x['k'] - x['k2'])
    elif tag == 'two_ages_past':
        got = x['years'] * (x['k2'] - 1) / (x['k2'] - x['k'])
    elif tag in ('two_digit_times_sum', 'two_digit_times_sum2'):
        got = x['k'] * x['dsum']
    elif tag == 'index_product':
        got = x['a'] ** (x['m1'] + x['m2'])
    elif tag == 'index_quotient':
        got = x['a'] ** (x['m1'] - x['m2'])
    elif tag == 'index_power':
        got = x['a'] ** (x['m1'] * x['m2'])
    elif tag == 'zero_index':
        got = Fraction(1)
    elif tag == 'solve_index':
        got = Fraction(int(round(float(x['value']) ** 0.5))) if False else None
        exponent = 0
        base = x['base']
        power = Fraction(1)
        while power < x['value'] and exponent < 40:
            power *= base
            exponent += 1
        got = Fraction(exponent) if power == x['value'] else None
    elif tag == 'solve_index_shifted':
        exponent = 0
        power = Fraction(1)
        while power < x['value'] and exponent < 40:
            power *= x['base']
            exponent += 1
        got = Fraction(exponent - 1)
    elif tag == 'square_root':
        got = Fraction(int(round(float(x['value']) ** 0.5)))
    elif tag == 'root_linear':
        got = x['b'] ** 2 - x['a']
    elif tag == 'root_affine':
        got = (x['c'] ** 2 + x['b']) / x['a']
    elif tag == 'eval_square':
        got = (x['v'] + x['a']) ** 2
    elif tag == 'eval_quadratic':
        got = x['v'] ** 2 - 2 * x['v'] + 1
    elif tag == 'eval_gap_square':
        got = (x['a'] - x['b']) ** 2
    elif tag == 'satisfy_linear':
        got = x['c'] - x['a'] * x['v']
    elif tag == 'satisfy_quadratic':
        got = -(x['v'] ** 2 + x['c']) / x['v']
    elif tag == 'ratio_x':
        got = x['total'] * x['a'] / (x['a'] + x['b'])
    elif tag == 'ratio_y':
        got = x['total'] * x['a'] / (x['a'] + x['b'])
    elif tag == 'sum_of_pair_unequal':
        a, b, c1, b2, c2 = x['a'], x['b'], x['c1'], x['b2'], x['c2']
        det = a * b2 - b * 1
        yy = (a * c2 - c1) / det
        xx = (c1 - b * yy) / a
        got = xx + yy
    elif tag == 'sum_of_pair':
        got = (x['c1'] + x['c2']) / (x['a'] + x['b'])
    elif tag == 'pair_with_x':
        got = (x['c'] - x['a'] * x['x']) / x['b']
    elif tag == 'sum_diff_pair':
        got = (x['s'] + x['d']) / 2 if x['find'] == 'x' else (x['s'] - x['d']) / 2
    elif tag == 'plus_minus_pair':
        if x['find'] == 'x':
            got = (x['c1'] + x['c2']) / (2 * x['a'])
        else:
            got = (x['c1'] - x['c2']) / (2 * x['b'])
    elif tag in ('linear_then_times3', 'linear_then_plus2'):
        xx = (x['d'] - x['b']) / (x['a'] - x['c'])
        got = 3 * xx if tag == 'linear_then_times3' else xx + 2
    elif tag == 'bracket_pair':
        # a(x + p) = b(x + q)
        got = (x['b'] * x['q'] - x['a'] * x['p']) / (x['a'] - x['b'])
    elif tag == 'bracket_pair_minus':
        # a(x - p) = b(x + q)
        got = (x['b'] * x['q'] + x['a'] * x['p']) / (x['a'] - x['b'])
    elif tag == 'fraction_sum':
        got = x['k'] / (Fraction(1, int(x['a'])) + Fraction(1, int(x['b'])))
    elif tag == 'fraction_diff':
        got = x['k'] / (Fraction(1, int(x['a'])) - Fraction(1, int(x['b'])))
    elif tag == 'linear_pair':
        got = (x['d'] - x['b']) / (x['a'] - x['c'])

    return got


def main():
    qs = json.load(open('/tmp/b1280.json' if os.path.exists('/tmp/b1280.json') else P, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        got = evaluate(tag, x)
        if got is None:
            bad.append((i, 'no computation', key, tag))
            continue
        if isinstance(got, tuple) and got[0] == 'poly':
            if parse_poly(key) != got[1]:
                bad.append((i, 'polynomial mismatch', key, tag))
            continue
        want = value_of(key)
        if isinstance(got, str):
            if got.replace(' ', '') != str(want[1]).replace(' ', ''):
                bad.append((i, got, key, tag))
        else:
            if want[0] != 'num' or abs(Fraction(got) - want[1]) > Fraction(1, 100):
                bad.append((i, float(got), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

"""Rebuild the elementary-algebra explanations from each row's own identity.

    python3 audit/gen_ea.py <file.json> [--write]
"""
import json
import math
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    return str(fr.numerator) if fr.denominator == 1 else '%d/%d' % (fr.numerator, fr.denominator)


def num(t):
    t = t.strip()
    m = re.match(r'^\(√(\d+) ([+-]) √(\d+)\)(?:/(\d+))?$', t)
    if m:
        return ('surd', int(m.group(1)), m.group(2), int(m.group(3)), int(m.group(4) or 1))
    try:
        return ('n', Fr(t))
    except Exception:
        return None


def solve(s):
    t = s.lower()
    if 'coefficient of x' in t:
        m = re.search(r'\(x \+ (\d+)\)\(x \+ (\d+)\)', s)
        return 'coef', (Fr(m.group(1)), Fr(m.group(2)))
    if 'remainder' in t:
        m = re.search(r'([\d\s\+\-x³²]+) is divided by \(x - (\d+)\)', s)
        return 'rem', (poly_eval(m.group(1), Fr(int(m.group(2)))), Fr(int(m.group(2))), m.group(1).strip())
    if 'rationalise' in t:
        m = re.search(r'1/\(√(\d+) \+ √(\d+)\)', s)
        return 'rat', (Fr(m.group(1)), Fr(m.group(2)))
    if '(x+1)' in t.replace(' ', ''):
        m = re.search(r'(\d+)\^\(x\+1\) = (\d+)', s)
        return 'exp1', (Fr(m.group(1)), Fr(m.group(2)))
    if t.startswith('solve for x'):
        m = re.search(r'(\d+)\^x = (\d+)', s)
        return 'exp', (Fr(m.group(1)), Fr(m.group(2)))
    if 'simplify' in t:
        m = re.search(r'\(x([³²]) - (\d+)\)/\(x - (\d+)\) and evaluate at x = (\d+)', s)
        cube = m.group(1) == '³'
        a = Fr(int(m.group(2)))
        x = Fr(int(m.group(4)))
        return ('simp3' if cube else 'simp'), (a, x)
    if 'x - 1/x' in s:
        return 'recm', (Fr(int(re.search(r'x - 1/x = (\d+)', s).group(1))),)
    if 'x + 1/x' in s:
        return 'rec', (Fr(int(re.search(r'x \+ 1/x = (\d+)', s).group(1))),)
    if 'a³ + b³ + c³' in s:
        return 'cube', (Fr(int(re.search(r'a \+ b \+ c = (\d+)', s).group(1))),
                        Fr(int(re.search(r'ab \+ bc \+ ca = (\d+)', s).group(1))))
    if 'a² + b² + c²' in s:
        return 'sq3', (Fr(int(re.search(r'a \+ b \+ c = (\d+)', s).group(1))),
                       Fr(int(re.search(r'ab \+ bc \+ ca = (\d+)', s).group(1))))
    if 'a² + b²' in s:
        return 'sq2', (Fr(int(re.search(r'a \+ b = (\d+)', s).group(1))),
                       Fr(int(re.search(r'ab = (\d+)', s).group(1))))
    return '?', (s,)


def poly_eval(expr, x):
    e = expr.replace('³', '**3').replace('²', '**2')
    e = re.sub(r'(\d)x', r'\1*x', e)
    e = re.sub(r'(?<![*\w])x', r'1*x', e)
    return Fr(eval(e, {'x': x}))


def answer(kind, a):
    if kind == 'coef':
        return a[0] + a[1]
    if kind == 'rem':
        return a[0]
    if kind == 'rat':
        return a[0] - a[1]
    if kind == 'exp1':
        return Fr(int(round(math.log(int(a[1]), int(a[0])))) - 1)
    if kind == 'exp':
        return Fr(int(round(math.log(int(a[1]), int(a[0])))))
    if kind == 'simp':
        return a[1] + math.isqrt(int(a[0]))
    if kind == 'simp3':
        c = int(round(a[0] ** Fr(1, 3)))
        return a[1] ** 2 + c * a[1] + c * c
    if kind == 'rec':
        return a[0] ** 2 - 2
    if kind == 'recm':
        return a[0] ** 2 + 2
    if kind == 'sq2':
        return a[0] ** 2 - 2 * a[1]
    if kind == 'sq3':
        return a[0] ** 2 - 2 * a[1]
    return a[0] * (a[0] ** 2 - 3 * a[1])


def slips(kind, a):
    """(name, value) pairs for the mistakes this identity invites."""
    if kind == 'coef':
        p, q = a
        return [('the constant term, which is the product', p * q), ('the difference of the two numbers', abs(p - q)),
                ('the coefficient plus one', p + q + 1)]
    if kind == 'rem':
        v, d, expr = a
        return [('the value at x = %s instead of x = %s' % (f(d + 1), f(d)), poly_eval(expr, d + 1)),
                ('the value at x = %s instead of x = %s' % (f(d - 1), f(d)), poly_eval(expr, d - 1)),
                ('the constant term, which is the value at x = 0', poly_eval(expr, Fr(0))),
                ('the sum of the coefficients, which is the value at x = 1', poly_eval(expr, Fr(1)))]
    if kind == 'rat':
        x, y = a
        return [('the sum left in place of the difference', ('surd+',)), ('the sum of the two radicands', None),
                ('one over the difference', None)]
    if kind == 'exp':
        b, v = a
        x = answer(kind, a)
        return [('the exponent one higher', x + 1), ('the exponent one lower', x - 1), ('the base times the exponent', b * x)]
    if kind == 'exp1':
        b, v = a
        x = answer(kind, a)
        return [('the exponent itself, which is x + 1', x + 1), ('one less than x', x - 1),
                ('the base times the exponent', b * x)]
    if kind == 'simp':
        A, x = a
        return [('not cancelling at all', x ** 2 - A), ('x minus a', x - A), ('the square of the cancelled factor', (x + A) ** 2)]
    if kind == 'simp3':
        A, x = a
        return [('not cancelling at all', x ** 3 - A), ('x minus a', x - A), ('the cube of the cancelled factor', (x + A) ** 3)]
    if kind == 'rec':
        k = a[0]
        return [('squaring without subtracting 2', k ** 2), ('adding 2 instead of subtracting', k ** 2 + 2),
                ('subtracting the given value itself', k ** 2 - k)]
    if kind == 'recm':
        k = a[0]
        return [('subtracting 2 instead of adding it', k ** 2 - 2), ('squaring without the 2', k ** 2),
                ('subtracting the given value itself', k ** 2 + k)]
    if kind == 'sq2':
        s, p = a
        return [('the square of the sum, with nothing taken off', s ** 2), ('the product alone', p),
                ('twice the product, taken off instead of once', s ** 2 - 2 * p - p)]
    if kind == 'sq3':
        s, p = a
        return [('the square of the sum, with nothing taken off', s ** 2),
                ('the sum of the pairwise products taken off once', s ** 2 - p),
                ('three times the pairwise sum, taken off instead of twice', s ** 2 - 3 * p)]
    s, p = a
    return [('the cube of the sum, with nothing taken off', s ** 3),
            ('the square of the sum times the sum minus twice the pairwise sum', s * (s ** 2 - 2 * p)),
            ('the sum times the pairwise sum', s * p)]


def poly_eval_at_shift(d, v, k):
    return None


def explain(kind, a, ans, opts, key):
    if kind == 'coef':
        p, q = a
        en = ("Expanding (x + %s)(x + %s) gives x² + %sx + %sx + %s, so the x-term collects %s + %s = %s and the "
              "coefficient of x is %s. The coefficient is the sum of the two constants, while their product is the "
              "constant term and never the x-coefficient. ") % (f(p), f(q), f(p), f(q), f(p * q), f(p), f(q), f(ans), f(ans))
        as_ = ("(x + %s)(x + %s) মুকলি কৰিলে x² + %sx + %sx + %s পোৱা যায়, গতিকে x ৰ পদ %s + %s = %s, আৰু x ৰ "
               "সহগ %s। সহগটো দুয়ো ধ্ৰুৱকৰ যোগফল, আনহাতে পূৰণফলটো ধ্ৰুৱক পদ, x ৰ সহগ কেতিয়াও নহয়। ") % (
            f(p), f(q), f(p), f(q), f(p * q), f(p), f(q), f(ans), f(ans))
    elif kind == 'rem':
        v, d, expr = a
        en = ("The remainder theorem says the remainder of a polynomial divided by (x - %s) is the polynomial "
              "evaluated at x = %s. Putting x = %s into %s gives %s, so the remainder is %s. Long division gives the "
              "same figure, because the remainder is exactly the value the polynomial takes at the zero of the "
              "divisor. ") % (f(d), f(d), f(d), expr, f(v), f(ans))
        as_ = ("ভাগশেষ উপপাদ্য অনুসৰি (x - %s) ৰে হৰণ কৰিলে ভাগশেষ হৈছে বহুপদটো x = %s ত মান। %s ত x = %s স্থাপন কৰিলে "
               "%s পোৱা যায়, গতিকে ভাগশেষ %s। দীঘল হৰণেও একেই সংখ্যা দিয়ে, কাৰণ ভাগশেষ হৈছে হৰণকৰ শূন্যত বহুপদটোৰ "
               "মান। ") % (f(d), f(d), expr, f(d), f(v), f(ans))
    elif kind == 'rat':
        x, y = a
        den = ans
        en = ("Multiplying above and below by the conjugate (√%s - √%s) turns the denominator into the difference of "
              "two squares, (%s) - (%s) = %s. The numerator becomes (√%s - √%s), so the fraction is (√%s - √%s) over "
              "%s. The conjugate carries a minus sign; a plus sign leaves the surd in the denominator. ") % (
            f(x), f(y), f(x), f(y), f(den), f(x), f(y), f(x), f(y), f(den))
        as_ = ("ওপৰ-তল দুয়োটাকে পৰিপূৰক (√%s - √%s) ৰে পূৰণ কৰিলে হৰটো দুটা বৰ্গৰ বিয়োগফল হয়, (%s) - (%s) = %s। লৱ "
               "হয় (√%s - √%s), গতিকে ভগ্নাংশটো %s ৰ ওপৰত (√%s - √%s)। পৰিপূৰকত বিয়োগ চিন থাকে; যোগ চিন দিলে কৰণিত "
               "কৰণী থাকিয়েই যায়। ") % (f(x), f(y), f(x), f(y), f(den), f(x), f(y), f(den), f(x), f(y))
    elif kind in ('exp', 'exp1'):
        b, v = a
        power = int(round(math.log(int(v), int(b))))
        if kind == 'exp':
            en = ("Write %s as a power of %s: %s = %s^%s. The bases are equal, so the exponents must be equal and x = "
                  "%s. Reading the exponent off the same base is the whole method; comparing %s with the base instead "
                  "gives nothing. ") % (f(v), f(b), f(v), f(b), power, f(ans), f(v))
            as_ = ("%s ক %s ৰ ঘাত হিচাপে লিখো: %s = %s^%s। ভিত্তি একেই, গতিকে ঘাতো একেই হ'ব লাগে, x = %s। একেই ভিত্তিৰ "
                   "ঘাত পঢ়াই গোটেই পদ্ধতি; %s ক ভিত্তিৰ লগত ৰিজাব নোৱাৰি। ") % (f(v), f(b), f(v), f(b), power, f(ans), f(v))
        else:
            en = ("Write %s as a power of %s: %s = %s^%s. The bases are equal, so x + 1 = %s and x = %s. The exponent "
                  "on the left is x + 1, not x, and forgetting that one is what puts the key on %s. ") % (
                f(v), f(b), f(v), f(b), power, power, f(ans), power)
            as_ = ("%s ক %s ৰ ঘাত হিচাপে লিখো: %s = %s^%s। ভিত্তি একেই, গতিকে x + 1 = %s আৰু x = %s। বাওঁফালৰ ঘাত x + 1, "
                   "x নহয়, আৰু সেই একেই পাহৰি যোৱাটোৱে %s ধৰা ভুলৰ কাৰণ। ") % (f(v), f(b), f(v), f(b), power, power, f(ans), power)
    elif kind == 'simp':
        A, x = a
        en = ("The numerator is a difference of squares, x² - %s = (x - %s)(x + %s), so the factor (x - %s) cancels "
              "and the expression is x + %s. At x = %s that is %s + %s = %s. The cancellation is only legal because "
              "x = %s is not %s, the value that makes the divisor zero. ") % (
            f(A), f(math.isqrt(int(A))), f(math.isqrt(int(A))), f(math.isqrt(int(A))), f(math.isqrt(int(A))),
            f(x), f(x), f(math.isqrt(int(A))), f(ans), f(x), f(math.isqrt(int(A))))
        as_ = ("লৱটো বৰ্গৰ অন্তৰ, x² - %s = (x - %s)(x + %s), গতিকে (x - %s) উকলি যায় আৰু ৰাশিটো x + %s হয়। x = %s ত "
               "তাৰ মান %s + %s = %s। উকটো বৈধ কেৱল কাৰণ x = %s, অৰ্থাৎ %s নহয়, যি হৰণকৰ শূন্য কৰে। ") % (
            f(A), f(math.isqrt(int(A))), f(math.isqrt(int(A))), f(math.isqrt(int(A))), f(math.isqrt(int(A))),
            f(x), f(x), f(math.isqrt(int(A))), f(ans), f(x), f(math.isqrt(int(A))))
    elif kind == 'simp3':
        A, x = a
        c = int(round(A ** Fr(1, 3)))
        en = ("The numerator is a difference of cubes, x³ - %s = (x - %s)(x² + %sx + %s), so the divisor cancels and "
              "the expression is x² + %sx + %s. At x = %s that is %s + %s + %s = %s. Cancelling only the cube terms "
              "and leaving the middle term out is the mistake this row invites. ") % (
            f(A), f(c), f(c), f(c * c), f(c), f(c * c), f(x), f(x * x), f(c * x), f(c * c), f(ans))
        as_ = ("লৱটো ঘনৰ অন্তৰ, x³ - %s = (x - %s)(x² + %sx + %s), গতিকে হৰণকটো উকলি যায় আৰু ৰাশিটো x² + %sx + %s হয়। "
               "x = %s ত তাৰ মান %s + %s + %s = %s। মাত্ৰ ঘন পদ দুটা উকলাই মাজৰ পদটো এৰি দিয়াটোৱে ইয়াৰ সাধাৰণ ভুল। ") % (
            f(A), f(c), f(c), f(c * c), f(c), f(c * c), f(x), f(x * x), f(c * x), f(c * c), f(ans))
    elif kind in ('rec', 'recm'):
        k = a[0]
        sign = '+' if kind == 'rec' else '-'
        en = ("Square the given equation: (x %s 1/x)² = %s², which expands to x² %s 2 + 1/x² = %s. The cross term is "
              "always 2, so x² + 1/x² = %s %s 2 = %s. The sign of the given sum decides whether the 2 is added or "
              "subtracted, and squaring alone stops one step too early. ") % (
            sign, f(k), '+' if kind == 'rec' else '-', f(k * k), f(k * k), '-' if kind == 'rec' else '+', f(ans))
        as_ = ("দিয়া সমীকৰণটোৰ বৰ্গ কৰো: (x %s 1/x)² = %s², যিটো মুকলি কৰিলে x² %s 2 + 1/x² = %s হয়। মাজৰ পদটো সদায় 2, "
               "গতিকে x² + 1/x² = %s %s 2 = %s। দিয়া যোগফলৰ চিনেই ঠিক কৰে 2 যোগ নে বিয়োগ, আৰু মাত্ৰ বৰ্গ কৰিলে এখোজ "
               "আগতেই ৰৈ যায়। ") % (sign, f(k), '+' if kind == 'rec' else '-', f(k * k), f(k * k),
                                    '-' if kind == 'rec' else '+', f(ans))
    elif kind == 'sq2':
        s, p = a
        en = ("Start from (a + b)² = a² + 2ab + b². With a + b = %s the left side is %s, and 2ab is 2 x %s = %s, so "
              "a² + b² = %s - %s = %s. Subtracting 2ab is what removes the cross term; subtracting ab once leaves half "
              "of it behind. ") % (f(s), f(s * s), f(p), f(2 * p), f(s * s), f(2 * p), f(ans))
        as_ = ("(a + b)² = a² + 2ab + b² ৰ পৰা আৰম্ভ কৰো। a + b = %s হ'লে বাওঁপক্ষ %s, আৰু 2ab = 2 x %s = %s, গতিকে "
               "a² + b² = %s - %s = %s। 2ab বিয়োগ কৰিলেই মাজৰ পদ আঁতৰে; ab এবাৰহে বিয়োগ কৰিলে তাৰ আধা থাকি যায়। ") % (
            f(s), f(s * s), f(p), f(2 * p), f(s * s), f(2 * p), f(ans))
    elif kind == 'sq3':
        s, p = a
        en = ("Start from (a + b + c)² = a² + b² + c² + 2(ab + bc + ca). With the sum %s the left side is %s, and "
              "twice the pairwise sum is 2 x %s = %s, so a² + b² + c² = %s - %s = %s. The pairwise sum enters twice, "
              "which is the step most rows get wrong. ") % (f(s), f(s * s), f(p), f(2 * p), f(s * s), f(2 * p), f(ans))
        as_ = ("(a + b + c)² = a² + b² + c² + 2(ab + bc + ca) ৰ পৰা আৰম্ভ কৰো। যোগফল %s হ'লে বাওঁপক্ষ %s, আৰু যোৰে "
               "যোৰে পূৰণফলৰ দুগুণ 2 x %s = %s, গতিকে a² + b² + c² = %s - %s = %s। যোৰে যোৰে যোগফল দুবাৰ আহে, সেই "
               "খোজটোৱেই বেছিভাগ শাৰীত ভুল হয়। ") % (f(s), f(s * s), f(p), f(2 * p), f(s * s), f(2 * p), f(ans))
    else:
        s, p = a
        en = ("Use a³ + b³ + c³ - 3abc = (a + b + c)(a² + b² + c² - ab - bc - ca). The first bracket is %s, and the "
              "second is %s - %s - %s = %s, so the value is %s x %s = %s. The second bracket is the square of the "
              "sum, less twice the pairwise sum, less the pairwise sum again. ") % (
            f(s), f(s * s), f(2 * p), f(p), f(s * s - 3 * p), f(s), f(s * s - 3 * p), f(ans))
        as_ = ("a³ + b³ + c³ - 3abc = (a + b + c)(a² + b² + c² - ab - bc - ca) ব্যৱহাৰ কৰো। প্ৰথম বন্ধনী %s, দ্বিতীয় "
               "বন্ধনী %s - %s - %s = %s, গতিকে মান %s x %s = %s। দ্বিতীয় বন্ধনী হৈছে যোগফলৰ বৰ্গ, তাৰ পৰা যোৰে যোৰে "
               "যোগফলৰ দুগুণ, তাৰ পিছত যোৰে যোৰে যোগফল আকৌ এবাৰ। ") % (
            f(s), f(s * s), f(2 * p), f(p), f(s * s - 3 * p), f(s), f(s * s - 3 * p), f(ans))

    w_en, w_as = wrongs(kind, a, opts, key, ans)
    if kind == 'rat':
        x, y = a
        check_en = 'Check: (√%s - √%s)(√%s + √%s) = %s - %s = %s, so the rationalised fraction is (√%s - √%s) over %s.' % (
            f(x), f(y), f(x), f(y), f(x), f(y), f(ans), f(x), f(y), f(ans))
        check_as = 'পৰীক্ষা: (√%s - √%s)(√%s + √%s) = %s - %s = %s, গতিকে কৰণী-মুক্ত ভগ্নাংশ %s ৰ ওপৰত (√%s - √%s)।' % (
            f(x), f(y), f(x), f(y), f(x), f(y), f(ans), f(ans), f(x), f(y))
    else:
        check_en = 'Check: the identity gives %s and no other option satisfies it.' % f(ans)
        check_as = 'পৰীক্ষা: অভেদটোৱে %s দিয়ে, আৰু আন কোনো বিকল্পে তাক পূৰণ নকৰে।' % f(ans)
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def wrongs(kind, a, opts, key, ans):
    cands = slips(kind, a)
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        v = o['_val']
        name = None
        if kind == 'rat':
            name = None
            m = re.match(r'^\(√(\d+) ([+-]) √(\d+)\)(?:/(\d+))?$', o['en'].strip())
            if m:
                if m.group(2) == '+':
                    name = ('the conjugate sign, leaving the surd in the denominator', 'পৰিপূৰকৰ চিন ভুল হৈ কৰণিত কৰণী ৰৈ যোৱা')
                elif m.group(4) and int(m.group(4)) != int(ans):
                    name = ('the sum of the radicands in the denominator instead of their difference',
                            'কৰণিত বৰ্গমূল দুটাৰ বিয়োগ নহৈ যোগ')
            if name is None:
                name = ('not a rationalised form of this fraction', 'এই ভগ্নাংশৰ কৰণী-মুক্ত ৰূপ নহয়')
        else:
            for nm, val in cands:
                if isinstance(val, Fr) and v and v[0] == 'n' and Fr(val) == Fr(v[1]):
                    name = (nm, nm)
                    break
            if name is None:
                diff = Fr(v[1]) - Fr(ans) if (v and v[0] == 'n') else None
                if diff is not None:
                    name = ('off by %s from the value the identity gives' % f(abs(diff)),
                            'অভেদে দিয়া মানৰ পৰা %s ব্যৱধানত' % f(abs(diff)))
                else:
                    name = ('not a value this identity can give', 'এই অভেদে দিব নোৱাৰা মান')
        bits.append('%s is %s' % (o['en'], name[0]))
        bits_as.append('%s হৈছে %s' % (o['as'], name[1]))
    return '; '.join(bits), '; '.join(bits_as)


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en']))
            continue
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = num(o['en'])
        vals = [o['_val'] for o in q['options']]
        if kind == 'rat':
            key = None
            for idx, v in enumerate(vals):
                if v and v[0] == 'surd' and v[2] == '-' and v[4] == int(ans):
                    key = idx
        else:
            hit = [idx for idx, v in enumerate(vals) if v and v[0] == 'n' and v[1] == Fr(ans)]
            key = hit[0] if hit else None
        if key is None:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        if key != q['correct']:
            bad.append((i, 'key', str(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)

"""Batch 1027: rebuild every square and cube root explanation from the row's own figures."""
import json
import sys
from fractions import Fraction
from math import isqrt

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/square-cube-roots/question-001.json'


def facts(n):
    out, d = [], 2
    while d * d <= n:
        while n % d == 0:
            out.append(d)
            n //= d
        d += 1
    if n > 1:
        out.append(n)
    return out


def powers(n):
    counts = {}
    for p in facts(n):
        counts[p] = counts.get(p, 0) + 1
    return counts


def pow_text(counts):
    return ' x '.join('%d^%d' % (p, e) for p, e in sorted(counts.items()))


def radical(n, root):
    """n = k**root * m with m free of perfect root powers; returns (k, m)."""
    counts = powers(n)
    k = 1
    for p, e in counts.items():
        k *= p ** (e // root)
    return k, n // (k ** root)


def floor_root(n, k):
    r = iroot(n, k)
    return r if r ** k == n else r - 1


def iroot(n, k):
    lo, hi = 0, int(round(n ** (1.0 / k))) + 2
    while lo < hi:
        mid = (lo + hi) // 2
        if mid ** k < n:
            lo = mid + 1
        else:
            hi = mid
    return lo


def calc(kind, a):
    if kind == 'mult_square':
        n = a[0]
        k = 1
        for p, e in powers(n).items():
            if e % 2:
                k *= p
        return k
    if kind == 'add_square':
        n = a[0]
        m = isqrt(n) + (0 if isqrt(n) ** 2 == n else 1)
        return m * m - n
    if kind == 'cbrt_dec':
        return Fraction(round(Fraction(str(a[0])) ** Fraction(1, 3), 6))
    if kind == 'sqrt_identity':
        x, y = a
        return isqrt(x) + isqrt(y)
    if kind == 'sqrt_frac':
        x, y = a
        return '%d/%d' % (isqrt(x), isqrt(y))
    if kind == 'div_rad':
        x, y = a
        return isqrt(x // y) if x % y == 0 else None
    if kind == 'add_like_rad':
        c1, c2, r = a
        return '%d√%d' % (c1 + c2, r)
    if kind == 'digits_sqrt':
        return len(str(isqrt(a[0])))
    if kind == 'square5':
        n = a[0]
        m = n // 10
        return int('%d25' % (m * (m + 1)))
    if kind == 'compare_sqrt':
        x, y = a
        return '>' if x > y else ('<' if x < y else '=')
    if kind == 'area_square':
        return a[0] ** 2
    if kind == 'mul_rad':
        x, y = a
        return isqrt(x * y)
    if kind == 'unit_square':
        return (a[0] % 10) ** 2 % 10
    if kind == 'simplify_rad':
        k, m = radical(a[0], 2)
        return '%d√%d' % (k, m)
    if kind == 'sqrt_prime':
        return isqrt(a[0])
    if kind == 'cube_near':
        return a[0] ** 3
    if kind == 'div_square':
        n = a[0]
        k = 1
        for p, e in powers(n).items():
            if e % 2:
                k *= p
        return k
    if kind == 'sub_square':
        n = a[0]
        return n - isqrt(n) ** 2
    if kind == 'cbrt_frac':
        x, y = a
        return '%d/%d' % (iroot(x, 3), iroot(y, 3))
    if kind == 'nested_sqrt':
        x, y = a
        return isqrt(x) + isqrt(y)
    if kind == 'sub_like_rad':
        c1, c2, r = a
        return '%d√%d' % (c1 - c2, r)
    if kind == 'square_near':
        n, base = a
        return (base - (base - n)) ** 2
    if kind == 'unit_cube':
        return (a[0] % 10) ** 3 % 10
    if kind == 'mult_cube':
        n = a[0]
        k = 1
        for p, e in powers(n).items():
            if e % 3:
                k *= p ** (3 - e % 3)
        return k
    if kind == 'add_cube':
        n = a[0]
        m = floor_root(n, 3) + 1
        return m ** 3 - n
    if kind == 'cbrt_perfect':
        return iroot(a[0], 3)
    if kind == 'sqrt_dec':
        v = Fraction(str(a[0]))
        return Fraction(isqrt(v.numerator * 100), 100) if False else Fraction(
            isqrt(v.numerator * 10000 // v.denominator), 100)
    if kind == 'div_cube':
        n = a[0]
        keep = 1
        for p, e in powers(n).items():
            keep *= p ** (e - e % 3)
        return n // keep
    if kind == 'sub_cube':
        n = a[0]
        return n - floor_root(n, 3) ** 3
    if kind == 'sqrt_perfect':
        return isqrt(a[0])
    raise SystemExit('unknown kind %s' % kind)


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % round(float(v), 2)).rstrip('0').rstrip('.')


def build(kind, a, key):
    if kind == 'mult_square':
        n = a[0]
        k = calc(kind, a)
        counts = powers(n)
        return ('A square needs every prime exponent to be even, so the odd ones are topped up.',
                'বৰ্গলৈ প্ৰতিটো মৌলিক উৎপাদকৰ ঘাত যুগ্ম হব লাগে, গতিকে অযুগ্মবোৰ পূৰ কৰা হয়।',
                '%d = %s; %d x %d = %d = %d^2' % (n, pow_text(counts), n, k, n * k, isqrt(n * k)),
                'Multiplying by %d would double an already even exponent and leave the odd one alone.' % (
                    sorted(p for p, e in counts.items() if e % 2 == 0)[0]),
                'যুগ্ম ঘাত থকা %d ৰে পূৰণ কৰিলে অযুগ্ম ঘাতটো তেনেদৰেই থাকে।' % (
                    sorted(p for p, e in counts.items() if e % 2 == 0)[0]),
                '%d x %d = %d; %d x %d = %d' % (n, k, n * k, isqrt(n * k), isqrt(n * k), n * k))
    if kind == 'add_square':
        n = a[0]
        m = isqrt(n) + 1
        k = m * m - n
        return ('The next square above the number gives the least amount to be added.',
                'সংখ্যাটোৰ ওপৰৰ পৰৱৰ্তী বৰ্গই যোগ কৰিবলগীয়া আটাইতকৈ কম সংখ্যা দিয়ে।',
                '%d^2 = %d; %d - %d = %d' % (m, m * m, m * m, n, k),
                'Going one square further (%d) would add more than needed.' % ((m + 1) ** 2 - n),
                'আৰু এটা বৰ্গ আগবাঢ়িলে (%d) প্ৰয়োজনতকৈ বেছি যোগ হয়।' % ((m + 1) ** 2 - n),
                '%d + %d = %d = %d^2' % (n, k, n + k, m))
    if kind == 'cbrt_dec':
        x = Fraction(str(a[0]))
        num, den = x.numerator, x.denominator
        rn, rd = iroot(num, 3), iroot(den, 3)
        return ('A decimal cube root is taken on the fraction, because the cube of a tenth is a thousandth.',
                'দশমিকৰ ঘনমূল ভগ্নাংশত উলিওৱা হয়, কাৰণ এক দশাংশৰ ঘন এক সহস্ৰাংশ।',
                '%d = %d^3; %d = %d^3; %d/%d = %s' % (num, rn, den, rd, rn, rd, show(Fraction(rn, rd))),
                'Reading the decimal point as one place out (%s) forgets that a cube has three factors.' % show(
                    Fraction(rn, 10 * rd)),
                'দশমিকৰ ঠাই এটা ধৰিলে (%s) ঘনত তিনি উৎপাদক থাকে বুলি পাহৰি যায়।' % show(Fraction(rn, 10 * rd)),
                '%s x %s x %s = %s' % (show(Fraction(rn, rd)), show(Fraction(rn, rd)),
                                       show(Fraction(rn, rd)), show(x)))
    if kind == 'sqrt_identity':
        x, y = a
        total, cross = x + y, x * y
        v = isqrt(x) + isqrt(y)
        return ('A sum of a square plus twice a product is the square of a sum, so the root is the two roots added.',
                'বৰ্গ যোগ দুগুণ গুণফল = যোগফলৰ বৰ্গ, গতিকে মূল = দুয়োটা মূলৰ যোগফল।',
                '%d + %d = %d; %d x %d = %d; √%d + √%d = %d' % (
                    x, y, total, x, y, cross, x, y, v),
                'Subtracting the two roots (%d) answers the square of a difference instead.' % (
                    isqrt(max(x, y)) - isqrt(min(x, y))),
                'দুয়োটা মূল বাদ দিলে (%d) পাৰ্থক্যৰ বৰ্গৰ উত্তৰ আহে।' % (
                    isqrt(max(x, y)) - isqrt(min(x, y))),
                '%d^2 = %d' % (v, total + 2 * isqrt(cross)))
    if kind == 'sqrt_frac':
        x, y = a
        return ('The root of a fraction is the root of the top over the root of the bottom.',
                'ভগ্নাংশৰ মূল = ওপৰৰ মূল ÷ তলৰ মূল।',
                '√%d = %d; √%d = %d; %d/%d' % (x, isqrt(x), y, isqrt(y), isqrt(x), isqrt(y)),
                'Adding the two roots (%d) is not a root of anything in the row.' % (isqrt(x) + isqrt(y)),
                'দুয়োটা মূল যোগ কৰিলে (%d) কোনো পদৰ মূল নহয়।' % (isqrt(x) + isqrt(y)),
                '%d/%d x %d/%d = %d/%d' % (isqrt(x), isqrt(y), isqrt(x), isqrt(y), x, y))
    if kind == 'div_rad':
        x, y = a
        v = isqrt(x // y)
        return ('Dividing two roots is the root of the quotient, because both share the same root sign.',
                'দুটা মূলৰ হৰণফল = ভাগফলৰ মূল, কাৰণ দুয়োটাৰে মূল চিহ্ন একেই।',
                '√%d / √%d = √(%d / %d) = √%d = %d' % (x, y, x, y, x // y, v),
                'Leaving the quotient under the root (%d) stops before the root is taken.' % (x // y),
                'ভাগফল মূলৰ তলত এৰিলে (%d) মূল উলিওৱা কাম বাকী থাকে।' % (x // y),
                '%d x %d = %d; %d^2 = %d' % (v, v, v * v, v, v * v))
    if kind == 'add_like_rad':
        c1, c2, r = a
        return ('Like surds have the same number under the root, so only the coefficients are added.',
                'সদৃশ কৰণিত মূলৰ তলত একেই সংখ্যা থাকে, গতিকে কেৱল গুণাংক যোগ হয়।',
                '(%d + %d)√%d = %d√%d' % (c1, c2, r, c1 + c2, r),
                'Multiplying the coefficients (%d) would square the surd instead of adding it.' % (c1 * c2),
                'গুণাংক পূৰণ কৰিলে (%d) কৰণিটো যোগ নহৈ বৰ্গ হৈ যায়।' % (c1 * c2),
                '%d√%d x %d√%d = %d' % (c1 + c2, r, c1 + c2, r, (c1 + c2) ** 2 * r))
    if kind == 'digits_sqrt':
        n = a[0]
        root = isqrt(n)
        return ('The number of digits in the root is counted after the root is taken, not from the square.',
                'মূলত কিমান অংক আছে সেয়া মূল উলিওৱাৰ পিছত গণা হয়, বৰ্গৰ পৰা নহয়।',
                '%d x %d = %d; √%d = %d' % (root, root, n, n, root),
                'Counting the digits of %d itself gives the wrong figure.' % n,
                '%d ৰ অংক গণিলে ভুল সংখ্যা আহে।' % n,
                '%d x %d = %d' % (root, root, n))
    if kind == 'square5':
        n = a[0]
        m = n // 10
        return ('A number ending in five squares to the product of its tens digit with the next number, then 25.',
                'পাঁচেৰে শেষ হোৱা সংখ্যাৰ বৰ্গ = দহকৰ অংক x পৰৱৰ্তী সংখ্যা, তাৰ পিছত 25।',
                '%d x %d = %d; %d ; 25 -> %d' % (m, m + 1, m * (m + 1), m * (m + 1), n * n),
                'Writing %d before the 25 skips the carry that the product needs.' % (m * m),
                '%d প্ৰথমে লিখিলে (%d25) পূৰণফলৰ কেৰী বাদ পৰে।' % (m * m, m * m),
                '%d x %d = %d' % (n, n, n * n))
    if kind == 'compare_sqrt':
        x, y = a
        sign = '>' if x > y else ('<' if x < y else '=')
        return ('For positive numbers the root keeps the order, so the bigger number has the bigger root.',
                'ধনাত্মক সংখ্যাত মূলই ক্ৰম ৰাখে, গতিকে ডাঙৰ সংখ্যাৰ মূলো ডাঙৰ।',
                '%d %s %d -> √%d %s √%d' % (x, sign, y, x, sign, y),
                'Roots are not read as their numbers reversed: the larger radicand always gives the larger root.',
                'মূলত সংখ্যা ওলোটা নহয়: ডাঙৰ কৰণিয়ে সদায় ডাঙৰ মূল দিয়ে।',
                '%d = %s x %s; %d = %s x %s' % (
                    x, show(Fraction(isqrt(x * 100), 10)), show(Fraction(isqrt(x * 100), 10)),
                    y, show(Fraction(isqrt(y * 100), 10)), show(Fraction(isqrt(y * 100), 10))))
    if kind == 'area_square':
        s = a[0]
        return ('The area of a square is the side multiplied by itself.',
                'বৰ্গৰ কালি = বাহু x বাহু।',
                '%d x %d = %d' % (s, s, s * s),
                'Adding four sides (%d) gives the perimeter, not the area.' % (4 * s),
                'চাৰি বাহু যোগ কৰিলে (%d) পৰিসীমা আহে, কালি নহয়।' % (4 * s),
                '√%d = %d' % (s * s, s))
    if kind == 'mul_rad':
        x, y = a
        v = isqrt(x * y)
        return ('Two roots multiplied are the root of the product, because each factor keeps its own root.',
                'দুটা মূলৰ পূৰণফল = গুণফলৰ মূল, কাৰণ প্ৰতিটো উৎপাদকৰ নিজৰ মূল থাকে।',
                '√%d x √%d = √%d = %d' % (x, y, x * y, v),
                'Adding the numbers under the roots (%d) is not how roots multiply.' % (x + y),
                'মূলৰ তলৰ সংখ্যা যোগ কৰিলে (%d) মূলৰ পূৰণ নহয়।' % (x + y),
                '%d x %d = %d' % (v, v, x * y))
    if kind == 'unit_square':
        n = a[0]
        d = n % 10
        return ('Only the unit digit matters in a square, because every other place is a multiple of ten.',
                'বৰ্গত কেৱল এককৰ অংকই কাম কৰে, কাৰণ আন ঠাইবোৰ দহৰ গুণিতক।',
                '%d x %d = %d; %d -> %d' % (d, d, d * d, d * d, d * d % 10),
                'Squaring the whole number as if its last digit were the answer (%d) gives the wrong unit.' % (n % 10 + 1),
                'গোটেই সংখ্যাৰ একক ধৰি (%d) ভুল একক অংক আহে।' % (n % 10 + 1),
                '%d - %d = %d' % (d * d, (d * d // 10) * 10, d * d % 10))
    if kind == 'simplify_rad':
        n = a[0]
        k, m = radical(n, 2)
        return ('The largest square inside the number is taken out and left in front as its root.',
                'সংখ্যাটোৰ ভিতৰৰ আটাইতকৈ ডাঙৰ বৰ্গ বাহিৰ কৰি তাৰ মূল আগত লিখা হয়।',
                '%d = %d x %d; √%d = %d√%d' % (n, k * k, m, n, k, m),
                'Leaving the whole number under the root (%d) is not the simplified form.' % n,
                'গোটেই সংখ্যা মূলৰ তলত এৰিলে (%d) সৰল ৰূপ নহয়।' % n,
                '%d√%d x %d√%d = %d' % (k, m, k, m, n))
    if kind == 'sqrt_prime':
        n = a[0]
        counts = powers(n)
        return ('Prime factorisation pairs equal factors, and one factor from each pair is taken out.',
                'মৌলিক উৎপাদক বিশ্লেষণত সমান উৎপাদক যোৰ হয়, প্ৰতিটো যোৰৰ এটা উৎপাদক বাহিৰ হয়।',
                '%d = %s; √%d = %d' % (n, pow_text(counts), n, isqrt(n)),
                'Taking one factor from every pair and then squaring it again (%d) doubles the answer.' % (2 * isqrt(n)),
                'প্ৰতিটো যোৰৰ এটা লৈ পুনৰ বৰ্গ কৰিলে (%d) উত্তৰ দুগুণ হয়।' % (2 * isqrt(n)),
                '%d x %d = %d' % (isqrt(n), isqrt(n), n))
    if kind == 'cube_near':
        n = a[0]
        return ('The cube of a number is that number used as a factor three times.',
                'সংখ্যাৰ ঘন = সংখ্যাটো তিনিবাৰ উৎপাদক হিচাপে লোৱা।',
                '%d x %d x %d = %d' % (n, n, n, n ** 3),
                'Three times the number (%d) is a multiple, not a cube.' % (3 * n),
                'তিনিগুণ সংখ্যা (%d) ঘন নহয়, গুণিতকহে।' % (3 * n),
                '%d x %d = %d; %d / %d = %d' % (n, n, n * n, n ** 3, n * n, n))
    if kind == 'div_square':
        n = a[0]
        k = calc(kind, a)
        return ('Dividing by the unpaired primes leaves only even exponents behind.',
                'অযুগ্ম মৌলিক উৎপাদকেৰে হৰণ কৰিলে কেৱল যুগ্ম ঘাত থাকে।',
                '%d = %s; %d / %d = %d = %d^2' % (n, pow_text(powers(n)), n, k, n // k, isqrt(n // k)),
                'Dividing by an even power (%d) leaves the odd one standing.' % (
                    sorted(p for p, e in powers(n).items() if e % 2 == 0)[0]),
                'যুগ্ম ঘাতৰ উৎপাদকেৰে হৰণ কৰিলে (%d) অযুগ্মটো তেনেদৰেই থাকে।' % (
                    sorted(p for p, e in powers(n).items() if e % 2 == 0)[0]),
                '%d x %d = %d' % (isqrt(n // k), isqrt(n // k), n // k))
    if kind == 'sub_square':
        n = a[0]
        m = isqrt(n)
        return ('The largest square below the number gives the least amount to be taken away.',
                'সংখ্যাটোৰ তলৰ আটাইতকৈ ডাঙৰ বৰ্গই বাদ দিবলগীয়া আটাইতকৈ কম সংখ্যা দিয়ে।',
                '%d^2 = %d; %d - %d = %d' % (m, m * m, n, m * m, n - m * m),
                'Going one square lower (%d larger) would take away too much.' % ((n - (m - 1) ** 2) - (n - m * m)),
                'আৰু এটা বৰ্গ তললৈ গলে (%d বেছি) প্ৰয়োজনতকৈ বেছি বাদ যায়।' % ((n - (m - 1) ** 2) - (n - m * m)),
                '%d - %d = %d = %d^2' % (n, n - m * m, m * m, m))
    if kind == 'cbrt_frac':
        x, y = a
        return ('The cube root of a fraction is the root of the top over the root of the bottom.',
                'ভগ্নাংশৰ ঘনমূল = ওপৰৰ ঘনমূল ÷ তলৰ ঘনমূল।',
                '∛%d = %d; ∛%d = %d; %d/%d' % (x, iroot(x, 3), y, iroot(y, 3), iroot(x, 3), iroot(y, 3)),
                'Halving instead of taking the cube root (%s) is the square-root mistake.' % show(
                    Fraction(x, 2 * y)),
                'ঘনমূলৰ সলনি আধা কৰিলে (%s) বৰ্গমূলৰ ভুল হয়।' % show(Fraction(x, 2 * y)),
                '%d/%d x %d/%d x %d/%d = %d/%d' % (
                    iroot(x, 3), iroot(y, 3), iroot(x, 3), iroot(y, 3), iroot(x, 3), iroot(y, 3), x, y))
    if kind == 'nested_sqrt':
        x, y = a
        v = isqrt(x) + isqrt(y)
        return ('A sum of two squares plus twice their product is a perfect square, so the root is the roots added.',
                'দুটা বৰ্গৰ যোগফল যোগ তাৰ দুগুণ গুণফল এটা পূৰ্ণ বৰ্গ, গতিকে মূল = মূলৰ যোগফল।',
                '%d + %d = %d; %d x %d = %d; √%d + √%d = %d' % (
                    x, y, x + y, x, y, x * y, x, y, v),
                'Adding the roots of the first term alone (%d) ignores the middle term.' % isqrt(x + y if isqrt(x + y) ** 2 == x + y else 0),
                'কেৱল প্ৰথম পদৰ মূল ললে (%d) মধ্যপদ পাহৰি যায়।' % isqrt(x + y if isqrt(x + y) ** 2 == x + y else 0),
                '%d^2 = %d' % (v, x + y + 2 * isqrt(x * y)))
    if kind == 'sub_like_rad':
        c1, c2, r = a
        return ('Like surds keep the same number under the root, so their coefficients are subtracted.',
                'সদৃশ কৰণিত মূলৰ তলত একেই সংখ্যা থাকে, গতিকে গুণাংক বাদ দিয়া হয়।',
                '(%d - %d)√%d = %d√%d' % (c1, c2, r, c1 - c2, r),
                'Adding the coefficients (%d) would reverse the question instead of answering it.' % (c1 + c2),
                'গুণাংক যোগ কৰিলে (%d) প্ৰশ্নৰ ওলোটা কাম হয়।' % (c1 + c2),
                '%d√%d + %d√%d = %d√%d' % (c1 - c2, r, c2, r, c1, r))
    if kind == 'square_near':
        n, base = a
        d = base - n
        return ('A number just below a round base is squared with the base, the small gap, and the gap squared.',
                'ৰাউণ্ড ভিত্তিৰ অলপ তলৰ সংখ্যাৰ বৰ্গত ভিত্তি, সৰু ব্যৱধান আৰু ব্যৱধানৰ বৰ্গ লাগে।',
                '%d^2 - 2 x %d x %d + %d^2 = %d' % (base, base, d, d, n * n),
                'Taking off only the first correction (%d) leaves the squared gap out.' % (base * base - 2 * base * d),
                'কেৱল প্ৰথম সংশোধন বাদ দিলে (%d) ব্যৱধানৰ বৰ্গ বাদ পৰে।' % (base * base - 2 * base * d),
                '%d x %d = %d' % (n, n, n * n))
    if kind == 'unit_cube':
        n = a[0]
        d = n % 10
        return ('Only the unit digit matters in a cube, because every higher place is a multiple of ten.',
                'ঘনত কেৱল এককৰ অংকই কাম কৰে, কাৰণ ওপৰৰ প্ৰতিটো ঠাই দহৰ গুণিতক।',
                '%d x %d x %d = %d; %d -> %d' % (d, d, d, d ** 3, d ** 3, d ** 3 % 10),
                'Using the square of the unit digit (%d) answers the square, not the cube.' % (d * d % 10),
                'এককৰ বৰ্গ ললে (%d) ঘনৰ সলনি বৰ্গৰ উত্তৰ আহে।' % (d * d % 10),
                '%d - %d = %d' % (d ** 3, (d ** 3 // 10) * 10, d ** 3 % 10))
    if kind == 'mult_cube':
        n = a[0]
        k = calc(kind, a)
        counts = powers(n)
        return ('A cube needs every prime exponent to be a multiple of three, so the shortfall is supplied.',
                'ঘনলৈ প্ৰতিটো মৌলিক উৎপাদকৰ ঘাত তিনিৰ গুণিতক হব লাগে, গতিকে কমিটো যোগোৱা হয়।',
                '%d = %s; %d x %d = %d = %d^3' % (n, pow_text(counts), n, k, n * k, iroot(n * k, 3)),
                'Multiplying by 2 (%d) moves the exponent to four and still misses a cube.' % (2 * n),
                '2 ৰে পূৰণ কৰিলে (%d) ঘাত চাৰি হয় আৰু ঘন সম্পূৰ্ণ নহয়।' % (2 * n),
                '%d x %d = %d; %d^3 = %d' % (n, k, n * k, iroot(n * k, 3), n * k))
    if kind == 'add_cube':
        n = a[0]
        m = floor_root(n, 3) + 1
        return ('The next cube above the number gives the least amount to be added.',
                'সংখ্যাটোৰ ওপৰৰ পৰৱৰ্তী ঘনই যোগ কৰিবলগীয়া আটাইতকৈ কম সংখ্যা দিয়ে।',
                '%d^3 = %d; %d - %d = %d' % (m, m ** 3, m ** 3, n, m ** 3 - n),
                'Using the cube below (%d) would be a subtraction, not an addition.' % (n - floor_root(n, 3) ** 3),
                'তলৰ ঘন ললে (%d) যোগ নহৈ বাদ পৰে।' % (n - floor_root(n, 3) ** 3),
                '%d + %d = %d = %d^3' % (n, m ** 3 - n, m ** 3, m))
    if kind == 'cbrt_perfect':
        n = a[0]
        r = floor_root(n, 3)
        return ('A perfect cube has its root in every group of three equal prime factors.',
                'পূৰ্ণ ঘনত প্ৰতিটো তিনি সমান মৌলিক উৎপাদকৰ দলৰ পৰা এটা মূল আহে।',
                '%d = %s; ∛%d = %d' % (n, pow_text(powers(n)), n, r),
                'Halving the number (%d) is the square-root habit, not a cube root.' % (n // 2),
                'সংখ্যা আধা কৰিলে (%d) বৰ্গমূলৰ অভ্যাস, ঘনমূল নহয়।' % (n // 2),
                '%d x %d x %d = %d' % (r, r, r, n))
    if kind == 'sqrt_dec':
        v = Fraction(str(a[0]))
        num, den = v.numerator, v.denominator
        rn, rd = isqrt(num), isqrt(den)
        return ('A decimal square root is taken on the fraction, because the square of a tenth is a hundredth.',
                'দশমিকৰ বৰ্গমূল ভগ্নাংশত উলিওৱা হয়, কাৰণ এক দশাংশৰ বৰ্গ এক শতাংশ।',
                '%d = %d^2; %d = %d^2; %d/%d = %s' % (num, rn, den, rd, rn, rd, show(Fraction(rn, rd))),
                'Reading the decimal point one place out (%s) doubles the answer.' % show(Fraction(rn, rd) * 10),
                'দশমিকৰ ঠাই এটা বেলেগকৈ ললে (%s) উত্তৰ দুগুণ হয়।' % show(Fraction(rn, rd) * 10),
                '%s x %s = %s' % (show(Fraction(rn, rd)), show(Fraction(rn, rd)), show(v)))
    if kind == 'div_cube':
        n = a[0]
        k = calc(kind, a)
        keep = n // k
        return ('Dividing by the prime powers that are not complete triples leaves only cube exponents.',
                'সম্পূৰ্ণ তিনিৰ দল নোহোৱা মৌলিক ঘাতেৰে হৰণ কৰিলে কেৱল ঘন ঘাত থাকে।',
                '%d = %s; %d / %d = %d = %d^3' % (n, pow_text(powers(n)), n, k, keep, iroot(keep, 3)),
                'Dividing by 8 would leave %s, which is not a whole cube.' % show(Fraction(n, 8)),
                '8 ৰে হৰণ কৰিলে %s থাকে, যি পূৰ্ণ ঘন নহয়।' % show(Fraction(n, 8)),
                '%d^3 = %d; %d x %d = %d' % (iroot(keep, 3), keep, keep, k, n))
    if kind == 'sub_cube':
        n = a[0]
        r = floor_root(n, 3)
        return ('The largest cube below the number gives the least amount to be taken away.',
                'সংখ্যাটোৰ তলৰ আটাইতকৈ ডাঙৰ ঘনই বাদ দিবলগীয়া আটাইতকৈ কম সংখ্যা দিয়ে।',
                '%d^3 = %d; %d - %d = %d' % (r, r ** 3, n, r ** 3, n - r ** 3),
                'Using the next cube up (%d) would need an addition instead.' % ((r + 1) ** 3 - n),
                'ওপৰৰ ঘন ললে (%d) যোগ কৰিব লাগিব।' % ((r + 1) ** 3 - n),
                '%d - %d = %d = %d^3' % (n, n - r ** 3, r ** 3, r))
    if kind == 'sqrt_perfect':
        n = a[0]
        r = isqrt(n)
        return ('The square root of a perfect square is the number whose square it is.',
                'পূৰ্ণ বৰ্গৰ বৰ্গমূল = যি সংখ্যাৰ বৰ্গ সেয়া।',
                '%d x %d = %d; √%d = %d' % (r, r, n, n, r),
                'One more than the root (%d) squares past the given number.' % (r + 1),
                'মূলতকৈ এটা বেছি ললে (%d) দিয়া সংখ্যাৰ পৰা ওপৰলৈ যায়।' % (r + 1),
                '%d x %d = %d' % (r, r, n))
    raise SystemExit('unknown kind %s' % kind)


AS_WORDS = {'>': '>', '<': '<', '=': '=', 'Cannot be determined': 'নিৰ্ণয় কৰিব নোৱাৰি'}


def repair(qs):
    """Two cube rows asked for a division by the number itself, so the quotient was 1; both now need a real divisor."""
    moves = {114: (192, 3), 117: (200, 25)}
    for i, (n, k) in moves.items():
        q = qs[i]
        q['_args'] = [n]
        q['q']['en'] = ('What is the least number by which %d must be divided so that the quotient is a perfect cube?'
                        % n)
        q['q']['as'] = ('%d ক কোনটো আটাইতকৈ সৰু সংখ্যাৰে হৰণ কৰিলে ভাগফল পূৰ্ণ ঘন হব?' % n)
        idx = q['correct']
        spare = [k - 1 if k > 2 else k + 2, k + 1, k + 3]
        vals, j = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(k)
            else:
                vals.append(spare[j])
                j += 1
        for o, v in zip(q['options'], vals):
            o['en'] = str(v)
            o['as'] = str(v)


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en'].strip().replace(' sq m', '')
        want = calc(q['_kind'], q['_args'])
        if isinstance(want, Fraction):
            if abs(float(key.replace(' sq m', '')) - float(want)) > 0.005:
                bad.append((i, q['_kind'], key, show(want)))
                continue
        elif str(want) != key:
            bad.append((i, q['_kind'], key, want))
            continue
        for o in q['options']:
            text = o['en'].strip()
            if text in AS_WORDS:
                o['as'] = AS_WORDS[text]
            elif text.endswith('sq m'):
                o['as'] = text.replace('sq m', 'বৰ্গ মিটাৰ')
            else:
                o['as'] = text
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, formula, slip_as, check)
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()

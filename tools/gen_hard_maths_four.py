#!/usr/bin/env python3
"""Build hard-level, type-diverse banks for the first four combo maths topics.

Each topic gets 120 items made from 30 question types x 4 parameter variants.
Every answer is computed by the same builder that writes the item, so the
stored key cannot drift from the maths.  The matching verifier re-runs the
builder from the manifest and compares the answer string.
"""

import json
import math
import re
from fractions import Fraction
from pathlib import Path

from hard_maths_frac import FRAC_KINDS
from hard_maths_roots import ROOT_KINDS
from hard_maths_surds import SURD_KINDS

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data/exams/assam-police-combo/elementary-mathematics"
VERIFY = ROOT / "tools/verification"
AS_DIGITS = str.maketrans("0123456789", "0123456789")

SOURCES = {
    "hcf": "https://en.wikipedia.org/wiki/Greatest_common_divisor",
    "lcm": "https://en.wikipedia.org/wiki/Least_common_multiple",
    "frac": "https://en.wikipedia.org/wiki/Fraction",
    "dec": "https://en.wikipedia.org/wiki/Decimal",
    "rec": "https://en.wikipedia.org/wiki/Repeating_decimal",
    "sqrt": "https://en.wikipedia.org/wiki/Square_root",
    "cbrt": "https://en.wikipedia.org/wiki/Cube_root",
    "surd": "https://en.wikipedia.org/wiki/Surd",
    "exp": "https://en.wikipedia.org/wiki/Exponentiation",
}


def as_digits(value):
    return str(value).translate(AS_DIGITS)


def fstr(value):
    f = Fraction(value)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def gcd_all(values):
    out = values[0]
    for value in values[1:]:
        out = math.gcd(out, value)
    return out


def lcm_all(values):
    out = values[0]
    for value in values[1:]:
        out = math.lcm(out, value)
    return out


def int_opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = str(candidate)
        if text != str(ans) and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    n = 1
    while len(out) < 3:
        text = str(int(ans) + n)
        if text != str(ans) and text not in out:
            out.append(text)
        n += 1
    return out


def frac_opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = fstr(candidate)
        if text != fstr(ans) and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def pair_opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = f"{candidate[0]} and {candidate[1]}"
        if text != ans and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def ensure_three(ans, distr):
    out = []
    for value in distr:
        text = str(value)
        if text != str(ans) and text not in out:
            out.append(text)
    if len(out) >= 3:
        return out[:3]
    # numeric fallback
    try:
        if "/" in str(ans):
            f = Fraction(str(ans))
            candidates = [f + 1, f - 1, f * 2, f / 2, f + Fraction(1, 2)]
        elif str(ans).replace(".", "", 1).isdigit():
            x = float(ans) if "." in str(ans) else int(ans)
            candidates = [x + 1, x - 1, x + 2, x * 2]
        else:
            m = re.match(r"^(-?\d+(?:\.\d+)?)\s*(.*)$", str(ans))
            if m:
                x = float(m.group(1)) if "." in m.group(1) else int(m.group(1))
                unit = m.group(2)
                candidates = [f"{x + 1}{unit}", f"{x - 1}{unit}", f"{x + 2}{unit}", f"{x * 2}{unit}"]
            else:
                candidates = ["Cannot be determined", "None of these", "Data insufficient"]
        for value in candidates:
            text = str(value)
            if text != str(ans) and text not in out:
                out.append(text)
            if len(out) == 3:
                break
    except Exception:
        pass
    while len(out) < 3:
        out.append(f"None of these ({len(out) + 1})")
    return out[:3]


def time_opts(start_hour, minutes, candidates):
    out = []
    for delta in candidates:
        total = start_hour * 60 + delta
        h, m = divmod(total, 60)
        text = f"{h}:{m:02d} a.m."
        if delta != minutes and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def clock_time(start_hour, minutes):
    total = start_hour * 60 + minutes
    h, m = divmod(total, 60)
    return f"{h}:{m:02d} a.m."


# ---------------------------------------------------------------------------
# HCF / LCM builders
# ---------------------------------------------------------------------------

def b_hcf3(a, b, c):
    ans = gcd_all([a, b, c])
    return dict(
        en=f"Find the HCF of {a}, {b} and {c} by prime factorisation.",
        as_=f"{a}, {b} আৰু {c} ৰ গ.সা.গু. মৌলিক উৎপাদক বিশ্লেষণেৰে নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans * 2, ans + 1, ans + 2, ans * 3]),
        exp_en=f"The common prime factors give HCF = {ans}.",
        exp_as=f"সাধাৰণ মৌলিক উৎপাদকবোৰৰ গুণফলেই গ.সা.গু. = {as_digits(ans)}।",
    )


def b_lcm3(a, b, c):
    ans = lcm_all([a, b, c])
    return dict(
        en=f"Find the LCM of {a}, {b} and {c}.",
        as_=f"{a}, {b} আৰু {c} ৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans // 2, ans + 6, ans - 6, ans * 2]),
        exp_en=f"LCM = {ans}, taking the highest power of every prime factor.",
        exp_as=f"প্ৰতিটো মৌলিক উৎপাদকৰ সৰ্বোচ্চ ঘাত লৈ ল.সা.গু. = {as_digits(ans)}।",
    )


def b_hcf_frac(n1, d1, n2, d2):
    ans = Fraction(math.gcd(n1, n2), math.lcm(d1, d2))
    return dict(
        en=f"Find the HCF of the fractions {n1}/{d1} and {n2}/{d2}.",
        as_=f"{n1}/{d1} আৰু {n2}/{d2} ভগ্নাংশ দুটাৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [Fraction(math.lcm(n1, n2), math.gcd(d1, d2)),
                             Fraction(math.gcd(n1, n2), math.gcd(d1, d2)),
                             Fraction(math.lcm(n1, n2), math.lcm(d1, d2))]),
        exp_en="HCF of fractions = HCF of numerators / LCM of denominators.",
        exp_as="ভগ্নাংশৰ গ.সা.গু. = লবসমূহৰ গ.সা.গু. / হৰসমূহৰ ল.সা.গু.।",
    )


def b_lcm_frac(n1, d1, n2, d2):
    ans = Fraction(math.lcm(n1, n2), math.gcd(d1, d2))
    return dict(
        en=f"Find the LCM of the fractions {n1}/{d1} and {n2}/{d2}.",
        as_=f"{n1}/{d1} আৰু {n2}/{d2} ভগ্নাংশ দুটাৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [Fraction(math.gcd(n1, n2), math.lcm(d1, d2)),
                             Fraction(math.lcm(n1, n2), math.lcm(d1, d2)),
                             Fraction(math.gcd(n1, n2), math.gcd(d1, d2))]),
        exp_en="LCM of fractions = LCM of numerators / HCF of denominators.",
        exp_as="ভগ্নাংশৰ ল.সা.গু. = লবসমূহৰ ল.সা.গু. / হৰসমূহৰ গ.সা.গু.।",
    )


def b_other(h, l, x):
    ans = h * l // x
    return dict(
        en=f"The HCF of two numbers is {h} and their LCM is {l}. If one number is {x}, find the other.",
        as_=f"দুটা সংখ্যাৰ গ.সা.গু. {h} আৰু ল.সা.গু. {l}। এটা সংখ্যা {x} হ'লে আনটো নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans + h, ans - h, ans * 2, l // h]),
        exp_en=f"Other number = HCF x LCM / first number = {h} x {l} / {x} = {ans}.",
        exp_as=f"আনটো সংখ্যা = গ.সা.গু. x ল.সা.গু. / প্ৰথম সংখ্যা = {as_digits(h)} x {as_digits(l)} / {as_digits(x)} = {as_digits(ans)}।",
    )


def b_product(h, product):
    ans = product // h
    return dict(
        en=f"The HCF of two numbers is {h} and their product is {product}. Find their LCM.",
        as_=f"দুটা সংখ্যাৰ গ.সা.গু. {h} আৰু গুণফল {product}। ল.সা.গু. নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans + h, ans - h, ans * 2, product]),
        exp_en=f"LCM = product / HCF = {product} / {h} = {ans}.",
        exp_as=f"ল.সা.গু. = গুণফল / গ.সা.গু. = {as_digits(product)} / {as_digits(h)} = {as_digits(ans)}।",
    )


def b_ratio_hcf(r1, r2, h):
    x, y = r1 * h, r2 * h
    ans = math.lcm(x, y)
    return dict(
        en=f"Two numbers are in the ratio {r1}:{r2} and their HCF is {h}. Find their LCM.",
        as_=f"দুটা সংখ্যা {r1}:{r2} অনুপাতত আছে আৰু গ.সা.গু. {h}। ল.সা.গু. নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans // r1, ans // r2, ans + h, x * y]),
        exp_en=f"The numbers are {x} and {y}; LCM = {ans}.",
        exp_as=f"সংখ্যা দুটা {as_digits(x)} আৰু {as_digits(y)}; ল.সা.গু. = {as_digits(ans)}।",
    )


def b_ratio_lcm(r1, r2, l):
    g = l // (r1 * r2)
    x, y = r1 * g, r2 * g
    ans = f"{x} and {y}"
    return dict(
        en=f"Two numbers are in the ratio {r1}:{r2} and their LCM is {l}. Find the numbers.",
        as_=f"দুটা সংখ্যা {r1}:{r2} অনুপাতত আছে আৰু ল.সা.গু. {l}। সংখ্যা দুটা নিৰ্ণয় কৰা।",
        ans=ans,
        distr=pair_opts(ans, [(r1 * l, r2 * l), (r1 * (g + 1), r2 * (g + 1)),
                              (r1 * g + r1, r2 * g + r2)]),
        exp_en=f"HCF = {g}, so the numbers are {x} and {y}.",
        exp_as=f"গ.সা.গু. = {as_digits(g)}, সেয়ে সংখ্যা দুটা {as_digits(x)} আৰু {as_digits(y)}।",
    )


def b_greatest_remainder(a, b, c, r):
    ans = gcd_all([a - r, b - r, c - r])
    return dict(
        en=f"Find the greatest number that divides {a}, {b} and {c}, leaving the same remainder {r} in each case.",
        as_=f"সৰ্বাধিক কোনটো সংখ্যাৰে {a}, {b} আৰু {c} ক ভাগ কৰিলে প্ৰতিটোতে একে ভাগশেষ {r} থাকে?",
        ans=str(ans),
        distr=int_opts(ans, [ans * 2, ans + 2, ans - 2, ans + 1]),
        exp_en=f"Required number = HCF of ({a}-{r}), ({b}-{r}) and ({c}-{r}) = {ans}.",
        exp_as=f"প্ৰয়োজনীয় সংখ্যা = ({as_digits(a)}-{as_digits(r)}), ({as_digits(b)}-{as_digits(r)}) আৰু ({as_digits(c)}-{as_digits(r)}) ৰ গ.সা.গু. = {as_digits(ans)}।",
    )


def b_greatest_remainder_diff(a, b, c, r1, r2, r3):
    ans = gcd_all([a - r1, b - r2, c - r3])
    return dict(
        en=f"Find the greatest number that divides {a}, {b} and {c}, leaving remainders {r1}, {r2} and {r3} respectively.",
        as_=f"সৰ্বাধিক কোনটো সংখ্যাৰে {a}, {b} আৰু {c} ক ভাগ কৰিলে ক্ৰমে {r1}, {r2} আৰু {r3} ভাগশেষ থাকে?",
        ans=str(ans),
        distr=int_opts(ans, [ans * 2, ans + 1, ans - 1, ans + 3]),
        exp_en=f"Required number = HCF of ({a}-{r1}), ({b}-{r2}) and ({c}-{r3}) = {ans}.",
        exp_as=f"প্ৰয়োজনীয় সংখ্যা = ({as_digits(a)}-{as_digits(r1)}), ({as_digits(b)}-{as_digits(r2)}) আৰু ({as_digits(c)}-{as_digits(r3)}) ৰ গ.সা.গু. = {as_digits(ans)}।",
    )


def b_remainder_same(a, b, c, r):
    ans = lcm_all([a, b, c]) + r
    return dict(
        en=f"Find the least number which, when divided by {a}, {b} and {c}, leaves the same remainder {r} in each case.",
        as_=f"আটাইতকৈ সৰু সংখ্যা নিৰ্ণয় কৰা যিটো {a}, {b} আৰু {c} ৰে ভাগ কৰিলে প্ৰতিটোতে একে ভাগশেষ {r} থাকে।",
        ans=str(ans),
        distr=int_opts(ans, [ans - r, ans + r, ans + 1, ans - 1]),
        exp_en=f"Required number = LCM({a},{b},{c}) + {r} = {ans}.",
        exp_as=f"প্ৰয়োজনীয় সংখ্যা = ল.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) + {as_digits(r)} = {as_digits(ans)}।",
    )


def b_least_deficit(a, b, c, d):
    ans = lcm_all([a, b, c]) - d
    return dict(
        en=f"Find the least number which, when divided by {a}, {b} and {c}, leaves remainders {a-d}, {b-d} and {c-d} respectively.",
        as_=f"আটাইতকৈ সৰু সংখ্যা নিৰ্ণয় কৰা যিটো {a}, {b} আৰু {c} ৰে ভাগ কৰিলে ক্ৰমে {a-d}, {b-d} আৰু {c-d} ভাগশেষ থাকে।",
        ans=str(ans),
        distr=int_opts(ans, [ans + d, ans + 1, ans - 1, ans + 2]),
        exp_en=f"Each remainder is short of the divisor by {d}, so the number is LCM({a},{b},{c}) - {d} = {ans}.",
        exp_as=f"প্ৰতিটো ভাগশেষ Divisor তকৈ {as_digits(d)} কম, সেয়ে সংখ্যাটো ল.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) - {as_digits(d)} = {as_digits(ans)}।",
    )


def b_add_divisible(n, a, b):
    l = math.lcm(a, b)
    ans = (-n) % l
    return dict(
        en=f"What is the least number that must be added to {n} so that the sum is exactly divisible by both {a} and {b}?",
        as_=f"{n} ৰ লগত আটাইতকৈ সৰু কোনটো সংখ্যা যোগ কৰিলে যোগফল {a} আৰু {b} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য হ'ব?",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, l - ans, ans + 2, ans + 3]),
        exp_en=f"LCM({a},{b}) = {l}; the remainder of {n} divided by {l} is {n % l}, so add {ans}.",
        exp_as=f"ল.সা.গু.({as_digits(a)},{as_digits(b)}) = {as_digits(l)}; {as_digits(n)} ক {as_digits(l)} ৰে ভাগ কৰিলে {as_digits(n % l)} ভাগশেষ থাকে, সেয়ে {as_digits(ans)} যোগ কৰিব লাগে।",
    )


def b_sub_divisible(n, a, b):
    l = math.lcm(a, b)
    ans = n % l
    return dict(
        en=f"What is the least number that must be subtracted from {n} so that the result is exactly divisible by both {a} and {b}?",
        as_=f"{n} ৰ পৰা আটাইতকৈ সৰু কোনটো সংখ্যা বিয়োগ কৰিলে ফলাফল {a} আৰু {b} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য হ'ব?",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, l - ans, ans + 2, ans + 3]),
        exp_en=f"LCM({a},{b}) = {l}; the remainder is {ans}, so subtract {ans}.",
        exp_as=f"ল.সা.গু.({as_digits(a)},{as_digits(b)}) = {as_digits(l)}; ভাগশেষ {as_digits(ans)}, সেয়ে {as_digits(ans)} বিয়োগ কৰিব লাগে।",
    )


def b_least_square(a, b):
    l = math.lcm(a, b)
    out = l
    p = 2
    n = l
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 2:
            out *= p
        p += 1
    if n > 1:
        out *= n
    return dict(
        en=f"Find the least perfect square that is exactly divisible by both {a} and {b}.",
        as_=f"আটাইতকৈ সৰু পূৰ্ণবৰ্গ নিৰ্ণয় কৰা যিটো {a} আৰু {b} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য।",
        ans=str(out),
        distr=int_opts(out, [out * 2, out // 2, out + 1, out - 1]),
        exp_en=f"LCM = {l}; multiply by the primes with odd powers to get {out}.",
        exp_as=f"ল.সা.গু. = {as_digits(l)}; অযুগ্ম ঘাত থকা মৌলিক উৎপাদকবোৰেৰে পূৰ্ণবৰ্গ কৰিলে {as_digits(out)} পোৱা যায়।",
    )


def b_least_cube(a, b):
    l = math.lcm(a, b)
    out = l
    n = l
    p = 2
    while p * p <= n:
        e = 0
        while n % p == 0:
            n //= p
            e += 1
        if e % 3:
            out *= p ** (3 - e % 3)
        p += 1
    if n > 1:
        out *= n ** 2
    return dict(
        en=f"Find the least perfect cube that is exactly divisible by both {a} and {b}.",
        as_=f"আটাইতকৈ সৰু পূৰ্ণঘন নিৰ্ণয় কৰা যিটো {a} আৰু {b} দুয়োটাই সম্পূৰ্ণৰূপে বিভাজ্য।",
        ans=str(out),
        distr=int_opts(out, [out * 2, out // 2, out + 1, out - 1]),
        exp_en=f"LCM = {l}; raise each prime to the next multiple of 3 to get {out}.",
        exp_as=f"ল.সা.গু. = {as_digits(l)}; প্ৰতিটো মৌলিক উৎপাদকৰ ঘাত 3 ৰ পৰৱৰ্তী গুণিতকলৈ বৃদ্ধি কৰিলে {as_digits(out)} পোৱা যায়।",
    )


def b_pair_count(h, l):
    q = l // h
    ans = 0
    for x in range(1, int(q ** 0.5) + 1):
        if q % x == 0 and math.gcd(x, q // x) == 1:
            ans += 1
    return dict(
        en=f"How many pairs of positive integers have HCF {h} and LCM {l}?",
        as_=f"কিমান যোৰ ধনাত্মক অখণ্ড সংখ্যাৰ গ.সা.গু. {h} আৰু ল.সা.গু. {l}?",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, ans + 2, ans * 2, ans - 1]),
        exp_en=f"Write LCM/HCF = {q}; the answer is half the number of co-prime factor pairs, giving {ans}.",
        exp_as=f"ল.সা.গু./গ.সা.গু. = {as_digits(q)}; সহ-মৌলিক উৎপাদক যোৰৰ সংখ্যাৰ পৰা {as_digits(ans)} পোৱা যায়।",
    )


def b_euclid(a, b):
    ans = math.gcd(a, b)
    return dict(
        en=f"Use Euclid's algorithm to find the HCF of {a} and {b}.",
        as_=f"ইউক্লিডৰ এলগৰিদম ব্যৱহাৰ কৰি {a} আৰু {b} ৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, ans * 2, ans - 1, ans + 3]),
        exp_en=f"Repeated division gives HCF = {ans}.",
        exp_as=f"পুনৰাবৃত্তি বিভাজনে গ.সা.গু. = {as_digits(ans)} দিয়ে।",
    )


def b_coprime(a, b):
    ans = a * b
    return dict(
        en=f"The numbers {a} and {b} are co-prime. What is their LCM?",
        as_=f"{a} আৰু {b} সহ-মৌলিক সংখ্যা। তেওঁলোকৰ ল.সা.গু. কিমান?",
        ans=str(ans),
        distr=int_opts(ans, [a + b, ans // a, ans // b, ans + 1]),
        exp_en=f"For co-prime numbers, LCM = product = {a} x {b} = {ans}.",
        exp_as=f"সহ-মৌলিক সংখ্যাৰ ল.সা.গু. = গুণফল = {as_digits(a)} x {as_digits(b)} = {as_digits(ans)}।",
    )


def _decimal_lcm(vals):
    # Scale to integers, take LCM, then scale back.
    places = max(len(str(v).split(".")[1]) if "." in str(v) else 0 for v in vals)
    scale = 10 ** places
    ints = [int(round(v * scale)) for v in vals]
    return Fraction(math.lcm(*ints), scale)


def _decimal_hcf(vals):
    places = max(len(str(v).split(".")[1]) if "." in str(v) else 0 for v in vals)
    scale = 10 ** places
    ints = [int(round(v * scale)) for v in vals]
    return Fraction(math.gcd(*ints), scale)


def b_dec_lcm(*vals):
    ans = _decimal_lcm(vals)
    return dict(
        en=f"Find the LCM of the decimals {', '.join(str(v) for v in vals)}.",
        as_=f"দশমিক সংখ্যা {', '.join(str(v) for v in vals)} ৰ ল.সা.গু. নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans * 2, ans / 2, ans + Fraction(1, 10)]),
        exp_en=f"Convert to integers, take their LCM and scale back: {fstr(ans)}.",
        exp_as=f"অখণ্ড সংখ্যালৈ ৰূপান্তৰ কৰি ল.সা.গু. লৈ পুনৰ দশমিকলৈ ৰূপান্তৰ কৰিলে {as_digits(fstr(ans))}।",
    )


def b_dec_hcf(*vals):
    ans = _decimal_hcf(vals)
    return dict(
        en=f"Find the HCF of the decimals {', '.join(str(v) for v in vals)}.",
        as_=f"দশমিক সংখ্যা {', '.join(str(v) for v in vals)} ৰ গ.সা.গু. নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans * 2, ans / 2, ans + Fraction(1, 10)]),
        exp_en=f"Convert to integers, take their HCF and scale back: {fstr(ans)}.",
        exp_as=f"অখণ্ড সংখ্যালৈ ৰূপান্তৰ কৰি গ.সা.গু. লৈ পুনৰ দশমিকলৈ ৰূপান্তৰ কৰিলে {as_digits(fstr(ans))}।",
    )


def b_bells(a, b, c):
    minutes = lcm_all([a, b, c])
    ans = clock_time(9, minutes)
    return dict(
        en=f"Three bells ring at intervals of {a}, {b} and {c} minutes. If they ring together at 9:00 a.m., at what time will they next ring together?",
        as_=f"তিনিটা ঘণ্টাই {a}, {b} আৰু {c} মিনিটৰ বিৰতিৰে বাজে। যদি 9:00 বজাত একেলগে বাজে, তেন্তে পুনৰ কেতিয়া একেলগে বাজিব?",
        ans=ans,
        distr=time_opts(9, minutes, [minutes + 2, minutes + 5, minutes + 10, minutes * 2]),
        exp_en=f"They meet after LCM({a},{b},{c}) = {minutes} minutes, i.e. at {ans}.",
        exp_as=f"ল.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) = {as_digits(minutes)} মিনিটৰ পিছত, অৰ্থাৎ {as_digits(ans)} বজাত।",
    )


def b_ribbons(a, b, c):
    ans = gcd_all([a, b, c])
    return dict(
        en=f"Three ribbons of length {a} cm, {b} cm and {c} cm are cut into equal pieces of the greatest possible length. What is the length of each piece?",
        as_=f"{a} ছে.মি., {b} ছে.মি. আৰু {c} ছে.মি. দীঘল তিনিখন ৰিবনক সৰ্বাধিক দীঘল সমান টুকুৰাত কাটিব লাগে। প্ৰতিটো টুকুৰাৰ দীঘ কিমান?",
        ans=f"{ans} cm",
        distr=[f"{ans * 2} cm", f"{ans + 2} cm", f"{ans - 2} cm"],
        exp_en=f"Greatest equal length = HCF({a},{b},{c}) = {ans} cm.",
        exp_as=f"সৰ্বাধিক সমান দীঘ = গ.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) = {as_digits(ans)} ছে.মি.।",
    )


def b_tiles(a, b):
    g = math.gcd(a, b)
    ans = (a * b) // (g * g)
    return dict(
        en=f"A rectangular floor {a} m by {b} m is to be paved with the largest possible square tiles. How many tiles are needed?",
        as_=f"{a} মি x {b} মি rectangular মজিয়া সৰ্বাধিক ডাঙৰ বৰ্গ টাইলৰে বনাব লাগে। কিমান টাইল লাগিব?",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, ans + 2, ans * 2, ans - 1]),
        exp_en=f"Largest tile side = HCF({a},{b}) = {g} m; number of tiles = ({a} x {b}) / {g}^2 = {ans}.",
        exp_as=f"সৰ্বাধিক টাইলৰ বাহু = গ.সা.গু.({as_digits(a)},{as_digits(b)}) = {as_digits(g)} মি; টাইলৰ সংখ্যা = ({as_digits(a)} x {as_digits(b)}) / {as_digits(g)}^2 = {as_digits(ans)}।",
    )


def b_runners(a, b, c):
    ans = lcm_all([a, b, c])
    return dict(
        en=f"Three runners complete a round in {a}, {b} and {c} minutes. If they start together, after how many minutes will they meet again at the starting point?",
        as_=f"তিনিজন দৌৰবিদে এটা পাক ক্ৰমে {a}, {b} আৰু {c} মিনিটত সম্পূৰ্ণ কৰে। একেলগে আৰম্ভ কৰিলে কিমান মিনিটৰ পিছত পুনৰ আৰম্ভণি বিন্দুত লগ পাব?",
        ans=f"{ans} minutes",
        distr=[f"{ans + 1} minutes", f"{ans - 1} minutes", f"{ans * 2} minutes"],
        exp_en=f"They meet after LCM({a},{b},{c}) = {ans} minutes.",
        exp_as=f"ল.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) = {as_digits(ans)} মিনিটৰ পিছত লগ পাব।",
    )


def b_gears(a, b):
    ans = lcm_all([a, b]) // a
    return dict(
        en=f"Two gears with {a} and {b} teeth mesh together. How many turns will the first gear make before both return to their starting position?",
        as_=f"{a} আৰু {b} দাঁত থকা দুটা গিয়াৰ একেলগে ঘূৰে। দুয়োটা পুনৰ আৰম্ভণি অৱস্থালৈ ঘূৰি অহাৰ আগতে প্ৰথম গিয়াৰে কিমান পাক ঘূৰিব?",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, ans - 1, ans * 2, b]),
        exp_en=f"LCM({a},{b}) = {lcm_all([a,b])} teeth; first gear turns = {lcm_all([a,b])}/{a} = {ans}.",
        exp_as=f"ল.সা.গু.({as_digits(a)},{as_digits(b)}) = {as_digits(lcm_all([a,b]))} দাঁত; প্ৰথম গিয়াৰৰ পাক = {as_digits(lcm_all([a,b]))}/{as_digits(a)} = {as_digits(ans)}।",
    )


def b_groups(a, b, c):
    ans = gcd_all([a, b, c])
    return dict(
        en=f"Find the greatest number of students in each group so that {a}, {b} and {c} students can be divided into equal groups with none left over.",
        as_=f"প্ৰতিটো দলত সৰ্বাধিক কিমান ছাত্ৰ থাকিলে {a}, {b} আৰু {c} ছাত্ৰক সমান দলত ভাগ কৰিব পৰা যাব আৰু কোনেও বাকী নাথাকিব?",
        ans=str(ans),
        distr=int_opts(ans, [ans * 2, ans + 1, ans - 1, ans + 2]),
        exp_en=f"Required group size = HCF({a},{b},{c}) = {ans}.",
        exp_as=f"প্ৰয়োজনীয় দলৰ আকাৰ = গ.সা.গু.({as_digits(a)},{as_digits(b)},{as_digits(c)}) = {as_digits(ans)}।",
    )


def b_sum_hcf(h, x, y):
    a, b = h * x, h * y
    ans = f"{a} and {b}"
    return dict(
        en=f"The HCF of two numbers is {h} and their sum is {a+b}. Find the numbers.",
        as_=f"দুটা সংখ্যাৰ গ.সা.গু. {h} আৰু যোগফল {a+b}। সংখ্যা দুটা নিৰ্ণয় কৰা।",
        ans=ans,
        distr=pair_opts(ans, [(a + h, b - h), (a - h, b + h), (a + h, b + h)]),
        exp_en=f"Write the numbers as {h}x and {h}y with x+y = {(a+b)//h}; co-prime x,y give {a} and {b}.",
        exp_as=f"সংখ্যা দুটা {as_digits(h)}x আৰু {as_digits(h)}y ধৰি x+y = {as_digits((a+b)//h)}; সহ-মৌলিক x,y ৰ পৰা {as_digits(a)} আৰু {as_digits(b)} পোৱা যায়।",
    )


def b_diff_hcf(h, x, y):
    a, b = h * x, h * y
    ans = f"{a} and {b}"
    return dict(
        en=f"The HCF of two numbers is {h} and their difference is {b-a}. Find the numbers.",
        as_=f"দুটা সংখ্যাৰ গ.সা.গু. {h} আৰু পাৰ্থক্য {b-a}। সংখ্যা দুটা নিৰ্ণয় কৰা।",
        ans=ans,
        distr=pair_opts(ans, [(a + h, b + h), (a - h, b - h), (a + h, b - h)]),
        exp_en=f"Write the numbers as {h}x and {h}y with y-x = {(b-a)//h}; co-prime x,y give {a} and {b}.",
        exp_as=f"সংখ্যা দুটা {as_digits(h)}x আৰু {as_digits(h)}y ধৰি y-x = {as_digits((b-a)//h)}; সহ-মৌলিক x,y ৰ পৰা {as_digits(a)} আৰু {as_digits(b)} পোৱা যায়।",
    )


def b_three_remainder(a, b, c, r1, r2, r3):
    for n in range(1, 20000):
        if n % a == r1 and n % b == r2 and n % c == r3:
            ans = n
            break
    else:
        raise ValueError("no solution")
    return dict(
        en=f"Find the least positive number which, when divided by {a}, {b} and {c}, leaves remainders {r1}, {r2} and {r3} respectively.",
        as_=f"আটাইতকৈ সৰু ধনাত্মক সংখ্যা নিৰ্ণয় কৰা যিটো {a}, {b} আৰু {c} ৰে ভাগ কৰিলে ক্ৰমে {r1}, {r2} আৰু {r3} ভাগশেষ থাকে।",
        ans=str(ans),
        distr=int_opts(ans, [ans + 1, ans - 1, ans + 2, ans + 3]),
        exp_en=f"Solving the three congruence conditions gives {ans}.",
        exp_as=f"তিনিওটা বিভাজ্যতাৰ চৰ্ত সমাধান কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


HCF_KINDS = {
    "hcf3": (b_hcf3, [(1008, 1260, 1800), (1512, 2016, 2520), (2376, 3168, 3960), (1080, 1440, 1800)]),
    "lcm3": (b_lcm3, [(12, 18, 27), (16, 24, 36), (21, 35, 49), (18, 24, 32)]),
    "hcf_frac": (b_hcf_frac, [(2, 3, 4, 9), (3, 5, 6, 7), (5, 6, 10, 21), (8, 15, 12, 25)]),
    "lcm_frac": (b_lcm_frac, [(3, 8, 5, 12), (3, 5, 5, 8), (2, 3, 4, 9), (5, 6, 10, 21)]),
    "other": (b_other, [(8, 240, 16), (12, 432, 24), (15, 900, 60), (18, 720, 90)]),
    "product": (b_product, [(12, 8640), (15, 2700), (18, 6480), (20, 5600)]),
    "ratio_hcf": (b_ratio_hcf, [(2, 3, 12), (3, 5, 10), (4, 5, 15), (5, 7, 8)]),
    "ratio_lcm": (b_ratio_lcm, [(2, 3, 72), (3, 4, 144), (5, 6, 180), (4, 7, 168)]),
    "greatest_remainder": (b_greatest_remainder, [(76, 116, 136, 6), (80, 116, 164, 8), (132, 192, 252, 12), (95, 145, 195, 5)]),
    "greatest_remainder_diff": (b_greatest_remainder_diff, [(98, 148, 186, 2, 4, 6), (108, 155, 202, 3, 5, 7), (128, 185, 242, 2, 5, 8), (124, 186, 248, 4, 6, 8)]),
    "remainder_same": (b_remainder_same, [(12, 18, 24, 5), (15, 20, 30, 7), (16, 24, 36, 9), (10, 15, 25, 4)]),
    "least_deficit": (b_least_deficit, [(8, 12, 18, 1), (10, 15, 20, 2), (12, 16, 24, 3), (9, 12, 15, 4)]),
    "add_divisible": (b_add_divisible, [(1000, 12, 18), (2000, 15, 20), (1500, 16, 24), (3000, 18, 24)]),
    "sub_divisible": (b_sub_divisible, [(1000, 12, 18), (2000, 15, 20), (1500, 16, 24), (3000, 18, 24)]),
    "least_square": (b_least_square, [(8, 12), (18, 24), (12, 15), (20, 30)]),
    "least_cube": (b_least_cube, [(4, 6), (6, 9), (8, 12), (10, 15)]),
    "pair_count": (b_pair_count, [(6, 120), (10, 900), (12, 432), (15, 900)]),
    "euclid": (b_euclid, [(1071, 462), (1288, 560), (2520, 1848), (4620, 3360)]),
    "coprime": (b_coprime, [(8, 9), (14, 15), (21, 22), (25, 27)]),
    "dec_lcm": (b_dec_lcm, [(0.6, 0.9, 1.2), (0.12, 0.18, 0.24), (0.3, 0.5, 0.7), (0.8, 1.2, 1.6)]),
    "dec_hcf": (b_dec_hcf, [(0.6, 0.9, 1.2), (0.12, 0.18, 0.24), (0.3, 0.5, 0.7), (0.8, 1.2, 1.6)]),
    "bells": (b_bells, [(8, 12, 18), (10, 15, 20), (12, 16, 24), (6, 8, 10)]),
    "ribbons": (b_ribbons, [(42, 56, 70), (36, 60, 84), (45, 75, 105), (48, 72, 120)]),
    "tiles": (b_tiles, [(12, 18), (15, 20), (16, 24), (18, 30)]),
    "runners": (b_runners, [(6, 8, 12), (8, 10, 15), (9, 12, 18), (10, 15, 20)]),
    "gears": (b_gears, [(12, 18), (15, 20), (16, 24), (18, 27)]),
    "groups": (b_groups, [(48, 60, 72), (56, 70, 84), (64, 80, 96), (72, 90, 108)]),
    "sum_hcf": (b_sum_hcf, [(12, 3, 4), (15, 3, 5), (18, 2, 5), (20, 3, 4)]),
    "diff_hcf": (b_diff_hcf, [(12, 3, 4), (15, 3, 5), (18, 2, 5), (20, 3, 4)]),
    "three_remainder": (b_three_remainder, [(3, 4, 5, 2, 3, 4), (5, 7, 9, 1, 3, 5), (4, 6, 8, 1, 3, 5), (6, 8, 10, 3, 5, 7)]),
}


def source_for(kind):
    if kind.startswith(("idx_", "solve_exp", "eval_", "mix_idx", "simplify_power")):
        return SOURCES["exp"]
    if kind.startswith(("sqrt", "cbrt", "simplify_rad", "mul_rad", "div_rad", "add_like", "sub_like", "mult_square", "div_square", "add_square", "sub_square", "unit_square", "unit_cube", "digits_sqrt", "square", "cube", "compare_sqrt", "nested_sqrt", "area_square")):
        return SOURCES["sqrt"] if not kind.startswith(("cbrt", "mult_cube", "div_cube", "add_cube", "sub_cube")) else SOURCES["cbrt"]
    if "frac" in kind or "ratio" in kind or "sum" in kind or "diff" in kind:
        return SOURCES["frac"]
    if "dec" in kind:
        return SOURCES["dec"]
    if kind.startswith("lcm") or kind in {"bells", "runners", "gears", "coprime", "least_square", "least_cube"}:
        return SOURCES["lcm"]
    return SOURCES["hcf"]


def build_bank(topic, kinds):
    items = []
    for kind, (builder, params_list) in kinds.items():
        for params in params_list:
            data = builder(*params)
            data["distr"] = ensure_three(data["ans"], data["distr"])
            data["exp_en"] = data["exp_en"].rstrip() + f" Correct answer: {data['ans']}."
            data["exp_as"] = data["exp_as"].rstrip() + f" শুদ্ধ উত্তৰ: {as_digits(data['ans'])}।"
            item = {
                "q": {"en": data["en"], "as": as_digits(data["as_"])},
                "options": [{"en": data["ans"], "as": as_digits(data["ans"])}]
                + [{"en": x, "as": as_digits(x)} for x in data["distr"]],
                "correct": 0,
                "explanation": {"en": data["exp_en"], "as": as_digits(data["exp_as"])},
                "source": source_for(kind),
                "difficulty": "hard",
                "tags": [topic, kind],
                "_kind": kind,
                "_args": list(params),
            }
            items.append(item)
    # balance keys and assign ids
    out = []
    for i, item in enumerate(items):
        shift = i % 4
        opts = item["options"]
        item["options"] = opts[shift:] + opts[:shift]
        item["correct"] = (4 - shift) % 4
        item["id"] = f"{topic}-{i+1:03d}"
        out.append(item)
    return out


def write_bank(topic, kinds):
    bank = build_bank(topic, kinds)
    if len(bank) != 120:
        raise SystemExit(f"{topic}: expected 120, got {len(bank)}")
    leaf = DATA / topic
    leaf.mkdir(parents=True, exist_ok=True)
    (leaf / "question-001.json").write_text(
        json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    manifest = {
        "leaf": topic,
        "target": 120,
        "items": [
            {"id": q["id"], "kind": q["_kind"], "args": q["_args"], "answer": q["options"][q["correct"]]["en"]}
            for q in bank
        ],
    }
    VERIFY.mkdir(parents=True, exist_ok=True)
    (VERIFY / f"combo-maths-{topic}.json").write_text(
        json.dumps(manifest, ensure_ascii=False, indent=1) + "\n", encoding="utf-8"
    )
    print(f"{topic}: {len(bank)} items")


if __name__ == "__main__":
    write_bank("hcf-lcm", HCF_KINDS)
    write_bank("fractions-decimals", FRAC_KINDS)
    write_bank("square-cube-roots", ROOT_KINDS)
    write_bank("surds-indices", SURD_KINDS)

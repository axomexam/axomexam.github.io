"""Hard fraction/decimal builders for the combo maths bank."""

import itertools
import math
from fractions import Fraction

AS_DIGITS = str.maketrans("0123456789", "0123456789")


def as_digits(value):
    return str(value).translate(AS_DIGITS)


def fstr(value):
    f = Fraction(value)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def fmt_dec(x):
    s = f"{float(x):.10f}".rstrip("0").rstrip(".")
    return s if s not in {"-0", ""} else "0"


def frac_opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = fstr(candidate)
        if text != fstr(ans) and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def dec_opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = fmt_dec(candidate) if isinstance(candidate, (int, float, Fraction)) else str(candidate)
        if text != str(ans) and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def b_frac_add(n1, d1, n2, d2, n3, d3):
    ans = Fraction(n1, d1) + Fraction(n2, d2) + Fraction(n3, d3)
    return dict(
        en=f"Simplify: {n1}/{d1} + {n2}/{d2} + {n3}/{d3}.",
        as_=f"সৰল কৰা: {n1}/{d1} + {n2}/{d2} + {n3}/{d3}।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, ans * 2, Fraction(n1 + n2 + n3, d1 + d2 + d3)]),
        exp_en=f"Take the LCM of the denominators and add: {fstr(ans)}.",
        exp_as=f"হৰসমূহৰ ল.সা.গু. লৈ যোগ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_frac_sub(n1, d1, n2, d2):
    ans = Fraction(n1, d1) - Fraction(n2, d2)
    return dict(
        en=f"Simplify: {n1}/{d1} - {n2}/{d2}.",
        as_=f"সৰল কৰা: {n1}/{d1} - {n2}/{d2}।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, -ans, ans * 2]),
        exp_en=f"Take the LCM of the denominators and subtract: {fstr(ans)}.",
        exp_as=f"হৰসমূহৰ ল.সা.গু. লৈ বিয়োগ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_frac_mul(n1, d1, n2, d2, n3, d3):
    ans = Fraction(n1, d1) * Fraction(n2, d2) * Fraction(n3, d3)
    return dict(
        en=f"Simplify: ({n1}/{d1}) x ({n2}/{d2}) x ({n3}/{d3}).",
        as_=f"সৰল কৰা: ({n1}/{d1}) x ({n2}/{d2}) x ({n3}/{d3})।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans * 2, ans / 2, ans + 1, Fraction(n1 * n2 + n3, d1 * d2 + d3)]),
        exp_en=f"Multiply numerators and denominators, then cancel: {fstr(ans)}.",
        exp_as=f"লব আৰু হৰ গুণ কৰি কাটি দিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_frac_div(n1, d1, n2, d2, n3, d3):
    ans = Fraction(n1, d1) / Fraction(n2, d2) / Fraction(n3, d3)
    return dict(
        en=f"Simplify: ({n1}/{d1}) / ({n2}/{d2}) / ({n3}/{d3}).",
        as_=f"সৰল কৰা: ({n1}/{d1}) / ({n2}/{d2}) / ({n3}/{d3})।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans * 2, ans / 2, 1 / ans, ans + 1]),
        exp_en=f"Invert the divisors and multiply: {fstr(ans)}.",
        exp_as=f"ভাজকবোৰ ওলোটা কৰি গুণ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_complex_frac(n1, d1, n2, d2, n3, d3):
    ans = (Fraction(n1, d1) + Fraction(n2, d2)) / Fraction(n3, d3)
    return dict(
        en=f"Simplify: ({n1}/{d1} + {n2}/{d2}) / ({n3}/{d3}).",
        as_=f"সৰল কৰা: ({n1}/{d1} + {n2}/{d2}) / ({n3}/{d3})।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans * 2, ans / 2, ans + 1, 1 / ans]),
        exp_en=f"First add the numerator, then multiply by the reciprocal: {fstr(ans)}.",
        exp_as=f"প্ৰথম লব যোগ কৰি তাৰ পিছত ওলোটা হৰৰে গুণ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_mixed_op(a, b, c, d, e, f):
    x = Fraction(a * d + b, d)
    y = Fraction(c * f + e, f)
    ans = x + y
    return dict(
        en=f"Simplify: {a} {b}/{d} + {c} {e}/{f}.",
        as_=f"সৰল কৰা: {a} {b}/{d} + {c} {e}/{f}।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, ans * 2, Fraction(a + c, d + f)]),
        exp_en=f"Convert to improper fractions and add: {fstr(ans)}.",
        exp_as=f"অশুদ্ধ ভগ্নাংশলৈ ৰূপান্তৰ কৰি যোগ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def _rec_frac(prefix, rep):
    p = int(prefix) if prefix else 0
    den = (10 ** len(prefix)) * (10 ** len(rep) - 1)
    num = int(str(prefix) + str(rep)) - p
    return Fraction(num, den)


def b_rec_to_frac(rep):
    ans = _rec_frac("", rep)
    return dict(
        en=f"Express the recurring decimal 0.{rep}... as a fraction in lowest terms.",
        as_=f"পুনৰাবৃত্তি দশমিক 0.{rep}... ক ন্যূনতম ৰূপত ভগ্নাংশলৈ ৰূপান্তৰ কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [Fraction(int(rep), 10 ** len(rep)), Fraction(int(rep), 9 * 10 ** len(rep)), ans + 1]),
        exp_en=f"Let x = 0.{rep}...; then 10^{len(rep)}x - x gives {fstr(ans)}.",
        exp_as=f"x = 0.{rep}... ধৰি 10^{len(rep)}x - x কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_mixed_rec_to_frac(prefix, rep):
    ans = _rec_frac(prefix, rep)
    return dict(
        en=f"Express the recurring decimal 0.{prefix}{rep}... as a fraction in lowest terms.",
        as_=f"পুনৰাবৃত্তি দশমিক 0.{prefix}{rep}... ক ন্যূনতম ৰূপত ভগ্নাংশলৈ ৰূপান্তৰ কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [Fraction(int(prefix + rep), 10 ** len(prefix + rep)), ans + 1, ans - 1]),
        exp_en=f"Subtract the non-repeating part and divide by 9s and 0s: {fstr(ans)}.",
        exp_as=f"অপুনৰাবৃত্তি অংশ বিয়োগ কৰি 9 আৰু 0 ৰে হৰ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_to_decimal(n, d):
    ans = fmt_dec(Fraction(n, d))
    return dict(
        en=f"Express the fraction {n}/{d} as a decimal.",
        as_=f"{n}/{d} ভগ্নাংশক দশমিকত প্ৰকাশ কৰা।",
        ans=ans,
        distr=dec_opts(ans, [fmt_dec(Fraction(n, d) + 0.1), fmt_dec(Fraction(n, d) - 0.1), fmt_dec(Fraction(n, d) * 2)]),
        exp_en=f"Divide {n} by {d} to get {ans}.",
        exp_as=f"{as_digits(n)} ক {as_digits(d)} ৰে ভাগ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_frac_to_rec_decimal(n, d, rep):
    ans = f"0.{rep}..."
    return dict(
        en=f"Express the fraction {n}/{d} as a recurring decimal.",
        as_=f"{n}/{d} ভগ্নাংশক পুনৰাবৃত্তি দশমিকত প্ৰকাশ কৰা।",
        ans=ans,
        distr=[f"0.{rep}{rep}...", f"0.{int(rep) + 1}...", f"0.{rep}5..."],
        exp_en=f"Long division repeats the digit {rep}, so the decimal is {ans}.",
        exp_as=f"দীঘল বিভাজনত {as_digits(rep)} পুনৰাবৃত্তি হয়, সেয়ে দশমিক {as_digits(ans)}।",
    )


def b_compare_frac(n1, d1, n2, d2):
    a, b = Fraction(n1, d1), Fraction(n2, d2)
    ans = ">" if a > b else "<" if a < b else "="
    return dict(
        en=f"Compare the fractions {n1}/{d1} and {n2}/{d2}. Which relation is correct?",
        as_=f"{n1}/{d1} আৰু {n2}/{d2} ভগ্নাংশ দুটা তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        ans=ans,
        distr=["<", ">", "="],
        exp_en=f"Cross-multiply: {n1} x {d2} {'>' if a > b else '<' if a < b else '='} {n2} x {d1}, so {ans}.",
        exp_as=f"ক্ৰছ-গুণ কৰিলে {as_digits(n1)} x {as_digits(d2)} {'>' if a > b else '<' if a < b else '='} {as_digits(n2)} x {as_digits(d1)}, সেয়ে {ans}।",
    )


def b_order_frac(n1, d1, n2, d2, n3, d3):
    vals = [Fraction(n1, d1), Fraction(n2, d2), Fraction(n3, d3)]
    order = sorted(vals)
    labels = [fstr(v) for v in vals]
    ans = " < ".join(fstr(v) for v in order)
    wrong = [x for x in (" < ".join(p) for p in itertools.permutations(labels)) if x != ans][:3]
    return dict(
        en=f"Arrange the fractions {n1}/{d1}, {n2}/{d2} and {n3}/{d3} in ascending order.",
        as_=f"{n1}/{d1}, {n2}/{d2} আৰু {n3}/{d3} ভগ্নাংশক ঊৰ্ধ্বক্ৰমত সজাই লিখা।",
        ans=ans,
        distr=wrong,
        exp_en=f"Convert to decimals or like fractions; ascending order is {ans}.",
        exp_as=f"দশমিক বা সমান হৰলৈ ৰূপান্তৰ কৰিলে ঊৰ্ধ্বক্ৰম {as_digits(ans)}।",
    )


def b_between_frac(n1, d1, n2, d2):
    a, b = Fraction(n1, d1), Fraction(n2, d2)
    mid = (a + b) / 2
    ans = fstr(mid)
    return dict(
        en=f"Which of the following fractions lies between {n1}/{d1} and {n2}/{d2}?",
        as_=f"তলৰ কোনটো ভগ্নাংশ {n1}/{d1} আৰু {n2}/{d2} ৰ মাজত আছে?",
        ans=ans,
        distr=frac_opts(ans, [a - Fraction(1, 10), b + Fraction(1, 10), (a + b) * 2]),
        exp_en=f"The midpoint is ({fstr(a)} + {fstr(b)})/2 = {ans}.",
        exp_as=f"মধ্যবিন্দু = ({as_digits(fstr(a))} + {as_digits(fstr(b))})/2 = {as_digits(ans)}।",
    )


def b_reciprocal_mixed(a, b, d):
    f = Fraction(a * d + b, d)
    ans = fstr(1 / f)
    return dict(
        en=f"What is the reciprocal of the mixed number {a} {b}/{d}?",
        as_=f"{a} {b}/{d} মিশ্ৰ সংখ্যাৰ প্ৰতিলোম কিমান?",
        ans=ans,
        distr=frac_opts(ans, [fstr(f), fstr(-f), fstr(1 / f + 1)]),
        exp_en=f"{a} {b}/{d} = {fstr(f)}; reciprocal = {ans}.",
        exp_as=f"{as_digits(a)} {as_digits(b)}/{as_digits(d)} = {as_digits(fstr(f))}; প্ৰতিলোম = {as_digits(ans)}।",
    )


def b_frac_of(n, d, total):
    ans = Fraction(n, d) * total
    return dict(
        en=f"What is {n}/{d} of {total}?",
        as_=f"{total} ৰ {n}/{d} কিমান?",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, Fraction(total, n * d)]),
        exp_en=f"({n}/{d}) x {total} = {fstr(ans)}.",
        exp_as=f"({as_digits(n)}/{as_digits(d)}) x {as_digits(total)} = {as_digits(fstr(ans))}।",
    )


def b_remaining_frac(n1, d1, n2, d2, total):
    left = Fraction(total) * (1 - Fraction(n1, d1)) * (1 - Fraction(n2, d2))
    return dict(
        en=f"A man spends {n1}/{d1} of Rs {total} and then {n2}/{d2} of the remainder. How much money is left?",
        as_=f"এজন মানুহে {total} টকাৰ {n1}/{d1} খৰচ কৰি বাকী থকা ধনৰ {n2}/{d2} খৰচ কৰে। তেওঁৰ ওচৰত কিমান ধন বাকী থাকিব?",
        ans=f"Rs {fstr(left)}",
        distr=[f"Rs {fstr(left + 1)}", f"Rs {fstr(left - 1)}", f"Rs {fstr(left * 2)}"],
        exp_en=f"Remaining = {total} x (1 - {n1}/{d1}) x (1 - {n2}/{d2}) = Rs {fstr(left)}.",
        exp_as=f"বাকী = {as_digits(total)} x (1 - {as_digits(n1)}/{as_digits(d1)}) x (1 - {as_digits(n2)}/{as_digits(d2)}) = {as_digits(fstr(left))} টকা।",
    )


def b_dec_add_sub(a, b, c):
    ans = fmt_dec(a + b - c)
    return dict(
        en=f"Evaluate: {fmt_dec(a)} + {fmt_dec(b)} - {fmt_dec(c)}.",
        as_=f"মান নিৰ্ণয় কৰা: {fmt_dec(a)} + {fmt_dec(b)} - {fmt_dec(c)}।",
        ans=ans,
        distr=dec_opts(ans, [a + b + c, a - b - c, a + b - c + 0.1]),
        exp_en=f"Align the decimal points and compute: {ans}.",
        exp_as=f"দশমিক বিন্দু মিলাই হিচাপ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_dec_mul(a, b):
    ans = fmt_dec(a * b)
    return dict(
        en=f"Evaluate: {fmt_dec(a)} x {fmt_dec(b)}.",
        as_=f"মান নিৰ্ণয় কৰা: {fmt_dec(a)} x {fmt_dec(b)}।",
        ans=ans,
        distr=dec_opts(ans, [a * b * 10, a * b / 10, a + b]),
        exp_en=f"Multiply ignoring the decimal, then place the decimal point: {ans}.",
        exp_as=f"দশমিক নধৰি গুণ কৰি পিছত দশমিক বিন্দু স্থাপন কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_dec_div(a, b):
    ans = fmt_dec(a / b)
    return dict(
        en=f"Evaluate: {fmt_dec(a)} / {fmt_dec(b)}.",
        as_=f"মান নিৰ্ণয় কৰা: {fmt_dec(a)} / {fmt_dec(b)}।",
        ans=ans,
        distr=dec_opts(ans, [a * b, b / a, a / b + 0.1]),
        exp_en=f"Shift the decimal point in both numbers and divide: {ans}.",
        exp_as=f"দুয়োটা সংখ্যাত দশমিক বিন্দু স্থানান্তৰ কৰি ভাগ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_dec_to_frac(a):
    s = fmt_dec(a)
    places = len(s.split(".")[1]) if "." in s else 0
    ans = Fraction(int(round(a * 10 ** places)), 10 ** places)
    return dict(
        en=f"Express the decimal {s} as a fraction in lowest terms.",
        as_=f"{s} দশমিকক ন্যূনতম ৰূপত ভগ্নাংশলৈ ৰূপান্তৰ কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [Fraction(int(round(a * 100)), 100), ans + 1, ans - 1]),
        exp_en=f"Write over 10^{places} and cancel: {fstr(ans)}.",
        exp_as=f"10^{places} ৰ ওপৰত লিখি কাটি দিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_order_dec(a, b, c):
    vals = sorted([a, b, c])
    labels = [fmt_dec(v) for v in [a, b, c]]
    ans = " < ".join(fmt_dec(v) for v in vals)
    wrong = [x for x in (" < ".join(p) for p in itertools.permutations(labels)) if x != ans][:3]
    return dict(
        en=f"Arrange the decimals {fmt_dec(a)}, {fmt_dec(b)} and {fmt_dec(c)} in ascending order.",
        as_=f"{fmt_dec(a)}, {fmt_dec(b)} আৰু {fmt_dec(c)} দশমিকক ঊৰ্ধ্বক্ৰমত সজাই লিখা।",
        ans=ans,
        distr=wrong,
        exp_en=f"Compare place values; ascending order is {ans}.",
        exp_as=f"স্থানীয় মান তুলনা কৰিলে ঊৰ্ধ্বক্ৰম {as_digits(ans)}।",
    )


def b_dec_cmp(a, b):
    ans = ">" if a > b else "<" if a < b else "="
    return dict(
        en=f"Compare the decimals {fmt_dec(a)} and {fmt_dec(b)}. Which relation is correct?",
        as_=f"{fmt_dec(a)} আৰু {fmt_dec(b)} দশমিক তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        ans=ans,
        distr=["<", ">", "="],
        exp_en=f"Compare digit by digit; the correct relation is {ans}.",
        exp_as=f"অংক অনুসৰি তুলনা কৰিলে শুদ্ধ সম্পৰ্ক {ans}।",
    )


def b_terminating(n, d, n2, d2, n3, d3, n4, d4):
    def terminates(x, y):
        g = math.gcd(x, y)
        y //= g
        while y % 2 == 0:
            y //= 2
        while y % 5 == 0:
            y //= 5
        return y == 1

    opts = [f"{n}/{d}", f"{n2}/{d2}", f"{n3}/{d3}", f"{n4}/{d4}"]
    good = [o for o, (x, y) in zip(opts, [(n, d), (n2, d2), (n3, d3), (n4, d4)]) if terminates(x, y)]
    ans = good[0]
    return dict(
        en=f"Which of these fractions has a terminating decimal: {', '.join(opts)}?",
        as_=f"এই ভগ্নাংশবোৰৰ কোনটোৰ দশমিক প্ৰকাশ সমাপ্ত হয়: {', '.join(opts)}?",
        ans=ans,
        distr=[o for o in opts if o != ans][:3],
        exp_en=f"{ans} has a denominator with only 2 and 5 as prime factors, so it terminates.",
        exp_as=f"{as_digits(ans)} ৰ হৰত কেৱল 2 আৰু 5 মৌলিক উৎপাদক আছে, সেয়ে দশমিক সমাপ্ত হয়।",
    )


def b_frac_equation(n1, d1, n2, d2):
    ans = Fraction(n2, d2) - Fraction(n1, d1)
    return dict(
        en=f"Solve for x: x + {n1}/{d1} = {n2}/{d2}.",
        as_=f"x ৰ বাবে সমাধান কৰা: x + {n1}/{d1} = {n2}/{d2}।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, Fraction(n1 + n2, d1 + d2)]),
        exp_en=f"x = {n2}/{d2} - {n1}/{d1} = {fstr(ans)}.",
        exp_as=f"x = {as_digits(n2)}/{as_digits(d2)} - {as_digits(n1)}/{as_digits(d1)} = {as_digits(fstr(ans))}।",
    )


def b_proportion_frac(n1, d1, n2, d2):
    ans = Fraction(n1, d1) * d2 / n2
    return dict(
        en=f"Find x if {n1}/{d1} : x = {n2}/{d2}.",
        as_=f"{n1}/{d1} : x = {n2}/{d2} হ'লে x নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, Fraction(n1 * n2, d1 * d2)]),
        exp_en=f"Cross-multiply: x = ({n1}/{d1}) x ({d2}/{n2}) = {fstr(ans)}.",
        exp_as=f"ক্ৰছ-গুণ কৰিলে x = ({as_digits(n1)}/{as_digits(d1)}) x ({as_digits(d2)}/{as_digits(n2)}) = {as_digits(fstr(ans))}।",
    )


def b_frac_of_frac(n1, d1, n2, d2):
    ans = Fraction(n1, d1) * Fraction(n2, d2)
    return dict(
        en=f"What is {n1}/{d1} of {n2}/{d2}?",
        as_=f"{n2}/{d2} ৰ {n1}/{d1} কিমান?",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, Fraction(n1 + n2, d1 + d2)]),
        exp_en=f"Multiply the two fractions: {fstr(ans)}.",
        exp_as=f"দুয়োটা ভগ্নাংশ গুণ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_mixed_number_ops(a, b, d, c, e, f):
    x = Fraction(a * d + b, d)
    y = Fraction(c * f + e, f)
    ans = x - y
    return dict(
        en=f"Simplify: {a} {b}/{d} - {c} {e}/{f}.",
        as_=f"সৰল কৰা: {a} {b}/{d} - {c} {e}/{f}।",
        ans=fstr(ans),
        distr=frac_opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"Convert to improper fractions and subtract: {fstr(ans)}.",
        exp_as=f"অশুদ্ধ ভগ্নাংশলৈ ৰূপান্তৰ কৰি বিয়োগ কৰিলে {as_digits(fstr(ans))} পোৱা যায়।",
    )


def b_decimal_expression(a, b, c):
    ans = fmt_dec(a * b + c)
    return dict(
        en=f"Evaluate: {fmt_dec(a)} x {fmt_dec(b)} + {fmt_dec(c)}.",
        as_=f"মান নিৰ্ণয় কৰা: {fmt_dec(a)} x {fmt_dec(b)} + {fmt_dec(c)}।",
        ans=ans,
        distr=dec_opts(ans, [a * b - c, a + b + c, a * b + c + 0.1]),
        exp_en=f"Multiply first, then add: {ans}.",
        exp_as=f"প্ৰথম গুণ কৰি তাৰ পিছত যোগ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_word_share(total, n1, d1, n2, d2):
    first = Fraction(total) * Fraction(n1, d1)
    second = Fraction(total) * Fraction(n2, d2)
    left = total - first - second
    return dict(
        en=f"A sum of Rs {total} is divided between A and B in the ratio {n1}:{n2}. What is B's share?",
        as_=f"{total} টকা A আৰু B ৰ মাজত {n1}:{n2} অনুপাতত ভাগ কৰা হ'ল। B ৰ অংশ কিমান?",
        ans=f"Rs {fstr(second)}",
        distr=[f"Rs {fstr(first)}", f"Rs {fstr(left)}", f"Rs {fstr(second + 100)}"],
        exp_en=f"B's share = {total} x {n2}/({n1}+{n2}) = Rs {fstr(second)}.",
        exp_as=f"B ৰ অংশ = {as_digits(total)} x {as_digits(n2)}/({as_digits(n1)}+{as_digits(n2)}) = {as_digits(fstr(second))} টকা।",
    )


FRAC_KINDS = {
    "frac_add": (b_frac_add, [(1, 2, 2, 3, 3, 4), (3, 4, 5, 6, 7, 8), (2, 3, 4, 5, 5, 6), (5, 6, 7, 9, 11, 18)]),
    "frac_sub": (b_frac_sub, [(7, 8, 3, 5), (9, 10, 5, 6), (11, 12, 7, 9), (13, 15, 5, 7)]),
    "frac_mul": (b_frac_mul, [(3, 5, 10, 9, 2, 3), (4, 7, 21, 8, 5, 6), (5, 8, 12, 15, 3, 4), (7, 9, 18, 21, 2, 5)]),
    "frac_div": (b_frac_div, [(3, 4, 9, 16, 2, 3), (5, 6, 10, 21, 7, 9), (2, 3, 4, 5, 8, 15), (7, 8, 14, 15, 3, 4)]),
    "complex_frac": (b_complex_frac, [(1, 2, 1, 3, 1, 4), (2, 3, 3, 4, 5, 6), (3, 5, 7, 10, 2, 5), (5, 6, 7, 12, 3, 4)]),
    "mixed_op": (b_mixed_op, [(2, 3, 5, 1, 1, 2), (3, 2, 7, 2, 3, 4), (4, 5, 9, 3, 1, 3), (5, 1, 6, 2, 5, 8)]),
    "rec_to_frac": (b_rec_to_frac, [("3",), ("6",), ("27",), ("45",)]),
    "mixed_rec_to_frac": (b_mixed_rec_to_frac, [("1", "6"), ("2", "3"), ("0", "27"), ("1", "45")]),
    "to_decimal": (b_to_decimal, [(3, 8), (9, 16), (7, 20), (11, 25)]),
    "frac_to_rec_decimal": (b_frac_to_rec_decimal, [(1, 3, "3"), (2, 3, "6"), (1, 7, "142857"), (5, 11, "45")]),
    "compare_frac": (b_compare_frac, [(3, 4, 5, 7), (7, 9, 5, 6), (8, 11, 7, 10), (11, 13, 9, 11)]),
    "order_frac": (b_order_frac, [(2, 3, 3, 5, 5, 8), (3, 4, 4, 5, 7, 9), (5, 6, 7, 9, 8, 11), (7, 8, 9, 10, 11, 13)]),
    "between_frac": (b_between_frac, [(2, 3, 3, 4), (3, 5, 2, 3), (5, 8, 3, 4), (7, 10, 4, 5)]),
    "reciprocal_mixed": (b_reciprocal_mixed, [(2, 3, 5), (3, 2, 7), (4, 5, 9), (5, 1, 6)]),
    "frac_of": (b_frac_of, [(3, 5, 250), (4, 7, 420), (5, 8, 640), (7, 12, 720)]),
    "remaining_frac": (b_remaining_frac, [(2, 5, 1, 3, 1200), (3, 7, 1, 2, 2100), (1, 4, 2, 3, 1800), (2, 3, 1, 4, 2400)]),
    "dec_add_sub": (b_dec_add_sub, [(12.45, 7.8, 3.25), (9.06, 4.7, 2.16), (15.75, 8.9, 4.65), (21.3, 14.85, 6.45)]),
    "dec_mul": (b_dec_mul, [(2.5, 1.6), (0.75, 0.4), (3.2, 2.25), (1.25, 0.08)]),
    "dec_div": (b_dec_div, [(4.5, 0.9), (7.2, 0.8), (6.25, 2.5), (9.6, 1.2)]),
    "dec_to_frac": (b_dec_to_frac, [(0.375,), (0.625,), (0.1875,), (2.75,)]),
    "frac_to_dec": (b_to_decimal, [(7, 8), (13, 16), (9, 40), (17, 25)]),
    "order_dec": (b_order_dec, [(0.3, 0.29, 0.301), (0.45, 0.405, 0.5), (1.2, 1.19, 1.201), (0.07, 0.007, 0.7)]),
    "dec_cmp": (b_dec_cmp, [(0.7, 0.68), (0.45, 0.5), (1.09, 1.1), (0.303, 0.33)]),
    "terminating": (b_terminating, [(3, 8, 5, 12, 7, 15, 2, 9), (7, 16, 5, 6, 4, 9, 11, 15), (3, 20, 2, 7, 5, 9, 7, 12), (9, 25, 5, 18, 3, 14, 7, 15)]),
    "frac_equation": (b_frac_equation, [(2, 3, 7, 8), (3, 5, 9, 10), (5, 6, 11, 12), (7, 9, 13, 15)]),
    "proportion_frac": (b_proportion_frac, [(2, 3, 4, 5), (3, 5, 6, 7), (5, 8, 10, 9), (7, 9, 14, 15)]),
    "frac_of_frac": (b_frac_of_frac, [(2, 3, 3, 4), (3, 5, 5, 6), (4, 7, 7, 8), (5, 9, 9, 10)]),
    "mixed_number_ops": (b_mixed_number_ops, [(5, 2, 3, 2, 1, 4), (7, 3, 5, 3, 1, 2), (8, 5, 6, 4, 2, 3), (9, 1, 4, 5, 3, 8)]),
    "decimal_expression": (b_decimal_expression, [(1.5, 2.4, 0.6), (2.25, 1.6, 0.8), (3.2, 0.75, 1.4), (4.5, 1.2, 2.7)]),
    "word_share": (b_word_share, [(1200, 2, 5, 3, 5), (2100, 3, 7, 4, 7), (1800, 1, 4, 3, 4), (2400, 5, 12, 7, 12)]),
}

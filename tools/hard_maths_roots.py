"""Hard square-root / cube-root builders for the combo maths bank."""

import math
from fractions import Fraction

AS_DIGITS = str.maketrans("0123456789", "0123456789")


def as_digits(value):
    return str(value).translate(AS_DIGITS)


def fstr(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def fmt_dec(x):
    s = f"{float(x):.10f}".rstrip("0").rstrip(".")
    return s if s not in {"-0", ""} else "0"


def opts(ans, candidates):
    out = []
    for candidate in candidates:
        text = str(candidate)
        if text != str(ans) and text not in out:
            out.append(text)
        if len(out) == 3:
            break
    return out


def rad_parts(n):
    """Return (outside, inside) with n = outside^2 * inside."""
    outside = 1
    inside = n
    p = 2
    while p * p <= inside:
        while inside % (p * p) == 0:
            inside //= p * p
            outside *= p
        p += 1
    return outside, inside


def rad_text(outside, inside):
    if inside == 1:
        return str(outside)
    if outside == 1:
        return f"√{inside}"
    return f"{outside}√{inside}"


def b_sqrt_perfect(n):
    ans = math.isqrt(n)
    return dict(
        en=f"Find the square root of {n}.",
        as_=f"{n} ৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2, ans * 2]),
        exp_en=f"{ans}^2 = {n}, so √{n} = {ans}.",
        exp_as=f"{as_digits(ans)}^2 = {as_digits(n)}, সেয়ে √{as_digits(n)} = {as_digits(ans)}।",
    )


def b_sqrt_prime(n):
    ans = math.isqrt(n)
    return dict(
        en=f"Find √{n} by prime factorisation.",
        as_=f"মৌলিক উৎপাদক বিশ্লেষণেৰে √{n} নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2, ans * 2]),
        exp_en=f"Pairing equal prime factors gives √{n} = {ans}.",
        exp_as=f"সমান মৌলিক উৎপাদক যোৰ কৰিলে √{as_digits(n)} = {as_digits(ans)}।",
    )


def b_sqrt_frac(n, d):
    ans = Fraction(math.isqrt(n), math.isqrt(d))
    return dict(
        en=f"Find the square root of the fraction {n}/{d}.",
        as_=f"{n}/{d} ভগ্নাংশৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=opts(fstr(ans), [fstr(ans + 1), fstr(ans - 1), fstr(ans * 2)]),
        exp_en=f"√{n}/√{d} = {math.isqrt(n)}/{math.isqrt(d)} = {fstr(ans)}.",
        exp_as=f"√{as_digits(n)}/√{as_digits(d)} = {as_digits(math.isqrt(n))}/{as_digits(math.isqrt(d))} = {as_digits(fstr(ans))}।",
    )


def b_sqrt_dec(x):
    ans = fmt_dec(math.sqrt(x))
    return dict(
        en=f"Find the square root of {fmt_dec(x)}.",
        as_=f"{fmt_dec(x)} ৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        ans=ans,
        distr=opts(ans, [fmt_dec(float(ans) + 0.1), fmt_dec(float(ans) - 0.1), fmt_dec(float(ans) * 2)]),
        exp_en=f"√{fmt_dec(x)} = {ans}.",
        exp_as=f"√{as_digits(fmt_dec(x))} = {as_digits(ans)}।",
    )


def b_cbrt_perfect(n):
    ans = round(n ** (1 / 3))
    return dict(
        en=f"Find the cube root of {n}.",
        as_=f"{n} ৰ ঘনমূল নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2, ans * 2]),
        exp_en=f"{ans}^3 = {n}, so ∛{n} = {ans}.",
        exp_as=f"{as_digits(ans)}^3 = {as_digits(n)}, সেয়ে ∛{as_digits(n)} = {as_digits(ans)}।",
    )


def b_cbrt_frac(n, d):
    a, b = round(n ** (1 / 3)), round(d ** (1 / 3))
    ans = Fraction(a, b)
    return dict(
        en=f"Find the cube root of the fraction {n}/{d}.",
        as_=f"{n}/{d} ভগ্নাংশৰ ঘনমূল নিৰ্ণয় কৰা।",
        ans=fstr(ans),
        distr=opts(fstr(ans), [fstr(ans + 1), fstr(ans - 1), fstr(ans * 2)]),
        exp_en=f"∛{n}/∛{d} = {a}/{b} = {fstr(ans)}.",
        exp_as=f"∛{as_digits(n)}/∛{as_digits(d)} = {as_digits(a)}/{as_digits(b)} = {as_digits(fstr(ans))}।",
    )


def b_cbrt_dec(x):
    ans = fmt_dec(round(x ** (1 / 3), 2))
    return dict(
        en=f"Find the cube root of {fmt_dec(x)} (correct to two decimal places).",
        as_=f"{fmt_dec(x)} ৰ ঘনমূল নিৰ্ণয় কৰা (দুই দশমিক স্থানলৈ শুদ্ধ)।",
        ans=ans,
        distr=opts(ans, [fmt_dec(float(ans) + 0.1), fmt_dec(float(ans) - 0.1), fmt_dec(float(ans) * 2)]),
        exp_en=f"∛{fmt_dec(x)} ≈ {ans}.",
        exp_as=f"∛{as_digits(fmt_dec(x))} ≈ {as_digits(ans)}।",
    )


def b_simplify_rad(n):
    out, inside = rad_parts(n)
    ans = rad_text(out, inside)
    return dict(
        en=f"Write √{n} in its simplest radical form.",
        as_=f"√{n} ক সৰলতম কৰণী ৰূপত লিখা।",
        ans=ans,
        distr=opts(ans, [f"√{n}", rad_text(out + 1, inside), rad_text(out, inside * 2)]),
        exp_en=f"√{n} = {ans}.",
        exp_as=f"√{as_digits(n)} = {as_digits(ans)}।",
    )


def b_mul_rad(a, b):
    prod = a * b
    root = math.isqrt(prod)
    ans = str(root) if root * root == prod else f"√{prod}"
    return dict(
        en=f"Evaluate: √{a} x √{b}.",
        as_=f"মান নিৰ্ণয় কৰা: √{a} x √{b}।",
        ans=ans,
        distr=opts(ans, [f"{prod}", f"√{a + b}", f"{a}√{b}"]),
        exp_en=f"√{a} x √{b} = √{a * b}.",
        exp_as=f"√{as_digits(a)} x √{as_digits(b)} = √{as_digits(a * b)}।",
    )


def b_div_rad(a, b):
    q = a // b
    root = math.isqrt(q)
    ans = str(root) if root * root == q else f"√{q}"
    return dict(
        en=f"Evaluate: √{a} / √{b}.",
        as_=f"মান নিৰ্ণয় কৰা: √{a} / √{b}।",
        ans=ans,
        distr=opts(ans, [f"√{a - b}", f"{q}", f"√{a * b}"]),
        exp_en=f"√{a} / √{b} = √{a // b}.",
        exp_as=f"√{as_digits(a)} / √{as_digits(b)} = √{as_digits(a // b)}।",
    )


def b_add_like_rad(a, b, n):
    ans = rad_text(a + b, n)
    return dict(
        en=f"Combine the like surds: {a}√{n} + {b}√{n}.",
        as_=f"সদৃশ কৰণী একত্ৰিত কৰা: {a}√{n} + {b}√{n}।",
        ans=ans,
        distr=opts(ans, [rad_text(a * b, n), rad_text(a + b, n * 2), f"{a + b}√{n * 2}"]),
        exp_en=f"Add the coefficients: ({a}+{b})√{n} = {ans}.",
        exp_as=f"সহগ যোগ কৰা: ({as_digits(a)}+{as_digits(b)})√{as_digits(n)} = {as_digits(ans)}।",
    )


def b_sub_like_rad(a, b, n):
    ans = rad_text(a - b, n)
    return dict(
        en=f"Combine the like surds: {a}√{n} - {b}√{n}.",
        as_=f"সদৃশ কৰণী একত্ৰিত কৰা: {a}√{n} - {b}√{n}।",
        ans=ans,
        distr=opts(ans, [rad_text(a + b, n), rad_text(abs(a - b), n * 2), f"{a - b}√{n * 2}"]),
        exp_en=f"Subtract the coefficients: ({a}-{b})√{n} = {ans}.",
        exp_as=f"সহগ বিয়োগ কৰা: ({as_digits(a)}-{as_digits(b)})√{as_digits(n)} = {as_digits(ans)}।",
    )


def _square_factor_needed(n):
    out = 1
    m = n
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e % 2:
            out *= p
        p += 1
    if m > 1:
        out *= m
    return out


def b_mult_square(n):
    ans = _square_factor_needed(n)
    return dict(
        en=f"What is the least number by which {n} must be multiplied so that the product is a perfect square?",
        as_=f"{n} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে গুণ কৰিলে গুণফল পূৰ্ণবৰ্গ হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"Multiply by {ans} to make every prime exponent even.",
        exp_as=f"প্ৰতিটো মৌলিক উৎপাদকৰ ঘাত যুগ্ম কৰিবলৈ {as_digits(ans)} ৰে গুণ কৰিব লাগে।",
    )


def b_div_square(n):
    ans = _square_factor_needed(n)
    return dict(
        en=f"What is the least number by which {n} must be divided so that the quotient is a perfect square?",
        as_=f"{n} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে ভাগ কৰিলে ভাগফল পূৰ্ণবৰ্গ হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"Divide by {ans} to remove the unpaired prime factors.",
        exp_as=f"অযুগ্ম মৌলিক উৎপাদক আঁতৰাবলৈ {as_digits(ans)} ৰে ভাগ কৰিব লাগে।",
    )


def b_add_square(n):
    ans = math.isqrt(n) + 1
    ans = ans * ans - n
    return dict(
        en=f"Find the least number to be added to {n} so that the sum is a perfect square.",
        as_=f"{n} ৰ লগত আটাইতকৈ সৰু কোনটো সংখ্যা যোগ কৰিলে যোগফল পূৰ্ণবৰ্গ হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2]),
        exp_en=f"The next square is {math.isqrt(n) + 1}^2 = {(math.isqrt(n) + 1) ** 2}; add {ans}.",
        exp_as=f"পৰৱৰ্তী পূৰ্ণবৰ্গ {as_digits(math.isqrt(n) + 1)}^2 = {as_digits((math.isqrt(n) + 1) ** 2)}; {as_digits(ans)} যোগ কৰিব লাগে।",
    )


def b_sub_square(n):
    ans = n - math.isqrt(n) ** 2
    return dict(
        en=f"Find the least number to be subtracted from {n} so that the result is a perfect square.",
        as_=f"{n} ৰ পৰা আটাইতকৈ সৰু কোনটো সংখ্যা বিয়োগ কৰিলে ফলাফল পূৰ্ণবৰ্গ হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2]),
        exp_en=f"The largest square below {n} is {math.isqrt(n)}^2 = {math.isqrt(n) ** 2}; subtract {ans}.",
        exp_as=f"{as_digits(n)} তকৈ সৰু সৰ্বাধিক পূৰ্ণবৰ্গ {as_digits(math.isqrt(n))}^2 = {as_digits(math.isqrt(n) ** 2)}; {as_digits(ans)} বিয়োগ কৰিব লাগে।",
    )


def _cube_factor_needed(n):
    out = 1
    m = n
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e % 3:
            out *= p ** (3 - e % 3)
        p += 1
    if m > 1:
        out *= m * m
    return out


def b_mult_cube(n):
    ans = _cube_factor_needed(n)
    return dict(
        en=f"What is the least number by which {n} must be multiplied so that the product is a perfect cube?",
        as_=f"{n} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে গুণ কৰিলে গুণফল পূৰ্ণঘন হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"Multiply by {ans} to make every prime exponent a multiple of 3.",
        exp_as=f"প্ৰতিটো মৌলিক উৎপাদকৰ ঘাত 3 ৰ গুণিতক কৰিবলৈ {as_digits(ans)} ৰে গুণ কৰিব লাগে।",
    )


def _cube_divisor(n):
    out = 1
    m = n
    p = 2
    while p * p <= m:
        e = 0
        while m % p == 0:
            m //= p
            e += 1
        if e % 3:
            out *= p ** (e % 3)
        p += 1
    if m > 1:
        out *= m
    return out


def b_div_cube(n):
    ans = _cube_divisor(n)
    return dict(
        en=f"What is the least number by which {n} must be divided so that the quotient is a perfect cube?",
        as_=f"{n} ক আটাইতকৈ সৰু কোনটো সংখ্যাৰে ভাগ কৰিলে ভাগফল পূৰ্ণঘন হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"Divide by {ans} to remove the prime powers not divisible by 3.",
        exp_as=f"3 ৰে বিভাজ্য নহয় এনে মৌলিক ঘাত আঁতৰাবলৈ {as_digits(ans)} ৰে ভাগ কৰিব লাগে।",
    )


def b_add_cube(n):
    r = round(n ** (1 / 3))
    while r ** 3 <= n:
        r += 1
    ans = r ** 3 - n
    return dict(
        en=f"Find the least number to be added to {n} so that the sum is a perfect cube.",
        as_=f"{n} ৰ লগত আটাইতকৈ সৰু কোনটো সংখ্যা যোগ কৰিলে যোগফল পূৰ্ণঘন হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2]),
        exp_en=f"The next cube is {r}^3 = {r ** 3}; add {ans}.",
        exp_as=f"পৰৱৰ্তী পূৰ্ণঘন {as_digits(r)}^3 = {as_digits(r ** 3)}; {as_digits(ans)} যোগ কৰিব লাগে।",
    )


def b_sub_cube(n):
    r = round(n ** (1 / 3))
    while r ** 3 > n:
        r -= 1
    ans = n - r ** 3
    return dict(
        en=f"Find the least number to be subtracted from {n} so that the result is a perfect cube.",
        as_=f"{n} ৰ পৰা আটাইতকৈ সৰু কোনটো সংখ্যা বিয়োগ কৰিলে ফলাফল পূৰ্ণঘন হ'ব?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2]),
        exp_en=f"The largest cube below {n} is {r}^3 = {r ** 3}; subtract {ans}.",
        exp_as=f"{as_digits(n)} তকৈ সৰু সৰ্বাধিক পূৰ্ণঘন {as_digits(r)}^3 = {as_digits(r ** 3)}; {as_digits(ans)} বিয়োগ কৰিব লাগে।",
    )


def b_unit_square(n):
    ans = (n % 10) ** 2 % 10
    return dict(
        en=f"What is the unit digit of the square of {n}?",
        as_=f"{n} ৰ বৰ্গৰ একক অংক কিমান?",
        ans=str(ans),
        distr=opts(ans, [(ans + 1) % 10, (ans + 2) % 10, (ans + 3) % 10]),
        exp_en=f"The unit digit of {n} is {n % 10}; its square ends in {ans}.",
        exp_as=f"{as_digits(n)} ৰ একক অংক {as_digits(n % 10)}; তাৰ বৰ্গই {as_digits(ans)} ত শেষ হয়।",
    )


def b_unit_cube(n):
    ans = (n % 10) ** 3 % 10
    return dict(
        en=f"What is the unit digit of the cube of {n}?",
        as_=f"{n} ৰ ঘনৰ একক অংক কিমান?",
        ans=str(ans),
        distr=opts(ans, [(ans + 1) % 10, (ans + 2) % 10, (ans + 3) % 10]),
        exp_en=f"The unit digit of {n} is {n % 10}; its cube ends in {ans}.",
        exp_as=f"{as_digits(n)} ৰ একক অংক {as_digits(n % 10)}; তাৰ ঘনই {as_digits(ans)} ত শেষ হয়।",
    )


def b_digits_sqrt(n):
    ans = len(str(math.isqrt(n)))
    return dict(
        en=f"How many digits are there in the square root of {n}?",
        as_=f"{n} ৰ বৰ্গমূলত কিমান অংক আছে?",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans + 2]),
        exp_en=f"√{n} = {math.isqrt(n)}, which has {ans} digits.",
        exp_as=f"√{as_digits(n)} = {as_digits(math.isqrt(n))}, য'ত {as_digits(ans)} অংক আছে।",
    )


def b_square5(n):
    ans = n * n
    return dict(
        en=f"Find {n}^2 using the ending-in-5 shortcut.",
        as_=f"5 ত শেষ হোৱা চুটি নিয়মেৰে {n}^2 নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + 10, ans - 10, ans + 100]),
        exp_en=f"{n}^2 = {n // 10} x {n // 10 + 1} followed by 25 = {ans}.",
        exp_as=f"{as_digits(n)}^2 = {as_digits(n // 10)} x {as_digits(n // 10 + 1)} ৰ পিছত 25 = {as_digits(ans)}।",
    )


def b_square_near(n, base):
    ans = n * n
    return dict(
        en=f"Find {n}^2 using the base {base}.",
        as_=f"{base} ভিত্তি ব্যৱহাৰ কৰি {n}^2 নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + base, ans - base, ans + 2 * base]),
        exp_en=f"{n} = {base} {'+' if n >= base else '-'} {abs(n - base)}; apply the identity to get {ans}.",
        exp_as=f"{as_digits(n)} = {as_digits(base)} {'+' if n >= base else '-'} {as_digits(abs(n - base))}; অভেদ প্ৰয়োগ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_cube_near(n):
    ans = n ** 3
    return dict(
        en=f"Find {n}^3.",
        as_=f"{n}^3 নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + n * n, ans - n * n, ans + n]),
        exp_en=f"{n}^3 = {n} x {n} x {n} = {ans}.",
        exp_as=f"{as_digits(n)}^3 = {as_digits(n)} x {as_digits(n)} x {as_digits(n)} = {as_digits(ans)}।",
    )


def b_compare_sqrt(a, b):
    ans = ">" if a > b else "<" if a < b else "="
    return dict(
        en=f"Compare √{a} and √{b}. Which relation is correct?",
        as_=f"√{a} আৰু √{b} তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        ans=ans,
        distr=["<", ">", "="],
        exp_en=f"Since {a} {'>' if a > b else '<' if a < b else '='} {b}, √{a} {ans} √{b}.",
        exp_as=f"{as_digits(a)} {'>' if a > b else '<' if a < b else '='} {as_digits(b)} হোৱাৰ বাবে √{as_digits(a)} {ans} √{as_digits(b)}।",
    )


def b_nested_sqrt(m, n):
    # sqrt(m + n + 2 sqrt(mn)) = sqrt(m) + sqrt(n)
    a, b = math.isqrt(m), math.isqrt(n)
    ans = str(a + b)
    return dict(
        en=f"Find the square root of {m + n} + 2√{m * n}.",
        as_=f"{m + n} + 2√{m * n} ৰ বৰ্গমূল নিৰ্ণয় কৰা।",
        ans=ans,
        distr=[str(a - b), str(a + b + 1), str(a * b)],
        exp_en=f"The expression is (√{m} + √{n})^2 = ({a}+{b})^2, so the root is {ans}.",
        exp_as=f"প্ৰকাশটো (√{as_digits(m)} + √{as_digits(n)})^2, সেয়ে মূল {as_digits(ans)}।",
    )


def b_sqrt_identity(a, b):
    ans = str(math.isqrt(a) + math.isqrt(b))
    return dict(
        en=f"Simplify: √({a + b} + 2√{a * b}).",
        as_=f"সৰল কৰা: √({a + b} + 2√{a * b})।",
        ans=ans,
        distr=[str(math.isqrt(a) - math.isqrt(b)), str(a + b), str(a * b)],
        exp_en=f"The expression is (√{a} + √{b})^2, so the root is {ans}.",
        exp_as=f"প্ৰকাশটো (√{as_digits(a)} + √{as_digits(b)})^2, সেয়ে মূল {as_digits(ans)}।",
    )


def b_area_square(side):
    ans = side * side
    return dict(
        en=f"The side of a square is {side} m. Find its area.",
        as_=f"এটা বৰ্গৰ বাহু {side} মি। তাৰ কালি নিৰ্ণয় কৰা।",
        ans=f"{ans} sq m",
        distr=[f"{ans + side} sq m", f"{ans - side} sq m", f"{4 * side} sq m"],
        exp_en=f"Area = side^2 = {side}^2 = {ans} sq m.",
        exp_as=f"কালি = বাহু^2 = {as_digits(side)}^2 = {as_digits(ans)} বৰ্গ মি।",
    )


ROOT_KINDS = {
    "sqrt_perfect": (b_sqrt_perfect, [(1849,), (2401,), (4096,), (5625,)]),
    "sqrt_prime": (b_sqrt_prime, [(1296,), (2025,), (3136,), (4624,)]),
    "sqrt_frac": (b_sqrt_frac, [(49, 64), (121, 144), (169, 196), (225, 256)]),
    "sqrt_dec": (b_sqrt_dec, [(0.64,), (1.44,), (2.25,), (6.25,)]),
    "cbrt_perfect": (b_cbrt_perfect, [(1728,), (3375,), (5832,), (9261,)]),
    "cbrt_frac": (b_cbrt_frac, [(8, 27), (64, 125), (216, 343), (512, 729)]),
    "cbrt_dec": (b_cbrt_dec, [(0.729,), (1.728,), (3.375,), (4.913,)]),
    "simplify_rad": (b_simplify_rad, [(72,), (108,), (180,), (252,)]),
    "mul_rad": (b_mul_rad, [(18, 8), (12, 27), (32, 50), (45, 20)]),
    "div_rad": (b_div_rad, [(243, 3), (175, 7), (288, 2), (392, 8)]),
    "add_like_rad": (b_add_like_rad, [(3, 5, 2), (4, 6, 3), (5, 7, 5), (6, 9, 7)]),
    "sub_like_rad": (b_sub_like_rad, [(9, 4, 3), (11, 5, 2), (13, 6, 5), (15, 7, 6)]),
    "mult_square": (b_mult_square, [(72,), (108,), (180,), (252,)]),
    "div_square": (b_div_square, [(72,), (108,), (180,), (252,)]),
    "add_square": (b_add_square, [(1500,), (2100,), (3200,), (4500,)]),
    "sub_square": (b_sub_square, [(1500,), (2100,), (3200,), (4500,)]),
    "mult_cube": (b_mult_cube, [(72,), (108,), (180,), (252,)]),
    "div_cube": (b_div_cube, [(72,), (108,), (180,), (252,)]),
    "add_cube": (b_add_cube, [(2000,), (3000,), (5000,), (7000,)]),
    "sub_cube": (b_sub_cube, [(2000,), (3000,), (5000,), (7000,)]),
    "unit_square": (b_unit_square, [(123,), (247,), (356,), (489,)]),
    "unit_cube": (b_unit_cube, [(123,), (247,), (356,), (489,)]),
    "digits_sqrt": (b_digits_sqrt, [(1521,), (10201,), (998001,), (1234321,)]),
    "square5": (b_square5, [(35,), (45,), (65,), (85,)]),
    "square_near": (b_square_near, [(98, 100), (102, 100), (97, 100), (103, 100)]),
    "cube_near": (b_cube_near, [(12,), (15,), (18,), (21,)]),
    "compare_sqrt": (b_compare_sqrt, [(7, 5), (11, 13), (17, 15), (21, 19)]),
    "nested_sqrt": (b_nested_sqrt, [(9, 4), (16, 9), (25, 16), (36, 25)]),
    "sqrt_identity": (b_sqrt_identity, [(4, 25), (9, 49), (16, 81), (25, 121)]),
    "area_square": (b_area_square, [(12,), (15,), (18,), (21,)]),
}

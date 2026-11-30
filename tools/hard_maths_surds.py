"""Hard surd / indices builders for the combo maths bank."""

import itertools
import math

AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def as_digits(value):
    return str(value).translate(AS_DIGITS)


def fstr(value):
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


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


def b_idx_mul(a, m, n):
    ans = a ** (m + n)
    return dict(
        en=f"Simplify: {a}^{m} x {a}^{n}.",
        as_=f"সৰল কৰা: {a}^{m} x {a}^{n}।",
        ans=str(ans),
        distr=opts(ans, [a ** (m * n), a ** (m - n), a ** m + a ** n]),
        exp_en=f"Add the exponents: {a}^{m}+{n} = {a}^{m+n} = {ans}.",
        exp_as=f"ঘাত যোগ কৰা: {as_digits(a)}^{as_digits(m)}+{as_digits(n)} = {as_digits(a)}^{as_digits(m+n)} = {as_digits(ans)}।",
    )


def b_idx_div(a, m, n):
    ans = a ** (m - n)
    return dict(
        en=f"Simplify: {a}^{m} / {a}^{n}.",
        as_=f"সৰল কৰা: {a}^{m} / {a}^{n}।",
        ans=str(ans),
        distr=opts(ans, [a ** (m + n), a ** (n - m), a ** (m * n)]),
        exp_en=f"Subtract the exponents: {a}^{m}-{n} = {a}^{m-n} = {ans}.",
        exp_as=f"ঘাত বিয়োগ কৰা: {as_digits(a)}^{as_digits(m)}-{as_digits(n)} = {as_digits(a)}^{as_digits(m-n)} = {as_digits(ans)}।",
    )


def b_idx_pow(a, m, n):
    ans = a ** (m * n)
    return dict(
        en=f"Simplify: ({a}^{m})^{n}.",
        as_=f"সৰল কৰা: ({a}^{m})^{n}।",
        ans=str(ans),
        distr=opts(ans, [a ** (m + n), a ** (m * n) + a, a ** m * n]),
        exp_en=f"Multiply the exponents: {a}^{m} x {n} = {a}^{m*n} = {ans}.",
        exp_as=f"ঘাত গুণ কৰা: {as_digits(a)}^{as_digits(m)} x {as_digits(n)} = {as_digits(a)}^{as_digits(m*n)} = {as_digits(ans)}।",
    )


def b_idx_neg(a, n):
    ans = f"1/{a ** n}"
    return dict(
        en=f"Find the value of {a}^(-{n}).",
        as_=f"{a}^(-{n}) ৰ মান নিৰ্ণয় কৰা।",
        ans=ans,
        distr=[f"-{a ** n}", f"{a ** n}", f"1/{a ** (n + 1)}"],
        exp_en=f"a^(-n) = 1/a^n, so {a}^(-{n}) = 1/{a ** n}.",
        exp_as=f"a^(-n) = 1/a^n, সেয়ে {as_digits(a)}^{as_digits(-n)} = 1/{as_digits(a ** n)}।",
    )


def b_idx_frac(a, m, n):
    ans = round(a ** (m / n))
    return dict(
        en=f"Evaluate: {a}^({m}/{n}).",
        as_=f"মান নিৰ্ণয় কৰা: {a}^({m}/{n})।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"{a}^({m}/{n}) = ({a}^{1/n})^{m} = {ans}.",
        exp_as=f"{as_digits(a)}^{as_digits(m)}/{as_digits(n)} = ({as_digits(a)}^{as_digits(1)}/{as_digits(n)})^{as_digits(m)} = {as_digits(ans)}।",
    )


def b_idx_zero(a, b):
    ans = 1 + 1
    return dict(
        en=f"Find the value of {a}^0 + {b}^0.",
        as_=f"{a}^0 + {b}^0 ৰ মান নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [0, a + b, 1]),
        exp_en="Any non-zero number to the power 0 is 1, so the sum is 2.",
        exp_as="শূন্য নহয় যিকোনো সংখ্যাৰ ঘাত ০ হ'লে মান ১, সেয়ে যোগফল ২।",
    )


def b_solve_exp(a, x):
    ans = a ** x
    return dict(
        en=f"Find x if {a}^x = {ans}.",
        as_=f"{a}^x = {ans} হ'লে x নিৰ্ণয় কৰা।",
        ans=str(x),
        distr=opts(x, [x + 1, x - 1, x + 2]),
        exp_en=f"{ans} = {a}^{x}, so x = {x}.",
        exp_as=f"{as_digits(ans)} = {as_digits(a)}^{as_digits(x)}, সেয়ে x = {as_digits(x)}।",
    )


def b_eval_two(a, m, b, n):
    ans = a ** m + b ** n
    return dict(
        en=f"Evaluate: {a}^{m} + {b}^{n}.",
        as_=f"মান নিৰ্ণয় কৰা: {a}^{m} + {b}^{n}।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, a ** m * b ** n]),
        exp_en=f"{a}^{m} = {a ** m} and {b}^{n} = {b ** n}; sum = {ans}.",
        exp_as=f"{as_digits(a)}^{as_digits(m)} = {as_digits(a ** m)} আৰু {as_digits(b)}^{as_digits(n)} = {as_digits(b ** n)}; যোগফল = {as_digits(ans)}।",
    )


def b_mix_idx(a, m, n, p):
    ans = a ** (m + n - p)
    return dict(
        en=f"Simplify: ({a}^{m} x {a}^{n}) / {a}^{p}.",
        as_=f"সৰল কৰা: ({a}^{m} x {a}^{n}) / {a}^{p}।",
        ans=str(ans),
        distr=opts(ans, [a ** (m + n + p), a ** (m - n - p), a ** (m * n - p)]),
        exp_en=f"Add and subtract exponents: {a}^{m}+{n}-{p} = {a}^{m+n-p} = {ans}.",
        exp_as=f"ঘাত যোগ আৰু বিয়োগ কৰা: {as_digits(a)}^{as_digits(m)}+{as_digits(n)}-{as_digits(p)} = {as_digits(a)}^{as_digits(m+n-p)} = {as_digits(ans)}।",
    )


def b_simplify_surd(n):
    out, inside = rad_parts(n)
    ans = rad_text(out, inside)
    return dict(
        en=f"Simplify the surd √{n}.",
        as_=f"√{n} কৰণী সৰল কৰা।",
        ans=ans,
        distr=opts(ans, [f"√{n}", rad_text(out + 1, inside), rad_text(out, inside * 2)]),
        exp_en=f"√{n} = {ans}.",
        exp_as=f"√{as_digits(n)} = {as_digits(ans)}।",
    )


def b_add_surds(a, b, n):
    ans = rad_text(a + b, n)
    return dict(
        en=f"Simplify: {a}√{n} + {b}√{n}.",
        as_=f"সৰল কৰা: {a}√{n} + {b}√{n}।",
        ans=ans,
        distr=opts(ans, [rad_text(a * b, n), rad_text(a + b, n * 2), f"{a + b}√{n * 2}"]),
        exp_en=f"Add coefficients: ({a}+{b})√{n} = {ans}.",
        exp_as=f"সহগ যোগ কৰা: ({as_digits(a)}+{as_digits(b)})√{as_digits(n)} = {as_digits(ans)}।",
    )


def b_sub_surds(a, b, n):
    ans = rad_text(a - b, n)
    return dict(
        en=f"Simplify: {a}√{n} - {b}√{n}.",
        as_=f"সৰল কৰা: {a}√{n} - {b}√{n}।",
        ans=ans,
        distr=opts(ans, [rad_text(a + b, n), rad_text(abs(a - b), n * 2), f"{a - b}√{n * 2}"]),
        exp_en=f"Subtract coefficients: ({a}-{b})√{n} = {ans}.",
        exp_as=f"সহগ বিয়োগ কৰা: ({as_digits(a)}-{as_digits(b)})√{as_digits(n)} = {as_digits(ans)}।",
    )


def b_mul_surds(a, m, b, n):
    out, inside = rad_parts(m * n)
    ans = rad_text(a * b * out, inside)
    return dict(
        en=f"Simplify: {a}√{m} x {b}√{n}.",
        as_=f"সৰল কৰা: {a}√{m} x {b}√{n}।",
        ans=ans,
        distr=opts(ans, [f"{a * b}√{m * n}", rad_text(a * b, m + n), f"{a + b}√{m * n}"]),
        exp_en=f"Multiply coefficients and radicands, then simplify: {ans}.",
        exp_as=f"সহগ আৰু কৰণী গুণ কৰি সৰল কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_div_surds(a, m, b, n):
    out, inside = rad_parts(m // n)
    ans = rad_text(a * out // b, inside) if (a * out) % b == 0 else f"{a}/{b}√{m // n}"
    return dict(
        en=f"Simplify: {a}√{m} / {b}√{n}.",
        as_=f"সৰল কৰা: {a}√{m} / {b}√{n}।",
        ans=ans,
        distr=opts(ans, [f"{a * b}√{m // n}", rad_text(a, m // n), f"{a}/{b}√{m * n}"]),
        exp_en=f"Divide coefficients and radicands, then simplify: {ans}.",
        exp_as=f"সহগ আৰু কৰণী ভাগ কৰি সৰল কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_rationalize_mono(k, a):
    g = math.gcd(k, a)
    k2, a2 = k // g, a // g
    if a2 == 1:
        ans = str(k2)
    elif k2 == 1:
        ans = f"√{a2}"
    else:
        ans = f"{k2}√{a2}/{a2}"
    return dict(
        en=f"Rationalise the denominator: {k}/√{a}.",
        as_=f"হৰ কৰণীমুক্ত কৰা: {k}/√{a}।",
        ans=ans,
        distr=[f"{k}√{a}", f"√{a}/{k}", f"{k}/{a}"],
        exp_en=f"Multiply numerator and denominator by √{a}: {ans}.",
        exp_as=f"লব আৰু হৰ √{as_digits(a)} ৰে গুণ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_rationalize_bino(a, b):
    ans = f"(√{a} - √{b})/{a - b}"
    return dict(
        en=f"Rationalise the denominator: 1/(√{a} + √{b}).",
        as_=f"হৰ কৰণীমুক্ত কৰা: 1/(√{a} + √{b})।",
        ans=ans,
        distr=[f"(√{a} + √{b})/{a - b}", f"1/(√{a} - √{b})", f"(√{a} - √{b})/{a + b}"],
        exp_en=f"Multiply by the conjugate (√{a} - √{b}); the denominator becomes {a - b}.",
        exp_as=f"সংযুক্ত (√{as_digits(a)} - √{as_digits(b)}) ৰে গুণ কৰিলে হৰ {as_digits(a - b)} হয়।",
    )


def b_rationalize_diff(a, b):
    ans = f"(√{a} + √{b})/{a - b}"
    return dict(
        en=f"Remove the surd from the denominator of 1/(√{a} - √{b}).",
        as_=f"1/(√{a} - √{b}) ৰ হৰৰ পৰা কৰণী আঁতৰোৱা।",
        ans=ans,
        distr=[f"(√{a} - √{b})/{a - b}", f"1/(√{a} + √{b})", f"(√{a} + √{b})/{a + b}"],
        exp_en=f"Multiply by the conjugate (√{a} + √{b}); the denominator becomes {a - b}.",
        exp_as=f"সংযুক্ত (√{as_digits(a)} + √{as_digits(b)}) ৰে গুণ কৰিলে হৰ {as_digits(a - b)} হয়।",
    )


def b_cmp_surds(a, b, c, d):
    left, right = a * a * b, c * c * d
    ans = ">" if left > right else "<" if left < right else "="
    return dict(
        en=f"Compare {a}√{b} and {c}√{d}. Which relation is correct?",
        as_=f"{a}√{b} আৰু {c}√{d} তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        ans=ans,
        distr=["<", ">", "="],
        exp_en=f"Square both: {left} {'>' if left > right else '<' if left < right else '='} {right}, so {ans}.",
        exp_as=f"দুয়োটাৰ বৰ্গ কৰিলে {as_digits(left)} {'>' if left > right else '<' if left < right else '='} {as_digits(right)}, সেয়ে {ans}।",
    )


def b_order_surds(a, b, c, d, e, f):
    vals = [(a * a * b, f"{a}√{b}"), (c * c * d, f"{c}√{d}"), (e * e * f, f"{e}√{f}")]
    order = sorted(vals)
    labels = [x[1] for x in vals]
    ans = " < ".join(x[1] for x in order)
    wrong = [x for x in (" < ".join(p) for p in itertools.permutations(labels)) if x != ans][:3]
    return dict(
        en=f"Arrange {a}√{b}, {c}√{d} and {e}√{f} in ascending order.",
        as_=f"{a}√{b}, {c}√{d} আৰু {e}√{f} ক ঊৰ্ধ্বক্ৰমত সজাই লিখা।",
        ans=ans,
        distr=wrong,
        exp_en=f"Square each surd and compare: {ans}.",
        exp_as=f"প্ৰতিটো কৰণীৰ বৰ্গ কৰি তুলনা কৰিলে {as_digits(ans)}।",
    )


def b_nested(m, n):
    a, b = math.isqrt(m), math.isqrt(n)
    ans = str(a + b)
    return dict(
        en=f"Simplify: √({m + n} + 2√{m * n}).",
        as_=f"সৰল কৰা: √({m + n} + 2√{m * n})।",
        ans=ans,
        distr=[str(a - b), str(a + b + 1), str(a * b)],
        exp_en=f"The expression is (√{m} + √{n})^2 = ({a}+{b})^2, so the root is {ans}.",
        exp_as=f"প্ৰকাশটো (√{as_digits(m)} + √{as_digits(n)})^2, সেয়ে মূল {as_digits(ans)}।",
    )


def b_identity_surd(a, b):
    ans = a - b
    return dict(
        en=f"Simplify: (√{a} + √{b})(√{a} - √{b}).",
        as_=f"সৰল কৰা: (√{a} + √{b})(√{a} - √{b})।",
        ans=str(ans),
        distr=opts(ans, [a + b, b - a, a * b]),
        exp_en=f"(x+y)(x-y) = x^2 - y^2 = {a} - {b} = {ans}.",
        exp_as=f"(x+y)(x-y) = x^2 - y^2 = {as_digits(a)} - {as_digits(b)} = {as_digits(ans)}।",
    )


def b_rat_sum(a):
    num, den = 2, a - 1
    g = math.gcd(num, den)
    num, den = num // g, den // g
    if den == 1:
        ans = f"{num}√{a}" if num != 1 else f"√{a}"
    else:
        ans = f"{num}√{a}/{den}" if num != 1 else f"√{a}/{den}"
    return dict(
        en=f"Simplify: 1/(√{a} + 1) + 1/(√{a} - 1).",
        as_=f"সৰল কৰা: 1/(√{a} + 1) + 1/(√{a} - 1)।",
        ans=ans,
        distr=[f"2√{a}/{a + 1}", f"2/({a} - 1)", f"√{a}/{a - 1}"],
        exp_en=f"Common denominator gives 2√{a}/({a}-1).",
        exp_as=f"সাধাৰণ হৰ লৈ {as_digits(2)}√{as_digits(a)}/({as_digits(a)}-{as_digits(1)}) পোৱা যায়।",
    )


def b_x_plus_recip(a, b):
    # x = a + sqrt(b), x + 1/x = 2a when (a+sqrt(b))(a-sqrt(b)) = 1
    ans = 2 * a
    return dict(
        en=f"If x = {a} + √{b} and ({a} + √{b})({a} - √{b}) = 1, find x + 1/x.",
        as_=f"যদি x = {a} + √{b} আৰু ({a} + √{b})({a} - √{b}) = 1, তেন্তে x + 1/x নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, a]),
        exp_en=f"1/x = {a} - √{b}; adding gives {ans}.",
        exp_as=f"1/x = {as_digits(a)} - √{as_digits(b)}; যোগ কৰিলে {as_digits(ans)} পোৱা যায়।",
    )


def b_x_sq_plus_recip_sq(a):
    ans = 4 * a * a - 2
    return dict(
        en=f"If x + 1/x = {2 * a}, find x^2 + 1/x^2.",
        as_=f"যদি x + 1/x = {2 * a}, তেন্তে x^2 + 1/x^2 নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [4 * a * a, ans + 2, ans - 2]),
        exp_en=f"x^2 + 1/x^2 = (x + 1/x)^2 - 2 = {4 * a * a} - 2 = {ans}.",
        exp_as=f"x^2 + 1/x^2 = (x + 1/x)^2 - 2 = {as_digits(4 * a * a)} - 2 = {as_digits(ans)}।",
    )


def b_x_cube_plus_recip_cube(a):
    s = 2 * a
    ans = s ** 3 - 3 * s
    return dict(
        en=f"If x + 1/x = {s}, find x^3 + 1/x^3.",
        as_=f"যদি x + 1/x = {s}, তেন্তে x^3 + 1/x^3 নিৰ্ণয় কৰা।",
        ans=str(ans),
        distr=opts(ans, [s ** 3, ans + 3 * s, ans - 3 * s]),
        exp_en=f"x^3 + 1/x^3 = (x + 1/x)^3 - 3(x + 1/x) = {ans}.",
        exp_as=f"x^3 + 1/x^3 = (x + 1/x)^3 - 3(x + 1/x) = {as_digits(ans)}।",
    )


def b_find_a_b(a, b):
    # (sqrt(a)+sqrt(b))^2 = (a+b) + 2 sqrt(ab)
    p, q, r = a + b, 2, a * b
    return dict(
        en=f"If (√{a} + √{b})^2 = p + q√r, find p + q.",
        as_=f"যদি (√{a} + √{b})^2 = p + q√r, তেন্তে p + q নিৰ্ণয় কৰা।",
        ans=str(p + q),
        distr=opts(p + q, [p, q, p + r]),
        exp_en=f"(√{a}+√{b})^2 = {p} + 2√{r}, so p+q = {p}+2 = {p + q}.",
        exp_as=f"(√{as_digits(a)}+√{as_digits(b)})^2 = {as_digits(p)} + 2√{as_digits(r)}, সেয়ে p+q = {as_digits(p)}+2 = {as_digits(p + q)}।",
    )


def b_eval_frac_exp(a, m, n, b, p, q):
    ans = round(a ** (m / n)) + round(b ** (p / q))
    return dict(
        en=f"Evaluate: {a}^({m}/{n}) + {b}^({p}/{q}).",
        as_=f"মান নিৰ্ণয় কৰা: {a}^({m}/{n}) + {b}^({p}/{q})।",
        ans=str(ans),
        distr=opts(ans, [ans + 1, ans - 1, ans * 2]),
        exp_en=f"{a}^({m}/{n}) = {round(a ** (m / n))} and {b}^({p}/{q}) = {round(b ** (p / q))}; sum = {ans}.",
        exp_as=f"{as_digits(a)}^{as_digits(m)}/{as_digits(n)} = {as_digits(round(a ** (m / n)))} আৰু {as_digits(b)}^{as_digits(p)}/{as_digits(q)} = {as_digits(round(b ** (p / q)))}; যোগফল = {as_digits(ans)}।",
    )


def b_eval_neg_frac(a, m, n):
    ans = f"1/{round(a ** (m / n))}"
    return dict(
        en=f"Find the value of {a} raised to the power -{m}/{n}.",
        as_=f"{a} ক -{m}/{n} ঘাতলৈ উন্নীত কৰিলে মান কিমান হয়?",
        ans=ans,
        distr=[f"-1/{round(a ** (m / n))}", f"{round(a ** (m / n))}", f"1/{a ** m}"],
        exp_en=f"{a}^({m}/{n}) = {round(a ** (m / n))}, so the negative power is {ans}.",
        exp_as=f"{as_digits(a)}^{as_digits(m)}/{as_digits(n)} = {as_digits(round(a ** (m / n)))}, সেয়ে ঋণাত্মক ঘাত {as_digits(ans)}।",
    )


def b_simplify_power(a, m, n, p):
    ans = a ** (m * n + p)
    return dict(
        en=f"Simplify: ({a}^{m})^{n} x {a}^{p}.",
        as_=f"সৰল কৰা: ({a}^{m})^{n} x {a}^{p}।",
        ans=str(ans),
        distr=opts(ans, [a ** (m * n - p), a ** (m + n + p), a ** (m * n * p)]),
        exp_en=f"Multiply then add exponents: {a}^{m*n}+{p} = {a}^{m*n+p} = {ans}.",
        exp_as=f"ঘাত গুণি তাৰ পিছত যোগ কৰা: {as_digits(a)}^{as_digits(m*n)}+{as_digits(p)} = {as_digits(a)}^{as_digits(m*n+p)} = {as_digits(ans)}।",
    )


def b_application_surd(side):
    ans = side
    return dict(
        en=f"The side of a square is √{side} m. Find its area.",
        as_=f"এটা বৰ্গৰ বাহু √{side} মি। তাৰ কালি নিৰ্ণয় কৰা।",
        ans=f"{ans} sq m",
        distr=[f"√{side} sq m", f"{2 * side} sq m", f"{ans + side} sq m"],
        exp_en=f"Area = (√{side})^2 = {ans} sq m.",
        exp_as=f"কালি = (√{as_digits(side)})^2 = {as_digits(ans)} বৰ্গ মি।",
    )


SURD_KINDS = {
    "idx_mul": (b_idx_mul, [(2, 3, 4), (3, 2, 5), (5, 3, 2), (7, 2, 4)]),
    "idx_div": (b_idx_div, [(2, 7, 3), (3, 6, 2), (5, 5, 2), (7, 8, 3)]),
    "idx_pow": (b_idx_pow, [(2, 3, 2), (3, 2, 3), (5, 2, 2), (7, 2, 3)]),
    "idx_neg": (b_idx_neg, [(2, 3), (3, 2), (5, 2), (2, 5)]),
    "idx_frac": (b_idx_frac, [(8, 2, 3), (16, 3, 4), (27, 2, 3), (32, 2, 5)]),
    "idx_zero": (b_idx_zero, [(5, 7), (9, 11), (13, 17), (19, 23)]),
    "solve_exp": (b_solve_exp, [(2, 5), (3, 4), (5, 3), (2, 7)]),
    "eval_two": (b_eval_two, [(2, 4, 3, 2), (3, 3, 2, 4), (5, 2, 2, 5), (7, 2, 3, 3)]),
    "mix_idx": (b_mix_idx, [(2, 3, 5, 4), (3, 2, 4, 3), (5, 3, 2, 4), (7, 2, 3, 2)]),
    "simplify_surd": (b_simplify_surd, [(48,), (75,), (108,), (180,)]),
    "add_surds": (b_add_surds, [(3, 5, 2), (4, 6, 3), (5, 7, 5), (6, 9, 7)]),
    "sub_surds": (b_sub_surds, [(9, 4, 3), (11, 5, 2), (13, 6, 5), (15, 7, 6)]),
    "mul_surds": (b_mul_surds, [(2, 3, 3, 5), (4, 2, 5, 3), (3, 6, 2, 10), (5, 3, 2, 7)]),
    "div_surds": (b_div_surds, [(6, 15, 3, 5), (10, 6, 5, 2), (8, 12, 4, 3), (12, 18, 3, 2)]),
    "rationalize_mono": (b_rationalize_mono, [(6, 3), (10, 5), (8, 2), (12, 6)]),
    "rationalize_bino": (b_rationalize_bino, [(6, 2), (7, 3), (8, 5), (11, 7)]),
    "rationalize_diff": (b_rationalize_diff, [(6, 2), (7, 3), (8, 5), (10, 7)]),
    "cmp_surds": (b_cmp_surds, [(2, 3, 3, 2), (3, 5, 5, 3), (4, 2, 3, 7), (5, 3, 4, 5)]),
    "order_surds": (b_order_surds, [(3, 2, 2, 5, 4, 2), (5, 3, 4, 5, 3, 7), (2, 7, 3, 3, 4, 2), (6, 2, 5, 3, 4, 5)]),
    "nested": (b_nested, [(9, 4), (16, 9), (25, 16), (36, 25)]),
    "identity_surd": (b_identity_surd, [(25, 4), (16, 9), (49, 16), (36, 25)]),
    "rat_sum": (b_rat_sum, [(3,), (5,), (6,), (7,)]),
    "x_plus_recip": (b_x_plus_recip, [(2, 3), (3, 8), (4, 15), (5, 24)]),
    "x_sq_plus_recip_sq": (b_x_sq_plus_recip_sq, [(2,), (3,), (4,), (5,)]),
    "x_cube_plus_recip_cube": (b_x_cube_plus_recip_cube, [(2,), (3,), (4,), (5,)]),
    "find_a_b": (b_find_a_b, [(2, 3), (3, 5), (5, 7), (7, 11)]),
    "eval_frac_exp": (b_eval_frac_exp, [(8, 2, 3, 4, 1, 2), (27, 2, 3, 16, 1, 2), (16, 3, 4, 25, 1, 2), (32, 2, 5, 9, 1, 2)]),
    "eval_neg_frac": (b_eval_neg_frac, [(16, 3, 4), (27, 2, 3), (25, 3, 2), (8, 2, 3)]),
    "simplify_power": (b_simplify_power, [(2, 3, 2, 4), (3, 2, 3, 2), (5, 2, 2, 3), (7, 2, 3, 2)]),
    "application_surd": (b_application_surd, [(5,), (7,), (11,), (13,)]),
}

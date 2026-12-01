#!/usr/bin/env python3
"""Independent verifier for the Assam Police Combo mathematics banks.

Reads each bank and its `tools/verification/combo-maths-<leaf>.json` manifest,
recomputes every key from the numbers in the stem (never from the writer's
stored answer) and checks that the key option is the recomputed value. It also
checks the structural rules: four distinct options, a valid key index, a
balanced key spread, and both languages present.

Usage:
    python3 tools/verify-combo-maths.py            # verify all four banks
    python3 tools/verify-combo-maths.py hcf-lcm    # one bank
"""

import json
import math
import os
import re
import sys
from decimal import Decimal
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "elementary-mathematics")
VERIFY = os.path.join(ROOT, "tools", "verification")
LEAVES = ["hcf-lcm", "fractions-decimals", "square-cube-roots", "surds-indices", "percentage", "profit-loss", "discount", "simple-compound-interest", "ratio-proportion", "partnership", "mixture-alligation", "work-wages", "pipes-cisterns", "time-speed-distance", "problems-on-ages", "area-perimeter-2d", "surface-area-volume-3d", "boats-streams", "algebra-data-interpretation"]

G = math.gcd
L = math.lcm

UNIT_RE = re.compile(r"\s*(km/h|cm3|cm³|m3|m³|cm2|cm²|sq\.?\s*cm|m2|m²|sq\.?\s*m|cm|mm|km|m|kg|g|litres?|liters?|days?|hours?|hrs?|minutes?|mins?|seconds?|secs?|years?|rupees?|rs\.?)$", re.I)


def bare(s):
    s = str(s).strip()
    s = re.sub(r"^(rs\.?|\u20b9)\s*", "", s, flags=re.I)
    s = s.replace(",", "")
    return UNIT_RE.sub("", s).strip()


def frac(n, d):
    f = Fraction(n, d)
    return str(f.numerator) if f.denominator == 1 else f"{f.numerator}/{f.denominator}"


def prime_factors(n):
    f = {}
    d = 2
    while d * d <= n:
        while n % d == 0:
            f[d] = f.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def fmt_time(start_h, minutes):
    total = start_h * 60 + minutes
    h, m = divmod(total, 60)
    return f"{h}:{m:02d} a.m."


def least_square_divisible(a, b):
    l = L(a, b)
    out = l
    for p, e in prime_factors(l).items():
        if e % 2:
            out *= p
    return out


# ---- recompute functions ---------------------------------------------------
def v_lcm(a):
    return str(L(*a))


def v_hcf(a):
    v = a[0]
    for x in a[1:]:
        v = G(v, x)
    return str(v)


def v_other(a):
    H_, L_, x = a
    assert L_ % H_ == 0 and (H_ * L_) % x == 0, a
    return str(H_ * L_ // x)


def v_hcf_frac(a):
    return frac(G(*[n for n, d in a]), L(*[d for n, d in a]))


def v_lcm_frac(a):
    return frac(L(*[n for n, d in a]), G(*[d for n, d in a]))


def v_remainder_same(a):
    x, y, z, r = a
    assert 0 <= r < min(x, y, z), a
    n = L(x, y, z) + r
    assert n % x == r and n % y == r and n % z == r, a
    return str(n)


def v_greatest_remainder(a):
    x, y, z, r = a
    v = G(G(x - r, y - r), z - r)
    assert v > r, f"divisor {v} cannot leave remainder {r}"
    assert x % v == r and y % v == r and z % v == r, a
    return str(v)


def v_least_deficit(a):
    x, y, z, d = a
    assert 0 < d < min(x, y, z), a
    n = L(x, y, z) - d
    assert x - n % x == d and y - n % y == d and z - n % z == d, a
    return str(n)


def v_time_after(a):
    x, y, z, start = a
    return fmt_time(start, L(x, y, z))


def v_least_square(a):
    return str(least_square_divisible(*a))


def v_add_divisible(a):
    n, x, y = a
    l = L(x, y)
    v = (l - n % l) % l
    if v == 0:
        v = l
    assert (n + v) % l == 0, a
    return str(v)


def v_sub_divisible(a):
    n, x, y = a
    v = n % L(x, y)
    assert (n - v) % L(x, y) == 0, a
    return str(v)


def v_dec_lcm(a):
    ints, scale = a
    return f"{L(*ints) / scale:g}"


def v_dec_hcf(a):
    ints, scale = a
    v = ints[0]
    for x in ints[1:]:
        v = G(v, x)
    return f"{v / scale:g}"


def v_pair_count(a):
    H_, L_ = a
    assert L_ % H_ == 0, a
    m = L_ // H_
    k = len(prime_factors(m))
    return str(2 ** (k - 1) if k else 1)


def v_greatest_remainder_diff(a):
    x, y, z, r1, r2, r3 = a
    v = G(G(x - r1, y - r2), z - r3)
    assert v > max(r1, r2, r3), f"divisor {v} cannot leave remainders {r1, r2, r3}"
    assert x % v == r1 and y % v == r2 and z % v == r3, a
    return str(v)


def v_lcm_hcf_quotient(a):
    return str(L(*a) // v_hcf_int(a))


def v_hcf_int(a):
    v = a[0]
    for x in a[1:]:
        v = G(v, x)
    return v




def mixed(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    if abs(f.numerator) > f.denominator:
        w = f.numerator // f.denominator
        r = f.numerator % f.denominator
        return f"{w} {r}/{f.denominator}"
    return f"{f.numerator}/{f.denominator}"


def dec_str(d):
    if isinstance(d, Fraction):
        d = Decimal(d.numerator) / Decimal(d.denominator)
    return format(Decimal(d).normalize(), "f")


def parse_num(s):
    s = str(s).strip()
    if "/" in s and " " not in s:
        n, d = s.split("/")
        return Fraction(int(n), int(d))
    if " " in s:
        w, fr = s.split()
        n, d = fr.split("/")
        return Fraction(int(w) * int(d) + int(n), int(d))
    return Fraction(Decimal(s))


def v_frac_cmp(a):
    n1, d1, n2, d2 = a
    f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
    sym = ">" if f1 > f2 else ("<" if f1 < f2 else "=")
    return f"{n1}/{d1} {sym} {n2}/{d2}"


def v_order_frac(a):
    fs, direction = a
    key = sorted(fs, key=lambda x: Fraction(x[0], x[1]))
    if direction == "desc":
        key = list(reversed(key))
    sep = " < " if direction == "asc" else " > "
    return sep.join(f"{n}/{d}" for n, d in key)


def v_frac_add(a):
    (n1, d1), (n2, d2) = a
    return frac((Fraction(n1, d1) + Fraction(n2, d2)).numerator,
                (Fraction(n1, d1) + Fraction(n2, d2)).denominator)


def v_frac_sub(a):
    n1, d1, n2, d2 = a
    s = Fraction(n1, d1) - Fraction(n2, d2)
    return frac(s.numerator, s.denominator)


def v_frac_mul(a):
    n1, d1, n2, d2 = a
    s = Fraction(n1, d1) * Fraction(n2, d2)
    return frac(s.numerator, s.denominator)


def v_frac_div(a):
    n1, d1, n2, d2 = a
    s = Fraction(n1, d1) / Fraction(n2, d2)
    return frac(s.numerator, s.denominator)


def v_complex_frac(a):
    n1, d1, n2, d2, n3, d3 = a
    s = (Fraction(n1, d1) + Fraction(n2, d2)) / Fraction(n3, d3)
    return frac(s.numerator, s.denominator)


def v_frac_of(a):
    n, d, whole = a
    return str(int(Fraction(n, d) * whole))


def v_mixed_op(a):
    w1, n1, d1, w2, n2, d2, op = a
    f1 = Fraction(w1 * d1 + n1, d1)
    f2 = Fraction(w2 * d2 + n2, d2)
    return mixed(f1 + f2 if op == "+" else f1 - f2)


def v_rec_to_frac(a):
    rep = a[0]
    k = len(rep)
    s = Fraction(int(rep), 10 ** k - 1)
    return f"{s.numerator}/{s.denominator}"


def v_to_decimal(a):
    n, d = a
    return dec_str(Decimal(n) / Decimal(d))


def v_dec_op(a):
    x, y, op = a
    dx, dy = Decimal(x), Decimal(y)
    if op == "+":
        return dec_str(dx + dy)
    if op == "-":
        return dec_str(dx - dy)
    if op == "x":
        return dec_str(dx * dy)
    return dec_str(dx / dy)


def v_order_dec(a):
    return " < ".join(sorted(a[0], key=Decimal))


def v_between(a):
    n1, d1, n2, d2, cn, cd = a
    lo, hi = sorted([Fraction(n1, d1), Fraction(n2, d2)])
    mid = Fraction(cn, cd)
    assert lo < mid < hi, a
    return f"{cn}/{cd}"


def v_expr_add_mul(a):
    n1, d1, n2, d2, e, f = a
    s = (Fraction(n1, d1) + Fraction(n2, d2)) * Fraction(e, f)
    return frac(s.numerator, s.denominator)


def v_remaining(a):
    n1, d1, n2, d2 = a
    s = (1 - Fraction(n1, d1)) * (1 - Fraction(n2, d2))
    return f"{s.numerator}/{s.denominator}"


def v_reciprocal(a):
    w, n, d = a
    s = 1 / Fraction(w * d + n, d)
    return f"{s.numerator}/{s.denominator}"


def v_dec_cmp(a):
    x, y = a
    sym = ">" if Decimal(x) > Decimal(y) else ("<" if Decimal(x) < Decimal(y) else "=")
    return f"{x} {sym} {y}"



def v_sqrt_int(a):
    n = a[0]
    return str(math.isqrt(n * n))


def v_sqrt_dec(a):
    k, den = a
    return dec_str(Fraction(k, den))


def v_sqrt_frac(a):
    n, d = a
    return f"{n}/{d}"


def v_cbrt_int(a):
    return str(a[0])


def v_cbrt_dec(a):
    k, den = a
    return dec_str(Fraction(k, den))


def v_cbrt_frac(a):
    n, d = a
    return f"{n}/{d}"


def v_mult_square(a):
    v = 1
    for p, e in prime_factors(a[0]).items():
        if e % 2:
            v *= p
    return str(v)


def v_add_square(a):
    n = a[0]
    r = math.isqrt(n)
    return str((r + 1) ** 2 - n)


def v_sub_square(a):
    n = a[0]
    return str(n - math.isqrt(n) ** 2)


def v_mult_cube(a):
    v = 1
    for p, e in prime_factors(a[0]).items():
        if e % 3:
            v *= p ** (3 - e % 3)
    return str(v)


def v_div_cube(a):
    v = 1
    for p, e in prime_factors(a[0]).items():
        if e % 3:
            v *= p ** (e % 3)
    return str(v)


def v_sqrt_prod(a):
    x, y = a
    r = math.isqrt(x * y)
    assert r * r == x * y, a
    return str(r)


def v_sqrt_quot(a):
    x, y = a
    assert x % y == 0, a
    r = math.isqrt(x // y)
    assert r * r == x // y, a
    return str(r)


def v_digits_sqrt(a):
    return str(len(str(math.isqrt(a[0]))))


def v_unit_square(a):
    return str((a[0] * a[0]) % 10)


def v_square5(a):
    n = 10 * a[0] + 5
    return str(n * n)


def v_diff_sq(a):
    x, y = a
    return str(x * x - y * y)


def v_simplify_rad(a):
    n = a[0]
    x, y = 1, n
    for p, e in prime_factors(n).items():
        x *= p ** (e // 2)
        y //= p ** (2 * (e // 2))
    return f"{x}\u221a{y}"


def v_combined_root(a):
    s_n, s_d, c_n, c_d = a
    return dec_str(Fraction(s_n, s_d) + Fraction(c_n, c_d))


def eval_rel(text):
    a, sym, b = str(text).split()
    x, y = parse_num(a), parse_num(b)
    return {"<": x < y, ">": x > y, "=": x == y}[sym]


def num_str(x):
    f = Fraction(x)
    if f.denominator == 1:
        return str(f.numerator)
    d = f.denominator
    while d % 2 == 0:
        d //= 2
    while d % 5 == 0:
        d //= 5
    if d == 1:
        s = format(Decimal(f.numerator) / Decimal(f.denominator), "f")
        return s.rstrip("0").rstrip(".")
    return f"{f.numerator}/{f.denominator}"


def pct_str(x):
    return num_str(x) + "%"


def v_pct_of(a):
    p, n = a
    return num_str(Fraction(p * n, 100))


def v_pct_what(a):
    m, n = a
    return pct_str(Fraction(m * 100, n))


def v_pct_base(a):
    m, p = a
    return num_str(Fraction(m * 100, p))


def v_pct_inc(a):
    n, p = a
    return num_str(Fraction(n * (100 + p), 100))


def v_pct_dec(a):
    n, p = a
    return num_str(Fraction(n * (100 - p), 100))


def v_pct_change(a):
    old, new = a
    assert new > old, a
    return pct_str(Fraction((new - old) * 100, old))


def v_pct_successive(a):
    p, q = a
    return pct_str(Fraction((100 + p) * (100 + q) - 10000, 100))


def v_pct_successive_dec(a):
    p, q = a
    return pct_str(Fraction(10000 - (100 - p) * (100 - q), 100))


def v_pct_rev_inc(a):
    v, p = a
    return num_str(Fraction(v * 100, 100 + p))


def v_pct_rev_dec(a):
    v, p = a
    return num_str(Fraction(v * 100, 100 - p))


def v_pct_chain(a):
    p, q = a
    return pct_str(Fraction(p * q, 100))


def v_pct_more_less(a):
    p = a[0]
    return pct_str(Fraction(p * 100, 100 + p))


def v_pct_pop(a):
    n, p, q = a
    return num_str(Fraction(n * (100 + p) * (100 + q), 10000))


def v_pct_fail(a):
    p, q, m = a
    assert q > p, a
    return num_str(Fraction(m * 100, q - p))


def v_pct_votes(a):
    p, q, d = a
    assert p > q, a
    return num_str(Fraction(d * 100, p - q))


def v_pct_commodity(a):
    p, q = a
    v = Fraction(10000 - (100 + p) * (100 - q), 100)
    assert v > 0, a
    return pct_str(v)


def v_pct_frac(a):
    n, d = a
    return pct_str(Fraction(n * 100, d))


def v_pct_decimal(a):
    x = a[0]
    return pct_str(Fraction(x) * 100)


def v_pct_mix(a):
    p, q, na, nb = a
    return pct_str(Fraction(p * na + q * nb, na + nb))


def v_pct_profit(a):
    cp, sp = a
    assert sp > cp, a
    return pct_str(Fraction((sp - cp) * 100, cp))


def v_pct_error(a):
    measured, true = a
    assert measured > true, a
    return pct_str(Fraction((measured - true) * 100, true))


def v_pl_profit_pct(a):
    cp, sp = a
    assert sp > cp, a
    return pct_str(Fraction((sp - cp) * 100, cp))


def v_pl_loss_pct(a):
    cp, sp = a
    assert cp > sp, a
    return pct_str(Fraction((cp - sp) * 100, cp))


def v_pl_sp_profit(a):
    cp, p = a
    return num_str(Fraction(cp) * (100 + Fraction(str(p))) / 100)


def v_pl_sp_loss(a):
    cp, p = a
    return num_str(Fraction(cp) * (100 - Fraction(str(p))) / 100)


def v_pl_cp_profit(a):
    sp, p = a
    return num_str(Fraction(sp) * 100 / (100 + Fraction(str(p))))


def v_pl_cp_loss(a):
    sp, p = a
    return num_str(Fraction(sp) * 100 / (100 - Fraction(str(p))))


def v_pl_profit_amt(a):
    cp, sp = a
    assert sp > cp, a
    return num_str(sp - cp)


def v_pl_loss_amt(a):
    cp, sp = a
    assert cp > sp, a
    return num_str(cp - sp)


def v_pl_two_items(a):
    p = a[0]
    return pct_str(Fraction(p * p, 100))


def v_pl_false_weight(a):
    true_w, false_w = a
    return pct_str(Fraction((true_w - false_w) * 100, false_w))


def v_pl_markup_discount(a):
    p, q = a
    return pct_str(Fraction((100 + p) * (100 - q) - 10000, 100))


def v_pl_ratio(a):
    cp, sp = a
    return pct_str(Fraction((sp - cp) * 100, cp))


def v_pl_equal_cp(a):
    p, q = a
    assert p > q, a
    return pct_str(Fraction(p - q, 2))


def v_pl_sell_to_gain(a):
    cp, actual = a
    assert cp > actual, a
    return pct_str(Fraction((cp - actual) * 100, cp))


def v_pl_fraction(a):
    n, d = a
    return pct_str(Fraction((d - n) * 100, d))


def v_pl_double(a):
    k = a[0]
    return pct_str((Fraction(str(k)) - 1) * 100)


def v_pl_chain(a):
    p, q, final = a
    return num_str(Fraction(final * 10000, (100 + p) * (100 + q)))


def v_pl_articles(a):
    x, y = a
    return pct_str(Fraction((x - y) * 100, y))


def v_pl_mix(a):
    q1, p1, q2, p2 = a
    return pct_str(Fraction(q1 * p1 + q2 * p2, q1 + q2))


def v_pl_overall(a):
    cp, overhead, sp = a
    total = cp + overhead
    return pct_str(Fraction((sp - total) * 100, total))


def v_disc_sp(a):
    mp, p = a
    return num_str(Fraction(mp) * (100 - Fraction(str(p))) / 100)


def v_disc_pct(a):
    mp, sp = a
    return pct_str(Fraction((mp - sp) * 100, mp))


def v_disc_mp(a):
    sp, p = a
    return num_str(Fraction(sp) * 100 / (100 - Fraction(str(p))))


def v_disc_amt(a):
    mp, p = a
    return num_str(Fraction(mp) * Fraction(str(p)) / 100)


def v_disc_succ(a):
    p, q = a
    return pct_str(Fraction(10000 - (100 - p) * (100 - q), 100))


def v_disc_succ_sp(a):
    mp, p, q = a
    return num_str(Fraction(mp * (100 - p) * (100 - q), 10000))


def v_disc_markup(a):
    p, q = a
    return pct_str(Fraction((100 + p) * (100 - q) - 10000, 100))


def v_disc_cp(a):
    mp, p, q = a
    return num_str(Fraction(mp * (100 - p), 100 + q))


def v_disc_mp_profit(a):
    cp, p, q = a
    return num_str(Fraction(cp * (100 + p) * 100, 100 - q))


def v_disc_three(a):
    p, q, r = a
    return pct_str(Fraction(1000000 - (100 - p) * (100 - q) * (100 - r), 10000))


def v_disc_free(a):
    x, y = a
    return pct_str(Fraction(y * 100, x + y))


def v_disc_tax(a):
    mp, p, q = a
    return num_str(Fraction(mp * (100 - p) * (100 + q), 10000))


def v_disc_cp_loss(a):
    mp, p, q = a
    return num_str(Fraction(mp * (100 - p), 100 - q))


def v_disc_fraction(a):
    n, d = a
    return pct_str(Fraction((d - n) * 100, d))


def v_disc_rise_fall(a):
    p, q = a
    v = Fraction(10000 - (100 + p) * (100 - q), 100)
    assert v > 0, a
    return pct_str(v)


def v_disc_two_articles(a):
    p, q = a
    return pct_str(Fraction(p + q, 2))


def v_disc_break_even(a):
    p, q = a
    return pct_str(Fraction((100 + q) * 100, 100 - p) - 100)


def v_disc_actual(a):
    mp, amt = a
    return pct_str(Fraction(amt * 100, mp))


def v_si(a):
    p, r, t = a
    return num_str(Fraction(p * r * t, 100))


def v_si_amount(a):
    p, r, t = a
    return num_str(Fraction(p) + Fraction(p * r * t, 100))


def v_si_rate(a):
    si, p, t = a
    return pct_str(Fraction(si * 100, p * t))


def v_si_time(a):
    si, p, r = a
    return num_str(Fraction(si * 100, p * r))


def v_si_principal(a):
    si, r, t = a
    return num_str(Fraction(si * 100, r * t))


def v_si_double(a):
    r = a[0]
    return num_str(Fraction(100) / Fraction(str(r)))


def v_si_triple(a):
    r = a[0]
    return num_str(Fraction(200) / Fraction(str(r)))


def v_si_ci_diff2(a):
    p, r = a
    return num_str(Fraction(p * r * r, 10000))


def v_si_ci_diff3(a):
    p, r = a
    rate = Fraction(r, 100)
    return num_str(Fraction(p) * (3 * rate * rate + rate * rate * rate))


def v_ci_amount(a):
    p, r, t = a
    return num_str(Fraction(p) * (1 + Fraction(r, 100)) ** t)


def v_ci_interest(a):
    p, r, t = a
    return num_str(Fraction(p) * ((1 + Fraction(r, 100)) ** t - 1))


def v_ci_half(a):
    p, r, t = a
    return num_str(Fraction(p) * (1 + Fraction(r, 200)) ** (2 * t))


def v_ci_quarter(a):
    p, r, t = a
    return num_str(Fraction(p) * (1 + Fraction(r, 400)) ** (4 * t))


def v_ci_rate(a):
    p, amount, t = a
    v = (Fraction(amount, p) ** Fraction(1, t) - 1) * 100
    return pct_str(v)


def v_ci_time(a):
    p, amount, r = a
    t = 0
    cur = Fraction(p)
    while cur < amount and t < 20:
        cur *= (1 + Fraction(r, 100))
        t += 1
    assert cur == amount, (p, amount, r, cur)
    return str(t)


def v_ci_principal(a):
    amount, r, t = a
    return num_str(Fraction(amount) / (1 + Fraction(r, 100)) ** t)


def v_ci_depreciate(a):
    p, r, t = a
    return num_str(Fraction(p) * (1 - Fraction(r, 100)) ** t)


def v_si_ci_ratio(a):
    r = a[0]
    return f"200:{200 + r}"


def v_ci_two_rates(a):
    p, r1, r2 = a
    return num_str(Fraction(p) * (1 + Fraction(r1, 100)) * (1 + Fraction(r2, 100)))


def v_ci_growth(a):
    p, r, t = a
    return num_str(Fraction(p) * (1 + Fraction(r, 100)) ** t)


def v_ratio_share(a):
    n, x, y = a
    return num_str(Fraction(n * y, x + y))


def v_ratio_simplify(a):
    x, y = a
    g = math.gcd(x, y)
    return f"{x//g}:{y//g}"


def v_ratio_sum(a):
    x, y, s = a
    return num_str(Fraction(s * x, x + y))


def v_ratio_diff(a):
    x, y, d = a
    return num_str(Fraction(d * y, y - x))


def v_ratio_three(a):
    x, y, z, s = a
    return num_str(Fraction(s * y, x + y + z))


def v_ratio_prop(a):
    x, y, z = a
    return num_str(Fraction(y * z, x))


def v_ratio_compound(a):
    x, y, z, w = a
    g = math.gcd(x * z, y * w)
    return f"{x*z//g}:{y*w//g}"


def v_ratio_inverse(a):
    x, y = a
    return f"{y}:{x}"


def v_ratio_add(a):
    x, y, z, w, t = a
    k = Fraction(t * (z - w), x * w - y * z)
    assert k.denominator == 1, a
    return num_str(y * k)


def v_ratio_age(a):
    x, y, z, w, t = a
    k = Fraction(t * (z - w), x * w - y * z)
    assert k.denominator == 1, a
    return num_str(y * k)


def v_ratio_income(a):
    x, y, z, w, s = a
    k = Fraction(s) / (x - Fraction(z * (x - y), z - w))
    assert k.denominator == 1, a
    return num_str(x * k)


def v_ratio_work(a):
    x, y = a
    g = math.gcd(y, x)
    return f"{y//g}:{x//g}"


def v_ratio_speed(a):
    x, y = a
    g = math.gcd(y, x)
    return f"{y//g}:{x//g}"


def v_ratio_map(a):
    n, d = a
    return num_str(Fraction(d * n, 100000))


def v_ratio_continued(a):
    p, q, r, s = a
    g = math.gcd(math.gcd(p * r, q * r), q * s)
    return f"{p*r//g}:{q*r//g}:{q*s//g}"


def v_ratio_dividend(a):
    x, y, z, s = a
    return num_str(Fraction(s * (x + y + z), y))


def v_ratio_third(a):
    x, y = a
    return num_str(Fraction(y * y, x))


def v_ratio_mean(a):
    x, y = a
    v = math.isqrt(x * y)
    assert v * v == x * y, a
    return str(v)


def v_ratio_duplicate(a):
    x, y, p = a
    return f"{x**p}:{y**p}"


def v_ratio_compare(a):
    x, y, z, w = a
    return f"{x}:{y}" if x * w > y * z else f"{z}:{w}"


def _ratio(a, b):
    g = math.gcd(a, b)
    return f"{a//g}:{b//g}"


def v_part_share(a):
    c1, c2, t1, t2, p = a
    return num_str(Fraction(p * c2 * t2, c1 * t1 + c2 * t2))


def v_part_ratio(a):
    c1, c2, t1, t2 = a
    return _ratio(c1 * t1, c2 * t2)


def v_part_total(a):
    s, x, y = a
    return num_str(Fraction(s * (x + y), x))


def v_part_capital(a):
    x, y, t1, t2 = a
    return _ratio(x * t2, y * t1)


def v_part_time(a):
    x, y, c1, c2 = a
    return _ratio(x * c2, y * c1)


def v_part_join(a):
    c1, c2, m, p = a
    return num_str(Fraction(p * c2 * (12 - m), c1 * 12 + c2 * (12 - m)))


def v_part_withdraw(a):
    c1, c2, m, p = a
    return num_str(Fraction(p * c1 * m, c1 * m + c2 * 12))


def v_part_salary(a):
    s, p = a
    return num_str(Fraction(s) + Fraction(p - s, 2))


def v_part_loss(a):
    loss, x, y = a
    return num_str(Fraction(loss * x, x + y))


def v_part_three(a):
    c1, c2, c3, t1, t2, t3, p = a
    return num_str(Fraction(p * c2 * t2, c1 * t1 + c2 * t2 + c3 * t3))


def v_part_percent(a):
    c1, c2 = a
    return pct_str(Fraction(c1 * 100, c1 + c2))


def v_part_missing_capital(a):
    c1, t1, t2, s, p = a
    return num_str(Fraction(c1 * t1 * (p - s), s * t2))


def v_part_missing_time(a):
    c1, t1, c2, s, p = a
    return num_str(Fraction(c1 * t1 * (p - s), s * c2))


def v_part_profit_ratio(a):
    x, y, c, d = a
    return _ratio(x * c, y * d)


def v_part_average_capital(a):
    c1, t1, c2 = a
    return num_str(Fraction(c1 * t1 + c2 * (12 - t1), 12))


def v_part_interest(a):
    c1, c2, r, p = a
    interest = Fraction(c1 * r, 100)
    total_interest = Fraction((c1 + c2) * r, 100)
    return num_str(interest + (Fraction(p) - total_interest) / 2)


def v_part_new_capital(a):
    c1, c2, c3, m = a
    return _ratio(c1 * m + c2 * (12 - m), c3 * 12)


def v_part_total_capital(a):
    c1, x, y, z = a
    return num_str(Fraction(c1 * (x + y + z), x))


def v_part_equal_share(a):
    c1, c2, t1 = a
    return num_str(Fraction(c1 * t1, c2))


def v_part_capital_change(a):
    c1, c2, c3, p = a
    A = c1 * 6 + c2 * 6
    B = c3 * 12
    return num_str(Fraction(p * A, A + B))


def v_mix_alligation(a):
    p, q, m = a
    return _ratio(q - m, m - p)


def v_mix_two(a):
    p, q, x, y = a
    return pct_str(Fraction(p * x + q * y, x + y))


def v_mix_price(a):
    x, y, p, q = a
    return num_str(Fraction(p * x + q * y, x + y))


def v_mix_add_water(a):
    v, p, q = a
    return num_str(Fraction(v * (p - q), q))


def v_mix_evaporate(a):
    v, p, q = a
    return num_str(Fraction(v * (q - p), q))


def v_mix_replace(a):
    v, x = a
    return num_str(v - x)


def v_mix_repeated(a):
    v, x, n = a
    return num_str(Fraction(v) * (Fraction(v - x, v) ** n))


def v_mix_three(a):
    q1, q2, q3, p1, p2, p3 = a
    return num_str(Fraction(q1 * p1 + q2 * p2 + q3 * p3, q1 + q2 + q3))


def v_mix_two_vessels(a):
    x, y, z, w = a
    milk = x * (z + w) + z * (x + y)
    water = y * (z + w) + w * (x + y)
    return _ratio(milk, water)


def v_mix_equal(a):
    p, q = a
    return pct_str(Fraction(p + q, 2))


def v_mix_profit(a):
    p, q, x, y, s = a
    cost = Fraction(p * x + q * y, x + y)
    return pct_str(Fraction((Fraction(str(s)) - cost) * 100, cost))


def v_mix_cheat(a):
    x, y = a
    return pct_str(Fraction(y * 100, x))


def v_mix_add_pure(a):
    v, p, q = a
    return num_str(Fraction(v * (q - p), 100 - q))


def v_mix_concentration(a):
    milk, water, target = a
    return num_str(Fraction(milk * 100, target) - (milk + water))


def v_mix_alligation_amount(a):
    p, q, m, n = a
    return num_str(Fraction(n * (q - m), q - p))


def v_mix_milk_water_ratio(a):
    v, x, y, add = a
    milk = Fraction(v * x, x + y)
    water = Fraction(v * y, x + y) + add
    return _ratio(int(milk), int(water))


def v_mix_dry_fruit(a):
    w, p, q = a
    return num_str(Fraction(w * (100 - p), 100 - q))


def v_mix_salt_add(a):
    v, p, x = a
    return pct_str(Fraction(Fraction(v * p, 100) + x, v + x) * 100)


def v_mix_price_profit(a):
    p, q, x, y, g = a
    cost = Fraction(p * x + q * y, x + y)
    return num_str(cost * (100 + g) / 100)


def v_mix_alligation_profit(a):
    p, q, m, g = a
    cost = Fraction(m * 100, 100 + g)
    left = Fraction(q) - cost
    right = cost - Fraction(p)
    return _ratio(left.numerator * right.denominator, right.numerator * left.denominator)


def v_work_together(a):
    x, y = a
    return num_str(Fraction(x * y, x + y))


def v_work_alone(a):
    t, x = a
    return num_str(Fraction(x * t, x - t))


def v_work_three(a):
    x, y, z = a
    return num_str(Fraction(x * y * z, x * y + x * z + y * z))


def v_work_days_remaining(a):
    x, d, y = a
    return num_str(Fraction(y * (x - d), x))


def v_work_ratio_efficiency(a):
    p, t = a
    return num_str(Fraction(t * (100 + p), 100))


def v_work_wages(a):
    x, y, w = a
    return num_str(Fraction(w * y, x + y))


def v_work_more_men(a):
    m, d1, d2 = a
    return num_str(Fraction(m * d1, d2))


def v_work_alternate(a):
    x, y = a
    return num_str(Fraction(2 * x * y, x + y))


def v_work_leave(a):
    t, x, y = a
    return num_str(Fraction(y * t, t - x))


def v_work_efficiency_ratio(a):
    x, y, t = a
    return num_str(Fraction(t * (x + y), x))


def v_work_men_days(a):
    m1, d1, m2 = a
    return num_str(Fraction(m1 * d1, m2))


def v_work_wages_three(a):
    x, y, z, w = a
    rate = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    return num_str(Fraction(w) * (Fraction(1, x) / rate))


def v_work_hours_ratio(a):
    h1, d1, h2, d2 = a
    return _ratio(h1 * d1, h2 * d2)


def v_work_wages_daily(a):
    x, y, w, t = a
    return num_str(Fraction(w * y, (x + y) * t))


def v_work_clock(a):
    x, y, d = a
    return num_str(Fraction(d) + y * (1 - Fraction(d) * (Fraction(1, x) + Fraction(1, y))))


def v_work_three_alone(a):
    x, y, z = a
    return num_str(2 / (Fraction(1, x) + Fraction(1, z) - Fraction(1, y)))


def v_work_more_days(a):
    k, t = a
    return num_str((Fraction(str(k)) + 1) * t)


def v_work_remaining(a):
    x, y, d = a
    return num_str(1 - Fraction(d) * (Fraction(1, x) + Fraction(1, y)))


def v_work_wages_three_c(a):
    x, y, z, w = a
    rate = Fraction(1, x) + Fraction(1, y) + Fraction(1, z)
    return num_str(Fraction(w) * (Fraction(1, z) / rate))


def v_work_time_ratio(a):
    x, y = a
    return _ratio(y, x)


def v_pipe_empty(a):
    x, y = a
    return num_str(Fraction(x * y, y - x))


def v_pipe_fill_together(a):
    x, y = a
    return num_str(Fraction(x * y, x + y))


def v_pipe_three_fill(a):
    x, y, z = a
    return num_str(Fraction(x * y * z, x * y + x * z + y * z))


def v_pipe_two_fill_one_drain(a):
    x, y, z = a
    return num_str(1 / (Fraction(1, x) + Fraction(1, y) - Fraction(1, z)))


def v_pipe_remaining(a):
    x, y, d = a
    return num_str(Fraction(d) + (1 - Fraction(d, x)) / (Fraction(1, x) + Fraction(1, y)))


def v_pipe_leave(a):
    x, y, d = a
    return num_str(Fraction(d) + (1 - Fraction(d) * (Fraction(1, x) + Fraction(1, y))) / Fraction(1, y))


def v_pipe_capacity(a):
    v, r = a
    return num_str(Fraction(v, r))


def v_pipe_efficiency(a):
    k, t = a
    return num_str(Fraction(t * (k + 1), k))


def v_pipe_half(a):
    x, = a
    return num_str(Fraction(x, 2))


def v_pipe_two_drains(a):
    x, y, z = a
    return num_str(1 / (Fraction(1, x) - Fraction(1, y) - Fraction(1, z)))


def v_pipe_percent(a):
    x, d = a
    return pct_str(Fraction(d * 100, x))


def v_pipe_ratio(a):
    x, y = a
    return _ratio(y, x)


def v_pipe_alternate(a):
    x, y = a
    return num_str(Fraction(2 * x * y, x + y))


def v_pipe_waste(a):
    x, t = a
    return num_str(Fraction(x * t, t - x))


def v_pipe_open_close(a):
    x, y, d = a
    return num_str(Fraction(d) + (1 - Fraction(d) * (Fraction(1, x) - Fraction(1, y))) / Fraction(1, x))


def v_pipe_three_half(a):
    x, y, z = a
    full = Fraction(x * y * z, x * y + x * z + y * z)
    return num_str(full / 2)


def v_pipe_two_tanks(a):
    v1, v2, r1, r2 = a
    return num_str(Fraction(v1 + v2, r1 + r2))


def v_pipe_time_diff(a):
    x, t = a
    s = Fraction(str(t))
    b = -(Fraction(x) + 2 * s)
    c = s * x
    d = b * b - 4 * c
    rn, rd = math.isqrt(d.numerator), math.isqrt(d.denominator)
    assert rn * rn == d.numerator and rd * rd == d.denominator, a
    return num_str((-b + Fraction(rn, rd)) / 2)


def v_pipe_rate(a):
    v, t = a
    return num_str(Fraction(v, t))


def v_pipe_three_quarter(a):
    x, = a
    return num_str(Fraction(3 * x, 4))


def v_tsd_speed(a):
    d, t = a
    return num_str(Fraction(str(d)) / Fraction(str(t)))


def v_tsd_time(a):
    d, s = a
    return num_str(Fraction(d, s))


def v_tsd_distance(a):
    s, t = a
    return num_str(Fraction(str(s)) * Fraction(str(t)))


def v_tsd_unit(a):
    s, = a
    return num_str(Fraction(s * 5, 18))


def v_tsd_mps_kmh(a):
    s, = a
    return num_str(Fraction(s * 18, 5))


def v_tsd_avg_dist(a):
    x, y = a
    return num_str(Fraction(2 * x * y, x + y))


def v_tsd_avg_time(a):
    x, y = a
    return num_str(Fraction(x + y, 2))


def v_tsd_opposite(a):
    l1, l2, s1, s2 = a
    return num_str(Fraction(l1 + l2, s1 + s2))


def v_tsd_same(a):
    l1, l2, s1, s2 = a
    return num_str(Fraction(l1 + l2, s1 - s2))


def v_tsd_pole(a):
    l, s = a
    return num_str(Fraction(l, s))


def v_tsd_platform(a):
    l, p, s = a
    return num_str(Fraction(l + p, s))


def v_tsd_late_early(a):
    x, y, late, early = a
    return num_str(Fraction(x * y * (late + early), 60 * (y - x)))


def v_tsd_speed_ratio(a):
    x, y = a
    return _ratio(y, x)


def v_tsd_three_parts(a):
    x, y = a
    return num_str(Fraction(3 * x * y, 2 * x + y))


def v_tsd_overtake(a):
    x, y, d = a
    return num_str(Fraction(y * d, y - x))


def v_tsd_circular(a):
    l, x, y = a
    return num_str(Fraction(l, x + y))


def v_tsd_walk_bus(a):
    s1, t1, s2, t2 = a
    return num_str(Fraction(str(s1)) * Fraction(str(t1)) + Fraction(str(s2)) * Fraction(str(t2)))


def v_tsd_speed_increase(a):
    p, = a
    return pct_str(Fraction(p * 100, 100 + p))


def v_tsd_stoppage(a):
    x, y = a
    return num_str(Fraction((y - x) * 60, y))


def v_tsd_two_parts(a):
    d, x, y = a
    return num_str(Fraction(d, 2 * x) + Fraction(d, 2 * y))


def v_age_father_twice(a):
    k, m, t = a
    return num_str(Fraction(t * (m - 1), k - m))


def v_age_ratio_sum(a):
    x, y, s = a
    return num_str(Fraction(s * x, x + y))


def v_age_ratio_after(a):
    x, y, z, w, t = a
    k = Fraction(t * (z - w), x * w - y * z)
    return num_str(y * k)


def v_age_ratio_before(a):
    x, y, z, w, t = a
    k = Fraction(t * (w - z), x * w - y * z)
    return num_str(y * k)


def v_age_diff_ratio(a):
    x, y, d = a
    return num_str(Fraction(d * y, y - x))


def v_age_sum_diff(a):
    s, d = a
    return num_str(Fraction(s + d, 2))


def v_age_three_ratio(a):
    x, y, z, s = a
    return num_str(Fraction(s * y, x + y + z))


def v_age_average(a):
    avg, x, y = a
    return num_str(Fraction(2 * avg * x, x + y))


def v_age_father_sum(a):
    k, s = a
    return num_str(Fraction(s, k + 1))


def v_age_mother_daughter(a):
    k, s, t = a
    return num_str(Fraction(s - 2 * t, k + 1))


def v_age_ratio_change(a):
    x, y, z, w, t = a
    k = Fraction(t * (z - w), x * w - y * z)
    return num_str((x + y) * k)


def v_age_years_ago(a):
    k, m, t = a
    return num_str(Fraction(t * (m - 1), m - k))


def v_age_future_sum(a):
    s, t = a
    return num_str(s + 2 * t)


def v_age_ratio_after_sum(a):
    x, y, s, t = a
    return num_str(Fraction((s - 2 * t) * x, x + y))


def v_age_father_after(a):
    k, age, t = a
    return num_str(Fraction(age - t, k))


def v_age_reverse(a):
    k, m, t = a
    return num_str(Fraction(k - t * (m - 1), m - 1))


def v_age_teacher_student(a):
    k, d = a
    return num_str(Fraction(d, k - 1))


def v_age_percent(a):
    p, s = a
    return num_str(Fraction(s * p, 100 + p))


def v_age_years_since(a):
    k, m, son = a
    return num_str(Fraction(son * (m - k), m - 1))


def v_age_sum_ratio_diff(a):
    s, x, y = a
    return num_str(Fraction(s * (y - x), x + y))


def v_area_triangle(a):
    b, h = a
    return num_str(Fraction(b * h, 2))


def v_area_rectangle(a):
    l, b = a
    return num_str(l * b)


def v_perimeter_rectangle(a):
    l, b = a
    return num_str(2 * (l + b))


def v_area_square(a):
    x, = a
    return num_str(x * x)


def v_perimeter_square(a):
    x, = a
    return num_str(4 * x)


def v_area_circle(a):
    r, = a
    return num_str(Fraction(22 * r * r, 7))


def v_circumference_circle(a):
    r, = a
    return num_str(Fraction(44 * r, 7))


def v_area_parallelogram(a):
    b, h = a
    return num_str(b * h)


def v_area_trapezium(a):
    x, y, h = a
    return num_str(Fraction((x + y) * h, 2))


def v_area_rhombus(a):
    x, y = a
    return num_str(Fraction(x * y, 2))


def v_perimeter_rhombus(a):
    x, = a
    return num_str(4 * x)


def v_area_semicircle(a):
    r, = a
    return num_str(Fraction(11 * r * r, 7))


def v_perimeter_semicircle(a):
    r, = a
    return num_str(Fraction(36 * r, 7))


def v_area_ring(a):
    R, r = a
    return num_str(Fraction(22 * (R * R - r * r), 7))


def v_area_rectangle_path(a):
    l, b, w = a
    return num_str((l + 2 * w) * (b + 2 * w) - l * b)


def v_perimeter_equilateral(a):
    x, = a
    return num_str(3 * x)


def v_area_square_diagonal(a):
    d, = a
    return num_str(Fraction(d * d, 2))


def v_rectangle_diagonal(a):
    l, b = a
    v = math.isqrt(l * l + b * b)
    assert v * v == l * l + b * b, a
    return str(v)


def v_area_circle_diameter(a):
    d, = a
    r = d // 2
    return num_str(Fraction(22 * r * r, 7))


def v_area_square_perimeter(a):
    p, = a
    return num_str(Fraction(p * p, 16))


def v_cube_volume(a):
    x, = a
    return num_str(x ** 3)


def v_cube_surface(a):
    x, = a
    return num_str(6 * x * x)


def v_cuboid_volume(a):
    l, b, h = a
    return num_str(l * b * h)


def v_cuboid_surface(a):
    l, b, h = a
    return num_str(2 * (l * b + b * h + h * l))


def v_cylinder_volume(a):
    r, h = a
    return num_str(Fraction(22 * r * r * h, 7))


def v_cylinder_surface(a):
    r, h = a
    return num_str(Fraction(44 * r * (r + h), 7))


def v_cylinder_curved(a):
    r, h = a
    return num_str(Fraction(44 * r * h, 7))


def v_sphere_surface(a):
    r, = a
    return num_str(Fraction(88 * r * r, 7))


def v_sphere_volume(a):
    r, = a
    return num_str(Fraction(88 * r ** 3, 21))


def v_cone_volume(a):
    r, h = a
    return num_str(Fraction(22 * r * r * h, 21))


def v_cone_curved(a):
    r, h = a
    l = math.isqrt(r * r + h * h)
    assert l * l == r * r + h * h, a
    return num_str(Fraction(22 * r * l, 7))


def v_cone_total(a):
    r, h = a
    l = math.isqrt(r * r + h * h)
    assert l * l == r * r + h * h, a
    return num_str(Fraction(22 * r * (l + r), 7))


def v_hemisphere_volume(a):
    r, = a
    return num_str(Fraction(44 * r ** 3, 21))


def v_hemisphere_surface(a):
    r, = a
    return num_str(Fraction(66 * r * r, 7))


def v_cuboid_diagonal(a):
    l, b, h = a
    v = math.isqrt(l * l + b * b + h * h)
    assert v * v == l * l + b * b + h * h, a
    return str(v)


def v_cube_edge_from_volume(a):
    v, = a
    r = round(v ** (1 / 3))
    assert r ** 3 == v, a
    return str(r)


def v_cube_edge_from_surface(a):
    s, = a
    r = math.isqrt(s // 6)
    assert 6 * r * r == s, a
    return str(r)


def v_cylinder_radius_from_volume(a):
    v, h = a
    r = math.isqrt(7 * v // (22 * h))
    assert 22 * r * r * h == 7 * v, a
    return str(r)


def v_cuboid_volume_from_area(a):
    area, h = a
    return num_str(area * h)


def v_cylinder_capacity_litres(a):
    v, = a
    return num_str(Fraction(v, 1000))


def v_boat_down(a):
    b, s = a
    return num_str(b + s)


def v_boat_up(a):
    b, s = a
    return num_str(b - s)


def v_boat_still(a):
    d, u = a
    return num_str(Fraction(d + u, 2))


def v_boat_stream(a):
    d, u = a
    return num_str(Fraction(d - u, 2))


def v_boat_time_down(a):
    d, s = a
    return num_str(Fraction(d, s))


def v_boat_time_up(a):
    d, s = a
    return num_str(Fraction(d, s))


def v_boat_round(a):
    d, x, y = a
    return num_str(Fraction(d, x) + Fraction(d, y))


def v_boat_distance_round(a):
    t, x, y = a
    return num_str(Fraction(str(t)) / (Fraction(1, x) + Fraction(1, y)))


def v_boat_ratio(a):
    x, y, s = a
    return num_str(Fraction(s * (x + y), x - y))


def v_boat_same_dist(a):
    t1, t2, s = a
    return num_str(Fraction(s * (t1 + t2), t2 - t1))


def v_boat_stream_times(a):
    d, t1, t2 = a
    return num_str(Fraction(d, 2) * (Fraction(1, t1) - Fraction(1, t2)))


def v_boat_from_times(a):
    d, t1, t2 = a
    return num_str(Fraction(d, 2) * (Fraction(1, t1) + Fraction(1, t2)))


def v_boat_time_diff(a):
    b, s, d = a
    return num_str(Fraction(2 * d * s, b * b - s * s))


def v_boat_time_ratio(a):
    b, s = a
    return _ratio(b + s, b - s)


def v_boat_distance_ratio(a):
    x, y = a
    return _ratio(x + y, x - y)


def v_boat_avg(a):
    d, u = a
    return num_str(Fraction(2 * d * u, d + u))


def v_boat_from_down(a):
    d, s = a
    return num_str(d - s)


def v_boat_stream_from_up(a):
    b, u = a
    return num_str(b - u)


def v_boat_down_distance(a):
    b, s, t = a
    return num_str((b + s) * t)


def v_boat_meet(a):
    d, x, y = a
    return num_str(Fraction(d, x + y))


def v_alg_linear(a):
    x, y = a
    return num_str(y - x)


def v_alg_linear_mul(a):
    x, y = a
    return num_str(Fraction(y, x))


def v_alg_two_step(a):
    x, y, z = a
    return num_str(Fraction(z - y, x))


def v_alg_bracket(a):
    x, y, z = a
    return num_str(Fraction(z, x) - y)


def v_alg_fraction(a):
    x, y, z = a
    return num_str((z - y) * x)


def v_alg_two_var_sum(a):
    s, d = a
    return num_str(Fraction(s + d, 2))


def v_alg_substitute(a):
    s, p = a
    return num_str(s * s - 2 * p)


def v_alg_diff_square(a):
    s, d = a
    return num_str(s * d)


def v_alg_simplify(a):
    x, y, z = a
    return num_str(x + y + z)


def v_alg_expand(a):
    x, y = a
    return num_str(x * y)


def v_alg_ratio(a):
    x, y, s = a
    return num_str(Fraction(s * x, x + y))


def v_alg_percent(a):
    p, v = a
    return num_str(Fraction(v * 100, p))


def v_alg_avg(a):
    x, = a
    return num_str(5 * x)


def v_alg_sequence(a):
    x, d, n = a
    return num_str(x + (n - 1) * d)


def v_alg_sum_sequence(a):
    x, d, n = a
    return num_str(Fraction(n, 2) * (2 * x + (n - 1) * d))


def v_di_total(a):
    return num_str(sum(a))


def v_di_average(a):
    return num_str(Fraction(sum(a), 5))


def v_di_percent(a):
    return pct_str(Fraction(a[1] * 100, sum(a)))


def v_di_ratio(a):
    return _ratio(a[0], a[4])


def v_di_range(a):
    return num_str(max(a) - min(a))


def extra_check(kind, item, opts, key_index):
    if kind == "between":
        n1, d1, n2, d2, cn, cd = item["args"]
        lo, hi = sorted([Fraction(n1, d1), Fraction(n2, d2)])
        inside = [o for o in opts if lo < parse_num(o) < hi]
        if len(inside) != 1 or inside[0] != opts[key_index]:
            return f"between options: {inside} not exactly the key"
    if kind == "cmp_surds":
        truth = [eval_surd_rel(o) for o in opts]
        if sum(truth) != 1 or not truth[key_index]:
            return f"surd relation options: {truth} not exactly the key"
    if kind in ("frac_cmp", "dec_cmp"):
        truth = [eval_rel(o) for o in opts]
        if sum(truth) != 1 or not truth[key_index]:
            return f"relation options: {truth} not exactly the key"
    return None


def v_simplify_surd(a):
    x, y = simplify_rad(a[0])
    return surd_str(x, y)


def v_add_surds(a):
    r = a[0][1]
    v = sum(c for c, _ in a)
    return surd_str(v, r) if v else "0"


def v_mul_surds(a):
    c1, r1, c2, r2 = a
    x, y = simplify_rad(r1 * r2)
    return surd_str(c1 * c2 * x, y)


def v_div_surds(a):
    c1, r1, c2, r2 = a
    assert c1 % c2 == 0 and r1 % r2 == 0, a
    x, y = simplify_rad(r1 // r2)
    return surd_str((c1 // c2) * x, y)


def v_rationalize1(a):
    x, y = a
    assert x % y == 0, a
    return surd_str(x // y, y)


def v_rationalize2(a):
    x, y = a
    return f"(\u221a{x}-\u221a{y})/{x-y}"


def v_cmp_surds(a):
    c1, r1, c2, r2 = a
    v1, v2 = c1 * c1 * r1, c2 * c2 * r2
    hi, lo = ((c1, r1), (c2, r2)) if v1 > v2 else ((c2, r2), (c1, r1))
    return f"{hi[0]}\u221a{hi[1]} > {lo[0]}\u221a{lo[1]}"


def v_order_surds(a):
    return " < ".join(f"{c}\u221a{r}" for c, r in sorted(a, key=lambda t: t[0] * t[0] * t[1]))


def v_idx_mul(a):
    x, m, n = a
    return f"{x}^{m+n}"


def v_idx_div(a):
    x, m, n = a
    return f"{x}^{m-n}"


def v_idx_pow(a):
    x, m, n = a
    return f"{x}^{m*n}"


def v_neg_exp(a):
    x, n = a
    return frac(1, x ** n)


def v_frac_exp(a):
    b, n, d = a
    v = round(b ** (n / d))
    assert v ** d == b ** n, a
    return str(v)


def v_solve_exp(a):
    base, num, den = a
    rhs = Fraction(num, den)
    for x in range(-12, 25):
        if Fraction(base) ** x == rhs:
            return str(x)
    raise AssertionError(f"no integer exponent for {a}")


def v_nested(a):
    x, y = a
    if math.isqrt(x) ** 2 == x:
        return f"{math.isqrt(x)}+\u221a{y}"
    return f"\u221a{x}+\u221a{y}"


def v_eval_indices(a):
    base, exps = a
    return str(base ** sum(exps))


def v_mix_idx(a):
    base, exps, dexp = a
    return str(base ** (sum(exps) - dexp))


def v_rat_sum(a):
    n = a[0]
    x, y = simplify_rad(n)
    coef = Fraction(2, n - 1) * x
    if coef.denominator == 1:
        return surd_str(coef.numerator, y) if y != 1 else str(coef.numerator)
    return f"{coef.numerator}\u221a{y}/{coef.denominator}"


def v_eval_two(a):
    b1, n1, d1, b2, n2, d2 = a
    v1 = round(b1 ** (n1 / d1))
    v2 = round(b2 ** (n2 / d2))
    assert v1 ** d1 == b1 ** n1 and v2 ** d2 == b2 ** n2, a
    return str(v1 + v2)


def v_identity_surd(a):
    return str(2 * a[0])


def surd_str(c, r):
    c, r = int(c), int(r)
    if r == 1:
        return str(c)
    return f"{c}\u221a{r}"


def simplify_rad(n):
    a, b = 1, n
    for p, e in prime_factors(n).items():
        a *= p ** (e // 2)
        b //= p ** (2 * (e // 2))
    return a, b


def parse_surd(text):
    s = str(text).strip()
    if "\u221a" not in s:
        return Fraction(Decimal(s))
    if s.startswith("\u221a"):
        c, r = 1, int(s[1:])
    else:
        c, r = s.split("\u221a")
        c, r = int(c), int(r)
    return Fraction(c) * Fraction(Decimal(r).sqrt())


def eval_surd_rel(text):
    m = re.match(r"(.+?)\s*([<>=])\s*(.+)", str(text))
    a, sym, b = m.group(1), m.group(2), m.group(3)
    x, y = parse_surd(a), parse_surd(b)
    return {"<": x < y, ">": x > y, "=": x == y}[sym]


REGISTRY = {
    "lcm": v_lcm,
    "hcf": v_hcf,
    "other": v_other,
    "hcf_frac": v_hcf_frac,
    "lcm_frac": v_lcm_frac,
    "remainder_same": v_remainder_same,
    "greatest_remainder": v_greatest_remainder,
    "least_deficit": v_least_deficit,
    "time_after": v_time_after,
    "least_square": v_least_square,
    "add_divisible": v_add_divisible,
    "sub_divisible": v_sub_divisible,
    "dec_lcm": v_dec_lcm,
    "dec_hcf": v_dec_hcf,
    "pair_count": v_pair_count,
    "greatest_remainder_diff": v_greatest_remainder_diff,
    "lcm_hcf_quotient": v_lcm_hcf_quotient,
    "frac_cmp": v_frac_cmp,
    "order_frac": v_order_frac,
    "frac_add": v_frac_add,
    "frac_sub": v_frac_sub,
    "frac_mul": v_frac_mul,
    "frac_div": v_frac_div,
    "complex_frac": v_complex_frac,
    "frac_of": v_frac_of,
    "mixed_op": v_mixed_op,
    "rec_to_frac": v_rec_to_frac,
    "to_decimal": v_to_decimal,
    "dec_op": v_dec_op,
    "order_dec": v_order_dec,
    "between": v_between,
    "expr_add_mul": v_expr_add_mul,
    "remaining": v_remaining,
    "reciprocal": v_reciprocal,
    "dec_cmp": v_dec_cmp,
    "sqrt_int": v_sqrt_int,
    "sqrt_dec": v_sqrt_dec,
    "sqrt_frac": v_sqrt_frac,
    "cbrt_int": v_cbrt_int,
    "cbrt_dec": v_cbrt_dec,
    "cbrt_frac": v_cbrt_frac,
    "mult_square": v_mult_square,
    "div_square": v_mult_square,
    "add_square": v_add_square,
    "sub_square": v_sub_square,
    "mult_cube": v_mult_cube,
    "div_cube": v_div_cube,
    "sqrt_prod": v_sqrt_prod,
    "sqrt_quot": v_sqrt_quot,
    "digits_sqrt": v_digits_sqrt,
    "unit_square": v_unit_square,
    "square5": v_square5,
    "diff_sq": v_diff_sq,
    "simplify_rad": v_simplify_rad,
    "combined_root": v_combined_root,
    "simplify_surd": v_simplify_surd,
    "add_surds": v_add_surds,
    "mul_surds": v_mul_surds,
    "div_surds": v_div_surds,
    "rationalize1": v_rationalize1,
    "rationalize2": v_rationalize2,
    "cmp_surds": v_cmp_surds,
    "order_surds": v_order_surds,
    "idx_mul": v_idx_mul,
    "idx_div": v_idx_div,
    "idx_pow": v_idx_pow,
    "neg_exp": v_neg_exp,
    "frac_exp": v_frac_exp,
    "solve_exp": v_solve_exp,
    "nested": v_nested,
    "eval_indices": v_eval_indices,
    "mix_idx": v_mix_idx,
    "rat_sum": v_rat_sum,
    "eval_two": v_eval_two,
    "identity_surd": v_identity_surd,
    "pct_of": v_pct_of,
    "pct_what": v_pct_what,
    "pct_base": v_pct_base,
    "pct_inc": v_pct_inc,
    "pct_dec": v_pct_dec,
    "pct_change": v_pct_change,
    "pct_successive": v_pct_successive,
    "pct_successive_dec": v_pct_successive_dec,
    "pct_rev_inc": v_pct_rev_inc,
    "pct_rev_dec": v_pct_rev_dec,
    "pct_chain": v_pct_chain,
    "pct_more_less": v_pct_more_less,
    "pct_pop": v_pct_pop,
    "pct_fail": v_pct_fail,
    "pct_votes": v_pct_votes,
    "pct_commodity": v_pct_commodity,
    "pct_frac": v_pct_frac,
    "pct_decimal": v_pct_decimal,
    "pct_mix": v_pct_mix,
    "pct_profit": v_pct_profit,
    "pct_error": v_pct_error,
    "pl_profit_pct": v_pl_profit_pct,
    "pl_loss_pct": v_pl_loss_pct,
    "pl_sp_profit": v_pl_sp_profit,
    "pl_sp_loss": v_pl_sp_loss,
    "pl_cp_profit": v_pl_cp_profit,
    "pl_cp_loss": v_pl_cp_loss,
    "pl_profit_amt": v_pl_profit_amt,
    "pl_loss_amt": v_pl_loss_amt,
    "pl_two_items": v_pl_two_items,
    "pl_false_weight": v_pl_false_weight,
    "pl_markup_discount": v_pl_markup_discount,
    "pl_ratio": v_pl_ratio,
    "pl_equal_cp": v_pl_equal_cp,
    "pl_sell_to_gain": v_pl_sell_to_gain,
    "pl_fraction": v_pl_fraction,
    "pl_double": v_pl_double,
    "pl_chain": v_pl_chain,
    "pl_articles": v_pl_articles,
    "pl_mix": v_pl_mix,
    "pl_overall": v_pl_overall,
    "disc_sp": v_disc_sp,
    "disc_pct": v_disc_pct,
    "disc_mp": v_disc_mp,
    "disc_amt": v_disc_amt,
    "disc_succ": v_disc_succ,
    "disc_succ_sp": v_disc_succ_sp,
    "disc_markup": v_disc_markup,
    "disc_cp": v_disc_cp,
    "disc_mp_profit": v_disc_mp_profit,
    "disc_three": v_disc_three,
    "disc_free": v_disc_free,
    "disc_tax": v_disc_tax,
    "disc_cp_loss": v_disc_cp_loss,
    "disc_fraction": v_disc_fraction,
    "disc_rise_fall": v_disc_rise_fall,
    "disc_two_articles": v_disc_two_articles,
    "disc_break_even": v_disc_break_even,
    "disc_actual": v_disc_actual,
    "si": v_si,
    "si_amount": v_si_amount,
    "si_rate": v_si_rate,
    "si_time": v_si_time,
    "si_principal": v_si_principal,
    "si_double": v_si_double,
    "si_triple": v_si_triple,
    "si_ci_diff2": v_si_ci_diff2,
    "si_ci_diff3": v_si_ci_diff3,
    "ci_amount": v_ci_amount,
    "ci_interest": v_ci_interest,
    "ci_half": v_ci_half,
    "ci_quarter": v_ci_quarter,
    "ci_rate": v_ci_rate,
    "ci_time": v_ci_time,
    "ci_principal": v_ci_principal,
    "ci_depreciate": v_ci_depreciate,
    "si_ci_ratio": v_si_ci_ratio,
    "ci_two_rates": v_ci_two_rates,
    "ci_growth": v_ci_growth,
    "ratio_share": v_ratio_share,
    "ratio_simplify": v_ratio_simplify,
    "ratio_sum": v_ratio_sum,
    "ratio_diff": v_ratio_diff,
    "ratio_three": v_ratio_three,
    "ratio_prop": v_ratio_prop,
    "ratio_compound": v_ratio_compound,
    "ratio_inverse": v_ratio_inverse,
    "ratio_add": v_ratio_add,
    "ratio_age": v_ratio_age,
    "ratio_income": v_ratio_income,
    "ratio_work": v_ratio_work,
    "ratio_speed": v_ratio_speed,
    "ratio_map": v_ratio_map,
    "ratio_continued": v_ratio_continued,
    "ratio_dividend": v_ratio_dividend,
    "ratio_third": v_ratio_third,
    "ratio_mean": v_ratio_mean,
    "ratio_duplicate": v_ratio_duplicate,
    "ratio_compare": v_ratio_compare,
    "part_share": v_part_share,
    "part_ratio": v_part_ratio,
    "part_total": v_part_total,
    "part_capital": v_part_capital,
    "part_time": v_part_time,
    "part_join": v_part_join,
    "part_withdraw": v_part_withdraw,
    "part_salary": v_part_salary,
    "part_loss": v_part_loss,
    "part_three": v_part_three,
    "part_percent": v_part_percent,
    "part_missing_capital": v_part_missing_capital,
    "part_missing_time": v_part_missing_time,
    "part_profit_ratio": v_part_profit_ratio,
    "part_average_capital": v_part_average_capital,
    "part_interest": v_part_interest,
    "part_new_capital": v_part_new_capital,
    "part_total_capital": v_part_total_capital,
    "part_equal_share": v_part_equal_share,
    "part_capital_change": v_part_capital_change,
    "mix_alligation": v_mix_alligation,
    "mix_two": v_mix_two,
    "mix_price": v_mix_price,
    "mix_add_water": v_mix_add_water,
    "mix_evaporate": v_mix_evaporate,
    "mix_replace": v_mix_replace,
    "mix_repeated": v_mix_repeated,
    "mix_three": v_mix_three,
    "mix_two_vessels": v_mix_two_vessels,
    "mix_equal": v_mix_equal,
    "mix_profit": v_mix_profit,
    "mix_cheat": v_mix_cheat,
    "mix_add_pure": v_mix_add_pure,
    "mix_concentration": v_mix_concentration,
    "mix_alligation_amount": v_mix_alligation_amount,
    "mix_milk_water_ratio": v_mix_milk_water_ratio,
    "mix_dry_fruit": v_mix_dry_fruit,
    "mix_salt_add": v_mix_salt_add,
    "mix_price_profit": v_mix_price_profit,
    "mix_alligation_profit": v_mix_alligation_profit,
    "work_together": v_work_together,
    "work_alone": v_work_alone,
    "work_three": v_work_three,
    "work_days_remaining": v_work_days_remaining,
    "work_ratio_efficiency": v_work_ratio_efficiency,
    "work_wages": v_work_wages,
    "work_more_men": v_work_more_men,
    "work_alternate": v_work_alternate,
    "work_leave": v_work_leave,
    "work_efficiency_ratio": v_work_efficiency_ratio,
    "work_men_days": v_work_men_days,
    "work_wages_three": v_work_wages_three,
    "work_hours_ratio": v_work_hours_ratio,
    "work_wages_daily": v_work_wages_daily,
    "work_clock": v_work_clock,
    "work_three_alone": v_work_three_alone,
    "work_more_days": v_work_more_days,
    "work_remaining": v_work_remaining,
    "work_wages_three_c": v_work_wages_three_c,
    "work_time_ratio": v_work_time_ratio,
    "pipe_empty": v_pipe_empty,
    "pipe_fill_together": v_pipe_fill_together,
    "pipe_three_fill": v_pipe_three_fill,
    "pipe_two_fill_one_drain": v_pipe_two_fill_one_drain,
    "pipe_remaining": v_pipe_remaining,
    "pipe_leave": v_pipe_leave,
    "pipe_capacity": v_pipe_capacity,
    "pipe_efficiency": v_pipe_efficiency,
    "pipe_half": v_pipe_half,
    "pipe_two_drains": v_pipe_two_drains,
    "pipe_percent": v_pipe_percent,
    "pipe_ratio": v_pipe_ratio,
    "pipe_alternate": v_pipe_alternate,
    "pipe_waste": v_pipe_waste,
    "pipe_open_close": v_pipe_open_close,
    "pipe_three_half": v_pipe_three_half,
    "pipe_two_tanks": v_pipe_two_tanks,
    "pipe_time_diff": v_pipe_time_diff,
    "pipe_rate": v_pipe_rate,
    "pipe_three_quarter": v_pipe_three_quarter,
    "tsd_speed": v_tsd_speed,
    "tsd_time": v_tsd_time,
    "tsd_distance": v_tsd_distance,
    "tsd_unit": v_tsd_unit,
    "tsd_mps_kmh": v_tsd_mps_kmh,
    "tsd_avg_dist": v_tsd_avg_dist,
    "tsd_avg_time": v_tsd_avg_time,
    "tsd_opposite": v_tsd_opposite,
    "tsd_same": v_tsd_same,
    "tsd_pole": v_tsd_pole,
    "tsd_platform": v_tsd_platform,
    "tsd_late_early": v_tsd_late_early,
    "tsd_speed_ratio": v_tsd_speed_ratio,
    "tsd_three_parts": v_tsd_three_parts,
    "tsd_overtake": v_tsd_overtake,
    "tsd_circular": v_tsd_circular,
    "tsd_walk_bus": v_tsd_walk_bus,
    "tsd_speed_increase": v_tsd_speed_increase,
    "tsd_stoppage": v_tsd_stoppage,
    "tsd_two_parts": v_tsd_two_parts,
    "age_father_twice": v_age_father_twice,
    "age_ratio_sum": v_age_ratio_sum,
    "age_ratio_after": v_age_ratio_after,
    "age_ratio_before": v_age_ratio_before,
    "age_diff_ratio": v_age_diff_ratio,
    "age_sum_diff": v_age_sum_diff,
    "age_three_ratio": v_age_three_ratio,
    "age_average": v_age_average,
    "age_father_sum": v_age_father_sum,
    "age_mother_daughter": v_age_mother_daughter,
    "age_ratio_change": v_age_ratio_change,
    "age_years_ago": v_age_years_ago,
    "age_future_sum": v_age_future_sum,
    "age_ratio_after_sum": v_age_ratio_after_sum,
    "age_father_after": v_age_father_after,
    "age_reverse": v_age_reverse,
    "age_teacher_student": v_age_teacher_student,
    "age_percent": v_age_percent,
    "age_years_since": v_age_years_since,
    "age_sum_ratio_diff": v_age_sum_ratio_diff,
    "area_triangle": v_area_triangle,
    "area_rectangle": v_area_rectangle,
    "perimeter_rectangle": v_perimeter_rectangle,
    "area_square": v_area_square,
    "perimeter_square": v_perimeter_square,
    "area_circle": v_area_circle,
    "circumference_circle": v_circumference_circle,
    "area_parallelogram": v_area_parallelogram,
    "area_trapezium": v_area_trapezium,
    "area_rhombus": v_area_rhombus,
    "perimeter_rhombus": v_perimeter_rhombus,
    "area_semicircle": v_area_semicircle,
    "perimeter_semicircle": v_perimeter_semicircle,
    "area_ring": v_area_ring,
    "area_rectangle_path": v_area_rectangle_path,
    "perimeter_equilateral": v_perimeter_equilateral,
    "area_square_diagonal": v_area_square_diagonal,
    "rectangle_diagonal": v_rectangle_diagonal,
    "area_circle_diameter": v_area_circle_diameter,
    "area_square_perimeter": v_area_square_perimeter,
    "cube_volume": v_cube_volume,
    "cube_surface": v_cube_surface,
    "cuboid_volume": v_cuboid_volume,
    "cuboid_surface": v_cuboid_surface,
    "cylinder_volume": v_cylinder_volume,
    "cylinder_surface": v_cylinder_surface,
    "cylinder_curved": v_cylinder_curved,
    "sphere_surface": v_sphere_surface,
    "sphere_volume": v_sphere_volume,
    "cone_volume": v_cone_volume,
    "cone_curved": v_cone_curved,
    "cone_total": v_cone_total,
    "hemisphere_volume": v_hemisphere_volume,
    "hemisphere_surface": v_hemisphere_surface,
    "cuboid_diagonal": v_cuboid_diagonal,
    "cube_edge_from_volume": v_cube_edge_from_volume,
    "cube_edge_from_surface": v_cube_edge_from_surface,
    "cylinder_radius_from_volume": v_cylinder_radius_from_volume,
    "cuboid_volume_from_area": v_cuboid_volume_from_area,
    "cylinder_capacity_litres": v_cylinder_capacity_litres,
    "boat_down": v_boat_down,
    "boat_up": v_boat_up,
    "boat_still": v_boat_still,
    "boat_stream": v_boat_stream,
    "boat_time_down": v_boat_time_down,
    "boat_time_up": v_boat_time_up,
    "boat_round": v_boat_round,
    "boat_distance_round": v_boat_distance_round,
    "boat_ratio": v_boat_ratio,
    "boat_same_dist": v_boat_same_dist,
    "boat_stream_times": v_boat_stream_times,
    "boat_from_times": v_boat_from_times,
    "boat_time_diff": v_boat_time_diff,
    "boat_time_ratio": v_boat_time_ratio,
    "boat_distance_ratio": v_boat_distance_ratio,
    "boat_avg": v_boat_avg,
    "boat_from_down": v_boat_from_down,
    "boat_stream_from_up": v_boat_stream_from_up,
    "boat_down_distance": v_boat_down_distance,
    "boat_meet": v_boat_meet,
    "alg_linear": v_alg_linear,
    "alg_linear_mul": v_alg_linear_mul,
    "alg_two_step": v_alg_two_step,
    "alg_bracket": v_alg_bracket,
    "alg_fraction": v_alg_fraction,
    "alg_two_var_sum": v_alg_two_var_sum,
    "alg_substitute": v_alg_substitute,
    "alg_diff_square": v_alg_diff_square,
    "alg_simplify": v_alg_simplify,
    "alg_expand": v_alg_expand,
    "alg_ratio": v_alg_ratio,
    "alg_percent": v_alg_percent,
    "alg_avg": v_alg_avg,
    "alg_sequence": v_alg_sequence,
    "alg_sum_sequence": v_alg_sum_sequence,
    "di_total": v_di_total,
    "di_average": v_di_average,
    "di_percent": v_di_percent,
    "di_ratio": v_di_ratio,
    "di_range": v_di_range,
}

def verify_leaf(leaf):
    bank = json.load(open(os.path.join(DATA, leaf, "question-001.json"), encoding="utf-8"))
    manifest = json.load(open(os.path.join(VERIFY, f"combo-maths-{leaf}.json"), encoding="utf-8"))
    by_id = {q["id"]: q for q in bank}
    errors = []
    verified = 0
    slots = {0: 0, 1: 0, 2: 0, 3: 0}

    for item in manifest["items"]:
        q = by_id.get(item["id"])
        if q is None:
            errors.append(f"{item['id']}: missing from bank")
            continue
        fn = REGISTRY.get(item["kind"])
        if fn is None:
            errors.append(f"{item['id']}: no verifier for kind {item['kind']}")
            continue
        try:
            got = fn(item["args"])
        except AssertionError as e:
            errors.append(f"{item['id']}: constraint failed: {e}")
            continue
        if bare(got) != bare(item["answer"]):
            errors.append(f"{item['id']}: manifest answer {item['answer']} != recomputed {got}")
            continue
        opts = [o["en"] for o in q["options"]]
        if len(set(opts)) != 4:
            errors.append(f"{item['id']}: options not distinct {opts}")
            continue
        if not (0 <= q["correct"] < 4):
            errors.append(f"{item['id']}: bad correct index {q['correct']}")
            continue
        if bare(opts[q["correct"]]) != bare(got):
            errors.append(f"{item['id']}: key {opts[q['correct']]!r} != recomputed {got!r}")
            continue
        if not q["q"].get("en") or not q["q"].get("as") or not q["explanation"].get("en") or not q["explanation"].get("as"):
            errors.append(f"{item['id']}: missing language text")
            continue
        ex = extra_check(item["kind"], item, opts, q["correct"])
        if ex:
            errors.append(f"{item['id']}: {ex}")
            continue
        verified += 1

    for q in bank:
        slots[q["correct"]] = slots.get(q["correct"], 0) + 1
    total = len(bank)
    worst = max(slots.values()) / total if total else 0
    if worst >= 0.5:
        errors.append(f"answer key skew: {slots}")

    print(f"{leaf}: {verified}/{len(manifest['items'])} recomputed, "
          f"{total} items, key spread {slots}")
    for e in errors:
        print("   ERROR", e)
    return not errors


def main():
    leaves = sys.argv[1:] or LEAVES
    ok = True
    for leaf in leaves:
        if not os.path.exists(os.path.join(VERIFY, f"combo-maths-{leaf}.json")):
            print(f"{leaf}: no manifest yet, skipped")
            continue
        ok = verify_leaf(leaf) and ok
    print("OK" if ok else "FAILED")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()

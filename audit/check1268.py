#!/usr/bin/env python3
"""Batch 1268, RRB NTPC compound interest: recompute every key from the row's own numbers.

Each row states its principal, rate, time and compounding, so the answer is computed with exact fractions and compared
with the keyed option. Families, checked in this order: doubling, population and depreciation, the compound-simple
difference (as a value and as a sum), a sum that becomes a known amount, a rate that is asked for, the sum from a
compound interest, the second year's interest alone, an amount, and finally the plain compound interest.
"""
import json
import math
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/compound-interest/question-001.json'


def money(text):
    return Fraction(int(re.sub(r'[^0-9]', '', text)))


def rate_of(stem):
    return Fraction(re.search(r'([\d.]+)% per annum', stem).group(1))


def period(stem):
    """Years as a fraction, so 6 months and 3 months work like any other time."""
    m = re.search(r'(\d+) months?', stem)
    if m:
        return Fraction(int(m.group(1)), 12)
    m = re.search(r'(?:for|after|in) (\d+) year', stem)
    return Fraction(int(m.group(1))) if m else None


def grow(principal, rate, years, times=1):
    return principal * (1 + rate / (100 * times)) ** (years * times)


def compute(stem):
    return classify(stem)[0]


def classify(stem):
    """Return (value, tag, data) for the family this row belongs to."""
    times = 4 if 'quarterly' in stem else 2 if 'half-yearly' in stem else 1

    m = re.search(r'(?:doubles|becomes? (\d+) times).*?in (\d+) years.*?become (\d+) times', stem)
    if m:
        k = 2 if 'doubles' in stem else int(m.group(1))
        t = int(m.group(2))
        want = int(m.group(3))
        return (Fraction(round(t * math.log(want) / math.log(k))), 'doubling', dict(k=k, t=t, want=want))

    # a rate that has to be found: the stem gives the two amounts and the time
    m = re.search(r'(?:₹([\d,]+) becomes? ₹([\d,]+)|₹([\d,]+) amount to ₹([\d,]+)) in (\d+) years', stem)
    if m and '% per annum' not in stem:
        start = money(m.group(1) or m.group(3))
        final = money(m.group(2) or m.group(4))
        n = int(m.group(5))
        return (Fraction(str(round((float(final / start) ** (1 / n) - 1) * 100, 2))), 'rate',
                dict(start=start, final=final, n=n))

    rate = rate_of(stem)
    if 'for the second year alone' in stem:
        principal = money(re.search(r'₹([\d,]+)', stem).group(1))
        return (principal * (1 + rate / 100) * rate / 100, 'second_year',
                dict(principal=principal, rate=rate))
    years = period(stem)

    if re.search(r'(increas|decreas|depreciat)', stem):
        if '2 years ago' in stem:
            now = money(re.search(r'is ([\d,]+) now', stem).group(1))
            return now / (1 + rate / 100) ** 2, 'past', dict(now=now, rate=rate)
        m = re.search(r'value after \d+ years is ₹([\d,]+)', stem)
        if m and 'present value is' in stem:
            value = money(m.group(1))
            return value / (1 - rate / 100) ** years, 'present', dict(value=value, rate=rate, n=years)
        base = money(re.search(r'(?:present population is|present value is) ₹?([\d,]+)', stem).group(1))
        sign = -1 if ('decreas' in stem or 'depreciat' in stem) else 1
        return (base * (1 + sign * rate / 100) ** years, 'growth',
                dict(base=base, rate=rate, n=years, sign=sign))

    m = re.search(r'difference between the compound interest and the simple interest on (?:a sum|₹([\d,]+))', stem)
    if m:
        if 'The sum is' in stem:
            diff = money(re.search(r'is ₹([\d,]+)\. The sum is', stem).group(1))
            if years == 2:
                return diff / (rate / 100) ** 2, 'sum_from_diff', dict(diff=diff, rate=rate, n=2)
            return diff / ((1 + rate / 100) ** 3 - 1 - 3 * rate / 100), 'sum_from_diff', dict(diff=diff, rate=rate, n=3)
        principal = money(m.group(1))
        return (grow(principal, rate, years) - principal - principal * rate * years / 100, 'diff',
                dict(principal=principal, rate=rate, n=years))

    # compound interest given, simple interest asked on the same sum, time and rate
    m = re.search(r'compound interest on ₹([\d,]+) at [\d.]+% per annum for (\d+) years is ₹([\d,]+)\. The simple interest', stem)
    if m:
        return (money(m.group(1)) * rate * int(m.group(2)) / 100, 'si_from_ci',
                dict(principal=money(m.group(1)), rate=rate, n=int(m.group(2)), ci=money(m.group(3))))

    # the compound interest exceeds the simple interest by ...
    m = re.search(r'compound interest on ₹([\d,]+) at [\d.]+% per annum for (\d+) years.*?exceeds the simple interest', stem)
    if m:
        principal = money(m.group(1))
        n = int(m.group(2))
        return (grow(principal, rate, n) - principal - principal * rate * n / 100, 'diff',
                dict(principal=principal, rate=rate, n=n))

    m = re.search(r'becomes ₹([\d,]+) in (\d+) years at (?:[\d.]+% per annum(?: compound interest)?\.?|compound interest)', stem)
    if m and 'The sum is' in stem:
        final = money(m.group(1))
        n = int(m.group(2))
        return final / (1 + rate / 100) ** n, 'sum_from_amount', dict(final=final, rate=rate, n=n)

    m = re.search(r'compound interest on a sum for (\d+) years at [\d.]+% per annum is ₹([\d,]+)', stem)
    if m:
        n, ci = int(m.group(1)), money(m.group(2))
        return ci / ((1 + rate / 100) ** n - 1), 'sum_from_ci', dict(ci=ci, rate=rate, n=n)

    principal = money(re.search(r'₹([\d,]+)', stem).group(1))
    if re.search(r'amount|amounts to', stem):
        return grow(principal, rate, years, times), 'amount', dict(principal=principal, rate=rate, n=years, times=times)
    return (grow(principal, rate, years, times) - principal, 'ci',
            dict(principal=principal, rate=rate, n=years, times=times))


def value_of(key):
    text = key.replace('₹', '').replace(',', '').replace('%', '').strip()
    if 'year' in text or not text:
        return None
    return Fraction(text)


def main():
    qs = json.load(open('/tmp/b1268.json' if os.path.exists('/tmp/b1268.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got = compute(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        want = value_of(key)
        if want is None:
            continue
        if abs(got - want) > Fraction(1, 100):
            bad.append((i, float(got), key))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

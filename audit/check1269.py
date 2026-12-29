#!/usr/bin/env python3
"""Batch 1269, RRB NTPC simple interest: recompute every key from the row's own numbers.

Simple interest is P × r × t / 100, and every row here is one arrangement of that identity: the interest, the amount,
the sum, the rate or the time, or two lendings combined. Time is read in years and months, so 3 years 4 months is
10/3 years and 5 months is 5/12. classify() returns (value, tag, data) so the explanation can show the arithmetic.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/simple-interest/question-001.json'


def money(text):
    return Fraction(int(re.sub(r'[^0-9]', '', text)))


def num(text):
    """Read '8 1/3', '12.5' or '4' as a fraction."""
    text = text.strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text)


def rate_of(stem):
    m = re.search(r'(\d+(?:\.\d+)?)%', stem)
    return num(m.group(1)) if m else None


def years_of(stem):
    """Years as a fraction, from 'for 3 years 4 months', 'in 2.5 years' or 'for 5 months'."""
    m = re.search(r'(\d+)\s*years?\s*(?:(\d+)\s*months?)?', stem)
    if m:
        total = Fraction(int(m.group(1)))
        if m.group(2):
            total += Fraction(int(m.group(2)), 12)
        return total
    m = re.search(r'(\d+)\s*months?', stem)
    if m:
        return Fraction(int(m.group(1)), 12)
    return None


def si(principal, rate, years):
    return principal * rate * years / 100


def classify(stem):
    rate = rate_of(stem)
    years = years_of(stem)
    nums = re.findall(r'₹([\d,]+)', stem)

    # ---- two-part lendings -------------------------------------------------
    m = re.search(r'₹([\d,]+) (?:is lent|lends ₹[\d,]+)? ?partly at ([\d.]+)% and the rest at ([\d.]+)% per annum'
                  r'(?: for (\d+) years)?.*?(?:total simple interest (?:for one year )?is|total simple interest is) '
                  r'₹([\d,]+)', stem)
    if m:
        total, r1, r2 = money(m.group(1)), num(m.group(2)), num(m.group(3))
        t = num(m.group(4)) if m.group(4) else Fraction(1)
        interest = money(m.group(5))
        x = (interest * 100 / t - total * r2) / (r1 - r2)
        asked = num(re.search(r'lent at ([\d.]+)% is', stem).group(1))
        value = x if asked == r1 else total - x
        return value, 'two_part', dict(total=total, r1=r1, r2=r2, t=t, interest=interest, asked=asked, x=x)

    m = re.search(r'₹([\d,]+) is lent in two parts, the first at (\d+)% for (\d+) years and the second at (\d+)% for '
                  r'(\d+) years.*?is ₹([\d,]+)', stem)
    if m:
        total, r1, t1, r2, t2, interest = (money(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)),
                                           num(m.group(5)), money(m.group(6)))
        x = (interest * 100 - total * r2 * t2) / (r1 * t1 - r2 * t2)
        return x, 'two_part_times', dict(total=total, r1=r1, t1=t1, r2=r2, t2=t2, interest=interest, x=x)

    # ---- ratios ------------------------------------------------------------
    m = re.search(r'ratio (\d+) : (\d+).*?first sum is ₹([\d,]+)', stem)
    if m:
        a, b, first = num(m.group(1)), num(m.group(2)), money(m.group(3))
        return first * b / a, 'ratio_sums', dict(a=a, b=b, first=first)

    m = re.search(r'Two sums are in the ratio (\d+) : (\d+) and are lent at (\d+)% and (\d+)% per annum for '
                  r'(\d+) years and (\d+) years', stem)
    if m:
        a, b, r1, r2, t1, t2 = [num(x) for x in m.groups()]
        return (a * r1 * t1) / (b * r2 * t2), 'ratio_interest', dict(a=a, b=b, r1=r1, r2=r2, t1=t1, t2=t2)

    m = re.search(r'Two equal sums are lent for (\d+) years and (\d+) years', stem)
    if m:
        t1, t2 = num(m.group(1)), num(m.group(2))
        return t1 / t2, 'ratio_time', dict(t1=t1, t2=t2)

    # ---- two amounts at two times -----------------------------------------
    m = re.search(r'(?:amounts? to|becomes) ₹([\d,]+) in (\d+) years and (?:to )?₹([\d,]+) in (\d+) years', stem)
    if m:
        a1, t1, a2, t2 = money(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4))
        per_year = (a2 - a1) / (t2 - t1)
        if 'The sum is' in stem:
            return a1 - per_year * t1, 'sum_two_amounts', dict(a1=a1, t1=t1, a2=a2, t2=t2, per_year=per_year)
        return per_year * 100 / (a1 - per_year * t1), 'rate_two_amounts', \
            dict(a1=a1, t1=t1, a2=a2, t2=t2, per_year=per_year)

    # ---- k times itself ----------------------------------------------------
    m = re.search(r'(doubles itself|becomes (\d+(?:\.\d+)?) times itself|trebles itself|triples itself|'
                  r'becomes (\d+)/(\d+) of itself).*?in (\d+(?:\.\d+)?) years.*?(?:become|becomes) (\d+(?:\.\d+)?) times',
                  stem)
    if m:
        k = num(m.group(2)) if m.group(2) else (Fraction(int(m.group(3)), int(m.group(4))) if m.group(3)
                                                else (Fraction(3) if ('trebles' in stem or 'triples' in stem)
                                                      else Fraction(2)))
        t, want = num(m.group(5)), num(m.group(6))
        return t * (want - 1) / (k - 1), 'time_ktimes_target', dict(k=k, t=t, want=want)

    m = re.search(r'(doubles itself|becomes (\d+(?:\.\d+)?) times itself|trebles itself|triples itself|'
                  r'becomes (\d+)/(\d+) of itself).*?in (\d+(?:\.\d+)?) years', stem)
    if m:
        k = num(m.group(2)) if m.group(2) else (Fraction(int(m.group(3)), int(m.group(4))) if m.group(3)
                                                else (Fraction(3) if ('trebles' in stem or 'triples' in stem)
                                                      else Fraction(2)))
        t = num(m.group(5))
        return (k - 1) * 100 / t, 'rate_ktimes', dict(k=k, t=t)

    m = re.search(r'At (\d+(?:\.\d+)?)% per annum simple interest, a sum of money doubles itself in', stem)
    if m:
        return Fraction(100) / num(m.group(1)), 'time_ktimes_rate', dict(k=Fraction(2), r=num(m.group(1)))

    m = re.search(r'becomes (\d+(?:\.\d+)?) times itself at (\d+(?:\.\d+)?)% per annum simple interest in', stem)
    if m:
        return (num(m.group(1)) - 1) * 100 / num(m.group(2)), 'time_ktimes_rate', \
            dict(k=num(m.group(1)), r=num(m.group(2)))

    m = re.search(r'In how many years will it treble itself', stem)
    if m:
        return Fraction(200) / rate, 'time_ktimes_rate', dict(k=Fraction(3), r=rate)

    # ---- interest as a fraction of the sum --------------------------------
    if re.search(r'interest (?:on a sum )?(?:be|is) (?:half|1/4|0\.7 times)', stem):
        frac = Fraction(1, 2) if 'half' in stem else (Fraction(1, 4) if '1/4' in stem else Fraction(7, 10))
        if 'In how many years' in stem:
            return frac * 100 / rate, 'time_fraction', dict(frac=frac, r=rate)
        return frac * 100 / years, 'rate_fraction', dict(frac=frac, t=years)

    # ---- a higher rate, a raised rate, two successive rates ----------------
    m = re.search(r'rate of simple interest is (\d+)% higher.*?increases by', stem)
    if m:
        principal = money(nums[0])
        return principal * num(m.group(1)) * years / 100, 'rate_increase', \
            dict(principal=principal, r=num(m.group(1)), t=years)

    m = re.search(r'at (\d+)% per annum for (\d+) years is ₹([\d,]+)\. If the rate were (\d+)% higher', stem)
    if m:
        principal, t, given, extra = money(nums[0]), num(m.group(2)), money(m.group(3)), num(m.group(4))
        base = given * 100 / (principal * t)
        return si(principal, base + extra, t), 'rate_raised', \
            dict(principal=principal, t=t, given=given, base=base, extra=extra)

    m = re.search(r'₹([\d,]+) is lent at (\d+)% for the first year and at (\d+)% for the second year', stem)
    if m:
        principal, r1, r2 = money(m.group(1)), num(m.group(2)), num(m.group(3))
        return si(principal, r1, 1) + si(principal, r2, 1), 'two_rates', \
            dict(principal=principal, r1=r1, r2=r2)

    m = re.search(r'₹([\d,]+) is lent at (\d+)% per annum simple interest\. After (\d+) years the rate is raised to '
                  r'(\d+)%\. The total interest after (\d+) years', stem)
    if m:
        principal, r1, t1, r2, t2 = (money(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)),
                                     num(m.group(5)))
        return si(principal, r1, t1) + si(principal, r2, t2 - t1), 'rate_changed', \
            dict(principal=principal, r1=r1, t1=t1, r2=r2, t2=t2)

    # ---- the same interest from two lendings -------------------------------
    m = re.search(r'What sum lent at (\d+(?:\.\d+)?)% per annum simple interest for (\d+(?:\.\d+)?) years yields the '
                  r'same interest as ₹([\d,]+) lent at (\d+(?:\.\d+)?)% per annum for (\d+) years', stem)
    if m:
        r1, t1, p2, r2, t2 = num(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4)), num(m.group(5))
        return p2 * r2 * t2 / (r1 * t1), 'sum_same_interest', dict(r1=r1, t1=t1, p2=p2, r2=r2, t2=t2)

    m = re.search(r'on a sum for (\d+) years at (\d+(?:\.\d+)?)% per annum equals the simple interest on ₹([\d,]+) for '
                  r'(\d+) years at (\d+(?:\.\d+)?)% per annum', stem)
    if m:
        t1, r1, p2, t2, r2 = num(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4)), num(m.group(5))
        return p2 * r2 * t2 / (r1 * t1), 'sum_same_interest', dict(r1=r1, t1=t1, p2=p2, r2=r2, t2=t2)

    m = re.search(r'sum of money for (\d+) years at (\d+(?:\.\d+)?)% per annum is ₹([\d,]+) less than the simple '
                  r'interest on the same sum for (\d+) years at (\d+(?:\.\d+)?)% per annum', stem)
    if m:
        t1, r1, less, t2, r2 = num(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4)), num(m.group(5))
        return less * 100 / (r2 * t2 - r1 * t1), 'sum_interest_gap', \
            dict(t1=t1, r1=r1, less=less, t2=t2, r2=r2)

    # ---- the same sum at a new rate or for a new time ----------------------
    m = re.search(r'on a sum for (\d+) years at (\d+(?:\.\d+)?)% per annum is ₹([\d,]+)\. The simple interest on the '
                  r'same sum for (\d+) years at (\d+(?:\.\d+)?)% per annum', stem)
    if m:
        t1, r1, interest, t2, r2 = (num(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4)),
                                    num(m.group(5)))
        principal = interest * 100 / (r1 * t1)
        return si(principal, r2, t2), 'same_sum_new', dict(principal=principal, r1=r1, t1=t1, r2=r2, t2=t2)

    m = re.search(r'₹([\d,]+) at (\d+)% per annum for (\d+) years is ₹([\d,]+)\. The simple interest on the same sum at '
                  r'(\d+)% per annum for (\d+) years', stem)
    if m:
        principal = money(m.group(1))
        return si(principal, num(m.group(5)), num(m.group(6))), 'same_sum_new', \
            dict(principal=principal, r1=num(m.group(2)), t1=num(m.group(3)), r2=num(m.group(5)), t2=num(m.group(6)))

    m = re.search(r'₹([\d,]+) for (\d+) years is ₹([\d,]+)\. In what time will ₹([\d,]+) yield ₹([\d,]+) as simple '
                  r'interest at the same rate', stem)
    if m:
        p1, t1, i1, p2, i2 = (money(m.group(1)), num(m.group(2)), money(m.group(3)), money(m.group(4)),
                              money(m.group(5)))
        base = i1 * 100 / (p1 * t1)
        return i2 * 100 / (p2 * base), 'time_same_rate', dict(p1=p1, t1=t1, i1=i1, p2=p2, i2=i2, r=base)

    m = re.search(r'interest for the first (\d+) years is ₹([\d,]+).*?next (\d+) years', stem)
    if m:
        t1, i1, t2 = num(m.group(1)), money(m.group(2)), num(m.group(3))
        return i1 * t2 / t1, 'interest_span', dict(t1=t1, i1=i1, t2=t2)

    # ---- simple interest against compound interest for two years ----------
    m = re.search(r'difference between the simple interest and the compound interest on ₹([\d,]+) for (\d+) years at '
                  r'(\d+(?:\.\d+)?)%', stem)
    if m:
        principal, t, r = money(m.group(1)), num(m.group(2)), num(m.group(3))
        ci = principal * (1 + r / 100) ** int(t) - principal
        return ci - si(principal, r, t), 'si_ci_gap', dict(principal=principal, t=t, r=r, ci=ci)

    m = re.search(r'₹([\d,]+) is lent at (\d+(?:\.\d+)?)% per annum simple interest for (\d+) years\. If the interest '
                  r'were compounded annually', stem)
    if m:
        principal, r, t = money(m.group(1)), num(m.group(2)), num(m.group(3))
        ci = principal * (1 + r / 100) ** int(t) - principal
        return ci - si(principal, r, t), 'si_ci_gap', dict(principal=principal, t=t, r=r, ci=ci)

    m = re.search(r'lends ₹([\d,]+) at (\d+)% per annum simple interest for (\d+) years and another ₹([\d,]+) at '
                  r'(\d+)% per annum simple interest for (\d+) years', stem)
    if m:
        p1, r1, t1, p2, r2, t2 = (money(m.group(1)), num(m.group(2)), num(m.group(3)), money(m.group(4)),
                                  num(m.group(5)), num(m.group(6)))
        return si(p1, r1, t1) + si(p2, r2, t2), 'two_lendings', \
            dict(p1=p1, r1=r1, t1=t1, p2=p2, r2=r2, t2=t2)

    m = re.search(r'invests ₹([\d,]+) at (\d+)% per annum simple interest and ₹([\d,]+) at (\d+)% per annum', stem)
    if m:
        p1, r1, p2, r2 = money(m.group(1)), num(m.group(2)), money(m.group(3)), num(m.group(4))
        return si(p1, r1, 1) + si(p2, r2, 1), 'two_lendings', \
            dict(p1=p1, r1=r1, t1=Fraction(1), p2=p2, r2=r2, t2=Fraction(1))

    # ---- the sum behind an amount or an interest --------------------------
    m = re.search(r'amounts? to ₹([\d,]+) in (\d+(?:\.\d+)?) years at (\d+(?:\.\d+)?)% per annum simple interest',
                  stem)
    if m:
        final, t, r = money(m.group(1)), num(m.group(2)), num(m.group(3))
        return final / (1 + r * t / 100), 'sum_from_amount', dict(final=final, r=r, t=t)

    m = re.search(r'becomes ₹([\d,]+) in (\d+(?:\.\d+)?) years at (\d+(?:\.\d+)?)% per annum simple interest', stem)
    if m:
        final, t, r = money(m.group(1)), num(m.group(2)), num(m.group(3))
        return final / (1 + r * t / 100), 'sum_from_amount', dict(final=final, r=r, t=t)

    m = re.search(r'on a sum for (\d+) years at (\d+(?:\.\d+)?)% per annum is ₹([\d,]+)', stem)
    if m:
        t, r, interest = num(m.group(1)), num(m.group(2)), money(m.group(3))
        return interest * 100 / (r * t), 'sum_from_interest', dict(i=interest, r=r, t=t)

    m = re.search(r'on a sum is ₹([\d,]+) in (\d+) years at (\d+(?:\.\d+)?)% per annum', stem)
    if m:
        interest, t, r = money(m.group(1)), num(m.group(2)), num(m.group(3))
        return interest * 100 / (r * t), 'sum_from_interest', dict(i=interest, r=r, t=t)

    m = re.search(r'invested at (\d+(?:\.\d+)?)% per annum simple interest earns ₹([\d,]+) as interest in (\d+) years',
                  stem)
    if m:
        r, interest, t = num(m.group(1)), money(m.group(2)), num(m.group(3))
        return interest * 100 / (r * t), 'sum_from_interest', dict(i=interest, r=r, t=t)

    m = re.search(r'sum for 8 months at 12% per annum is ₹([\d,]+)', stem)
    if m:
        interest = money(m.group(1))
        return interest * 100 / (12 * Fraction(8, 12)), 'sum_from_interest', \
            dict(i=interest, r=Fraction(12), t=Fraction(8, 12))

    # ---- the rate ----------------------------------------------------------
    m = re.search(r'becomes ₹([\d,]+) in (\d+) years from ₹([\d,]+) at simple interest', stem)
    if m:
        final, t, principal = money(m.group(1)), num(m.group(2)), money(m.group(3))
        return (final - principal) * 100 / (principal * t), 'rate_from_amount', \
            dict(principal=principal, final=final, t=t)

    m = re.search(r'₹([\d,]+) amounts? to ₹([\d,]+) in (\d+(?:\.\d+)?) years', stem)
    if m:
        principal, final, t = money(m.group(1)), money(m.group(2)), num(m.group(3))
        return (final - principal) * 100 / (principal * t), 'rate_from_amount', \
            dict(principal=principal, final=final, t=t)

    m = re.search(r'₹([\d,]+) is lent at simple interest\. After (\d+) years the amount is ₹([\d,]+)', stem)
    if m:
        principal, t, final = money(m.group(1)), num(m.group(2)), money(m.group(3))
        return (final - principal) * 100 / (principal * t), 'rate_from_amount', \
            dict(principal=principal, final=final, t=t)

    m = re.search(r'₹([\d,]+) for (\d+) years is ₹([\d,]+)\. The rate per annum', stem)
    if m:
        principal, t, interest = money(m.group(1)), num(m.group(2)), money(m.group(3))
        return interest * 100 / (principal * t), 'rate_from_interest', dict(principal=principal, i=interest, t=t)

    m = re.search(r'₹([\d,]+) earns ₹([\d,]+) as simple interest in (\d+) years', stem)
    if m:
        principal, interest, t = money(m.group(1)), money(m.group(2)), num(m.group(3))
        return interest * 100 / (principal * t), 'rate_from_interest', dict(principal=principal, i=interest, t=t)

    m = re.search(r'₹([\d,]+) amounts to ₹([\d,]+) in (\d+) years at simple interest', stem)
    if m:
        principal, final, t = money(m.group(1)), money(m.group(2)), num(m.group(3))
        return (final - principal) * 100 / (principal * t), 'rate_from_amount', \
            dict(principal=principal, final=final, t=t)

    # ---- the time ----------------------------------------------------------
    m = re.search(r'In what time will ₹([\d,]+) amount to ₹([\d,]+) at (\d+(?:\.\d+)?)%', stem)
    if m:
        principal, final, r = money(m.group(1)), money(m.group(2)), num(m.group(3))
        return (final - principal) * 100 / (principal * r), 'time_from_amount', \
            dict(principal=principal, final=final, r=r)

    m = re.search(r'After how many years will the total amount be ₹([\d,]+)', stem)
    if m:
        final, principal = money(m.group(1)), money(nums[0])
        return (final - principal) * 100 / (principal * rate), 'time_from_amount', \
            dict(principal=principal, final=final, r=rate)

    m = re.search(r'In how many years will it amount to ₹([\d,]+)', stem)
    if m:
        final, principal = money(m.group(1)), money(nums[0])
        return (final - principal) * 100 / (principal * rate), 'time_from_amount', \
            dict(principal=principal, final=final, r=rate)

    m = re.search(r'In how many years will the interest be ₹([\d,]+)', stem)
    if m:
        interest, principal = money(m.group(1)), money(nums[0])
        return interest * 100 / (principal * rate), 'time_from_interest', \
            dict(principal=principal, i=interest, r=rate)

    # ---- the amount, then the plain interest -------------------------------
    if re.search(r'amount to be repaid|He repays|amount at the end of the year|total amount', stem):
        principal = money(nums[0])
        return principal + si(principal, rate, years), 'amount', dict(principal=principal, r=rate, t=years)

    principal = money(nums[0])
    return si(principal, rate, years), 'interest', dict(principal=principal, r=rate, t=years)


def value_of(text):
    text = text.replace('₹', '').replace(',', '').replace('%', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return num(a.strip()) / num(b.strip())
    if 'year' in text:
        return num(text.replace('years', '').replace('year', '').strip())
    try:
        return num(text)
    except Exception:
        return None


def main():
    qs = json.load(open('/tmp/b1269.json' if os.path.exists('/tmp/b1269.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, d = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        want = value_of(key)
        if want is None:
            bad.append((i, 'key', key))
            continue
        if abs(got - want) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

"""Recompute every LCM and HCF row from its stem and compare with the stored key.

Covers: plain LCM and HCF of integers, of fractions (LCM of numerators over HCF of denominators
and the reverse), of decimals (scaled to integers), the second number from HCF and LCM, the
least number leaving a fixed remainder, the greatest divisor leaving a fixed remainder, the
smallest exactly divisible number, bell intervals, square tiles, and the count of pairs sharing
a given HCF and LCM.
"""
import json
import math
import re
from fractions import Fraction

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/lcm-hcf/question-001.json'


def lcm(a, b):
    return a * b // math.gcd(a, b)


def lcm_all(xs):
    out = 1
    for x in xs:
        out = lcm(out, x)
    return out


def hcf_all(xs):
    out = xs[0]
    for x in xs[1:]:
        out = math.gcd(out, x)
    return out


def fracs(stem):
    return [(int(a), int(b)) for a, b in re.findall(r'(\d+)/(\d+)', stem)]


def ints(stem):
    return [int(x) for x in re.findall(r'\b\d+\b', stem)]


def solve(stem):
    s = stem.lower()
    if 'of the fractions' in s:
        f = fracs(stem)
        nums = [a for a, _ in f]
        dens = [b for _, b in f]
        if 'find the lcm' in s:
            return ('value', Fraction(lcm_all(nums), hcf_all(dens)))
        return ('value', Fraction(hcf_all(nums), lcm_all(dens)))
    if re.search(r'lcm of \d+\.\d', s) or re.search(r'hcf of \d+\.\d', s):
        decs = [x for x in re.findall(r'\d+\.\d+', stem)]
        scale = 10 ** max(len(d.split('.')[1]) for d in decs)
        vals = [int(round(float(d) * scale)) for d in decs]
        base = lcm_all(vals) if 'lcm' in s else hcf_all(vals)
        return ('value', Fraction(base, scale))
    if 'number of pairs' in s:
        h = int(re.search(r'hcf is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        q = l // h
        k = 0
        d = 2
        while d * d <= q:
            if q % d == 0:
                k += 1
                while q % d == 0:
                    q //= d
            d += 1
        if q > 1:
            k += 1
        return ('value', 2 ** (k - 1))
    if 'hcf of two numbers is' in s:
        h = int(re.search(r'hcf of two numbers is (\d+)', s).group(1))
        l = int(re.search(r'lcm is (\d+)', s).group(1))
        one = int(re.search(r'one number is (\d+)', s).group(1))
        return ('value', h * l // one)
    if 'leaves the same remainder' in s or 'leaves a remainder' in s:
        nums = [int(x) for x in re.findall(r'\b(\d+)\b', stem)]
        r = nums[-1]
        parts = nums[:-1]
        return ('value', lcm_all(parts) + r)
    if 'greatest number that divides' in s and 'remainder' in s:
        m = re.search(r'divides ([\d, and]+) leaving the same remainder (\d+)', s)
        parts = [int(x) for x in re.findall(r'\d+', m.group(1))]
        r = int(m.group(2))
        return ('value', hcf_all([p - r for p in parts]))
    if 'square tiles' in s:
        l = int(re.search(r'(\d+) m long', s).group(1))
        w = int(re.search(r'(\d+) m wide', s).group(1))
        h = math.gcd(l, w)
        return ('value', (l // h) * (w // h))
    if 'bells ring at intervals' in s:
        return ('value', lcm_all(ints(stem)))
    if 'smallest number that is exactly divisible' in s:
        return ('value', lcm_all(ints(stem)))
    if 'greatest number that divides' in s and 'exactly' in s:
        return ('value', hcf_all(ints(stem)))
    nums = ints(stem)
    if 'find the lcm' in s:
        return ('value', lcm_all(nums))
    if 'find the hcf' in s:
        return ('value', hcf_all(nums))
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        want = solve(q['q']['en'])
        if want is None:
            unknown.append(i)
            continue
        key = q['options'][q['correct']]['en'].strip()
        try:
            got = Fraction(key)
        except Exception:
            unknown.append((i, key))
            continue
        if got != want[1]:
            bad.append((i, str(want[1]), key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  MISMATCH row %d: computed %s, key says %s' % b)
    if unknown:
        print('  unknown', unknown)


if __name__ == '__main__':
    main()

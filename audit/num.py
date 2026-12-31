"""Recompute every number-system row from its stem."""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/number-system/question-001.json'


def lcm_all(xs):
    out = 1
    for x in xs:
        out = out * x // math.gcd(out, x)
    return out


def factor(n):
    out, d = {}, 2
    while d * d <= n:
        while n % d == 0:
            out[d] = out.get(d, 0) + 1
            n //= d
        d += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def solve(stem):
    s = stem.lower()
    if 'must be added' in s:
        n = int(re.search(r'to (\d+)', s).group(1))
        divs = [int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])]
        L = lcm_all(divs)
        return ('added', (-n) % L)
    if 'must be subtracted' in s:
        n = int(re.search(r'from (\d+)', s).group(1))
        divs = [int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])]
        return ('subtracted', n % lcm_all(divs))
    if 'leaves a remainder' in s:
        d = int(re.search(r'divided by (\d+)', s).group(1))
        r = int(re.search(r'remainder of (\d+)', s).group(1))
        return ('largest-3', ((999 - r) // d) * d + r)
    if 'largest 4-digit' in s:
        divs = [int(x) for x in re.findall(r'\d+', s.split('divisible by')[1])]
        L = lcm_all(divs)
        return ('largest-4', (9999 // L) * L)
    if 'remainder when' in s:
        a, b, m = re.search(r'when (\d+)\^(\d+) is divided by (\d+)', s).groups()
        return ('power-remainder', pow(int(a), int(b), int(m)))
    if 'unit digit' in s:
        a, b = re.search(r'of (\d+)\^(\d+)', s).groups()
        return ('unit', pow(int(a), int(b), 10))
    if 'number of positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        out = 1
        for e in factor(n).values():
            out *= e + 1
        return ('divisors', out)
    if 'sum of all positive divisors' in s:
        n = int(re.search(r'divisors of (\d+)', s).group(1))
        out = 1
        for p, e in factor(n).items():
            out *= (p ** (e + 1) - 1) // (p - 1)
        return ('divisor-sum', out)
    if 'zeros at the end' in s:
        n = int(re.search(r'end of (\d+)!', s).group(1))
        return ('zeros', sum(n // 5 ** k for k in range(1, 10)))
    if 'highest power' in s:
        p, n = re.search(r'power of (\d+) that divides (\d+)!', s).groups()
        p, n = int(p), int(n)
        return ('highest-power', sum(n // p ** k for k in range(1, 20)))
    if 'exactly divisible by 11' in s:
        return ('div-11', None)
    if 'sum of the first' in s:
        n = int(re.search(r'first (\d+)', s).group(1))
        return ('sum-n', n * (n + 1) // 2)
    if 'divisible by' in s and ' or ' in s:
        n = int(re.search(r'to (\d+) that', s).group(1))
        a, b = [int(x) for x in re.search(r'divisible by (\d+) or (\d+)', s).groups()]
        return ('count-or', n // a + n // b - n // lcm_all([a, b]))
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        w = solve(q['q']['en'])
        if w is None:
            unknown.append(i)
            continue
        if w[1] is None:
            continue
        key = int(re.match(r'\d+', q['options'][q['correct']]['en']).group(0))
        if key != w[1]:
            bad.append((i, w[0], w[1], key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  row %d (%s): computed %s, key says %s' % b)
    if unknown:
        print('  unknown rows', unknown)


if __name__ == '__main__':
    main()

"""Recompute every compound-interest row from its stem and compare with the stored key.

Options are printed rounded to two decimals, so a match is a match within 0.02.
"""
import json
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/compound-interest/question-001.json'


def nums(stem):
    flat = re.sub(r'(\d),(\d{3})', r'\1\2', stem)
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', flat)]


def amount(p, r, n, times=1):
    return p * (1 + r / (100 * times)) ** (n * times)


def solve(stem):
    s = stem.lower()
    v = nums(stem)
    if 'depreciates' in s:
        return ('value', v[0] * (1 - v[1] / 100) ** v[2])
    if 'effective annual rate' in s:
        return ('value', ((1 + v[0] / 200) ** 2 - 1) * 100)
    if 'for the first year and' in s:
        return ('value', v[0] * (1 + v[1] / 100) * (1 + v[2] / 100))
    if 'difference between compound interest and simple interest' in s:
        p = float(re.search(r'on (?:₹)?([\d,]+(?:\.\d+)?)', stem).group(1).replace(',', ''))
        r = float(re.search(r'at ([\d.]+)%', stem).group(1))
        n = int(re.search(r'for (\d+) year', stem).group(1))
        ci = p * (1 + r / 100) ** n - p
        si = p * r * n / 100
        return ('value', ci - si)
    if 'compounded half-yearly' in s or 'compounded quarterly' in s:
        times = 2 if 'half-yearly' in s else 4
        return ('value', amount(v[0], v[1], int(v[2]), times))
    if 'find the principal' in s or 'find the sum' in s:
        years = int(float(re.search(r'after (\d+) year', s).group(1)))
        rate = float(re.search(r'at (\d+(?:\.\d+)?)%', s).group(1))
        amt = float(re.search(r'is ([\d,]+(?:\.\d+)?)', s).group(1).replace(',', ''))
        return ('value', amt / (1 + rate / 100) ** years)
    if 'find the rate percent' in s:
        return ('value', ((v[1] / v[0]) ** (1 / int(v[2])) - 1) * 100)
    if 'will' in s and 'amount to' in s:
        return ('value', ((v[1] / v[0]) ** (1 / int(v[2])) - 1) * 100)
    if 'compound amount' in s:
        return ('value', amount(v[0], v[1], int(v[2])))
    if 'compound interest' in s:
        return ('value', amount(v[0], v[1], int(v[2])) - v[0])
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
        key = re.match(r'-?\d+(?:\.\d+)?', q['options'][q['correct']]['en'].replace('₹', '').replace('%', '')).group(0)
        if abs(float(key) - want[1]) > 0.02:
            bad.append((i, round(want[1], 2), q['options'][q['correct']]['en']))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  MISMATCH row %d: computed %s, key says %s' % b)
    if unknown:
        print('  unknown', unknown)


if __name__ == '__main__':
    main()

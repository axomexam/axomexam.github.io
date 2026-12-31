"""Recompute every age row from its stem.

Families: age after n years, ratio with a sum, ratio with a difference, a ratio that changes after
n years, father twice the son after n years, sum and difference, father m times the son now and k
times after n years, father m times n years ago and k times now, and the average of a family.
"""
import json
import re
from fractions import Fraction

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/problems-on-ages/question-001.json'


def nums(s):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', s)]


def solve(stem):
    s = stem.lower()
    if 'average age' in s:
        total, n = re.search(r'total age of (\d+) members .* is (\d+) years', s).groups()
        return ('average', Fraction(int(n), int(total)))
    if re.search(r'what will be his age after (\d+) years', s):
        age, add = re.search(r'is (\d+) years old.*after (\d+) years', s).groups()
        return ('after', Fraction(int(age) + int(add)))
    if 'years ago' in s:
        n = int(re.search(r'(\d+) years ago', s).group(1))
        m = int(re.search(r'was (\d+) times', s).group(1))
        k = int(re.search(r'is (\d+) times', s).group(1))
        return ('past', Fraction(n * (m - 1), m - k))
    if 'after' in s and 'ratio becomes' in s:
        a, b, n, p, q = [int(x) for x in re.findall(r'\d+', s)][:5]
        # (a k + n) / (b k + n) = p / q
        k = Fraction(n * (q - p), p * b - q * a)
        who = 'b' if "b's" in s else 'a'
        return ('ratio-after', (b if who == 'b' else a) * k)
    if 'father is' in s and 'times as old' in s and 'after' in s:
        m = int(re.search(r'father is (\d+) times', s).group(1))
        n = int(re.search(r'after (\d+) years', s).group(1))
        k = int(re.search(r'he will be (\d+) times', s).group(1))
        return ('future-multiple', Fraction(n * (k - 1), m - k))
    if 'father is' in s and 'after how many years' in s:
        f, son = [int(x) for x in re.findall(r'is (\d+) years old|son is (\d+) years old', s) for x in x if x]
        return ('years-later', Fraction(f - 2 * son))
    if 'sum of the ages' in s and 'difference' in s:
        total = int(re.search(r'is (\d+) years and', s).group(1))
        diff = int(re.search(r'difference is (\d+) years', s).group(1))
        return ('sum-diff', Fraction(total + diff, 2))
    if 'difference of their ages' in s:
        a, b, d = [int(x) for x in re.findall(r'\d+', s)][:3]
        return ('ratio-diff', Fraction(d * a, a - b))
    if 'ratio' in s and 'sum of their ages' in s:
        a, b, total = [int(x) for x in re.findall(r'\d+', s)][:3]
        return ('ratio-sum', Fraction(total * a, a + b))
    if 'times' in s and 'it will be' in s:
        n = int(re.search(r'after (\d+) years', s).group(1))
        words = {'two': 2, 'twice': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
        m = words.get(re.search(r'is (\w+) times', s).group(1))
        k = words.get(re.search(r'it will be (\w+)', s).group(1))
        if m and k:
            return ('word-multiple', Fraction(n * (k - 1), m - k))
    if 'years older' in s:
        gap = int(re.search(r'is (\d+) years older', s).group(1))
        n = int(re.search(r'in (\d+) years', s).group(1))
        k = {'three': 3, 'two': 2, 'four': 4, 'five': 5}.get(re.search(r'will be (\w+) times', s).group(1))
        return ('older', Fraction(gap + n - k * n, k - 1))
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
        key = q['options'][q['correct']]['en']
        got = Fraction(str(float(re.match(r'-?[\d.]+', key).group(0))))
        if got != w[1]:
            bad.append((i, w[0], str(w[1]), key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  row %d (%s): computed %s, key says %s' % b)
    if unknown:
        print('  unknown rows', unknown)


if __name__ == '__main__':
    main()

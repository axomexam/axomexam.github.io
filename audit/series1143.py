"""Batch 1143: find the rule of every series and check that the key is the next term."""
import json
import re
import sys
from fractions import Fraction

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/number-alphabet-series/question-001.json'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def primes(n=30):
    out, k = [], 2
    while len(out) < n:
        if all(k % p for p in out if p * p <= k):
            out.append(k)
        k += 1
    return out


def rules(seq):
    """every rule that fits the whole sequence, as (priority, name, next value)"""
    out = []
    n = len(seq)
    d1 = [b - a for a, b in zip(seq, seq[1:])]
    if len(set(d1)) == 1:
        out.append((1, 'ap', seq[-1] + d1[0]))
    if all(seq) and len(set(Fraction(b) / Fraction(a) for a, b in zip(seq, seq[1:]))) == 1:
        r = Fraction(seq[1]) / Fraction(seq[0])
        out.append((2, 'gp', Fraction(seq[-1]) * r))
    if n >= 4 and all(seq[i] == seq[i - 1] + seq[i - 2] for i in range(2, n)):
        out.append((3, 'fib', seq[-1] + seq[-2]))
    for k in (2, 3, 4):
        cs = {seq[i] - k * seq[i - 1] for i in range(1, n)}
        if len(cs) == 1:
            out.append((4, 'affine%d' % k, k * seq[-1] + cs.pop()))
    d2 = [b - a for a, b in zip(d1, d1[1:])]
    if len(d2) >= 1 and len(set(d2)) == 1:
        out.append((5, 'diff_ap', seq[-1] + d1[-1] + d2[0]))
    if len(d2) >= 3 and all(d2[i + 1] - d2[i] == d2[1] - d2[0] for i in range(len(d2) - 1)) and len(set(d2)) > 1:
        out.append((5, 'diff_ap_growing', seq[-1] + d1[-1] + d2[-1] + (d2[-1] - d2[-2])))
    if len(d1) >= 2 and d1[0] and all(b == a * (d1[1] // d1[0]) for a, b in zip(d1, d1[1:])) and d1[1] % d1[0] == 0:
        out.append((6, 'diff_gp', seq[-1] + d1[-1] * (d1[1] // d1[0])))
    if len(d1) >= 5 and len(set(d1[0::2])) == 1 and len(set(d1[1::2])) == 1:
        alt = d1[0] if len(d1) % 2 == 0 else d1[1]
        out.append((7, 'alt_diff', seq[-1] + alt))
    dd = [b - a for a, b in zip(d1, d1[1:])]
    if len(dd) >= 3 and len(set(dd[0::2])) == 1 and len(set(dd[1::2])) == 1:
        nxt = dd[len(dd) % 2]
        out.append((7, 'dd_alt', seq[-1] + d1[-1] + nxt))
    for k in range(1, 40):
        if len(d1) >= 3 and all(d1[i] == (k + i) ** 2 for i in range(len(d1))):
            out.append((7, 'diff_squares', seq[-1] + (k + len(d1)) ** 2))
    if len(d1) >= 2 and all(d1[i + 1] - d1[i] == d1[1] - d1[0] for i in range(len(d1) - 1)) and len(set(d1)) > 1:
        out.append((8, 'diff_ap2', seq[-1] + d1[-1] + (d1[1] - d1[0])))
    pr = primes(80)
    for start in range(len(pr) - n):
        if seq == pr[start:start + n]:
            out.append((6, 'primes_run', pr[start + n]))
    # named shapes, checked against the first term's index
    def fits(f):
        try:
            return all(seq[i] == f(i + 1) for i in range(n))
        except Exception:
            return False
    shapes = [
        ('squares', lambda i: i * i), ('cubes', lambda i: i ** 3), ('nn', lambda i: i ** i),
        ('n(n+1)', lambda i: i * (i + 1)), ('n2+1', lambda i: i * i + 1), ('n2-1', lambda i: i * i - 1),
        ('n3-1', lambda i: i ** 3 - 1), ('n3+n2', lambda i: i ** 3 + i * i), ('factorial', lambda i: __import__('math').factorial(i)),
        ('triangular', lambda i: i * (i + 1) // 2), ('odd', lambda i: 2 * i - 1), ('even', lambda i: 2 * i),
        ('primes', lambda i: primes(n + 1)[i - 1]), ('prime_sq', lambda i: primes(n + 1)[i - 1] ** 2),
        ('odd_sq', lambda i: (2 * i - 1) ** 2),
    ]
    for name, f in shapes:
        if fits(f):
            out.append((6, name, f(n + 1)))
    # squares of a run of whole numbers, either way
    for start in range(1, 40):
        if all(seq[i] == (start + i) ** 2 for i in range(n)):
            out.append((6, 'squares_run', (start + n) ** 2))
        if all(seq[i] == (start + i) ** 3 for i in range(n)):
            out.append((6, 'cubes_run', (start + n) ** 3))
    # ratios 2, 3, 4, ... or 3, 4, 5 ...
    if n >= 3 and all(seq[i + 1] == seq[i] * (2 + i) for i in range(n - 1)):
        out.append((10, 'ratio_run', seq[-1] * (2 + n - 1)))
    if n >= 4:
        odd, even = seq[0::2], seq[1::2]
        do = {b - a for a, b in zip(odd, odd[1:])}
        de = {b - a for a, b in zip(even, even[1:])}
        if len(do) == 1 and len(de) == 1:
            d_odd, d_even = do.pop(), de.pop()
            if n >= 5 or abs(d_odd) == abs(d_even):
                nxt = odd[-1] + d_odd if n % 2 == 0 else even[-1] + d_even
                out.append((8, 'two_aps', nxt))
    return sorted(out)


def parse(stem):
    """(kind, list of terms) — numbers, letters or letter-number terms"""
    m = re.search(r'series:\s*(.+?)\.?$', stem.strip())
    parts = [p.strip() for p in m.group(1).split(',')]
    return parts


def to_pos(p):
    return A.index(p) + 1


def solve(i, stem, opts, key):
    parts = parse(stem)
    given = [p for p in parts if p != '?']
    if re.fullmatch(r'[A-Z]', given[0]):
        seq = [to_pos(p) for p in given]
        kind = 'letter'
    elif re.fullmatch(r'[A-Z]\d+', given[0]):
        letters = [to_pos(p[0]) for p in given]
        nums = [int(p[1:]) for p in given]
        if len(set(b - a for a, b in zip(letters, letters[1:]))) == 1 and letters[1] - letters[0] == nums[1] - nums[0]:
            d = letters[1] - letters[0]
            return ('%s%d' % (A[letters[-1] + d - 1], nums[-1] + d), 'both_ap',
                    dict(letters=letters, nums=nums, d=d))
        # both halves follow the same shape: use the letter rule and the number rule
        lr = rules(letters)
        nr = rules(nums)
        if lr and nr:
            return ('%s%d' % (A[lr[0][2] - 1], nr[0][2]), 'paired',
                    dict(letters=letters, nums=nums, lrule=lr[0], nrule=nr[0]))
        return None
    elif re.fullmatch(r'\d+[A-Z]', given[0]):
        nums = [int(re.match(r'\d+', p).group()) for p in given]
        letters = [to_pos(p[-1]) for p in given]
        lr, nr = rules(letters), rules(nums)
        if lr and nr:
            return ('%d%s' % (nr[0][2], A[lr[0][2] - 1]), 'num_letter',
                    dict(letters=letters, nums=nums, lrule=lr[0], nrule=nr[0]))
        return None
    else:
        seq = [float(p) if '.' in p else int(p) for p in given]
        kind = 'number'
    found = rules(seq)
    if not found:
        return None
    val = found[0][2]
    if kind == 'letter':
        if not (0 < int(val) <= 26):
            return None
        ans = A[int(val) - 1]
    else:
        ans = ('%g' % val)
        ans = str(int(val)) if float(val).is_integer() else ans
    return (ans, found[0][1], dict(seq=seq, rules=found, kind=kind))


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[1], got[2].get('rules')))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())

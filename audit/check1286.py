"""Batch 1286, RRB NTPC statistics: recompute every key from the row's own numbers.

The file is the mean, median, mode and range of small lists, the mean of the first n natural numbers and of the first n even, odd
or multiple rows, the sum from a mean, the missing number from a mean, the mean after one number is removed, added or replaced,
the shift and scale rules, the mean of the factors of a number and the split between two groups. Every key is recomputed with
exact fractions and each option text is read back as a number before the comparison.
"""
import json
import os
import re
from fractions import Fraction


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def numbers(text):
    return [Fraction(x) for x in re.findall(r'\d+', text)]


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    t = m(r'The median of the first (\d+) natural numbers is', s)
    if t:
        return 'median_first_n', dict(n=int(t.group(1)))
    t = m(r'The median of the numbers ([\d, ]+) is', s)
    if t:
        return 'median', dict(values=numbers(t.group(1)))
    t = m(r'The median of ([\d, ]+) is', s)
    if t:
        return 'median', dict(values=numbers(t.group(1)))
    t = m(r'The mode of the numbers ([\d, ]+) is', s)
    if t:
        return 'mode', dict(values=numbers(t.group(1)))
    t = m(r'The mode of ([\d, ]+) is', s)
    if t:
        return 'mode', dict(values=numbers(t.group(1)))
    t = m(r'The range of the first (\d+) natural numbers is', s)
    if t:
        return 'range_first_n', dict(n=int(t.group(1)))
    t = m(r'The range of ([\d, ]+) is', s)
    if t:
        return 'range', dict(values=numbers(t.group(1)))
    t = m(r'The mean of the first (\d+) natural numbers is', s)
    if t:
        return 'mean_natural', dict(n=int(t.group(1)))
    t = m(r'The mean of the first (\d+) even natural numbers is', s)
    if t:
        return 'mean_even', dict(n=int(t.group(1)))
    t = m(r'The mean of the first (\d+) odd natural numbers is', s)
    if t:
        return 'mean_odd', dict(n=int(t.group(1)))
    t = m(r'The mean of the first (\d+) multiples of (\d+) is', s)
    if t:
        return 'mean_multiples', dict(n=int(t.group(1)), k=Fraction(int(t.group(2))))
    t = m(r'The mean of the numbers (\d+) to (\d+) is', s)
    if t:
        return 'mean_range', dict(a=Fraction(int(t.group(1))), b=Fraction(int(t.group(2))))
    t = m(r'The mean of the numbers ([\d, ]+) is', s)
    if t:
        return 'mean', dict(values=numbers(t.group(1)))
    t = m(r'The mean of the numbers ([\d, ]+and [\d, ]+) is', s)
    if t:
        return 'mean', dict(values=numbers(t.group(1)))
    t = m(r'The mean of ([\d, ]+) is', s)
    if t:
        return 'mean', dict(values=numbers(t.group(1)))

    t = m(r'If the mean of (\d+) numbers is (\d+), their sum is', s)
    if t:
        return 'sum_from_mean', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))))
    t = m(r'If the mean of (\d+) numbers is (\d+), the sum of the numbers is', s)
    if t:
        return 'sum_from_mean', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))))
    t = m(r'The mean of three numbers is (\d+)\. If two of them are (\d+) and (\d+), the third is', s)
    if t:
        return 'missing_one', dict(mean=Fraction(int(t.group(1))), known=[Fraction(int(t.group(2))),
                                                                          Fraction(int(t.group(3)))], n=3)
    t = m(r'The mean of four numbers is (\d+)\. If three of them are (\d+), (\d+) and (\d+), the fourth is', s)
    if t:
        return 'missing_one', dict(mean=Fraction(int(t.group(1))),
                                   known=[Fraction(int(t.group(i))) for i in (2, 3, 4)], n=4)
    t = m(r'[Tt]he mean of (\d+) numbers is (\d+)(?:\. If| and) one number is (\d+), the mean of the remaining (\d+) is', s)
    if t:
        return 'remaining_mean', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                      known=Fraction(int(t.group(3))), left=Fraction(int(t.group(4))))
    t = m(r'If each of (\d+) numbers is (increased|decreased) by (\d+), the mean', s)
    if t:
        return 'shift_word', dict(sign=1 if t.group(2) == 'increased' else -1, k=Fraction(int(t.group(3))))
    t = m(r'If each of (\d+) numbers is tripled, the mean', s)
    if t:
        return 'scale_word', dict(k=Fraction(3))
    t = m(r'If each of (\d+) numbers is multiplied by (\d+), the mean', s)
    if t:
        return 'scale_word', dict(k=Fraction(int(t.group(2))))
    t = m(r'If the mean of (\d+) numbers is (\d+), the mean when each number is doubled is', s)
    if t:
        return 'double_mean', dict(mean=Fraction(int(t.group(2))))
    t = m(r'The mean of (\d+) numbers is (\d+)\. If (\d+) is added to each, the new mean is', s)
    if t:
        return 'add_each', dict(mean=Fraction(int(t.group(2))), k=Fraction(int(t.group(3))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and each is increased by (\d+), the new mean is', s)
    if t:
        return 'add_each', dict(mean=Fraction(int(t.group(2))), k=Fraction(int(t.group(3))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and each is decreased by (\d+), the new mean is', s)
    if t:
        return 'add_each', dict(mean=Fraction(int(t.group(2))), k=-Fraction(int(t.group(3))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and one number is removed, the mean of the remaining (\d+) is (\d+)\. '
          r'The removed number is', s)
    if t:
        return 'removed_number', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                      left=Fraction(int(t.group(3))), new_mean=Fraction(int(t.group(4))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and a number is added so that the new mean is (\d+), the added number is', s)
    if t:
        return 'added_number', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                    new_mean=Fraction(int(t.group(3))))
    t = m(r'The mean of (\d+) consecutive (numbers|odd numbers|even numbers) is (\d+)\. The (largest|smallest) is', s)
    if t:
        return 'consecutive', dict(n=int(t.group(1)), kind=t.group(2), mean=Fraction(int(t.group(3))),
                                   want=t.group(4))
    t = m(r'The mean of (\d+) consecutive numbers is (\d+)\. The (largest|smallest) is', s)
    if t:
        return 'consecutive', dict(n=int(t.group(1)), kind='numbers', mean=Fraction(int(t.group(2))), want=t.group(3))
    t = m(r'If the mean of ([\d, xand ]+) is (\d+), the value of x is', s)
    if t:
        return 'solve_x', dict(known=[Fraction(x) for x in re.findall(r'\d+', t.group(1))],
                               mean=Fraction(int(t.group(2))))
    t = m(r'The mean of all the factors of (\d+) is', s)
    if t:
        return 'factors_mean', dict(n=int(t.group(1)))
    t = m(r'If the mean of (\d+) observations is (\d+) and the mean of the first (\d+) is (\d+), the mean of the last (\d+) '
          r'is', s)
    if t:
        return 'split_mean', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                  k=Fraction(int(t.group(3))), k_mean=Fraction(int(t.group(4))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and the mean of (\d+) of them is (\d+), the mean of the other (\d+) is', s)
    if t:
        return 'split_mean', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                  k=Fraction(int(t.group(3))), k_mean=Fraction(int(t.group(4))))
    t = m(r'The mean of (\d+) numbers is (\d+)\. If one number (\d+) is replaced by (\d+), the new mean is', s)
    if t:
        return 'replace_number', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                      old=Fraction(int(t.group(3))), new=Fraction(int(t.group(4))))
    t = m(r'If the mean of (\d+) numbers is (\d+) and a fifth number (\d+) is added, the new mean is', s)
    if t:
        return 'added_value', dict(n=Fraction(int(t.group(1))), mean=Fraction(int(t.group(2))),
                                   value=Fraction(int(t.group(3))))
    raise ValueError('unclassified stem')


def evaluate(tag, x):
    """('num', Fraction) or ('word', text)."""
    if tag == 'median':
        v = sorted(x['values'])
        n = len(v)
        return 'num', v[n // 2] if n % 2 else (v[n // 2 - 1] + v[n // 2]) / 2
    if tag == 'median_first_n':
        n = x['n']
        return 'num', Fraction(n + 1, 2) if n % 2 else Fraction(n + 1, 2)
    if tag == 'mode':
        counts = {}
        for value in x['values']:
            counts[value] = counts.get(value, 0) + 1
        best = max(counts.values())
        winners = [v for v, c in counts.items() if c == best]
        return 'num', max(winners) if len(winners) == 1 else None
    if tag == 'range':
        return 'num', max(x['values']) - min(x['values'])
    if tag == 'range_first_n':
        return 'num', Fraction(x['n'] - 1)
    if tag == 'mean':
        return 'num', sum(x['values']) / len(x['values'])
    if tag == 'mean_natural':
        n = x['n']
        return 'num', Fraction(n + 1, 2)
    if tag == 'mean_even':
        return 'num', Fraction(x['n']) + 1
    if tag == 'mean_odd':
        return 'num', Fraction(x['n'])
    if tag == 'mean_multiples':
        return 'num', x['k'] * Fraction(x['n'] + 1, 2)
    if tag == 'mean_range':
        return 'num', (x['a'] + x['b']) / 2
    if tag == 'sum_from_mean':
        return 'num', x['n'] * x['mean']
    if tag == 'missing_one':
        return 'num', x['mean'] * x['n'] - sum(x['known'])
    if tag == 'remaining_mean':
        return 'num', (x['n'] * x['mean'] - x['known']) / x['left']
    if tag == 'shift_word':
        return 'word', ('decreases by ' if x['sign'] < 0 else 'increases by ') + str(x['k'])
    if tag == 'scale_word':
        return 'word', f'is multiplied by {x["k"]}'
    if tag == 'double_mean':
        return 'num', x['mean'] * 2
    if tag == 'add_each':
        return 'num', x['mean'] + x['k']
    if tag == 'removed_number':
        return 'num', x['n'] * x['mean'] - x['left'] * x['new_mean']
    if tag == 'added_number':
        return 'num', (x['n'] + 1) * x['new_mean'] - x['n'] * x['mean']
    if tag == 'consecutive':
        n, mean = x['n'], x['mean']
        step = 1 if x['kind'] == 'numbers' else 2
        first = mean - Fraction(step * (n - 1), 2)
        return 'num', first if x['want'] == 'smallest' else first + step * (n - 1)
    if tag == 'solve_x':
        return 'num', x['mean'] * (len(x['known']) + 1) - sum(x['known'])
    if tag == 'factors_mean':
        n = x['n']
        factors = [Fraction(d) for d in range(1, n + 1) if n % d == 0]
        return 'num', sum(factors) / len(factors)
    if tag == 'split_mean':
        return 'num', (x['n'] * x['mean'] - x['k'] * x['k_mean']) / (x['n'] - x['k'])
    if tag == 'replace_number':
        return 'num', x['mean'] + (x['new'] - x['old']) / x['n']
    if tag == 'added_value':
        return 'num', (x['n'] * x['mean'] + x['value']) / (x['n'] + 1)
    raise ValueError(f'no evaluation for {tag}')


def option_value(text):
    t = text.strip().replace('−', '-').replace(',', '')
    m2 = re.fullmatch(r'(\d+)/(\d+)', t)
    if m2:
        return Fraction(int(m2.group(1)), int(m2.group(2)))
    try:
        return Fraction(t)
    except Exception:
        return None


def main():
    path = '/tmp/b1286.json' if os.path.exists('/tmp/b1286.json') else P
    qs = json.load(open(path, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}', stem[:70]))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        kind, value = evaluate(tag, x)
        if kind == 'word':
            if value != key.strip():
                bad.append((i, value, key, tag))
        else:
            want = option_value(key)
            if want is None or want != value:
                bad.append((i, str(value), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


P = 'data/exams/rrb-ntpc/mathematics/statistics/question-001.json'

if __name__ == '__main__':
    main()

"""Verify and explain the average bank from each row's own numbers."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/average/question-001.json'
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def solve(s):
    m = re.search(r'average of (\d+) numbers is (\d+)\. If the average of the first (\d+) is (\d+) and of the last (\d+) is (\d+)', s)
    if m:
        n, a, p, ap, q, aq = [int(g) for g in m.groups()]
        return ('overlap', p * ap + q * aq - n * a,
                'the first six and the last six share one number, so the shared number is %d×%d + %d×%d − %d×%d'
                % (p, ap, q, aq, n, a))
    m = re.search(r'class of (\d+) students is (\d+) years\. When the teacher joins, the average becomes (\d+)', s)
    if m:
        n, a, b = [int(g) for g in m.groups()]
        return ('teacher', (n + 1) * b - n * a, 'the new total %d×%d must cover the class %d×%d and the teacher' % (n + 1, b, n, a))
    m = re.search(r'Find the average of the squares of the first (\d+) natural numbers', s)
    if m:
        n = int(m.group(1))
        return ('squares', (n + 1) * (2 * n + 1) / 6, 'sum of squares %d×%d×%d ÷ 6 over %d terms'
                % (n, n + 1, 2 * n + 1, n))
    m = re.search(r'Find the average of the first (\d+) natural numbers', s)
    if m:
        n = int(m.group(1))
        return ('naturals', (n + 1) / 2, 'the average of 1 to %d is (%d + 1) ÷ 2' % (n, n))
    m = re.search(r'Find the average of all integers from (\d+) to (\d+) inclusive', s)
    if m:
        a, b = [int(g) for g in m.groups()]
        return ('range', (a + b) / 2, 'the numbers run from %d to %d and pair off, so the average is (%d + %d) ÷ 2' % (a, b, a, b))
    m = re.search(r'Find the average of ([0-9, ]+)\.', s)
    if m:
        xs = [int(v) for v in re.findall(r'\d+', m.group(1))]
        return ('list', sum(xs) / len(xs), 'the total %d is shared over %d numbers' % (sum(xs), len(xs)))
    m = re.search(r'average of (\d+) numbers is (\d+)\. When a new number (\d+) is included, the new average is', s)
    if m:
        n, a, x = [int(g) for g in m.groups()]
        return ('include', (n * a + x) / (n + 1), 'the old total %d×%d plus %d is shared over %d numbers' % (n, a, x, n + 1))
    m = re.search(r'average of (\d+) numbers is (\d+)\. If one number (\d+) is removed, the new average is', s)
    if m:
        n, a, x = [int(g) for g in m.groups()]
        return ('remove', (n * a - x) / (n - 1), 'the total %d×%d loses %d and is shared over %d numbers' % (n, a, x, n - 1))
    m = re.search(r'(\d+) students is (\d+) years\. If a student aged (\d+) is replaced by one aged (\d+), the new average', s)
    if m:
        n, a, old, new = [int(g) for g in m.groups()]
        return ('replace', a + (new - old) / n, 'the total rises by %d − %d = %d over %d students' % (new, old, new - old, n))
    m = re.search(r'at (\d+) km/h and returns at (\d+) km/h', s)
    if m:
        a, b = [int(g) for g in m.groups()]
        return ('speed', 2 * a * b / (a + b), 'equal distances, so the average speed is 2×%d×%d ÷ (%d + %d)' % (a, b, a, b))
    m = re.search(r'(\d+) students have an average of (\d+) marks and (\d+) students have an average of (\d+) marks', s)
    if m:
        n1, a1, n2, a2 = [int(g) for g in m.groups()]
        return ('weighted', (n1 * a1 + n2 * a2) / (n1 + n2), 'the marks total %d×%d + %d×%d over %d students'
                % (n1, a1, n2, a2, n1 + n2))
    m = re.search(r'average of (\d+) runs in (\d+) innings\. How many runs must he score in the next innings to raise his average to (\d+)', s)
    if m:
        a, n, t = [int(g) for g in m.groups()]
        return ('batsman', t * (n + 1) - a * n, 'the new total %d×%d must cover the %d runs already made over %d innings'
                % (t, n + 1, a, n))
    m = re.search(r'average age of (\d+) children is (\d+) years\. What will be their average age after (\d+) years', s)
    if m:
        n, a, k = [int(g) for g in m.groups()]
        return ('age', a + k, 'every child grows %d years, so the average grows by the same %d' % (k, k))
    m = re.search(r'average of (\d+) numbers is (\d+)\. If (\d+) of them are ([0-9, ]+), find the missing number', s)
    if m:
        n, a, cnt, rest = int(m.group(1)), int(m.group(2)), int(m.group(3)), m.group(4)
        xs = [int(v) for v in re.findall(r'\d+', rest)]
        return ('missing', n * a - sum(xs), 'the total must be %d×%d = %d and the %d given numbers add to %d'
                % (n, a, n * a, cnt, sum(xs)))
    m = re.search(r'total marks obtained by a student in (\d+) subjects is (\d+)', s)
    if m:
        n, t = [int(g) for g in m.groups()]
        return ('total', t / n, 'the total %d is shared over %d subjects' % (t, n))
    return None, None, None


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad = []
    for i, q in enumerate(qs):
        fam, val, work = solve(q['q']['en'])
        key = q['options'][q['correct']]['en']
        if fam is None:
            bad.append((i, 'no family', q['q']['en'][:60]))
            continue
        ok = abs(float(fmt(val)) - float(key.replace(' years', '').replace(' km/h', '').replace(' marks', ''))) < 0.02
        if not ok:
            bad.append((i, fam, fmt(val), key))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main('--write' in sys.argv)

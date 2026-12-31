"""Verify and explain the mixture bank: every row recomputed from its own numbers."""
import json
import re
import sys
from fractions import Fraction as Fr

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/mixture-alligation/question-001.json'
LETTER = 'ABCD'


def num(s):
    return float(s.replace('₹', '').replace(',', '').strip())


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def ratio(a, b):
    f = Fr(int(a), int(b))
    return '%d : %d' % (f.numerator, f.denominator)


def solve(stem):
    """Return (family, value as string, working as a short English phrase)."""
    s = stem
    if 'mixes' in s and 'profit percent' in s:
        m = re.search(r'ratio (\d+) : (\d+)', s)
        milk, water = int(m.group(1)), int(m.group(2))
        pct = Fr(water, milk) * 100
        return ('milkman', fmt(float(pct)), 'profit is the water given free over the milk paid for: %d/%d × 100'
                % (water, milk))
    if 'In what ratio must' in s:
        vals = [num(x) for x in re.findall(r'at (?:₹)?([\d.]+)', s)]
        m = re.search(r'worth (?:₹)?([\d.]+)', s)
        a, b, mean = vals[0], vals[1], num(m.group(1))
        lo, hi = Fr(b - mean), Fr(mean - a)
        f = lo / hi
        return ('alligation', '%d : %d' % (f.numerator, f.denominator),
                'the cheaper part is the dearer gap %s over the cheaper gap %s' % (fmt(float(lo)), fmt(float(hi))))
    if 'Equal quantities' in s:
        rs = re.findall(r'ratios (\d+) : (\d+) and (\d+) : (\d+)', s)
        a, b, c, d = [int(x) for x in rs[0]]
        milk = Fr(a, a + b) + Fr(c, c + d)
        water = Fr(2) - milk
        f = milk / water
        return ('two-vessel', '%d : %d' % (f.numerator, f.denominator),
                'half a litre from each vessel carries %s and %s of milk'
                % (fmt(float(Fr(a, a + b))), fmt(float(Fr(c, c + d)))))
    if 'must be added' in s and '%' in s:
        m = re.search(r'to ([\d.]+) litres of milk containing ([\d.]+)% milk so that the mixture contains ([\d.]+)%', s)
        V, f1, f2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        milk = V * f1 / 100
        total = milk / (f2 / 100)
        return ('add-water', fmt(total - V),
                'the milk is %s litres and it must end up as %s%% of the new volume' % (fmt(milk), fmt(f2)))
    if 'replaced with water' in s:
        m = re.search(r'(?:contains|holds) ([\d.]+) litres of (?:pure )?milk\. ([\d.]+) litres', s)
        V, k = num(m.group(1)), num(m.group(2))
        n = 2 if 'twice' in s else 2
        m2 = re.search(r'(\d+) times', s)
        if m2:
            n = int(m2.group(1))
        left = V * (1 - k / V) ** n
        return ('replacement', fmt(left),
                'each draw leaves %s of the milk behind, and that happens %d times' % (fmt((V - k) / V), n))
    if 'sold at' in s:
        m = re.search(r'([\d.]+) kg of goods at ([\d.]+) per kg is mixed with ([\d.]+) kg at ([\d.]+) per kg and the mixture is sold at ([\d.]+)', s)
        q1, p1, q2, p2, sp = [num(g) for g in m.groups()]
        cost = (q1 * p1 + q2 * p2) / (q1 + q2)
        return ('profit', fmt((sp - cost) / cost * 100),
                'the mix costs %s per kg and sells at %s' % (fmt(cost), fmt(sp)))
    if 'water is added' in s:
        m = re.search(r'([\d.]+) litres of a solution contains ([\d.]+)% acid\. If ([\d.]+) litres of water is added', s)
        V, pct, w = num(m.group(1)), num(m.group(2)), num(m.group(3))
        acid = V * pct / 100
        return ('dilution', fmt(acid / (V + w) * 100),
                'the acid stays at %s litres while the volume grows to %s' % (fmt(acid), fmt(V + w)))
    if 'Find the quantity of milk' in s:
        m = re.search(r'([\d.]+) litres of a mixture contains milk and water in the ratio (\d+) : (\d+)', s)
        V, a, b = num(m.group(1)), int(m.group(2)), int(m.group(3))
        return ('split', fmt(V * a / (a + b)), 'milk is %d of the %d parts of %s litres' % (a, a + b, fmt(V)))
    if 'Find the average price' in s:
        m = re.search(r'((?:[\d.]+ kg at [\d.]+(?:, )?)+) are mixed', s)
        parts = re.findall(r'([\d.]+) kg (?:of \w+ )?at ([\d.]+)', s)
        q = sum(num(a) for a, b in parts)
        cost = sum(num(a) * num(b) for a, b in parts)
        return ('average', fmt(cost / q), 'the total cost %s is shared over %s kg' % (fmt(cost), fmt(q)))
    return None, None, None


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad = []
    for i, q in enumerate(qs):
        fam, val, work = solve(q['q']['en'])
        key = q['options'][q['correct']]['en'].replace(' ', '')
        if fam is None:
            bad.append((i, 'no family', q['q']['en'][:50]))
            continue
        v = val.replace(' ', '')
        same = v == key
        if not same:
            try:
                same = abs(float(v) - float(key)) < 0.006
            except ValueError:
                same = False
        if not same:
            bad.append((i, fam, val, q['options'][q['correct']]['en']))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main()

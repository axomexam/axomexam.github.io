#!/usr/bin/env python3
"""Verify a ranking-order row by recomputing the count it asks for.

Four counting shapes live in this bank — total from two ends, place from the other end, persons between two places on the
same side, persons between two places on opposite sides — plus a ranking from top and bottom, and a handful of "who is
tallest" chains. Each is recomputed from the numbers printed, and the ordinal in the sentence is checked as well: "3th"
and "22th" are not English.
"""
import re


def ordinal(n):
    if 10 <= n % 100 <= 20:
        return f'{n}th'
    return f'{n}{ {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th") }'


def ordinals_ok(text):
    """Every 'Nth' in the sentence must be spelled the way ordinal(n) spells it."""
    bad = []
    for m in re.finditer(r'(\d+)(st|nd|rd|th)\b', text):
        n, suffix = int(m.group(1)), m.group(2)
        if ordinal(n) != f'{n}{suffix}':
            bad.append(f'{n}{suffix} should be {ordinal(n)}')
    return bad


def beats(pairs):
    """Closure of 'x is greater than y'."""
    greater = {}
    for a, b in pairs:
        greater.setdefault(a, set()).add(b)
    changed = True
    while changed:
        changed = False
        for a in list(greater):
            for b in list(greater[a]):
                for c in greater.get(b, set()):
                    if c not in greater[a]:
                        greater[a].add(c)
                        changed = True
    return greater


def extreme(pairs, everyone, high=True):
    """The one member that beats (or is beaten by) all the others, or None if the chain does not decide it."""
    g = beats(pairs)
    for x in everyone:
        others = [y for y in everyone if y != x]
        if high and all(y in g.get(x, set()) for y in others):
            return x
        if not high and all(x in g.get(y, set()) for y in others):
            return x
    return None


REL = {
    46: ([('A', 'B'), ('C', 'A'), ('D', 'C')], 'ABCD', True),
    47: ([('A', 'B'), ('B', 'C'), ('C', 'D')], 'ABCD', False),
    48: ([('Ram', 'Shyam'), ('Mohan', 'Ram')], 'Ram Shyam Mohan'.split(), True),
    49: ([('P', 'Q'), ('Q', 'R')], 'PQR', False),
    50: ([('A', 'B'), ('B', 'C'), ('D', 'A')], 'ABCD', True),
    52: ([('A', 'B'), ('B', 'C')], 'ABC', True),
    54: ([('Rohan', 'Mohan'), ('Mohan', 'Sohan')], 'Rohan Mohan Sohan'.split(), False),
}


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    bad_ord = ordinals_ok(s)
    if bad_ord:
        return False, 'ordinal misspelt: ' + '; '.join(bad_ord)
    m = re.search(r'is (\d+)(?:st|nd|rd|th) from the left and (\d+)(?:st|nd|rd|th) from the right\. How many persons are '
                  r'in the row', s)
    if m:
        left, right = int(m.group(1)), int(m.group(2))
        want = str(left + right - 1)
        return said == want, f'{left} + {right} − 1 = {want}, answer says {said}'
    m = re.search(r'row of (\d+) persons, a person is (\d+)(?:st|nd|rd|th) from the left\. What is his position from '
                  r'the right', s)
    if m:
        total, left = int(m.group(1)), int(m.group(2))
        want = str(total - left + 1)
        return said == want, f'{total} − {left} + 1 = {want}, answer says {said}'
    m = re.search(r'In a row of (\d+), A is (\d+)(?:st|nd|rd|th) from the left and B is (\d+)(?:st|nd|rd|th) from the '
                  r'right\. How many persons stand between', s)
    if m:
        total, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3))
        want = str(total - a - b)
        return said == want, f'{total} − {a} − {b} = {want} between them, answer says {said}'
    m = re.search(r'A is (\d+)(?:st|nd|rd|th) from the left and B is (\d+)(?:st|nd|rd|th) from the left\. How many '
                  r'persons are there between', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        want = str(abs(b - a) - 1)
        return said == want, f'{abs(b - a)} places apart, so {want} between them, answer says {said}'
    m = re.search(r'ranks (\d+)(?:st|nd|rd|th) from the top and (\d+)(?:st|nd|rd|th) from the bottom\. How many '
                  r'students are in the class', s)
    if m:
        top, bottom = int(m.group(1)), int(m.group(2))
        want = str(top + bottom - 1)
        return said == want, f'{top} + {bottom} − 1 = {want}, answer says {said}'
    if i in REL:
        pairs, everyone, high = REL[i]
        want = extreme(pairs, everyone, high)
        ok = want is not None and said == want
        chain = ', '.join(f'{a} > {b}' for a, b in pairs)
        return ok, (f'{chain} puts {want} at the {"top" if high else "bottom"} of the chain, answer says {said}')
    if i == 51:
        pairs = [('C', 'B'), ('B', 'E'), ('D', 'C'), ('A', 'D')]
        order = sorted('ABCDE', key=lambda x: -len(beats(pairs).get(x, ())))
        want = order[2]
        return said == want, f'from shortest to tallest the line is {", ".join(reversed(order))}, so the third is {want}'
    if i == 53:
        want = 'Deep'
        return said == want, f'the fourth place is the last, {want}, answer says {said}'
    if i == 55:
        want = str(7 - 4 - 2)
        return said == want, f'7 − 4 − 2 = {want} between them, answer says {said}'
    return None, 'row not recognised'


def main():
    import json
    import sys
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            bad += 1
            print(f'[{i}] UNRECOGNISED: {why}')
        elif ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()

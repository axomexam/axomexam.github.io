#!/usr/bin/env python3
"""Verify a series row by fitting the rule and running it forward.

A next-term row is settled by fitting every rule in a small catalogue to the terms printed, keeping the ones that fit
all of them, and taking the value they predict. If two rules fit but disagree the row is ambiguous and is reported as
such, because the printed terms do not determine the next one. A wrong-term row is settled by removing each term in
turn and seeing which removal leaves a series one rule explains.
"""
import math
import re

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def num(term):
    t = term.strip()
    if re.fullmatch(r'-?\d+', t):
        return int(t)
    if len(t) == 1 and t in LETTERS:
        return LETTERS.index(t) + 1
    return None


def name(value, letters):
    return LETTERS[value - 1] if letters else str(value)


def _ratio(t, i):
    return t[i + 1] / t[i] if t[i] else None


def fits(t):
    """Every rule that explains all the terms, as (label, params, next value)."""
    out = []
    if len(t) < 3:
        return out
    d = [t[i + 1] - t[i] for i in range(len(t) - 1)]
    if len(set(d)) == 1:
        out.append(('constant step', {'step': d[0]}, t[-1] + d[0]))
    if all(t[i] for i in range(len(t) - 1)) and len({round(_ratio(t, i), 6) for i in range(len(t) - 1)}) == 1:
        r = _ratio(t, 0)
        if r is not None and r == int(r):
            out.append(('constant ratio', {'ratio': int(r)}, int(t[-1] * r)))
    if len(t) >= 4:
        dd = [d[i + 1] - d[i] for i in range(len(d) - 1)]
        if len(set(dd)) == 1:
            out.append(('growing steps', {'gaps': d, 'rise': dd[0]}, t[-1] + d[-1] + dd[0]))
        if d[0] != d[1] and all(d[i] == d[i % 2] for i in range(len(d))):
            out.append(('alternating steps', {'gaps': d}, t[-1] + d[len(d) % 2]))
        if all(t[i] == t[i - 1] + t[i - 2] for i in range(2, len(t))):
            out.append(('sum of the two before', {}, t[-1] + t[-2]))
        if all(t[i] == t[i - 1] + t[i - 2] + 1 for i in range(2, len(t))):
            out.append(('sum of the two before plus one', {}, t[-1] + t[-2] + 1))
    roots = [math.isqrt(x) if x >= 0 else -1 for x in t]
    if all(r >= 0 and r * r == x for r, x in zip(roots, t)) and len({roots[i + 1] - roots[i] for i in range(len(roots) - 1)}) == 1:
        step = roots[1] - roots[0]
        out.append(('squares', {'from': roots[0], 'step': step}, (roots[-1] + step) ** 2))
    cubes = [round(x ** (1 / 3)) if x >= 0 else -1 for x in t]
    if all(c >= 0 and c ** 3 == x for c, x in zip(cubes, t)) and len({cubes[i + 1] - cubes[i] for i in range(len(cubes) - 1)}) == 1:
        step = cubes[1] - cubes[0]
        out.append(('cubes', {'from': cubes[0], 'step': step}, (cubes[-1] + step) ** 3))
    for k in (1, 2, 3):
        for shift in range(4):
            c = t[0] - (1 + shift) ** k
            if all(t[i] == (i + 1 + shift) ** k + c for i in range(len(t))):
                out.append((f'position to the {k} plus {c}', {'power': k, 'add': c, 'shift': shift},
                            (len(t) + 1 + shift) ** k + c))
    for r in range(2, 8):
        c = t[1] - r * t[0]
        if all(t[i + 1] == r * t[i] + c for i in range(len(t) - 1)):
            out.append((f'times {r} then {c:+d}', {'ratio': r, 'add': c}, r * t[-1] + c))
    return out


def next_value(terms):
    cands = fits(terms)
    if not cands:
        return None, []
    values = {c[2] for c in cands}
    if len(values) != 1:
        return None, cands
    return values.pop(), cands


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def wrong_term(terms):
    """Which term breaks the series, and what it should have been.

    Each term but the first is set aside, the rest are tested against the same small catalogue, and the term is put
    back at the value the rule predicts for its position. The first term is the anchor and is not treated as the fault,
    which is what keeps "2, 3, 5, 7, 9, 11, 13" a list of primes with 9 wrong rather than a list of even steps with 2
    wrong.
    """
    n = len(terms)
    for i in range(1, n):
        others = [terms[j] for j in range(n) if j != i]
        if all(is_prime(x) for x in others) and not is_prime(terms[i]):
            nxt = terms[i] + 1
            while not is_prime(nxt):
                nxt += 1
            return terms[i], nxt, ('primes', {}, nxt)
    for i in range(1, n):
        gaps = [terms[j + 1] - terms[j] for j in range(n - 1) if j not in (i - 1, i)]
        if gaps and len(set(gaps)) == 1:
            d = gaps[0]
            should = terms[i - 1] + d if i > 0 else terms[i + 1] - d
            if should != terms[i]:
                return terms[i], should, ('constant step', {'step': d}, should)
        ratios = [terms[j + 1] / terms[j] for j in range(n - 1) if j not in (i - 1, i) and terms[j]]
        if len(ratios) >= 2 and len({round(r, 6) for r in ratios}) == 1 and ratios[0] == int(ratios[0]):
            r = int(ratios[0])
            should = int(terms[i - 1] * r) if i > 0 else int(terms[i + 1] / r)
            if should != terms[i]:
                return terms[i], should, ('constant ratio', {'ratio': r}, should)
        others = [terms[j] for j in range(n) if j != i]
        for k in (2, 3):
            roots = [round(x ** (1 / k)) for x in others]
            if all(r ** k == x for r, x in zip(roots, others)) and \
                    len({roots[j + 1] - roots[j] for j in range(len(roots) - 1)}) == 1:
                step = roots[1] - roots[0]
                should = (roots[-1] + step) ** k if i == n - 1 else (roots[i] + step) ** k
                if should != terms[i]:
                    return terms[i], should, ('squares' if k == 2 else 'cubes', {'step': step}, should)
        if all(is_prime(x) for x in others) and not is_prime(terms[i]):
            nxt = terms[i] + 1
            while not is_prime(nxt):
                nxt += 1
            return terms[i], nxt, ('primes', {}, nxt)
    return None, None, None


def parse_terms(text):
    return [num(x) for x in text.split(',') if x.strip() and x.strip() != '?']


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    letters = bool(re.search(r'[A-Z]', s.split(':')[1] if ':' in s else s)) and not re.search(r'\d', s.split(':')[1] if ':' in s else s)
    m = re.search(r'(?:next term|letter comes next): (.*?)(?:\?|$)', s)
    if m:
        terms = parse_terms(m.group(1))
        value, cands = next_value(terms)
        if value is None:
            return None, f'the terms {terms} fit {[c[0] for c in cands]} and do not settle the next one'
        want = name(value, letters)
        return said == want, f'{terms} run on to {want} by {cands[0][0]}, answer says {said}'
    m = re.search(r'wrong term in the series: (.*)$', s)
    if m:
        terms = parse_terms(m.group(1))
        bad, should, rule = wrong_term(terms)
        if bad is None:
            return None, f'no single removal makes {terms} regular'
        want = name(bad, letters)
        return said == want, f'{terms} break at {want}, which should be {name(should, letters)} by {rule[0]}'
    m = re.search(r'middle of the letters from ([A-Z]) to ([A-Z])', s)
    if m:
        lo, hi = LETTERS.index(m.group(1)) + 1, LETTERS.index(m.group(2)) + 1
        want = LETTERS[(lo + hi) // 2 - 1]
        return said == want, f'the middle of {lo} and {hi} is {(lo + hi) // 2}, the letter {want}, answer says {said}'
    m = re.search(r'from ([A-Z]) to ([A-Z]) are written in reverse order.*?(\d+)(?:st|nd|rd|th) from the left', s)
    if m:
        run = list(LETTERS[LETTERS.index(m.group(1)):LETTERS.index(m.group(2)) + 1])[::-1]
        want = run[int(m.group(3)) - 1]
        return said == want, f'the reverse run is {", ".join(run)}, and the {m.group(3)} is {want}, answer says {said}'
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

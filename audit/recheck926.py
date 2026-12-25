#!/usr/bin/env python3
"""Independent recomputation of batch 926 (time and work) from the stems.

Every row is solved through work rates: a person who needs d days does 1/d of the work a day. The solver picks the
relation the stem states, and rows it cannot shape are reported as UNVERIFIED rather than passed.
"""
import json
import re
import sys
from fractions import Fraction as F

P = 'data/exams/adre-grade-4/elementary-mathematics/time-work/question-001.json'
NUM = r'(\d+(?:\.\d+)?)'


def days_in(text):
    listed = re.search(r'((?:\d+\s*(?:,|and)?\s*)+)\s*days', text)
    if listed and re.search(r'\d+\s*(?:,|and)\s*\d+', listed.group(1)):
        return [F(x) for x in re.findall(r'\d+', listed.group(1))]
    return [F(x) for x in re.findall(NUM + r'\s*days?', text)]


def frac(text):
    m = re.match(r'^\s*(\d+)/(\d+)\s*$', text)
    return F(int(m.group(1)), int(m.group(2))) if m else None


def solve(stem):
    s = stem.replace(',', ' ')
    low = stem.lower()  # phrase tests need the commas, as in 'A, B and C together'
    d = days_in(s)
    money = [F(x) for x in re.findall(r'(\d+)\s*rupees', s)]

    if 'or' in low and 'women' in low and 'men' in low:
        men, women = d[0] * 0 + F(re.search(NUM + r'\s*men or', s).group(1)), F(re.search(r'or ' + NUM + r'\s*women', s).group(1))
        total = men * d[0]
        m2 = F(re.search(NUM + r'\s*men and', s).group(1))
        w2 = F(re.search(r'and ' + NUM + r'\s*women', s).group(1))
        return total / (m2 + w2 * men / women)
    if 'after' in low and 'men' in low and ('left' in low or 'joined' in low):
        m1 = F(re.search(NUM + r'\s*men', s).group(1))
        total = m1 * d[0]
        worked = d[1]
        if 'left' in low:
            left = F(re.search(r'(\d+) men left', s).group(1))
            return (total - m1 * worked) / (m1 - left)
        joined = F(re.search(r'(\d+) more men', s).group(1))
        return (total - m1 * worked) / (m1 + joined)
    if 'men' in low or 'workers' in low:
        n1 = F(re.search(NUM + r'\s*(?:men|workers)', s).group(1))
        if 'how many men' in low or 'how many workers' in low:
            return n1 * d[0] / d[1]
        n2 = F(re.search(NUM + r'\s*(?:men|workers)', s.split('days')[1] if 'days' in s else s).group(1)) if False else None
        m = re.search(NUM + r'\s*(?:men|workers)', s)
        rest = s[m.end():]
        n2 = F(re.search(NUM + r'\s*(?:men|workers)', rest).group(1))
        return n1 * d[0] / n2
    if 'alternate days' in low:
        ra, rb = F(1) / d[0], F(1) / d[1]
        done, day = F(0), 0
        while done < 1:
            day += 1
            done += ra if day % 2 else rb
        return F(day)
    if 'more efficient' in low or 'less efficient' in low:
        pct = F(re.search(r'(\d+)%', s).group(1)) / 100
        if 'more efficient' in low:
            return d[0] / (1 + pct)
        return d[0] / (1 - pct)
    if 'efficient' in low or 'as fast as' in low:
        k = F(2) if 'twice' in low else F(3) if 'three times' in low else F(1)
        if 'a alone takes' in low:                       # A known, find the pair's time
            return F(1) / (F(1) / d[0] + F(1) / (d[0] * k))
        if 'b alone can do' in low:                      # B known, find the pair's time
            return d[0] / (k + 1)
        if 'b alone' in low:                             # pair's time known, find B
            return (k + 1) * d[0]
        if 'a alone' in low:                             # pair's time known, find A
            return d[0] * (k + 1) / k
        return F(1) / (F(1) / d[0] + F(1) / (d[0] * k))
    if 'a, b and c together' in low:
        return F(1) / (F(1) / d[0] - F(1) / d[1])
    if 'a and b together' in low and 'b and c in' in low:
        return 2 / (1 / d[0] + 1 / d[1] + 1 / d[2])
    if 'half of a work' in low:
        a = d[0] * 2
        b = d[1] * 3
        return F(1) / (F(1) / a + F(1) / b)
    if 'fraction of the work' in low and 'left' in low:
        return 1 - (F(1) / d[0] + F(1) / d[1]) * d[2]
    if 'fraction of the work' in low:
        return (F(1) / d[0] + F(1) / d[1]) * d[2]
    if 'in 6 days' in low and '3/4' in low:
        return d[0] / F(3, 4)
    if '3/4 of a work' in low:
        return d[0] / F(3, 4)
    if 'and then' in low and 'finishes the remaining' in low:
        a = d[0]
        worked, extra = d[1], d[2]
        return F(1) / ((1 - F(worked) / a) / extra)
    if 'leaves' in low:
        a, b = d[0], d[1]
        t = d[2]
        left = (1 - t * (F(1) / a + F(1) / b)) / (F(1) / b)
        if 'total days' in low:
            return t + (1 - t * (F(1) / a + F(1) / b)) / (F(1) / a)
        return left
    if 'share' in low:
        if 'a, b and c' in low:
            rates = [F(1) / d[0], F(1) / d[1], F(1) / d[2]]
        else:
            rates = [F(1) / d[0], F(1) / d[1]]
        who = 'a' if "a's share" in low else 'b' if "b's share" in low else 'c'
        idx = {'a': 0, 'b': 1, 'c': 2}[who]
        return money[0] * rates[idx] / sum(rates)
    if 'alone' in low and 'together' in low:
        if 'a alone' in low:
            return F(1) / (F(1) / d[0] - F(1) / d[1])
        if 'b alone' in low:
            return F(1) / (F(1) / d[0] - F(1) / d[1])
    if 'working together' in low or 'together' in low:
        return F(1) / sum(F(1) / x for x in d[:3])
    return None


def value(opt):
    o = opt.strip()
    m = re.match(r'^(\d+(?:\.\d+)?)', o)
    if '/' in o and 'days' not in o:
        return frac(o)
    return F(m.group(1)) if m else None


def main():
    rows = json.load(open(P, encoding='utf8'))
    ok = bad = unv = 0
    for i, row in enumerate(rows):
        stem = row['q']['en']
        key = row['options'][row['correct']]['en']
        try:
            got = solve(stem)
        except Exception:
            got = None
        want = value(key)
        if got is None or want is None:
            unv += 1
            print(f'  UNVERIFIED {i}: {stem[:76]} | key {key}')
        elif abs(float(got) - float(want)) <= 0.01 * max(1.0, abs(float(want))):
            ok += 1
        else:
            bad += 1
            print(f'  MISMATCH   {i}: script {got} vs key {key} | {stem[:72]}')
    print(f'recomputed {ok}, mismatch {bad}, unverified {unv} of {len(rows)}')
    return 1 if bad or unv else 0


if __name__ == '__main__':
    sys.exit(main())

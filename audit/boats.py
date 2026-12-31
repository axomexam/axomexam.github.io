"""Recompute every boats-and-streams row from its stem and compare with the stored key.

Options are printed rounded to two decimals, so a match is a match within 0.01. The round-trip
rows that ask for the boat's own speed are quadratic and are solved in closed form.
"""
import json
import math
import re

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/boats-streams/question-001.json'


def nums(stem):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', stem)]


def solve(stem):
    s = stem.lower()
    n = nums(stem)
    if 'ratio of the' in s:
        b, st = n[0], n[1]
        # the ratio asked for is of times, and time runs as the inverse of speed
        return ('ratio', (b - st, b + st))
    if 'and returns in' in s and 'stream is' in s and 'speed of the boat' in s:
        d, t, st = n[0], n[1], n[2]
        # d/(b+st) + d/(b-st) = t  ->  t b^2 - 2 d b - t st^2 = 0
        a, b_, c = t, -2 * d, -t * st * st
        disc = b_ * b_ - 4 * a * c
        return ('value', (-b_ + math.sqrt(disc)) / (2 * a))
    if 'and returns the same distance' in s:
        d = n[0]
        b, st = n[1], n[2]
        return ('value', d / (b + st) + d / (b - st))
    if 'takes' in s and 'hours to go a certain distance downstream and return' in s:
        t, b, st = n[0], n[1], n[2]
        return ('value', t * (b * b - st * st) / (2 * b))
    if 'covers' in s and 'downstream in' in s:
        d, t1, t2 = n[0], n[1], n[2]
        down, up = d / t1, d / t2
        if 'speed of the boat' in s:
            return ('value', (down + up) / 2)
        return ('value', (down - up) / 2)
    if 'goes' in s and 'km downstream in a stream of speed' in s:
        b, d, st = n[0], n[1], n[2]
        return ('value', d / (b + st))
    if 'goes' in s and 'km upstream in a stream of speed' in s:
        b, d, st = n[0], n[1], n[2]
        return ('value', d / (b - st))
    if 'speed of a boat in still water is' in s and 'find the downstream' in s:
        return ('value', n[0] + n[1])
    if 'speed of a boat in still water is' in s and 'find the upstream' in s:
        return ('value', n[0] - n[1])
    if 'downstream speed of a boat is' in s and 'speed of the boat' in s:
        return ('value', (n[0] + n[1]) / 2)
    if 'speed of a boat downstream is' in s and 'speed of the stream' in s:
        return ('value', (n[0] - n[1]) / 2)
    if 'speed of a boat downstream is' in s and 'speed of the boat' in s:
        return ('value', (n[0] + n[1]) / 2)
    if 'downstream speed of a boat is' in s and 'speed of the stream' in s:
        return ('value', (n[0] - n[1]) / 2)
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    bad, unknown = [], []
    for i, q in enumerate(qs):
        want = solve(q['q']['en'])
        key = q['options'][q['correct']]['en']
        if want is None:
            unknown.append(i)
            continue
        kind, v = want
        if kind == 'ratio':
            got = tuple(float(x) for x in key.split(':'))
            ok = abs(got[0] - v[0]) < 1e-6 and abs(got[1] - v[1]) < 1e-6
        else:
            ok = abs(float(re.match(r'-?\d+(?:\.\d+)?', key).group(0)) - v) < 0.01
        if not ok:
            bad.append((i, v if kind == 'value' else v, key))
    print('rows %d  mismatch %d  unknown %d' % (len(qs), len(bad), len(unknown)))
    for b in bad:
        print('  MISMATCH row %d: computed %s, key says %s' % (b[0], round(float(b[1]), 4) if not isinstance(b[1], tuple) else b[1], b[2]))
    if unknown:
        print('  unknown', unknown)


if __name__ == '__main__':
    main()

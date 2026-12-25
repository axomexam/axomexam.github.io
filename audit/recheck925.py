#!/usr/bin/env python3
"""Independent recomputation of batch 925 (time, speed and distance) from the stems.

Quantities are read by their unit — km/h, m/s, km, m, hours, minutes, seconds — not by the order they appear, and the
answer is worked out from the relation the question states. Rows the parser cannot shape are reported, never passed.
"""
import json
import re
import sys

P = 'data/exams/adre-grade-4/elementary-mathematics/time-speed-distance/question-001.json'


def q(s):
    def g(pat):
        return [float(x) for x in re.findall(pat, s)]
    return {
        'kmh': g(r'(\d+(?:\.\d+)?)\s*km/h'),
        'ms': g(r'(\d+(?:\.\d+)?)\s*m/s'),
        'km': g(r'(\d+(?:\.\d+)?)\s*km(?!\s*/)'),
        'm': g(r'(\d+(?:\.\d+)?)\s*m(?!\s*/|[a-z])'),
        'h': g(r'(\d+(?:\.\d+)?)\s*hours?'),
        's': g(r'(\d+(?:\.\d+)?)\s*(?:seconds?|s\b)'),
        'min': g(r'(\d+(?:\.\d+)?)\s*minutes?'),
    }


def hours_of(v):
    """A time written as '3 hours 12 minutes' or '2 hours 30 minutes'."""
    h = v['h'][0] if v['h'] else 0.0
    if v['min']:
        h += v['min'][0] / 60
    return h


def solve(stem):
    S = stem.replace(',', '')
    low = S.lower()
    v = q(S)
    kmh, ms, km, m, h, sec, mins = v['kmh'], v['ms'], v['km'], v['m'], v['h'], v['s'], v['min']

    if 'convert' in low or 'equals how many' in low or 'covers how many metres' in low:
        if 'km/h into m/s' in low or 'km/h equals' in low or 'covers how many metres' in low:
            return kmh[0] * 5 / 18
        return ms[0] * 18 / 5
    if 'find the speed of the other' in low:
        return kmh[0] - kmh[1]
    if 'relative speed' in low:
        return kmh[0] + kmh[1] if 'opposite' in low else kmh[0] - kmh[1]
    if 'stream' in low and ('still water' in low or 'boat' in low):
        if 'find the speed in still water' in low:
            return (kmh[0] + kmh[1]) / 2
        if 'find the speed of the stream' in low:
            return (kmh[0] - kmh[1]) / 2
        if 'downstream speed' in low:
            return kmh[0] + kmh[1]
        if 'upstream speed' in low:
            return kmh[0] - kmh[1]
        if 'downstream in' in low:                      # distance and time given, find still-water speed
            return km[0] / h[0] - kmh[0]
    if 'platform' in low or 'bridge' in low or 'tunnel' in low:
        if 'find its speed' in low:
            return (m[0] + m[1]) / sec[0]
        if 'find the length of the train' in low or 'length of the bridge' in low:
            if ms:
                return ms[0] * sec[0] - m[0]
            return kmh[0] * 5 / 18 * sec[0] - m[0]
        return (m[0] + m[1]) / ms[0]
    if 'pole' in low or 'signal post' in low:
        if 'find its speed' in low:
            return m[0] / sec[0]
        if ms:
            return ms[0] * sec[0]
        return kmh[0] * 5 / 18 * sec[0]
    if 'average speed' in low and ('first half' in low or 'half of a journey' in low or len(km) >= 2):
        if 'first half' in low or 'half of a journey' in low:
            a, b = kmh[0], kmh[1]
            return 2 * a * b / (a + b)
        return (km[0] + km[1]) / (km[0] / kmh[0] + km[1] / kmh[1])
    if 'meet' in low:
        return km[0] / (kmh[0] + kmh[1])
    if 'opposite directions' in low:
        return (kmh[0] + kmh[1]) * h[0]
    if 'same direction' in low:
        return abs(kmh[0] - kmh[1]) * h[0]
    if 'and at' in low or 'and then at' in low or 'and 300 km by car' in low:
        if 'total distance' in low:
            return kmh[0] * h[0] + kmh[1] * h[1]
        if 'total time' in low:
            return km[0] / kmh[0] + km[1] / kmh[1]
    if 'returns by cycle' in low:
        return h[0] + km[0] / kmh[0]
    if 'find the distance' in low or 'how far' in low or 'how much distance' in low:
        if ms and sec:
            return ms[0] * sec[0]
        if h and mins:
            return kmh[0] * (h[0] + mins[0] / 60)
        if mins:
            return kmh[0] * (mins[0] / 60)
        if h and len(h) > 1:
            return kmh[0] * h[0] + kmh[1] * h[1]
        return kmh[0] * hours_of(v)
    if 'in m/s' in low and kmh:
        return kmh[0] * 5 / 18
    if 'in km/h' in low and ms:
        return ms[0] * 18 / 5
    if 'find its speed' in low or 'find his speed' in low or 'find the speed' in low or 'what is its speed' in low:
        if 'km/h' in low and m and sec and not km:
            return m[0] / sec[0] * 18 / 5
        if m and sec:
            return m[0] / sec[0]
        return km[0] / hours_of(v)
    if 'how long' in low or 'find the time' in low or 'time taken' in low or 'take to cover' in low:
        return km[0] / kmh[0]
    return None


def value(opt):
    t = opt.replace(',', '')
    two = re.match(r'^\s*(\d+)\s*hours?\s*(\d+)\s*minutes?', t)
    if two:
        return float(two.group(1)) + float(two.group(2)) / 60
    m = re.match(r'^\s*(\d+(?:\.\d+)?)', t)
    return float(m.group(1)) if m else None


def main():
    d = json.load(open(P, encoding='utf8'))
    ok = bad = unv = 0
    for i, row in enumerate(d):
        stem = row['q']['en']
        key = row['options'][row['correct']]['en']
        try:
            got = solve(stem)
        except Exception:
            got = None
        want = value(key)
        if got is None or want is None:
            unv += 1
            print(f'  UNVERIFIED {i}: {stem[:78]} | key {key}')
        elif abs(got - want) <= 0.02 * max(1.0, abs(want)):
            ok += 1
        else:
            bad += 1
            print(f'  MISMATCH   {i}: script {got:.4f} vs key {key} | {stem[:74]}')
    print(f'recomputed {ok}, mismatch {bad}, unverified {unv} of {len(d)}')
    return 1 if bad or unv else 0


if __name__ == '__main__':
    sys.exit(main())

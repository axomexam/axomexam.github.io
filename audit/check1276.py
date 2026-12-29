#!/usr/bin/env python3
"""Batch 1276, RRB NTPC boats and streams: recompute every key from the row's own numbers.

Downstream is boat plus stream and upstream is boat minus stream, so the boat is half the sum of the two speeds and the
stream is half their difference. Every row here is one of those two facts, a division by the resulting speed, or an
equation between a downstream leg and an upstream leg.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/boats-streams/question-001.json'


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    return Fraction(str(text).replace(',', '').strip())


def hours_of(text):
    m = re.search(r'(\d+) hours? (\d+) minutes', text)
    if m:
        return num(m.group(1)) + num(m.group(2)) / 60
    m = re.search(r'(\d+) hours?', text)
    if m:
        return num(m.group(1))
    return None


def boat_and_stream(s):
    """The still-water speed and the stream speed as the row states them, or None."""
    b = rx(r'(?:speed (?:of a boat )?in still water is|can row|rows at) ([\d.]+) km/h', s)
    st = rx(r'(?:stream is) ([\d.]+) km/h', s)
    if b and st:
        return num(b.group(1)), num(st.group(1))
    return None


def _solve_equal_legs(d1, d2, t, s):
    """d1/(b+s) + d2/(b−s) = t, solved for the still-water speed b."""
    a = t
    c = -s * s * t - s * (d2 - d1)
    for k in range(1, 300):
        cand = Fraction(k)
        if a * cand * cand - (d1 + d2) * cand + c == 0:
            return cand
    raise ValueError('no clean root')


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    # ---- a ratio between the two landing times ------------------------------
    m = rx(r'covers a distance downstream in (\d+) hours and the same distance upstream in (\d+) hours\. The ratio of the '
           r'downstream to upstream speed', s)
    if m:
        t1, t2 = num(m.group(1)), num(m.group(2))
        return t2 / t1, 'ratio_speeds', dict(t1=t1, t2=t2)
    m = rx(r'covers a distance downstream in (\d+) hours and the same distance upstream in (\d+) hours\. The ratio of the '
           r'speed of the boat to the speed of the stream', s)
    if m:
        t1, t2 = num(m.group(1)), num(m.group(2))
        return (t1 + t2) / (t2 - t1), 'ratio_boat_stream', dict(t1=t1, t2=t2)

    # ---- both speeds stated: the boat, the stream or a two-leg trip --------
    m = rx(r'downstream speed is ([\d.]+) km/h and upstream speed is ([\d.]+) km/h', s)
    if m:
        d, u = num(m.group(1)), num(m.group(2))
        m2 = rx(r'The time to go (\d+) km downstream and return (\d+) km upstream', s)
        if m2:
            d1, d2 = num(m2.group(1)), num(m2.group(2))
            return d1 / d + d2 / u, 'trip_from_both', dict(d=d, u=u, d1=d1, d2=d2)
        if 'speed in still water' in s:
            return (d + u) / 2, 'still_from_both', dict(d=d, u=u)
        if 'speed of the stream' in s:
            return (d - u) / 2, 'stream_from_both', dict(d=d, u=u)

    # ---- the same distance covered in two stated times ---------------------
    m = rx(r'goes (\d+) km downstream in (\d+) hours and the same distance upstream in (\d+) hours\. (?:The speed of the '
           r'stream|Its speed in still water)', s)
    if m:
        dist, t1, t2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        d, u = dist / t1, dist / t2
        if 'speed of the stream' in s:
            return (d - u) / 2, 'stream_from_times', dict(dist=dist, t1=t1, t2=t2, d=d, u=u)
        return (d + u) / 2, 'still_from_times', dict(dist=dist, t1=t1, t2=t2, d=d, u=u)
    m = rx(r'goes (\d+) km downstream in (\d+) hours and (\d+) km upstream in (\d+) hours\. (?:The speed of the stream|Its '
           r'speed in still water)', s)
    if m:
        d1, t1, d2, t2 = [num(x) for x in m.groups()]
        d, u = d1 / t1, d2 / t2
        if 'speed of the stream' in s:
            return (d - u) / 2, 'stream_from_times', dict(dist1=d1, t1=t1, dist2=d2, t2=t2, d=d, u=u)
        return (d + u) / 2, 'still_from_times', dict(dist1=d1, t1=t1, dist2=d2, t2=t2, d=d, u=u)

    # ---- a leg with its own distance and time ------------------------------
    m = rx(r'covers (\d+) km (downstream|upstream) in (\d+) hours?(?: (\d+) minutes)?\. Its (?:downstream|upstream) speed', s)
    if m:
        dist, kind = num(m.group(1)), m.group(2)
        t = hours_of(m.group(0))
        return dist / t, 'speed_from_time', dict(dist=dist, kind=kind, t=t)
    m = rx(r'(?:goes|can travel|covers|travels) (\d+) km (downstream|upstream) in (\d+) hours\. If the stream is '
           r'([\d.]+) km/h, the (?:(?:speed of the boat in still water)|(?:time to travel (\d+) km (downstream|upstream)))', s)
    if m:
        dist, kind, t, st = num(m.group(1)), m.group(2), num(m.group(3)), num(m.group(4))
        v = dist / t
        b = (v - st) if kind == 'downstream' else (v + st)
        if m.group(5):
            d2, kind2 = num(m.group(5)), m.group(6)
            return d2 / ((b + st) if kind2 == 'downstream' else (b - st)), 'chain_time', \
                dict(dist=dist, kind=kind, t=t, s=st, b=b, d2=d2, kind2=kind2)
        return b, 'still_from_leg', dict(dist=dist, kind=kind, t=t, s=st, v=v)
    m = rx(r'goes (\d+) km (downstream|upstream) in (\d+) hours and the stream is ([\d.]+) km/h\. The speed of the boat in '
           r'still water', s)
    if m:
        dist, kind, t, st = num(m.group(1)), m.group(2), num(m.group(3)), num(m.group(4))
        v = dist / t
        return (v - st) if kind == 'downstream' else (v + st), 'still_from_leg', \
            dict(dist=dist, kind=kind, t=t, s=st, v=v)

    # ---- the same time on a downstream and an upstream leg -----------------
    m = rx(r'goes (\d+) km downstream and (\d+) km upstream in the same time\. If the stream is ([\d.]+) km/h, the speed in '
           r'still water', s)
    if m:
        d1, d2, st = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return st * (d1 + d2) / (d1 - d2), 'same_time', dict(d1=d1, d2=d2, s=st)
    m = rx(r'rows (\d+) km downstream and (\d+) km upstream in (\d+) hours in total\. If the stream is ([\d.]+) km/h, the '
           r'speed in still water', s)
    if m:
        d1, d2, t, st = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4))
        return _solve_equal_legs(d1, d2, t, st), 'round_trip_unknown', dict(d1=d1, d2=d2, t=t, s=st)

    # ---- boat and stream stated: a speed, a time or a two-leg trip ---------
    both = boat_and_stream(s)
    if both:
        b, st = both
        m2 = rx(r'Its (downstream|upstream) speed', s)
        if m2:
            return (b + st) if m2.group(1) == 'downstream' else (b - st), 'speed_from_both', \
                dict(b=b, s=st, kind=m2.group(1))
        m2 = rx(r'[Tt]he time to (?:go|row|travel) (\d+) km (downstream) and (?:return )?(\d+) km (upstream)', s)
        if m2:
            d1, d2 = num(m2.group(1)), num(m2.group(3))
            return d1 / (b + st) + d2 / (b - st), 'round_trip', dict(b=b, s=st, d1=d1, d2=d2)
        m2 = rx(r'The total time for a (\d+) km downstream trip and a (\d+) km upstream trip', s)
        if m2:
            d1, d2 = num(m2.group(1)), num(m2.group(2))
            return d1 / (b + st) + d2 / (b - st), 'round_trip', dict(b=b, s=st, d1=d1, d2=d2)
        m2 = rx(r'[Tt]he time to (?:go|row|travel) (\d+) km (downstream|upstream)', s)
        if m2:
            dist, kind = num(m2.group(1)), m2.group(2)
            return dist / ((b + st) if kind == 'downstream' else (b - st)), 'time_from_both', \
                dict(b=b, s=st, dist=dist, kind=kind)

    raise ValueError('unclassified stem')


def value_of(text):
    text = ' '.join(text.split()).replace(',', '')
    m = re.match(r'^([\d.]+) : ([\d.]+)$', text)
    if m:
        return num(m.group(1)) / num(m.group(2))
    m = re.match(r'^(\d+) (\d+)/(\d+) hours?$', text)
    if m:
        return num(m.group(1)) + Fraction(int(m.group(2)), int(m.group(3)))
    m = re.match(r'^([\d.]+)(?: (\d+)/(\d+))?(?: km/h)?(?: hours?)?$', text)
    if m:
        value = num(m.group(1))
        if m.group(2):
            value += Fraction(int(m.group(2)), int(m.group(3)))
        return value
    return None


def main():
    qs = json.load(open('/tmp/b1276.json' if os.path.exists('/tmp/b1276.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        want = value_of(key)
        if want is None:
            bad.append((i, 'key', key))
            continue
        if abs(got - want) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 1274, RRB NTPC time, speed and distance: recompute every key from the row's own numbers.

Each family is one line of algebra: distance over time, speed times time, the 5/18 and 18/5 conversions, the harmonic
average for two halves of a journey and the equal-time mean, three equal stretches, relative speed when two bodies move
apart, towards or behind each other, the meeting point, the late-and-early row, the average of mixed segments, and the
stoppage time a train loses in an hour.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/time-speed-distance/question-001.json'


def rx(pattern, text):
    """Literal spaces in the pattern become optional, so an empty optional group cannot demand two spaces."""
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text.replace(',', ''))


def hours_of(text, hint=None):
    """A duration written as hours, minutes or both, in hours."""
    m = re.search(r'(\d+) hours? (\d+) minutes', text)
    if m:
        return num(m.group(1)) + num(m.group(2)) / 60
    m = re.search(r'(\d+) hour (\d+) minutes', text)
    if m:
        return num(m.group(1)) + num(m.group(2)) / 60
    m = re.search(r'(\d+) minutes', text)
    if m:
        return num(m.group(1)) / 60
    m = re.search(r'(\d+) hours?', text)
    if m:
        return num(m.group(1))
    return None


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    # ---- speed from a distance and a time ----------------------------------
    m = rx(r'(?:travels|covers|cycles) (\d+) km in (\d+) minutes\. His speed', s)
    if m:
        dist, mi = num(m.group(1)), num(m.group(2))
        return dist / (mi / 60), 'speed', dict(dist=dist, unit='km', t=mi / 60, h=0, mi=mi)
    m = rx(r'(?:travels|covers|cycles|runs) (\d+) (km|m) in (\d+) hours?(?: (\d+) minutes)?(?: (\d+) minutes)?', s)
    if m:
        dist, unit, h, mi = num(m.group(1)), m.group(2), num(m.group(3)), m.group(4)
        t = h + (num(mi) / 60 if mi else 0)
        return dist / t, 'speed', dict(dist=dist, unit=unit, t=t, h=h, mi=mi)
    m = rx(r'runs (\d+) m in (\d+) seconds, his speed in km/h', s)
    if m:
        d, sec = num(m.group(1)), num(m.group(2))
        return d / sec * Fraction(18, 5), 'speed_ms', dict(d=d, sec=sec)

    # ---- distance from a speed and a time ----------------------------------
    m = rx(r'(?:runs|travels) at (\d+) km/h for (\d+) (hours?|minutes)(?: (\d+) minutes)?\. The distance', s)
    if m:
        v, amount, unit, mi = num(m.group(1)), num(m.group(2)), m.group(3), m.group(4)
        if unit.startswith('minute'):
            t = amount / 60
        else:
            t = amount + (num(mi) / 60 if mi else 0)
        return v * t, 'distance', dict(v=v, t=t, h=amount, mi=mi, unit=unit)

    # ---- time from a distance and a speed ----------------------------------
    m = rx(r'time taken to cover (\d+) km at (\d+) km/h', s)
    if m:
        d, v = num(m.group(1)), num(m.group(2))
        return d / v, 'time', dict(d=d, v=v)

    # ---- the km/h and m/s conversions --------------------------------------
    m = rx(r'(\d+) km/h expressed in metres per second', s)
    if m:
        v = num(m.group(1))
        return v * Fraction(5, 18), 'kmh_to_ms', dict(v=v)
    m = rx(r'(\d+) m/s expressed in kilometres per hour', s)
    if m:
        v = num(m.group(1))
        return v * Fraction(18, 5), 'ms_to_kmh', dict(v=v)

    # ---- the late and early rows -------------------------------------------
    m = rx(r'Walking at (\d+) km/h (?:a man|he) (?:reaches his office )?(\d+) minutes late, and (?:walking )?at (\d+) km/h '
           r'he is (\d+) minutes (late|early)\. The distance', s)
    if m:
        v1, late1, v2, off2, kind2 = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)), m.group(5)
        diff = (late1 + off2) / 60 if kind2 == 'early' else abs(late1 - off2) / 60
        return diff / (1 / v1 - 1 / v2), 'late_early', \
            dict(v1=v1, late1=late1, v2=v2, off2=off2, kind2=kind2, diff=diff)
    m = rx(r'Walking at (\d+) km/h a man is (\d+) minutes late, and at (\d+) km/h he is (\d+) minutes late\. The distance', s)
    if m:
        v1, l1, v2, l2 = [num(x) for x in m.groups()]
        diff = (l1 - l2) / 60
        return diff / (1 / v1 - 1 / v2), 'late_early', \
            dict(v1=v1, late1=l1, v2=v2, off2=l2, kind2='late', diff=diff)

    # ---- a round trip that takes a stated time -----------------------------
    m = rx(r'(?:goes|cycles) to a place at (\d+) km/h and returns at (\d+) km/h, taking (\d+) hours in all', s)
    if m:
        v1, v2, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return t / (1 / v1 + 1 / v2), 'round_trip_time', dict(v1=v1, v2=v2, t=t)

    # ---- a part of the journey by train ------------------------------------
    m = rx(r'covers (\d+) km partly by (?:train|bus) at (\d+) km/h and partly by (?:car|train) at (\d+) km/h, taking (\d+) '
           r'hours in all\. The distance covered by (train|bus)', s)
    if m:
        total, v1, v2, t, which = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)), m.group(5)
        x = (t * v2 - total) / (v2 / v1 - 1)
        return x, 'partly_by', dict(total=total, v1=v1, v2=v2, t=t, which=which)

    # ---- stoppage time per hour --------------------------------------------
    m = rx(r'train travels at (\d+) km/h excluding stoppages and at (\d+) km/h including stoppages\. The time it stops per '
           r'hour', s)
    if m:
        fast, slow = num(m.group(1)), num(m.group(2))
        return (fast - slow) * 60 / fast, 'stoppage', dict(fast=fast, slow=slow)

    # ---- the two halves of a journey given the total time ------------------
    m = rx(r'completes a journey in (\d+) hours, covering the first half at (\d+) km/h and the second half at (\d+) km/h\. '
           r'The total distance', s)
    if m:
        t, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return 2 * t / (1 / v1 + 1 / v2), 'half_distance_from_time', dict(t=t, v1=v1, v2=v2)
    m = rx(r'covers half of a (\d+) km journey at (\d+) km/h and the other half at (\d+) km/h\. The total time', s)
    if m:
        total, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return (total / 2) / v1 + (total / 2) / v2, 'half_journey_time', dict(total=total, v1=v1, v2=v2)

    # ---- three equal distances ---------------------------------------------
    m = rx(r'covers three equal distances at (\d+), (\d+) and (\d+) km/h', s)
    if m:
        v = [num(x) for x in m.groups()]
        return 3 / sum(1 / x for x in v), 'three_equal', dict(v=v)

    # ---- half the journey at one speed, half at another --------------------
    m = rx(r'covers half of a journey at (\d+) km/h and the other half at (\d+) km/h\. His average speed', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return 2 * v1 * v2 / (v1 + v2), 'half_avg', dict(v1=v1, v2=v2)
    m = rx(r'goes to a place at (\d+) km/h and returns at (\d+) km/h\. His average speed for the whole journey', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return 2 * v1 * v2 / (v1 + v2), 'half_avg', dict(v1=v1, v2=v2)

    # ---- equal times -------------------------------------------------------
    m = rx(r'travels for equal times at (\d+) km/h and (\d+) km/h\. His average speed', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return (v1 + v2) / 2, 'equal_times', dict(v1=v1, v2=v2)

    # ---- mixed segments ----------------------------------------------------
    m = rx(r'man travels (?:for )?(\d+) hours at (\d+) km/h and (\d+) hours at (\d+) km/h\. His average speed', s)
    if m:
        t1, v1, t2, v2 = [num(x) for x in m.groups()]
        return (t1 * v1 + t2 * v2) / (t1 + t2), 'segments_time', dict(t1=t1, v1=v1, t2=t2, v2=v2)
    m = rx(r'man travels (\d+) km at (\d+) km/h and then (\d+) km at (\d+) km/h\. His average speed', s)
    if m:
        d1, v1, d2, v2 = [num(x) for x in m.groups()]
        return (d1 + d2) / (d1 / v1 + d2 / v2), 'segments_distance', dict(d1=d1, v1=v1, d2=d2, v2=v2)
    m = rx(r'man covers (\d+) km at (\d+) km/h and the next (\d+) km at (\d+) km/h\. His average speed', s)
    if m:
        d1, v1, d2, v2 = [num(x) for x in m.groups()]
        return (d1 + d2) / (d1 / v1 + d2 / v2), 'segments_distance', dict(d1=d1, v1=v1, d2=d2, v2=v2)
    m = rx(r'car covers (?:the first )?(\d+) km at (\d+) km/h and (?:then |the next )(\d+) km at (\d+) km/h\. Its average '
           r'speed', s)
    if m:
        d1, v1, d2, v2 = [num(x) for x in m.groups()]
        return (d1 + d2) / (d1 / v1 + d2 / v2), 'segments_distance', dict(d1=d1, v1=v1, d2=d2, v2=v2)
    m = rx(r'man covers (\d+)/(\d+) of a journey of (\d+) km at (\d+) km/h and the rest at (\d+) km/h\. His average speed', s)
    if m:
        p, q, total, v1, v2 = [num(x) for x in m.groups()]
        d1 = total * p / q
        d2 = total - d1
        return total / (d1 / v1 + d2 / v2), 'fraction_journey', \
            dict(p=p, q=q, total=total, v1=v1, v2=v2, d1=d1, d2=d2)
    m = rx(r'covers (\d+)/(\d+) of a journey of (\d+) km at (\d+) km/h and the rest at (\d+) km/h\. Its average speed', s)
    if m:
        p, q, total, v1, v2 = [num(x) for x in m.groups()]
        d1 = total * p / q
        d2 = total - d1
        return total / (d1 / v1 + d2 / v2), 'fraction_journey', \
            dict(p=p, q=q, total=total, v1=v1, v2=v2, d1=d1, d2=d2)
    m = rx(r'covers the first third of a (\d+) km journey at (\d+) km/h and the remaining two-thirds at (\d+) km/h\. His '
           r'average speed', s)
    if m:
        total, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        d1 = total / 3
        d2 = total - d1
        return total / (d1 / v1 + d2 / v2), 'fraction_journey', \
            dict(p=1, q=3, total=total, v1=v1, v2=v2, d1=d1, d2=d2)
    m = rx(r'covers (\d+) km in the first hour and (\d+) km in the next hour\. His average speed', s)
    if m:
        d1, d2 = num(m.group(1)), num(m.group(2))
        return (d1 + d2) / 2, 'equal_time_blocks', dict(d1=d1, d2=d2)
    m = rx(r'walks at (\d+) km/h for (\d+) hours?(?: (\d+) minutes)? and runs at (\d+) km/h for (\d+) minutes\. The total '
           r'distance', s)
    if m:
        v1, h, mi, v2, mi2 = num(m.group(1)), num(m.group(2)), m.group(3), num(m.group(4)), num(m.group(5))
        t1 = h + (num(mi) / 60 if mi else 0)
        return v1 * t1 + v2 * num(mi2) / 60, 'two_legs_distance', \
            dict(v1=v1, t1=t1, v2=v2, t2=num(mi2) / 60, h=h, mi=mi, mi2=mi2)
    m = rx(r'travels (\d+) hours at (\d+) km/h and (\d+) hours at (\d+) km/h\. The total distance', s)
    if m:
        t1, v1, t2, v2 = [num(x) for x in m.groups()]
        return t1 * v1 + t2 * v2, 'two_legs_distance', dict(t1=t1, v1=v1, t2=t2, v2=v2)

    m = rx(r'travels at (\d+) km/h for (\d+) minutes\. The distance covered', s)
    if m:
        v, mi = num(m.group(1)), num(m.group(2))
        return v * mi / 60, 'distance', dict(v=v, t=mi / 60, h=0, mi=mi)
    m = rx(r'man walking at (\d+) km/h covers a distance in (\d+) hours\. The distance', s)
    if m:
        v, t = num(m.group(1)), num(m.group(2))
        return v * t, 'distance', dict(v=v, t=t, h=t, mi=None)
    m = rx(r'distance covered in (\d+) minutes at (\d+) km/h', s)
    if m:
        mi, v = num(m.group(1)), num(m.group(2))
        return v * mi / 60, 'distance', dict(v=v, t=mi / 60, h=0, mi=mi)

    # ---- the ratio rows ----------------------------------------------------
    m = rx(r'ratio of the speeds of A and B is (\d+) : (\d+), the ratio of the times', s)
    if m:
        a, b = num(m.group(1)), num(m.group(2))
        return b / a, 'speed_ratio', dict(a=a, b=b)
    m = rx(r'car covers a distance at (\d+) km/h and returns at (\d+) km/h\. The ratio of the times', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return (1 / v1) / (1 / v2), 'time_ratio', dict(v1=v1, v2=v2)
    m = rx(r'car covers a distance in (\d+) hours at (\d+) km/h\. To cover the same distance in (\d+) hours, its speed', s)
    if m:
        t1, v1, t2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return t1 * v1 / t2, 'same_distance_speed', dict(t1=t1, v1=v1, t2=t2)

    # ---- two bodies: apart, towards, behind --------------------------------
    m = rx(r'Two cars start from the same point in opposite directions at (\d+) km/h and (\d+) km/h\. The distance between '
           r'them after (\d+) hours', s)
    if m:
        v1, v2, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return (v1 + v2) * t, 'apart', dict(v1=v1, v2=v2, t=t)
    m = rx(r'Two persons start from the same place in the same direction at (\d+) km/h and (\d+) km/h\. The distance between '
           r'them after (\d+) hours', s)
    if m:
        v1, v2, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return abs(v1 - v2) * t, 'same_direction_gap', dict(v1=v1, v2=v2, t=t)
    m = rx(r'Two cars start from the same point in the same direction at (\d+) km/h and (\d+) km/h\. The distance between them '
           r'after (\d+) hours', s)
    if m:
        v1, v2, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return abs(v1 - v2) * t, 'same_direction_gap', dict(v1=v1, v2=v2, t=t)
    m = rx(r'Two (?:cars|persons) travel in the same direction at (\d+) km/h and (\d+) km/h\. Their relative speed', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return abs(v1 - v2), 'relative_speed', dict(v1=v1, v2=v2, same=True)
    m = rx(r'Two persons walk towards each other at (\d+) km/h and (\d+) km/h\. Their relative speed', s)
    if m:
        v1, v2 = num(m.group(1)), num(m.group(2))
        return v1 + v2, 'relative_speed', dict(v1=v1, v2=v2, same=False)
    m = rx(r'Two (\w+) (\d+) km apart start towards each other at (\d+) km/h and (\d+) km/h\. They meet after', s)
    if m:
        gap, v1, v2 = num(m.group(2)), num(m.group(3)), num(m.group(4))
        return gap / (v1 + v2), 'meet_after', dict(gap=gap, v1=v1, v2=v2)
    m = rx(r'Two men (\d+) km apart walk towards each other at (\d+) km/h and (\d+) km/h\. They meet after', s)
    if m:
        gap, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return gap / (v1 + v2), 'meet_after', dict(gap=gap, v1=v1, v2=v2)
    m = rx(r'car travelling at (\d+) km/h chases a car at (\d+) km/h that is (\d+) km ahead\. The faster car catches it in', s)
    if m:
        v1, v2, gap = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return gap / (v1 - v2), 'catch_up', dict(v1=v1, v2=v2, gap=gap)
    m = rx(r'thief runs at (\d+) km/h and a policeman chases at (\d+) km/h\. If the thief is (\d+) km ahead, the policeman '
           r'catches him in', s)
    if m:
        v1, v2, gap = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return gap / (v2 - v1) * 60, 'catch_up_minutes', dict(v1=v1, v2=v2, gap=gap)
    m = rx(r'Two cars start at the same time from points (\d+) km apart towards each other at (\d+) km/h and (\d+) km/h\. How '
           r'far from the first car', s)
    if m:
        gap, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return v1 * gap / (v1 + v2), 'meet_point', dict(gap=gap, v1=v1, v2=v2, which='first')
    m = rx(r'Two cars start towards each other from points (\d+) km apart at (\d+) km/h and (\d+) km/h\. How far from the '
           r'faster car', s)
    if m:
        gap, v1, v2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        faster = max(v1, v2)
        return faster * gap / (v1 + v2), 'meet_point', dict(gap=gap, v1=v1, v2=v2, which='faster')
    m = rx(r'Two stations are (\d+) km apart\. Two cars start towards each other and meet after (\d+) hours\. If one car runs '
           r'at (\d+) km/h, the speed of the other', s)
    if m:
        gap, t, v1 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return gap / t - v1, 'other_speed', dict(gap=gap, t=t, v1=v1)

    raise ValueError('unclassified stem')


def value_of(text):
    text = ' '.join(text.split()).replace(',', '')
    m = rx(r'^(\d+(?:\.\d+)?) : (\d+(?:\.\d+)?)$', text)
    if m:
        return num(m.group(1)) / num(m.group(2))
    m = rx(r'^([\d.]+)(?: (\d+/\d+))? (km/h|m/s|km|hours?|minutes?|m)$', text)
    if m:
        whole = num(m.group(1))
        if m.group(2):
            whole += num(m.group(2))
        return whole
    m = rx(r'^(\d+) (\d+)/(\d+) (km/h|km|hours?)$', text)
    if m:
        return num(m.group(1)) + Fraction(int(m.group(2)), int(m.group(3)))
    return None


def main():
    qs = json.load(open('/tmp/b1274.json' if os.path.exists('/tmp/b1274.json') else P, encoding='utf8'))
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

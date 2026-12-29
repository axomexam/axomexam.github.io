"""Batch 1278, RRB NTPC problems on trains: recompute every key from the row's own numbers.

A train clears a pole in its own length over its own speed, a platform or bridge in its own length plus theirs, and two
trains in the sum of their lengths over the relative speed — the sum when they run opposite ways and the difference when
they chase one another.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/problems-on-trains/question-001.json'
MS = Fraction(5, 18)


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text.replace(',', ''))


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)
    s = re.sub(r'train (\d+) m long', r'\1 m long train', s)
    s = re.sub(r'(\d+) m long running at (\d+) km/h', r'\1 m long train running at \2 km/h', s)
    s = re.sub(r'crosses a (platform|bridge) in (\d+) seconds at (\d+) km/h',
               r'running at \3 km/h crosses a \1 in \2 seconds', s)
    s = re.sub(r'crosses a (\d+) m (long )?(platform|bridge) in (\d+) seconds at (\d+) km/h',
               r'running at \5 km/h crosses a \1 m \3 in \4 seconds', s)
    s = re.sub(r'(?:Its|The) speed (?:of the train )?is', 'Its speed is', s)

    # ---- two trains with both lengths and both speeds ---------------------
    m = rx(r'Two trains (\d+) m and (\d+) m long run in opposite directions at (\d+) km/h and (\d+) km/h\. They cross each '
           r'other in', s)
    if m:
        l1, l2, v1, v2 = [num(x) for x in m.groups()]
        return (l1 + l2) / ((v1 + v2) * MS), 'opposite', dict(l1=l1, l2=l2, v1=v1, v2=v2)
    m = rx(r'Two trains of length (\d+) m each run in opposite directions at (\d+) km/h and (\d+) km/h\. They cross each other '
           r'in', s)
    if m:
        l1, v1, v2 = [num(x) for x in m.groups()]
        return 2 * l1 / ((v1 + v2) * MS), 'opposite', dict(l1=l1, l2=l1, v1=v1, v2=v2)
    m = rx(r'Two trains of equal length (\d+) m run in opposite directions at (\d+) km/h and (\d+) km/h\. They cross each '
           r'other in', s)
    if m:
        l1, v1, v2 = [num(x) for x in m.groups()]
        return 2 * l1 / ((v1 + v2) * MS), 'opposite', dict(l1=l1, l2=l1, v1=v1, v2=v2)
    m = rx(r'Two trains (\d+) m and (\d+) m long run in the same direction at (\d+) km/h and (\d+) km/h\. The faster train '
           r'crosses the slower in', s)
    if m:
        l1, l2, v1, v2 = [num(x) for x in m.groups()]
        return (l1 + l2) / ((v1 - v2) * MS), 'same_direction', dict(l1=l1, l2=l2, v1=v1, v2=v2)
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses another (\d+) m long train running at (\d+) km/h in the same '
           r'direction\. The time taken is', s)
    if m:
        l1, v1, l2, v2 = [num(x) for x in m.groups()]
        return (l1 + l2) / ((v1 - v2) * MS), 'same_direction', dict(l1=l1, l2=l2, v1=v1, v2=v2)
    m = rx(r'Two trains (\d+) m and (\d+) m long cross each other in (\d+) seconds when running in opposite directions and in '
           r'(\d+) seconds when running in the same direction\. The speed of the faster train is', s)
    if m:
        l1, l2, t_opp, t_same = [num(x) for x in m.groups()]
        total = l1 + l2
        sum_v = total / t_opp
        diff_v = total / t_same
        return (sum_v + diff_v) / 2 / MS, 'faster_of_two', \
            dict(l1=l1, l2=l2, t_opp=t_opp, t_same=t_same, sum_v=sum_v, diff_v=diff_v)
    m = rx(r'Two trains of equal length run in opposite directions at (\d+) km/h and (\d+) km/h, crossing each other in (\d+) '
           r'seconds\. The length of each train is', s)
    if m:
        v1, v2, t = [num(x) for x in m.groups()]
        return (v1 + v2) * MS * t / 2, 'equal_length', dict(v1=v1, v2=v2, t=t)

    # ---- a passenger in one train watching the other -----------------------
    m = rx(r'Two trains run in opposite directions at (\d+) km/h and (\d+) km/h\. A passenger in the faster train sees the '
           r'slower train pass in (\d+) seconds\. The length of the slower train is', s)
    if m:
        v1, v2, t = [num(x) for x in m.groups()]
        return (v1 + v2) * MS * t, 'passenger_opposite', dict(v1=v1, v2=v2, t=t)

    # ---- a walking man and a train ----------------------------------------
    m = rx(r'(\d+) m long train passes a man walking at (\d+) km/h in the same direction in (\d+) seconds\. Its speed is', s)
    if m:
        length, walk, t = [num(x) for x in m.groups()]
        return length / t / MS + walk, 'overtake_walker', dict(length=length, walk=walk, t=t)
    m = rx(r'(\d+) m long train passes a man walking at (\d+) km/h in the opposite direction in (\d+) seconds\. Its speed is', s)
    if m:
        length, walk, t = [num(x) for x in m.groups()]
        return length / t / MS - walk, 'meets_walker', dict(length=length, walk=walk, t=t)

    # ---- pole and platform in two times -----------------------------------
    m = rx(r'train passes a man standing on a platform in (\d+) seconds and a (\d+) m long platform in (\d+) seconds\. Its '
           r'length is', s)
    if m:
        t1, plat, t2 = [num(x) for x in m.groups()]
        return plat * t1 / (t2 - t1), 'length_from_two_times', dict(t1=t1, plat=plat, t2=t2, kind='platform')
    m = rx(r'train passes a pole in (\d+) seconds and a (\d+) m (?:bridge|long bridge) in (\d+) seconds\. Its speed is', s)
    if m:
        t1, span, t2 = [num(x) for x in m.groups()]
        length = span * t1 / (t2 - t1)
        return length / t1 / MS, 'speed_from_two_times', dict(t1=t1, span=span, t2=t2, length=length)
    m = rx(r'train crosses a platform (\d+) m long in (\d+) seconds and a pole in (\d+) seconds\. The length of the train '
           r'is', s)
    if m:
        plat, t2, t1 = [num(x) for x in m.groups()]
        return plat * t1 / (t2 - t1), 'length_from_two_times', dict(t1=t1, plat=plat, t2=t2, kind='platform')
    m = rx(r'train crosses a telegraph post in (\d+) seconds and a bridge (\d+) m long in (\d+) seconds\. Its speed is', s)
    if m:
        t1, span, t2 = [num(x) for x in m.groups()]
        length = span * t1 / (t2 - t1)
        return length / t1 / MS, 'speed_from_two_times', dict(t1=t1, span=span, t2=t2, length=length)
    m = rx(r'train crosses a (\d+) m long platform in (\d+) seconds and a pole in (\d+) seconds\. Its speed is', s)
    if m:
        plat, t2, t1 = [num(x) for x in m.groups()]
        length = plat * t1 / (t2 - t1)
        return length / t1 / MS, 'speed_from_two_times', dict(t1=t1, span=plat, t2=t2, length=length, kind='platform')
    m = rx(r'train crosses a (\d+) m platform in (\d+) seconds and a pole in (\d+) seconds\. Its length is', s)
    if m:
        plat, t2, t1 = [num(x) for x in m.groups()]
        return plat * t1 / (t2 - t1), 'length_from_two_times', dict(t1=t1, plat=plat, t2=t2, kind='platform')

    # ---- a pole: length, speed and time in threes --------------------------
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses a pole in', s)
    if m:
        length, speed = num(m.group(1)), num(m.group(2))
        return length / (speed * MS), 'time_over_pole', dict(length=length, speed=speed)
    m = rx(r'(\d+) m long train crosses a pole in (\d+) seconds\. Its speed is', s)
    if m:
        length, t = num(m.group(1)), num(m.group(2))
        return length / t / MS, 'speed_over_pole', dict(length=length, t=t)
    m = rx(r'train running at (\d+) km/h crosses a pole in (\d+) seconds\. Its length is', s)
    if m:
        speed, t = num(m.group(1)), num(m.group(2))
        return speed * MS * t, 'length_from_speed', dict(speed=speed, t=t)
    m = rx(r'train crosses a pole in (\d+) seconds at (\d+) km/h\. Its length is', s)
    if m:
        t, speed = num(m.group(1)), num(m.group(2))
        return speed * MS * t, 'length_from_speed', dict(speed=speed, t=t)

    # ---- a man or a post standing still, with the length or the speed ------
    m = rx(r'(\d+) m long train crosses a man(?: standing on a platform)? in (\d+) seconds\. Its speed is', s)
    if m:
        length, t = num(m.group(1)), num(m.group(2))
        return length / t / MS, 'speed_over_pole', dict(length=length, t=t)
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses a man(?: standing on a platform)? in', s)
    if m:
        length, speed = num(m.group(1)), num(m.group(2))
        return length / (speed * MS), 'time_over_pole', dict(length=length, speed=speed)
    if m:
        length, speed = num(m.group(1)), num(m.group(2))
        return length / (speed * MS), 'time_over_pole', dict(length=length, speed=speed)
    m = rx(r'(\d+) m long train crosses a man in (\d+) seconds\. Its speed is', s)
    if m:
        length, t = num(m.group(1)), num(m.group(2))
        return length / t / MS, 'speed_over_pole', dict(length=length, t=t)
    m = rx(r'(\d+) m long train crosses a man in (\d+) seconds(?:\.|, )', s)
    if m and 'speed' in s:
        length, t = num(m.group(1)), num(m.group(2))
        return length / t / MS, 'speed_over_pole', dict(length=length, t=t)
    m = rx(r'(\d+) m long train crosses a pole in (\d+) seconds\. Its speed is', s)
    if m:
        length, t = num(m.group(1)), num(m.group(2))
        return length / t / MS, 'speed_over_pole', dict(length=length, t=t)

    # ---- a platform or bridge, time asked --------------------------------
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses a (\d+) m long (?:platform|bridge) in:', s)
    if m:
        length, speed, span = [num(x) for x in m.groups()]
        return (length + span) / (speed * MS), 'time_over_span', dict(length=length, speed=speed, span=span)

    # ---- a platform or bridge ---------------------------------------------
    m = rx(r'(\d+) m long train (?:running at (\d+) km/h )?crosses a (\d+) m long (?:platform|bridge|long platform|long '
           r'bridge) in (\d+) seconds\. Its speed is', s)
    if m:
        length, plat, t = num(m.group(1)), num(m.group(3)), num(m.group(4))
        return (length + plat) / t / MS, 'speed_over_span', dict(length=length, span=plat, t=t)
    m = rx(r'(\d+) m long train crosses a (\d+) m long (?:platform|bridge) in (\d+) seconds\. Its speed is', s)
    if m:
        length, plat, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return (length + plat) / t / MS, 'speed_over_span', dict(length=length, span=plat, t=t)
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses a (?:platform|bridge) in (\d+) seconds\. The length of the '
           r'(?:platform|bridge) is', s)
    if m:
        length, speed, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - length, 'span_from_speed', dict(length=length, speed=speed, t=t)
    m = rx(r'train running at (\d+) km/h crosses a (\d+) m long (?:platform|bridge) in (\d+) seconds\. Its length is', s)
    if m:
        speed, plat, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - plat, 'length_from_span', dict(speed=speed, span=plat, t=t)
    m = rx(r'train crosses a (\d+) m long platform in (\d+) seconds at (\d+) km/h\. The length of the train is', s)
    if m:
        plat, t, speed = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - plat, 'length_from_span', dict(speed=speed, span=plat, t=t)
    m = rx(r'train running at (\d+) km/h crosses a (\d+) m platform in (\d+) seconds\. The length of the train is', s)
    if m:
        speed, plat, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - plat, 'length_from_span', dict(speed=speed, span=plat, t=t)
    m = rx(r'train (\d+) m long crosses a (\d+) m platform in (\d+) seconds at (\d+) km/h\. The length of the train is', s)
    if m:
        plat, t, speed = num(m.group(2)), num(m.group(3)), num(m.group(4))
        return speed * MS * t - plat, 'length_from_span', dict(speed=speed, span=plat, t=t)
    m = rx(r'train crosses a (\d+) m platform in (\d+) seconds at (\d+) km/h\. The length of the train is', s)
    if m:
        plat, t, speed = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - plat, 'length_from_span', dict(speed=speed, span=plat, t=t)
    m = rx(r'train (\d+) m long crosses a bridge in (\d+) seconds at (\d+) km/h\. The length of the bridge is', s)
    if m:
        length, t, speed = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - length, 'span_from_speed', dict(length=length, speed=speed, t=t)
    m = rx(r'train (\d+) m long running at (\d+) km/h crosses a bridge in (\d+) seconds\. The length of the bridge is', s)
    if m:
        length, speed, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - length, 'span_from_speed', dict(length=length, speed=speed, t=t)
    m = rx(r'(\d+) m long train running at (\d+) km/h crosses a (?:platform|bridge) in (\d+) seconds\. The length of the '
           r'platform is', s)
    if m:
        length, speed, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return speed * MS * t - length, 'span_from_speed', dict(length=length, speed=speed, t=t)

    raise ValueError('unclassified stem')


def value_of(text):
    text = ' '.join(text.split()).replace(',', '')
    m = re.match(r'^(\d+(?:\.\d+)?)(?:\s+(\d+)/(\d+))?\s*(seconds?|km/h|m)$', text)
    if m:
        value = num(m.group(1))
        if m.group(2):
            value += Fraction(int(m.group(2)), int(m.group(3)))
        return (m.group(4), value)
    return None


def main():
    qs = json.load(open('/tmp/b1278.json' if os.path.exists('/tmp/b1278.json') else P, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        want = value_of(key)
        if want is None:
            bad.append((i, 'key', key))
            continue
        if abs(got - want[1]) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

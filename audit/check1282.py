"""Batch 1282, RRB NTPC height and distance: recompute every key from the row's own numbers.

Each row is one right-triangle move — tan θ = height / distance, sin θ = height / string, the broken tree, the two readings
after walking towards the tower, the shadow that lengthens as the sun drops, the two poles apart, the window above the ground —
so every key is recomputed numerically with tan 30° = 1/√3, tan 45° = 1 and tan 60° = √3, and the option text is read back as
a number before the two are compared.
"""
import json
import math
import os
import re

P = 'data/exams/rrb-ntpc/mathematics/height-distance/question-001.json'
S3 = math.sqrt(3)
TAN = {30: 1 / S3, 45: 1.0, 60: S3, 75: 2 + S3}


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text).replace('−', '-'))


def num(text):
    text = str(text)
    return float(text.replace('√3', '')) * (S3 if '√3' in text else 1)


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem).replace('−', '-')

    if 'shadow equal to its height' in s:
        return 'shadow_equal', dict(object='tower', h=None, shadow=None)
    if 'shadow √3 times its height' in s:
        return 'shadow_sqrt3', {}
    if 'shadow (1/√3) times its height' in s:
        return 'shadow_inv_sqrt3', {}
    if 'A vertical stick 1 m long casts a shadow 1 m long' in s:
        return 'shadow_equal', dict(object='stick', h=1.0, shadow=1.0)

    t = m(r'A (?:vertical )?(?:stick|pole|tower) (\d+) m (?:long|high) casts a shadow (?:of )?(\d+√3) m', s)
    if t:
        return 'shadow_angle', dict(h=num(t.group(1)), shadow=num(t.group(2)))
    t = m(r'The angle of elevation of the sun is (\d+)°\. The length of the shadow of a pole (\d+) m high', s)
    if t:
        return 'shadow_length', dict(angle=num(t.group(1)), h=num(t.group(2)))

    t = m(r'Two poles of heights (\d+) m and (\d+) m stand on level ground\. If the distance between their feet is (\d+) '
          r'm, the distance between their tops', s)
    if t:
        return 'poles', dict(h1=num(t.group(1)), h2=num(t.group(2)), d=num(t.group(3)))
    t = m(r'A tower of height (\d+) m subtends an angle of elevation of (\d+)° from a point on the ground\. The distance', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'The top of a pole (\d+) m high makes an angle of elevation of (\d+)° at a point on the ground\. The distance', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'From the top of a (\d+) m (?:tower|building|cliff|lighthouse|hill) the angle of depression of .*? is (\d+)°\. '
          r'The distance', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'The angle of elevation of the top of a tower from a point is (\d+)°, and the tower is (\d+) m from that point\. '
          r'The height', s)
    if t:
        return 'height_from_distance', dict(angle=num(t.group(1)), d=num(t.group(2)))
    t = m(r'The top of a (?:tower|pole|tree) makes an angle of elevation of (\d+)° at a point (\d+√3|\d+) m from its foot\. '
          r'The height', s)
    if t:
        return 'height_from_distance', dict(angle=num(t.group(1)), d=num(t.group(2)))
    t = m(r'The angle of elevation of the top of a tower is (\d+)° from a point (\d+√3|\d+) m from its base\. The height', s)
    if t:
        return 'height_from_distance', dict(angle=num(t.group(1)), d=num(t.group(2)))
    t = m(r'The angle of elevation of the top of a tower from a point on the ground is (\d+)°\. If the tower is (\d+) m '
          r'high, the distance', s)
    if t:
        return 'distance_from_height', dict(angle=num(t.group(1)), h=num(t.group(2)))
    t = m(r'The angle of elevation of the top of a pole (\d+) m high is (\d+)°\. The distance of the point of observation', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))

    t = m(r'A ladder (\d+) m long makes an angle of (\d+)° with the ground\. The height of the wall', s)
    if t:
        return 'ladder_height', dict(L=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A ladder of length (\d+) m makes an angle of (\d+)° with the ground\. The height reached', s)
    if t:
        return 'ladder_height', dict(L=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A ladder (\d+) m long rests against a wall with its foot (\d+) m from the wall\. The height', s)
    if t:
        return 'ladder_pyth', dict(L=num(t.group(1)), d=num(t.group(2)))
    t = m(r'A ladder (\d+) m long is placed against a wall so that its foot is (\d+) m from the wall\. The angle', s)
    if t:
        return 'ladder_angle', dict(L=num(t.group(1)), d=num(t.group(2)))
    t = m(r'A ladder of length (\d+) m rests on a wall and makes an angle of (\d+)° with the ground\. The distance of the '
          r'foot', s)
    if t:
        return 'ladder_foot', dict(L=num(t.group(1)), angle=num(t.group(2)))

    t = m(r'A man ([\d.]+) m tall stands (\d+) m from a tower\..*?is (\d+)°\. The height of the tower', s)
    if t:
        return 'man_height', dict(man=num(t.group(1)), d=num(t.group(2)), angle=num(t.group(3)))
    t = m(r'A ([\d.]+) m tall observer finds the angle of elevation of the top of a pole (\d+) m away to be (\d+)°\. The '
          r'height of the pole', s)
    if t:
        return 'man_height', dict(man=num(t.group(1)), d=num(t.group(2)), angle=num(t.group(3)))

    t = m(r'A tree breaks (?:in a storm )?and its top touches the ground (\d+) m from the foot(?:, making| at) an angle of '
          r'(\d+)°(?: with the ground)?\. The height of the broken part', s)
    if t:
        return 'broken_part', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A tree (\d+) m high is broken by wind so that its top touches the ground making an angle of (\d+)° with the '
          r'ground\. The distance of the top from the foot', s)
    if t:
        return 'broken_distance', dict(H=num(t.group(1)), angle=num(t.group(2)))

    t = m(r'from a point is (\d+)°\. (?:On walking|After walking|After moving) (\d+) m towards (?:the tower|it) the angle '
          r'becomes (\d+)°\. The height', s)
    if t:
        return 'walk_towards', dict(a=num(t.group(1)), d=num(t.group(2)), b=num(t.group(3)))

    t = m(r'from two points (\d+) m apart on the same side are (\d+)° and (\d+)°\. The height', s)
    if t:
        return 'two_points', dict(D=num(t.group(1)), a=num(t.group(2)), b=num(t.group(3)))

    t = m(r'The shadow of a tower (?:standing on level ground )?is (\d+) m longer when the sun\'s altitude is (\d+)° than '
          r'when it is (\d+)°\. The height', s)
    if t:
        return 'shadow_longer', dict(D=num(t.group(1)), a=num(t.group(2)), b=num(t.group(3)))

    t = m(r'The angle of elevation of the top of a hill from the foot of a tower is (\d+)° and from the top of the tower is '
          r'(\d+)°\. If the tower is (\d+) m high, the height of the hill', s)
    if t:
        return 'hill_tower', dict(a=num(t.group(1)), b=num(t.group(2)), H=num(t.group(3)))

    t = m(r'Two poles of heights (\d+) m and (\d+) m stand (?:on level ground\. If the distance between their feet is )?'
          r'(\d+) m(?: apart)?\. The distance between their tops', s)
    if t:
        return 'poles', dict(h1=num(t.group(1)), h2=num(t.group(2)), d=num(t.group(3)))

    t = m(r'A kite (?:is flying at a height of|is at a height of) (\d+) m with the string making an angle of (\d+)° with the '
          r'ground\. The length of the string', s)
    if t:
        return 'kite_string', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A boy flying a kite has let out (\d+) m of string at an angle of elevation of (\d+)°\. The height of the kite', s)
    if t:
        return 'kite_height', dict(L=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A kite string (\d+) m long makes an angle of (\d+)° with the ground\. The height of the kite', s)
    if t:
        return 'kite_height', dict(L=num(t.group(1)), angle=num(t.group(2)))

    t = m(r'From the top of a tower (\d+) m high the angles of depression of the top and bottom of a building are (\d+)° and '
          r'(\d+)°\. The height of the building', s)
    if t:
        return 'tower_building', dict(H=num(t.group(1)), a=num(t.group(2)), b=num(t.group(3)))

    t = m(r'From a window (\d+) m above the ground, the angle of elevation of the top of a tower is (\d+)° and the angle of '
          r'depression of its foot is (\d+)°\. The height of the tower', s)
    if t:
        return 'window_tower', dict(h=num(t.group(1)), a=num(t.group(2)), b=num(t.group(3)))

    t = m(r'A flagstaff stands on a tower\. From a point on the ground the angles of elevation of the top and bottom of the '
          r'flagstaff are (\d+)° and (\d+)°\. The height of the flagstaff', s)
    if t:
        return 'flagstaff', dict(a=num(t.group(1)), b=num(t.group(2)))

    t = m(r'A person standing on the bank of a river observes the angle of elevation of the top of a tree on the opposite '
          r'bank to be (\d+)°\. If the tree is (\d+) m high, the width of the river', s)
    if t:
        return 'river_width', dict(angle=num(t.group(1)), h=num(t.group(2)))

    t = m(r'Two buildings are (\d+) m apart\. The angle of elevation of the top of the first from the foot of the second is '
          r'(\d+)°\. The height of the first building', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'The angle of elevation of a jet plane from a point on the ground is (\d+)°\. If the plane is at a height of '
          r'(\d+) m, its horizontal distance', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(2)), angle=num(t.group(1)))

    t = m(r'.*?(\d+√3|\d+) m (?:away|from the foot of the (?:tower|building|tree|pole|hill)|from its foot|from its base|from '
          r'the base|from the tree|from the pole|from that point) .*?is (\d+)°\. The height of the (?:tower|building|tree|'
          r'temple|pole)', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'.*?The angle of elevation of the top of a (?:tower|building|monument|pole) (?:from a point )?(\d+√3|\d+) m '
          r'away is (\d+)°\. The height', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'.*?a point (\d+√3|\d+) m from its foot (?:the angle of elevation of the top )?is (\d+)°\. The height', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'From a point on the ground (\d+) m from the foot of a tree, the angle of elevation of the top is (\d+)°\. The '
          r'height', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'A man observes the top of a tree at an angle of elevation of (\d+)°\. If he is (\d+) m from the tree, the '
          r'height', s)
    if t:
        return 'height_from_distance', dict(d=num(t.group(2)), angle=num(t.group(1)))

    t = m(r'.*?(?:height|high|tall) (?:of |is |)(\d+) m (?:high|tall)?.*?is (\d+)°\. The distance of the (?:point|car|boat|'
          r'ship|top) from', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'.*?is (\d+) m (?:high|tall).*?is (\d+)°\. The distance of the (?:point|car|boat|ship) from', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    t = m(r'.*?(\d+) m (?:high|away|from the foot).*?(\d+)°\. The distance of the (?:point|car|boat|ship|tree) from', s)
    if t:
        return 'distance_from_height', dict(h=num(t.group(1)), angle=num(t.group(2)))
    raise ValueError('unclassified stem')


def option_value(text):
    t = text.strip().replace('−', '-').replace('√', 'S')
    t = re.sub(r'(\d)\s*\(', r'\1*(', t)
    t = re.sub(r'(\d)\s*S(\d)', r'\1*S\2', t)
    t = t.replace(')(', ')*(').replace('/*', '/')
    t = re.sub(r'\s*(m|°)$', '', t).strip()
    try:
        return float(eval(t, {f'S{i}': math.sqrt(i) for i in range(2, 10)}, {'__builtins__': {}}))
    except Exception:
        return None


def evaluate(tag, x):
    if tag == 'shadow_equal':
        return 45.0
    if tag == 'shadow_sqrt3':
        return 30.0
    if tag == 'shadow_inv_sqrt3':
        return 60.0
    if tag == 'shadow_angle':
        return math.degrees(math.atan(x['h'] / x['shadow']))
    if tag == 'shadow_length':
        return x['h'] / TAN[x['angle']]
    if tag == 'height_from_distance':
        return x['d'] * TAN[x['angle']]
    if tag == 'distance_from_height':
        return x['h'] / TAN[x['angle']]
    if tag == 'man_height':
        return x['d'] * TAN[x['angle']] + x['man']
    if tag == 'ladder_height':
        return x['L'] * math.sin(math.radians(x['angle']))
    if tag == 'ladder_pyth':
        return math.sqrt(x['L'] ** 2 - x['d'] ** 2)
    if tag == 'ladder_angle':
        return math.degrees(math.acos(x['d'] / x['L']))
    if tag == 'ladder_foot':
        return x['L'] * math.cos(math.radians(x['angle']))
    if tag == 'broken_part':
        return x['d'] / math.cos(math.radians(x['angle']))
    if tag == 'broken_distance':
        length = x['H'] / (1 + math.sin(math.radians(x['angle'])))
        return length * math.cos(math.radians(x['angle']))
    if tag == 'walk_towards':
        return x['d'] / (1 / TAN[x['a']] - 1 / TAN[x['b']])
    if tag == 'two_points':
        return x['D'] / (1 / TAN[x['a']] - 1 / TAN[x['b']])
    if tag == 'shadow_longer':
        return x['D'] / (1 / TAN[x['a']] - 1 / TAN[x['b']])
    if tag == 'hill_tower':
        return x['H'] * TAN[x['a']] / (TAN[x['a']] - TAN[x['b']])
    if tag == 'poles':
        return math.hypot(x['d'], abs(x['h2'] - x['h1']))
    if tag == 'kite_string':
        return x['h'] / math.sin(math.radians(x['angle']))
    if tag == 'kite_height':
        return x['L'] * math.sin(math.radians(x['angle']))
    if tag == 'tower_building':
        return x['H'] - (x['H'] / TAN[x['b']]) * TAN[x['a']]
    if tag == 'window_tower':
        return x['h'] + (x['h'] / TAN[x['b']]) * TAN[x['a']]
    if tag == 'flagstaff':
        return ('sym', 'd(√3 − 1)' if x['a'] == 60 else 'd(√3 + 1)')
    if tag == 'river_width':
        return x['h'] / TAN[x['angle']]
    raise ValueError(f'no evaluation for {tag}')


def main():
    path = '/tmp/b1282.json' if os.path.exists('/tmp/b1282.json') else P
    qs = json.load(open(path, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem, key = q['q']['en'], q['options'][q['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}', stem[:70]))
            continue
        if tag == 'height_from_distance' and x.get('d') is None and x.get('angle') is None:
            bad.append((i, 'needs numbers', stem[:80]))
            continue

        if tag == 'distance_from_height' and x.get('h') is None:
            bad.append((i, 'needs height', stem[:80]))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        got = evaluate(tag, x)
        if isinstance(got, tuple):
            if got[1] != re.sub(r'\s*m$', '', key.strip()):
                bad.append((i, got[1], key, tag))
            continue
        want = option_value(key)
        if want is None:
            bad.append((i, round(got, 3), f'cannot read option {key!r}', tag))
        elif abs(got - want) > max(0.05, 0.005 * abs(want)):
            bad.append((i, round(got, 3), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

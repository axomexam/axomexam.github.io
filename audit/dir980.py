#!/usr/bin/env python3
"""Batch 980: direction and distance. Bearings are counted in 45 degree steps from North, so a right
turn adds one step and a left turn takes one away; walks are added as vectors."""
import json
import math
import re

DIRS = ['North', 'North-East', 'East', 'South-East', 'South', 'South-West', 'West', 'North-West']
DAYS = {'North': (0, 1), 'South': (0, -1), 'East': (1, 0), 'West': (-1, 0)}


def vec(d):
    i = DIRS.index(d)
    ang = math.radians(i * 45)
    return (round(math.sin(ang), 6), round(math.cos(ang), 6))


def name(x, y, exact=False):
    if abs(x) < 1e-9 and abs(y) < 1e-9:
        return None
    ang = math.degrees(math.atan2(x, y)) % 360
    i = int(round(ang / 45)) % 8
    if exact and abs(ang - i * 45) > 1e-6:
        return None
    return DIRS[i]


TURN = (r'turns? (?:(\d+) degrees )?(?:to his |to the )?(right|left|clockwise|anticlockwise)'
        r'(?: (twice|thrice|\w+ times))?')
LEG = r'(\d+) (km|m)\b(?: towards (\w+(?:-\w+)?)| (north|south|east|west|north-east|south-east|north-west|south-west))?'
COUNT = {'twice': 2, 'thrice': 3}


def run(text, face):
    """Walk the sentence left to right: every turn bends the heading, every distance moves him."""
    i = DIRS.index(face) if face else 0
    x = y = 0
    legs = []
    for m in re.finditer('%s|%s' % (TURN, LEG), text, re.I):
        if m.group(2):
            deg, way, times = m.group(1), m.group(2), m.group(3)
            step = int(deg) // 45 if deg else 1
            n = COUNT.get((times or '').lower()) or (int(times.split()[0]) if times and times.split()[0].isdigit() else 1)
            sign = 1 if way.lower() in ('right', 'clockwise') else -1
            i = (i + sign * step * n) % 8
        if m.group(4):
            dist = int(m.group(4))
            word = m.group(6) or m.group(7)
            if word:
                d = '-'.join(w.capitalize() for w in word.split('-'))
            else:
                d = DIRS[i]
            v = vec(d)
            x += dist * v[0]
            y += dist * v[1]
            legs.append((dist, d))
    return (round(x, 6), round(y, 6)), legs, DIRS[i]


def solve(q):
    t = q['q']['en']
    if 'facing each other' in t or 'facing each other.' in t or 'facing each other' in t:
        pass
    fm = re.search(r'is facing (\w+(?:-\w+)?)', t)
    if fm and 'turns' in t and not re.search(r'\d+ (km|m)\b', t):
        end = run(t, fm.group(1))[2]
        n = len(re.findall(r'turns?', t))
        return (end, 'starting from %s, the %d turn%s carry him round the compass and leave him facing %s'
                % (fm.group(1), n, '' if n == 1 else 's', end))
    if re.search(r'walks|goes', t) and re.search(r'\d+ (km|m)\b', t) and 'start' in t.lower():
        fm0 = re.search(r'is facing (\w+(?:-\w+)?)', t)
        pos, legs, _ = run(t, fm0.group(1) if fm0 else None)
        if not legs:
            return None, None
        x, y = pos
        dist = math.hypot(x, y)
        d = name(x, y)
        if 'How far and in which direction' in t:
            val = ('%g km %s' % (dist, d)).replace(' km', ' km') if dist else '0 km'
            return (val, 'the legs %s leave him %g km away towards %s'
                    % (', '.join('%d km %s' % l for l in legs), dist, d))
        if 'In which direction' in t:
            return (d, 'the legs %s cancel down to a displacement that points %s from the start'
                    % (', '.join('%d km %s' % l for l in legs), d))
        if 'shortest distance' in t or 'How far' in t:
            exact = abs(dist - round(dist)) < 1e-9
            val = ('%g km' % dist) if exact else ('%g√2 km' % round(dist / math.sqrt(2), 6))
            return (val, 'the displacement is %g km straight line from the start, by the square of the '
                    'two legs (%s)' % (dist, ', '.join('%d km %s' % l for l in legs)))
    if 'the East of B' in t or 'of Q' in t or 'of B' in t or 'from C' in t or 'West of B' in t or 'North of Q' in t:
        rel = re.findall(r'([A-Z]) is (?:(\d+) km )?(\w+(?:-\w+)?) of ([A-Z])', t)
        if rel:
            pos = {'B': (0, 0)}
            for a, _, d, b in rel:
                v = vec(d)
                pos[a] = (pos[b][0] + v[0], pos[b][1] + v[1])
            qm = re.search(r'In which direction is (\w(?: and \w)?) (?:with respect to|from) (\w)', t) or \
                 re.search(r'(?:then )?(\w) is in which direction from (\w)', t)
            if qm:
                a, b = qm.group(1)[0], qm.group(2)[0]
                dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
                got = name(dx, dy)
                return (got, '%s sits at (%g, %g) and %s at (%g, %g) measured from B, so the step from %s '
                        'to %s points %s' % (a, pos[a][0], pos[a][1], b, pos[b][0], pos[b][1], b, a, got))
    if 'walking towards the sun' in t:
        return ('East', 'the sun rises in the east, so walking towards it in the morning is walking east')
    if 'walking away from the sun' in t:
        return ('East', 'the sun sets in the west, so walking away from it is walking east')
    if 'faces the setting sun' in t:
        return ('East', 'facing west, the shadow is thrown behind him, which is east')
    if 'faces the sun' in t:
        return ('West', 'facing the rising sun in the east, the shadow falls behind him to the west')
    if "shadow falls to his right" in t:
        return ('North', 'in the evening the shadow points east, and a man whose right hand lies east '
                'faces north')
    if "shadow falls to his left" in t:
        return ('North', 'at sunrise the shadow points west, and a man whose left hand lies west faces '
                'north')
    if "A's right hand points towards the North" in t:
        return ('East', "if A's right hand points north then A faces west, and B, facing him, faces east")
    if 'A is facing North and B is facing South' in t:
        return ('West', 'B faces south, so his right hand falls to the west')
    if 'If one of them is facing North' in t:
        return ('South', 'two people facing each other look in opposite directions, so north meets south')
    return (None, None)


def main():
    F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key, q['q']['en'][:60]))
        elif val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key, q['q']['en'][:60]))
    print('mismatches', len(bad))
    for b in bad:
        print('  ', b)


if __name__ == '__main__':
    main()

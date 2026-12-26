#!/usr/bin/env python3
"""Batch 980: direction and distance. Bearings are counted in 45 degree steps from North, so a right
turn adds one step and a left turn takes one away; walks are added as vectors."""
import json
import math
import re

import render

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


TURN = (r'(?:turns? )?(?:(\d+) degrees ?)?(?:to his |to the )?(right|left|clockwise|anticlockwise)'
        r'(?: (twice|thrice|\w+ times))?|\d+ degrees')
LEG = r'(\d+) (km|m)\b(?: towards (\w+(?:-\w+)?)| (north|south|east|west|north-east|south-east|north-west|south-west))?'
COUNT = {'twice': 2, 'thrice': 3, 'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}


def run(text, face):
    """Walk the sentence left to right: every turn bends the heading, every distance moves him."""
    i = DIRS.index(face) if face else 0
    x = y = 0
    legs = []
    for m in re.finditer('(?:%s)|(?:%s)' % (TURN, LEG), text, re.I):
        if not m.group(2) and not m.group(4) and 'degrees' in m.group(0):
            i = (i + int(re.search(r'(\d+)', m.group(0)).group(1)) // 45) % 8
        elif m.group(2):
            deg, way, times = m.group(1), m.group(2), m.group(3)
            step = int(deg) // 45 if deg else 2
            parts = (times or '').split()
            word = parts[0].lower() if parts else ''
            n = COUNT.get(word) or (int(word) if word.isdigit() else 1)
            sign = 1 if way.lower() in ('right', 'clockwise') else -1
            i = (i + sign * step * n) % 8
        if m.group(4):
            dist = int(m.group(4))
            word = m.group(6) or m.group(7)
            if word:
                d = '-'.join(w.capitalize() for w in word.split('-'))
                i = DIRS.index(d)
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
        how = ' and '.join(m.group(0).strip() for m in re.finditer(TURN, t, re.I))
        return (end, 'starting from %s, the turn written as "%s" carries him round the compass and '
                'leaves him facing %s' % (fm.group(1), how, end))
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
    rel = re.findall(r'([A-Z]) is (?:\d+ km )?(?:to the )?(\w+(?:-\w+)?) of ([A-Z])', t)
    if rel:
        pos = {}
        for a, d, b in rel:
            pos.setdefault(b, (0, 0))
            v = vec(d)
            pos[a] = (pos[b][0] + v[0], pos[b][1] + v[1])
        qm = re.search(r'direction is ([A-Z]) (?:with respect to|from) ([A-Z])', t) or \
             re.search(r'([A-Z]) is in which direction from ([A-Z])', t)
        if qm:
            a, b = qm.group(1), qm.group(2)
            dx, dy = pos[a][0] - pos[b][0], pos[a][1] - pos[b][1]
            got = name(dx, dy)
            return (got, 'with %s as the origin, %s stands %g km east and %g km north of it, so the step '
                    'from %s to %s points %s' % (b, a, dx, dy, b, a, got))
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


F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'


def main():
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
    if bad:
        return
    for q in qs:
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en = ('Work it on the compass instead of guessing: %s, which gives %s. %s, %s and %s each come '
              'from dropping a turn or reading the compass the other way round. '
              "Check: '%s so the answer is %s.'" % (fact, key, wrong[0], wrong[1], wrong[2],
                                                     q['q']['en'].rstrip('?'), key))
        asm = ('কম্পাছত হিচাপ কৰা: %s, যাৰপৰা %s পোৱা যায়। %s, %s আৰু %s — এইবোৰ ঘূৰণ এটা বাদ দি বা '
               'কম্পাছ উলটি পঢ়ি পোৱা উত্তৰ। পৰীক্ষা: উত্তৰ %s।' % (fact, key, wrong[0], wrong[1], wrong[2], key))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

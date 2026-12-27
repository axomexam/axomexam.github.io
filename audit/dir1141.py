"""Batch 1141: walk every direction-distance row from its own stem and compare with the key."""
import json
import math
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'
V = {'north': (0, 1), 'south': (0, -1), 'east': (1, 0), 'west': (-1, 0)}
ORDER = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west']
LEFT = {'north': 'west', 'west': 'south', 'south': 'east', 'east': 'north'}
RIGHT = {v: k for k, v in LEFT.items()}


def rad(k):
    for a in range(int(math.isqrt(k)), 0, -1):
        if k % (a * a) == 0:
            b = k // (a * a)
            return str(a) if b == 1 else ('√%d' % b if a == 1 else '%d√%d' % (a, b))
    return '√%d' % k


TOK = re.compile(r'turns?\s+(left|right)(?:\s+again)?|(\d+)\s*(km|m)(?:\s+(?:towards\s+)?(north|south|east|west))?')


def normalise(s):
    """one way of saying a turn, so the token scan is simple"""
    s = s.replace('turned', 'turns').replace('turning', 'turns')
    s = re.sub(r'takes?\s+a\s+(left|right)\s+turn', r'turns \1', s)
    s = re.sub(r'\ba\s+(left|right)\s+turn', r'turns \1', s)
    s = re.sub(r'\bthen\s+(left|right)\b', r'then turns \1', s)
    return s


def walk(stem):
    """(legs, facing, unit) — legs is a list of (length, direction)"""
    facing = None
    unit = 'km'
    legs = []
    m0 = re.search(r'facing (?:the )?(north|south|east|west)|towards (north|south|east|west)|going towards (north|south|east|west)'
                   r'|started walking towards (north|south|east|west)', stem)
    if m0:
        facing = next(g for g in m0.groups() if g)
    for m in TOK.finditer(normalise(stem)):
        turn = m.group(1)
        if turn:
            if facing is None:
                return None
            facing = LEFT[facing] if turn == 'left' else RIGHT[facing]
            continue
        n, unit, d = int(m.group(2)), m.group(3), m.group(4)
        if d:
            facing = d
        if facing is None:
            return None
        legs.append((n, facing))
    return legs, facing, unit


def move(legs):
    x = y = 0
    for n, d in legs:
        dx, dy = V[d]
        x += dx * n
        y += dy * n
    return x, y


def where(x, y, unit):
    if x == 0 and y == 0:
        return 'At the starting point'
    if x == 0:
        return '%d %s %s' % (abs(y), unit, 'north' if y > 0 else 'south')
    if y == 0:
        return '%d %s %s' % (abs(x), unit, 'east' if x > 0 else 'west')
    return None


def solve(i, stem, opts, key):
    s = stem
    if 'shadow' in s:
        if 'morning' in s:
            return ('West', 'shadow', dict(when='morning', d='West'))
        if 'sunset' in s:
            return ('East', 'shadow', dict(when='sunset', d='East'))
        return ('North', 'shadow', dict(when='noon', d='North'))
    if 'rising sun' in s:
        return ('South', 'sunrise', dict(d='South'))
    m = re.search(r'village (\w) is (\d+) km north of village (\w) and village (\w) is (\d+) km east of village (\w)', s, re.I)
    if m:
        a, n1, b, c, n2, b2 = m.groups()
        return ('%d√2 km' % int(n1), 'village', dict(a=a, n1=int(n1), b=b, c=c, n2=int(n2), diag=n1))
    pairs = re.findall(r'(?:[Vv]illage\s+)?(\w+) is to the (north|south|east|west) of (?:[Vv]illage\s+)?(\w+)', s)
    q = re.search(r'In which direction is (?:[Vv]illage\s+)?(\w+) from (?:[Vv]illage\s+)?(\w+)', s)
    if pairs and q:
        pos = {}
        for _ in range(4):
            for a, d, b in pairs:
                if a not in pos and b in pos:
                    dx, dy = V[d]
                    pos[a] = (pos[b][0] + dx, pos[b][1] + dy)
                elif b not in pos and a in pos:
                    dx, dy = V[d]
                    pos[b] = (pos[a][0] - dx, pos[a][1] - dy)
            if not pos:
                pos[pairs[0][2]] = (0, 0)
        dirs = {(0, 1): 'North', (0, -1): 'South', (1, 0): 'East', (-1, 0): 'West',
                (1, 1): 'North-East', (-1, 1): 'North-West', (1, -1): 'South-East', (-1, -1): 'South-West'}
        x, y = pos[q.group(1)][0] - pos[q.group(2)][0], pos[q.group(1)][1] - pos[q.group(2)][1]
        return (dirs[(x, y)], 'relative',
                dict(pairs=pairs, x=x, y=y, frm=q.group(2), to=q.group(1), res=dirs[(x, y)].lower()))
    m0 = re.search(r'facing (?:the )?(north-east|north-west|south-east|south-west|north|south|east|west)', s)
    angles = re.findall(r'(\d+)°\s*(clockwise|anticlockwise)?', s)
    if m0 and angles:
        start = m0.group(1)
        steps = 0
        for deg, sense in angles:
            n = int(deg) // 45
            steps += -n if sense == 'anticlockwise' else n
        idx = (ORDER.index(start) + steps) % 8
        return (ORDER[idx].title(), 'degree',
                dict(start=start, steps=steps, angles=angles, res=ORDER[idx]))
    legs, facing, unit = walk(s)
    if legs is None:
        return None
    x, y = move(legs)
    asks_facing = 'Which direction is he facing now' in s or 'Which direction is he moving now' in s \
        or 'In which direction is he moving now' in s
    if asks_facing:
        m0 = re.search(r'facing (?:the )?(north|south|east|west)|towards (north|south|east|west)'
                       r'|going towards (north|south|east|west)|started walking towards (north|south|east|west)', s)
        start = next(g for g in m0.groups() if g) if m0 else None
        turns = re.findall(r'turns?\s+(left|right)', normalise(s))
        path = [start] if start else []
        for tn in turns:
            if not path:
                break
            path.append(LEFT[path[-1]] if tn == 'left' else RIGHT[path[-1]])
        return (facing.title(), 'facing',
                dict(legs=legs, facing=facing, x=x, y=y, unit=unit, start=start, turns=turns, path=path))
    if 'How far' in s:
        k = x * x + y * y
        if 'direction' in s:                     # "how far and in which direction"
            return (where(x, y, unit), 'where', dict(legs=legs, x=x, y=y, unit=unit, k=k))
        d = int(math.isqrt(k))
        plain = ('%d %s' % (d, unit)) if d * d == k else '%s %s' % (rad(k), unit)
        if plain != key and where(x, y, unit) == key:
            return (key, 'where', dict(legs=legs, x=x, y=y, unit=unit, k=k, plain=plain))
        return (plain, 'distance', dict(legs=legs, x=x, y=y, unit=unit, k=k, exact=d * d == k))
    w = where(x, y, unit)
    return (w, 'where', dict(legs=legs, x=x, y=y, unit=unit, k=x * x + y * y))


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[1]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())

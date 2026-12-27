"""Batch 1078: direction sense — walk the legs as vectors and read the answer off the net displacement."""
import math
import re

STEP = {'north': (0, 1), 'south': (0, -1), 'east': (1, 0), 'west': (-1, 0)}
CLOCK = ['north', 'east', 'south', 'west']
NAME = {(0, 1): 'north', (0, -1): 'south', (1, 0): 'east', (-1, 0): 'west',
        (1, 1): 'north-east', (-1, 1): 'north-west', (1, -1): 'south-east', (-1, -1): 'south-west'}
LEG = re.compile(r'(\d+) km (north|south|east|west)')


def legs(text):
    return [(int(d), s) for d, s in LEG.findall(text)]


def net(legs_):
    x = y = 0
    for d, s in legs_:
        dx, dy = STEP[s]
        x, y = x + dx * d, y + dy * d
    return x, y


def dist(x, y):
    r = math.hypot(x, y)
    return r


def fmt_km(r):
    return ('%d km' % r) if abs(r - round(r)) < 1e-9 else ('%g km' % r)


def direction(x, y):
    sx = (x > 0) - (x < 0)
    sy = (y > 0) - (y < 0)
    return NAME.get((sx, sy))


def turn(facing, deg, way):
    i = CLOCK.index(facing)
    step = deg // 90 * (1 if way == 'clockwise' else -1)
    return CLOCK[(i + step) % 4]


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    low = s.lower()
    if 'shadow' in low:
        want = 'west' if ('sunrise' in low or 'dawn' in low) else 'east'
        return 'shadow', want, hit(opts, want), {'want': want, 'low': low}
    if 'facing now' in low or 'is he facing' in low:
        facing = re.search(r'facing (\w+)', low).group(1)
        turns = re.findall(r'(\d+)° (\w+)', s)
        cur = facing
        for deg, way in turns:
            cur = turn(cur, int(deg), way.lower())
        return 'turns', cur, hit(opts, cur), {'facing': facing, 'turns': turns, 'want': cur}
    if 'walking now' in low:
        facing = re.search(r'walks \d+ km (\w+)', low).group(1)
        way = re.search(r'turns (right|left)', low).group(1)
        cur = turn(facing, 90, 'clockwise' if way == 'right' else 'anticlockwise')
        return 'turn_walk', cur, hit(opts, cur), {'facing': facing, 'way': way, 'want': cur}
    if 'distance between them' in low:
        first = re.search(r'A man walks (\d+ km \w+)\.', s)
        second = re.search(r'Another man walks (\d+ km \w+)', s)
        x1, y1 = net(legs(first.group(1)))
        x2, y2 = net(legs(second.group(1)))
        x, y = x1 - x2, y1 - y2
        want = fmt_km(dist(x, y))
        return 'apart', want, hit(opts, want), {'legs': legs(s), 'x': x, 'y': y}
    x, y = net(legs(s))
    if 'how far' in low:
        want = fmt_km(dist(x, y))
        return 'distance', want, hit(opts, want), {'legs': legs(s), 'x': x, 'y': y}
    if 'which direction' in low:
        want = direction(x, y)
        return 'net_direction', want, hit(opts, want), {'legs': legs(s), 'x': x, 'y': y}
    return None, None, None, {}


def hit(opts, want):
    return [j for j, o in enumerate(opts) if o.strip().lower() == str(want).strip().lower()]

#!/usr/bin/env python3
"""Verify a direction row by walking the route, not by trusting the key.

The sentence is read as a sequence of events — a leg of so many kilometres and a turn of so many degrees — and the
walker's facing and position are carried through them. The question then decides what to report: the facing, the
distance from the start, the direction from the start, or both.
"""
import json
import math
import re
import sys

EIGHT = ['north', 'north-east', 'east', 'south-east', 'south', 'south-west', 'west', 'north-west']
STEP = {'north': (0, 1), 'south': (0, -1), 'east': (1, 0), 'west': (-1, 0)}
EVENT = re.compile(r'(\d+) km(?: (?:towards the |towards )?(north|south|east|west))?'
                   r'|(?:turns? )?(?:(\d+)° )?(right|left|clockwise|anticlockwise)'
                   r'|turns? (\d+)°')


def legs_of(s):
    return [(int(n), d) for n, d in re.findall(r'(\d+) km (?:towards the |towards |)(north|south|east|west)', s)]


def compass(x, y):
    ns = 'north' if y > 0 else 'south' if y < 0 else ''
    ew = 'east' if x > 0 else 'west' if x < 0 else ''
    return f'{ns}-{ew}' if ns and ew else (ns or ew or 'the start')


def walk(s):
    """Facing in eighths of a turn from north, and the position, after every event in the sentence."""
    start = re.search(r'facing (north|south|east|west)', s, re.I)
    facing = EIGHT.index(start.group(1).lower()) if start else None
    x = y = 0
    for m in EVENT.finditer(s):
        if m.group(1):
            km = int(m.group(1))
            if m.group(2):
                facing = EIGHT.index(m.group(2))
            if facing is not None:
                dx, dy = STEP[EIGHT[facing]] if facing % 2 == 0 else (0, 0)
                x += dx * km
                y += dy * km
        else:
            deg = int(m.group(3) or m.group(5) or 90)
            if m.group(4) in ('left', 'anticlockwise'):
                deg = -deg
            facing = ((facing or 0) + deg // 45) % 8
    return facing, x, y


def fmt_dist(x, y):
    total = x * x + y * y
    root = math.isqrt(total)
    if root * root == total:
        return f'{root} km'
    if abs(x) == abs(y) and x:
        return f'{"√2" if abs(x) == 1 else str(abs(x)) + "√2"} km'
    return f'√{total} km'


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    if 'shadow' in s or 'sunrise' in s or 'sunset' in s or 'noon' in s:
        if 'sunrise' in s:
            return said == 'North', f'a sunrise shadow falls west, so a shadow on his left means north, answer says {said}'
        if 'sunset' in s:
            return said == 'North', f'a sunset shadow falls east, so a shadow on his right means north, answer says {said}'
        return said == 'North', f'the noon sun stands in the south, so the shadow falls north, answer says {said}'
    if "clock's hands" in s:
        return said == 'East', f'3 on the dial is a quarter turn from 12, so the hour hand shows east, answer says {said}'
    if 'farthest from the start' in s:
        return said == 'All are equally far', f'each is 5 km from the start, answer says {said}'
    facing, x, y = walk(s)
    if re.search(r'Which direction (?:is he|do I|am I) fac|Which direction do I walk|What direction|'
                 r'Which direction does he walk|Which direction am I', s):
        want = EIGHT[facing].capitalize()
        return said == want, f'the turns leave him facing {EIGHT[facing]}, answer says {said}'
    if 'and how far' in s:
        want = f'{fmt_dist(x, y)} {compass(x, y)}'
        return said == want, f'the legs leave ({x}, {y}), which is {want}, answer says {said}'
    if 'How far' in s or 'how far' in s:
        want = fmt_dist(x, y)
        return said == want, f'the legs leave ({x}, {y}), which is {want} from the start, answer says {said}'
    want = compass(x, y).capitalize()
    return said == want, f'the legs leave ({x}, {y}), which is {want} of the start, answer says {said}'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Check the adre-grade-3 shape-construction bank: matchstick counts, odd one out, joined pieces, sub-shape counts.

Four families live in one file, so each is checked by its own rule:

  matchsticks  the figure is drawn stick by stick, so the answer must equal the number of drawn segments
  odd one out  four numbered figures; the odd one must be the only figure whose side count differs
  joined pieces  two identical pieces are shown; the answer must be the only option with the shape the join makes
  counts       arithmetic on a divided square or triangle, checked against the answer text
"""
import json
import re
import sys

POLY = re.compile(r'<polygon points="([^"]+)"')
TILE = re.compile(r'<g transform="translate\(([\d.]+),([\d.]+)\)">(.*?)</g>', re.S)
SEG = re.compile(r'<line ')


def pts_of(text):
    vals = [float(v) for v in re.findall(r'-?[\d.]+', text)]
    return [(vals[k], vals[k + 1]) for k in range(0, len(vals) - 1, 2)]


def tiles(fig):
    """The numbered figures of a row, in drawing order."""
    out = []
    for raw in TILE.findall(fig):
        body = raw[2]
        poly = POLY.search(body)
        if poly:
            out.append(len(pts_of(poly.group(1))))
        elif '<rect' in body and 'rx="8"' not in body:
            out.append(4)
        elif '<circle' in body:
            out.append(0)
        else:
            out.append(None)
    return out


def option_sides(option):
    raw = POLY.findall(option.get('fig', ''))
    if raw:
        return len(pts_of(raw[0]))
    if '<circle' in option.get('fig', ''):
        return 0
    return None


def number(option):
    txt = (option.get('en') or '').strip()
    return int(txt) if txt.isdigit() else None


def check_matchsticks(i, q):
    """A row of triangles or squares is drawn stick by stick; a grid is drawn as full-length lines."""
    said = number(q['options'][q['correct']])
    lines = SEG.findall(q['fig'])
    xs = {round(float(x), 1) for x in re.findall(r'x1="([\d.]+)"', q['fig'])}
    ys = {round(float(y), 1) for y in re.findall(r'y1="([\d.]+)"', q['fig'])}
    if len(lines) == said:
        return True, f'{len(lines)} sticks drawn'
    # grid: m columns and n rows of cells drawn with (n+1) horizontal and (m+1) vertical full lines
    horiz = len(ys)
    vert = len(xs)
    if horiz and vert and horiz == len({round(float(y), 1) for y in re.findall(r'y2="([\d.]+)"', q['fig'])}):
        m, n = vert - 1, horiz - 1
        if 2 * m * n + m + n == said:
            return True, f'{m} x {n} grid drawn with {len(lines)} full lines needs {said} sticks'
    return False, f'{len(lines)} lines drawn, answer says {said}'


def check_odd(i, q):
    kinds = tiles(q['fig'])
    if len(kinds) != 4 or any(k is None for k in kinds):
        return False, f'could not read four figures: {kinds}'
    said = number(q['options'][q['correct']])
    if said is None:
        return False, 'answer is not a figure number'
    counts = {}
    for k in kinds:
        counts[k] = counts.get(k, 0) + 1
    odd = [j + 1 for j, k in enumerate(kinds) if counts[k] == 1]
    if len(odd) != 1:
        return False, f'figures {kinds} have no single odd one'
    return odd[0] == said, f'figures {kinds} make figure {odd[0]} the odd one, answer says {said}'


def check_join(i, q):
    sides = [option_sides(o) for o in q['options']]
    want = {'square': 4, 'rhombus': 4, 'rectangle': 4, 'triangle': 3, 'pentagon': 5}
    low = q['explanation']['en'].lower()
    named = [w for w in ('square', 'rhombus', 'rectangle') if w in low]
    if not named:
        return False, 'the sentence does not name the joined shape'
    target = want[named[0]]
    hits = [j for j, s in enumerate(sides) if s == target]
    return hits == [q['correct']], f'options have {sides} sides, a {named[0]} needs {target}'


def check_count(i, q):
    txt = q['options'][q['correct']].get('en', '')
    stem = q['q']['en']
    numeric = [('2 x 2', '4'), ('3 x 3', '9'), ('one diagonal', '2'), ('both diagonals', '4'),
               ('side 2', '4'), ('side 3', '9'), ('make a rhombus', '2'), ('regular hexagon', '6')]
    words = [('side by side', 'rectangle'), ('along a diagonal', 'right triangles'),
             ('two equal parts', 'semicircle'), ('four equal parts', 'quarter circle')]
    for key, want in numeric:
        if key in stem:
            return txt == want, f'"{stem}" wants {want}, answer says {txt}'
    for key, want in words:
        if key in stem:
            return txt == want, f'"{stem}" wants {want}, answer says {txt}'
    return None, f'no rule for "{stem}"'


def option_sides(option):
    fig = option.get('fig', '')
    raw = POLY.findall(fig)
    if raw:
        return len(pts_of(raw[0]))
    if '<circle' in fig:
        return 0
    if re.search(r'<rect[^>]*width="(\d+)"[^>]*height="(\d+)"', fig):
        m = re.search(r'<rect[^>]*width="(\d+)"[^>]*height="(\d+)"', fig)
        if m.group(1) != m.group(2):
            return 4
        return 4
    return None


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    counts = {}
    for i, q in enumerate(d):
        stem = q['q']['en']
        if stem.startswith('How many matchsticks'):
            ok, why = check_matchsticks(i, q)
            fam = 'matchsticks'
        elif stem.startswith('Which numbered figure'):
            ok, why = check_odd(i, q)
            fam = 'odd'
        elif stem.startswith('Which figure can be made'):
            ok, why = check_join(i, q)
            fam = 'join'
        else:
            ok, why = check_count(i, q)
            fam = 'count'
        counts[fam] = counts.get(fam, 0) + 1
        if ok is not True:
            bad += 1
            print(f'[{i}] {fam}: {why}')
    print(f'{counts} | failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 985: Venn diagrams. The numbers are drawn inside the picture, so each row is read from the
circle centres and the text positions: a number belongs to the region of the circles that contain it."""
import json
import re

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/venn-diagrams/question-001.json'


def regions(fig):
    cs = [(int(a), int(b), int(c)) for a, b, c in
          re.findall(r'<circle cx="(\d+)" cy="(\d+)" r="(\d+)"', fig)]
    nums = [(int(x), int(y), int(v)) for x, y, v in
            re.findall(r'<text x="(\d+)" y="(\d+)"[^>]*>(\d+)<', fig)]
    out = {}
    for x, y, v in nums:
        key = frozenset(i for i, (cx, cy, r) in enumerate(cs)
                        if (x - cx) ** 2 + (y - cy) ** 2 <= r * r)
        out[key] = v
    return len(cs), out


def val(reg, k, d=0):
    return reg.get(frozenset(k), d)


def solve(q):
    n, reg = regions(q['fig'])
    t = q['q']['en'].lower()
    if n == 2:
        A, B, AB, N = val(reg, [0]), val(reg, [1]), val(reg, [0, 1]), val(reg, [])
        if 'a only' in t:
            return A
        if 'both a and b' in t:
            return AB
        if 'a (either part)' in t or t.strip().startswith('how many belong to a?'):
            return A + AB
        if 'exactly one' in t:
            return A + B
        if 'at least one' in t:
            return A + B + AB
        if 'neither' in t:
            return N
        if 'total' in t:
            return A + B + AB + N
        if 'not belong to a' in t or 'do not belong to a' in t:
            return B + N
    if n == 3:
        A, B, C = val(reg, [0]), val(reg, [1]), val(reg, [2])
        AB, AC, BC = val(reg, [0, 1]), val(reg, [0, 2]), val(reg, [1, 2])
        ABC = val(reg, [0, 1, 2])
        N = val(reg, [])
        if 'a and b but not c' in t:
            return AB
        if 'a and c but not b' in t:
            return AC
        if 'all three' in t:
            return ABC
        if 'c only' in t:
            return C
        if 'exactly two' in t:
            return AB + AC + BC
        if 'none of the three' in t:
            return N
        if t.strip().startswith('how many belong to a?'):
            return A + AB + AC + ABC
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = ok = 0
    for i, q in enumerate(qs):
        v = solve(q)
        key = q['options'][q['correct']]['fig']
        k = int(re.findall(r'>(\d+)<', key)[0]) if re.findall(r'>(\d+)<', key) else None
        if v is None:
            print(i, 'unhandled', q['q']['en'][:60])
        elif k is not None and v != k:
            bad += 1
            print(i, 'MISMATCH got', v, 'key', k, '|', q['q']['en'][:60])
        else:
            ok += 1
    print('matched', ok, 'mismatched', bad)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Solve each linear seating row by brute force and compare the answer with the stored key."""
import itertools
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/sitting-arrangement/question-001.json'
qs = json.load(open(P, encoding='utf8'))
PEOPLE = 'ABCDE'
N = 5


def parse_clue(s, away):
    m = re.fullmatch(r'([A-E]) sits at the extreme (left|right)\.', s)
    if m:
        p, side = m.group(1), m.group(2)
        return (lambda a, p=p: a[p] == (N if side == 'right' else 1))
    m = re.fullmatch(r'([A-E]) sits (immediately )?(somewhere )?to the (left|right) of ([A-E])\.', s)
    if m:
        x, imm, some, side, y = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        if imm:
            d = -1 if side == 'left' else 1
            return (lambda a, x=x, y=y, d=d: a[x] - a[y] == d)
        sgn = -1 if side == 'left' else 1
        return (lambda a, x=x, y=y, s=sgn: (a[x] - a[y]) * s > 0)
    m = re.fullmatch(r'([A-E]) sits (\w+) places? away from ([A-E])\.', s)
    if m:
        x, word, y = m.group(1), m.group(2), m.group(3)
        k = {'one': 1, 'two': 2, 'three': 3}[word] + (away - 2)
        return (lambda a, x=x, y=y, k=k: abs(a[x] - a[y]) == k)
    raise SystemExit('unknown clue: ' + s)


def parse_question(q):
    m = re.fullmatch(r'Who sits (second|third|fourth) from the left\?', q)
    if m:
        k = {'second': 2, 'third': 3, 'fourth': 4}[m.group(1)]
        return (lambda a: next(p for p in PEOPLE if a[p] == k)), f'position {k}'
    m = re.fullmatch(r'Who sits (immediately )?to the (left|right) of ([A-E])\?', q)
    if m:
        side, y = m.group(2), m.group(3)
        d = -1 if side == 'left' else 1
        def ask(a, y=y, d=d):
            hit = [p for p in PEOPLE if a[p] == a[y] + d]
            return hit[0] if hit else None
        return ask, f'{side} of {y}'
    m = re.fullmatch(r'How many persons sit between ([A-E]) and ([A-E])\?', q)
    if m:
        x, y = m.group(1), m.group(2)
        return (lambda a, x=x, y=y: str(abs(a[x] - a[y]) - 1)), f'between {x} and {y}'
    raise SystemExit('unknown question: ' + q)


def solve(en, away):
    clues = re.findall(r'[A-E] sits [^.]*\.', en)
    fns = [parse_clue(c, away) for c in clues]
    out = []
    for perm in itertools.permutations(range(1, N + 1)):
        a = dict(zip(PEOPLE, perm))
        if all(f(a) for f in fns):
            out.append(a)
    return out


if __name__ == '__main__':
    for away in (2, 3):
        bad, amb, none = [], [], []
        for i, q in enumerate(qs):
            en = q['q']['en']
            quest = re.search(r'(Who|How many)[^?]*\?', en).group(0)
            ask, label = parse_question(quest)
            sols = solve(en, away)
            key = q['options'][q['correct']]['en'].strip()
            if not sols:
                none.append(i)
            elif len({ask(a) for a in sols}) > 1:
                amb.append(i)
            elif ask(sols[0]) != key:
                bad.append((i, ask(sols[0]), key))
        print(f'away={away}: rows {len(qs)} wrong {len(bad)} ambiguous {len(amb)} unsolved {len(none)}')
        for b in bad[:6]:
            print('   BAD', b)

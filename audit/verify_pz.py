#!/usr/bin/env python3
"""Solve each floor puzzle by brute force and compare the answer with the stored key."""
import itertools
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/puzzles/question-001.json'
qs = json.load(open(P, encoding='utf8'))
PEOPLE = 'ABCDEF'


def parse_clue(s):
    m = re.fullmatch(r'([A-F]) lives on the (bottom|top) floor\.', s)
    if m:
        p, end = m.group(1), m.group(2)
        return (lambda a, p=p: a[p] == (1 if end == 'bottom' else 6))
    m = re.fullmatch(r'([A-F]) lives (immediately|two floors|three floors) (above|below) ([A-F])\.', s)
    if m:
        x, step, way, y = m.group(1), m.group(2), m.group(3), m.group(4)
        d = {'immediately': 1, 'two floors': 2, 'three floors': 3}[step] * (1 if way == 'above' else -1)
        return (lambda a, x=x, y=y, d=d: a[x] - a[y] == d)
    m = re.fullmatch(r'([A-F]) lives somewhere (above|below) ([A-F])\.', s)
    if m:
        x, way, y = m.group(1), m.group(2), m.group(3)
        sign = 1 if way == 'above' else -1
        return (lambda a, x=x, y=y, s=sign: (a[x] - a[y]) * s > 0)
    raise SystemExit('unknown clue: ' + s)


def parse_question(q):
    m = re.fullmatch(r'Who lives on floor (\d)\?', q)
    if m:
        n = int(m.group(1))
        return (lambda a: next(p for p in PEOPLE if a[p] == n)), f'floor {n}'
    m = re.fullmatch(r'Who lives immediately above ([A-F])\?', q)
    if m:
        y = m.group(1)
        return (lambda a, y=y: next(p for p in PEOPLE if a[p] == a[y] + 1)), f'above {y}'
    m = re.fullmatch(r'How many floors are there between ([A-F]) and ([A-F])\?', q)
    if m:
        x, y = m.group(1), m.group(2)
        return (lambda a, x=x, y=y: str(abs(a[x] - a[y]) - 1)), f'between {x} and {y}'
    raise SystemExit('unknown question: ' + q)


bad, amb = [], []
for i, q in enumerate(qs):
    en = q['q']['en']
    clues = re.findall(r'[A-F] lives [^.]*\.', en)
    quest = re.search(r'(Who|How many)[^?]*\?', en).group(0)
    fns = [parse_clue(c) for c in clues]
    ask, label = parse_question(quest)
    sols = []
    for perm in itertools.permutations(range(1, 7)):
        a = dict(zip(PEOPLE, perm))
        if all(f(a) for f in fns):
            sols.append(a)
    answers = {ask(a) for a in sols}
    key = q['options'][q['correct']]['en'].strip()
    if not sols:
        bad.append((i, 'no arrangement satisfies the clues', label))
    elif len(answers) > 1:
        amb.append((i, f'{len(sols)} arrangements, answers {sorted(answers)}', label, key))
    elif answers.pop() != key:
        bad.append((i, f'solver says {answers}, key says {key}', label))

print('rows', len(qs), 'wrong key', len(bad), 'ambiguous', len(amb))
for b in bad[:10]:
    print('  BAD', b)
for b in amb[:10]:
    print('  AMB', b)

#!/usr/bin/env python3
"""Pin the under-determined seating rows with one extra clue, then rebuild every explanation."""
import itertools
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_sa2 as V

SRC = sys.argv[1] if len(sys.argv) > 1 else V.P
qs = json.load(open(SRC, encoding='utf8'))
PEOPLE = V.PEOPLE


def ask_of(en):
    return V.parse_question(re.search(r'(Who|How many)[^?]*\?', en).group(0))


def clue_en(kind, x, y=None):
    if kind == 'left_end':
        return f'{x} sits at the extreme left.'
    if kind == 'right_end':
        return f'{x} sits at the extreme right.'
    if kind == 'imm_left':
        return f'{x} sits immediately to the left of {y}.'
    if kind == 'imm_right':
        return f'{x} sits immediately to the right of {y}.'
    if kind == 'some_left':
        return f'{x} sits somewhere to the left of {y}.'
    return f'{x} sits somewhere to the right of {y}.'


CLUE_AS = {
    'left_end': '{x} বাওঁফালৰ একেবাৰে মূৰত বহে।',
    'right_end': '{x} সোঁফালৰ একেবাৰে মূৰত বহে।',
    'imm_left': '{x}, {y} ৰ লগত লগত বাওঁফালে বহে।',
    'imm_right': '{x}, {y} ৰ লগত লগত সোঁফালে বহে।',
    'some_left': '{x}, {y} ৰ বাওঁফালে ক\'ৰবাত বহে।',
    'some_right': '{x}, {y} ৰ সোঁফালে ক\'ৰবাত বহে।',
}


def candidates():
    for x in PEOPLE:
        yield ('left_end', x, None)
        yield ('right_end', x, None)
    for x in PEOPLE:
        for y in PEOPLE:
            if x != y:
                yield ('imm_left', x, y)
    for x in PEOPLE:
        for y in PEOPLE:
            if x != y:
                yield ('imm_right', x, y)
    for x in PEOPLE:
        for y in PEOPLE:
            if x != y:
                yield ('some_left', x, y)
                yield ('some_right', x, y)


def holds(kind, x, y, a):
    if kind == 'left_end':
        return a[x] == 1
    if kind == 'right_end':
        return a[x] == 5
    if kind == 'imm_left':
        return a[x] - a[y] == -1
    if kind == 'imm_right':
        return a[x] - a[y] == 1
    if kind == 'some_left':
        return a[x] < a[y]
    return a[x] > a[y]


fixed = []
for i, q in enumerate(qs):
    en = q['q']['en']
    ask, label = ask_of(en)
    sols = V.solve(en, 2)
    answers = {ask(a) for a in sols}
    key = q['options'][q['correct']]['en'].strip()
    if len(sols) <= 1:
        continue
    target = [a for a in sols if ask(a) == key]
    if not target:
        print('row', i, 'the key matches no arrangement — needs a human')
        continue
    t = target[0]
    pick = None
    for kind, x, y in candidates():
        if not holds(kind, x, y, t):
            continue
        left = [a for a in sols if holds(kind, x, y, a)]
        if len(left) == 1:
            pick = (kind, x, y)
            break
    if not pick:
        print('row', i, 'no single clue separates the solutions')
        continue
    kind, x, y = pick
    add_en = clue_en(kind, x, y)
    add_as = CLUE_AS[kind].format(x=x, y=y or '')
    q['q']['en'] = en.replace(' ' + re.search(r'(Who|How many)[^?]*\?', en).group(0),
                              ' ' + add_en + ' ' + re.search(r'(Who|How many)[^?]*\?', en).group(0))
    head = q['q']['as'].rsplit('?', 1)[0]
    cut = head.rindex('।') + 1
    q['q']['as'] = head[:cut] + ' ' + add_as + ' ' + head[cut:].strip() + '?'
    after = V.solve(q['q']['en'], 2)
    ok = len(after) == 1 and ask_of(q['q']['en'])[0](after[0]) == key
    fixed.append((i, add_en, add_as, len(sols), len(after), ok))
    print(f'row {i}: {len(sols)} solutions -> added "{add_en}" -> {len(after)} solution(s), key ok={ok}')

json.dump(qs, open(SRC, 'w', encoding='utf8'), ensure_ascii=False)
print('rows repaired', len(fixed))

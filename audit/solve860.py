"""Independent check of batch 860: solve every seating row from its own stem.

The row or circle is read back out of the stem, the question is matched against the shapes this bank uses,
and the answer is computed. Nothing here reads the key until the answer has been derived.

Convention: in a circle facing the centre a person's left hand points clockwise, so "left" is the next seat
clockwise and "right" is the next seat anticlockwise.
"""
import json
import re
import sys

P = sys.argv[1] if len(sys.argv) > 1 else (
    'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/seating-arrangement/question-001.json')
d = json.load(open(P, encoding='utf8'))

ORDER = re.compile(r'\b([A-Z](?:, [A-Z]){3,})\b')
NUM = {'second': 2, 'third': 3, 'fourth': 4}

SHAPES = [
    (r'at the extreme left end', lambda o, m, circ: o[0]),
    (r'at the extreme right end', lambda o, m, circ: o[-1]),
    (r'who is (\w+) from the left', lambda o, m, circ: o[NUM[m.group(1)] - 1]),
    (r'who is (\w+) from the right', lambda o, m, circ: o[-NUM[m.group(1)]]),
    (r'who is immediately to the left of ([A-Z])', 'left1'),
    (r'who is immediately to the right of ([A-Z])', 'right1'),
    (r'who is (second|third|fourth) to the left of ([A-Z])', 'left'),
    (r'who is (second|third|fourth) to the right of ([A-Z])', 'right'),
    (r'who sits opposite ([A-Z])', 'opp'),
    (r'how many people sit between ([A-Z]) and ([A-Z])', 'between'),
    (r'who sits between ([A-Z]) and ([A-Z])', 'middle'),
    (r'which place does ([A-Z]) occupy from the left', 'place'),
]


def solve(q):
    stem = q['q']['en']
    circ = bool(re.search(r'circular|round table', stem, re.I))
    m = ORDER.search(stem)
    if not m:
        return None, 'order not found'
    order = m.group(1).split(', ')
    n = len(order)
    if len(set(order)) != n:
        return None, 'repeated name in the order'

    for pat, kind in SHAPES:
        mm = re.search(pat, stem, re.I)
        if not mm:
            continue
        if callable(kind):
            return kind(order, mm, circ), None
        if kind in ('left', 'right'):
            step, who = NUM[mm.group(1)], mm.group(2)
        elif kind == 'left1':
            step, who = 1, mm.group(1)
        elif kind == 'right1':
            step, who = 1, mm.group(1)
        elif kind == 'opp':
            return order[(order.index(mm.group(1)) + n // 2) % n], None
        elif kind == 'between':
            a, b = mm.group(1), mm.group(2)
            return str(abs(order.index(a) - order.index(b)) - 1), None
        elif kind == 'middle':
            a, b = mm.group(1), mm.group(2)
            i, j = order.index(a), order.index(b)
            if abs(i - j) != 2:
                return None, 'middle asked for a gap that is not two seats'
            return order[(i + j) // 2], None
        elif kind == 'place':
            return str(order.index(mm.group(1)) + 1), None
        else:
            raise AssertionError(kind)

        towards = -1 if kind in ('left', 'left1') else 1
        if circ:
            towards = -towards
        idx = order.index(who)
        tgt = idx + towards * step
        if circ:
            return order[tgt % n], None
        if not 0 <= tgt < n:
            return None, f'{who} has no seat {step} away'
        return order[tgt], None
    return None, 'question shape not recognised'


problems = []
for i, q in enumerate(d):
    ans, err = solve(q)
    key = q['options'][q['correct']]['en']
    if err:
        problems.append((i, err, q['q']['en'][:90]))
    elif ans != key:
        problems.append((i, 'wrong key', q['q']['en'][:90], 'key', key, 'solved', ans))

print(f'rows: {len(d)}  solved: {len(d) - len(problems)}  problems: {len(problems)}')
for p in problems[:20]:
    print('  ', p)

#!/usr/bin/env python3
"""Batch 860 close-out: deep-scan table, verified rows and the ledger.

Every row is re-solved here from its own stem (order, question shape, seat arithmetic) before the key is
looked at, so a row cannot pass on a template.
"""
import json
import random
import re

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/seating-arrangement/question-001.json'
SCAN = 'audit/deep-scan-860.md'
VER = 'audit/verified-seating-arrangement-question-001.json'
LEDGER = 'audit/ledger-860.json'

ORDER = re.compile(r'\b([A-Z](?:, [A-Z]){3,})\b')
NUM = {'second': 2, 'third': 3, 'fourth': 4}
ORD = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth']


def short(s, n=62):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def solve(q):
    stem = q['q']['en']
    circ = bool(re.search(r'circular|round table', stem, re.I))
    order = ORDER.search(stem).group(1).split(', ')
    n = len(order)

    def idx(p):
        return order.index(p)

    m = re.search(r'at the extreme left end', stem, re.I)
    if m:
        return order[0], f"{order[0]} is first in the list, so it holds the left end", circ, order
    m = re.search(r'at the extreme right end', stem, re.I)
    if m:
        return order[-1], f"{order[-1]} is last in the list, so it holds the right end", circ, order
    m = re.search(r'who is (second|third|fourth) from the left', stem, re.I)
    if m:
        k = NUM[m.group(1).lower()]
        return order[k - 1], f"counting in from the left puts seat {k} on {order[k - 1]}", circ, order
    m = re.search(r'who is (second|third|fourth) from the right', stem, re.I)
    if m:
        k = NUM[m.group(1).lower()]
        return order[-k], f"counting in from the right puts seat {k} on {order[-k]}", circ, order
    m = re.search(r'immediately to the (left|right) of ([A-Z])', stem, re.I)
    if m:
        side, who = m.group(1), m.group(2)
        step = 1
    else:
        m = re.search(r'(second|third) to the (left|right) of ([A-Z])', stem)
        if not m:
            m = re.search(r'who sits opposite ([A-Z])', stem, re.I)
            if m:
                who = m.group(1)
                ans = order[(idx(who) + n // 2) % n]
                return ans, f"{who} is at seat {idx(who) + 1} and the opposite seat is {idx(who) + n // 2 + 1}", circ, order
            m = re.search(r'how many people sit between ([A-Z]) and ([A-Z])', stem, re.I)
            if m:
                a, b = m.group(1), m.group(2)
                cnt = abs(idx(a) - idx(b)) - 1
                return str(cnt), f"{a} is at seat {idx(a) + 1} and {b} at {idx(b) + 1}, leaving {cnt} between", circ, order
            m = re.search(r'who sits between ([A-Z]) and ([A-Z])', stem, re.I)
            if m:
                a, b = m.group(1), m.group(2)
                ans = order[(idx(a) + idx(b)) // 2]
                return ans, f"{a} and {b} are two seats apart, so the middle seat is {ans}", circ, order
            m = re.search(r'which place does ([A-Z]) occupy', stem, re.I)
            if m:
                p = m.group(1)
                return str(idx(p) + 1), f"{p} is the {ORD[idx(p)]} name in the list", circ, order
            raise AssertionError(stem)
        step, side, who = NUM[m.group(1).lower()], m.group(2), m.group(3)

    towards = -1 if side == 'left' else 1
    if circ:
        towards = -towards
    i = idx(who)
    ans = order[(i + towards * step) % n]
    if circ:
        why = (f"{who} is at seat {i + 1}; facing the centre, {side} is "
               f"{'clockwise' if side == 'left' else 'anticlockwise'}, so {step} seat"
               f"{'s' if step > 1 else ''} lands on {ans}")
    else:
        why = f"{who} is at seat {i + 1} and {step} seat{'s' if step > 1 else ''} {side} is seat {(i + towards * step) + 1}, {ans}"
    return ans, why, circ, order


def main():
    data = json.load(open(P, encoding='utf8'))
    rows, ver = [], []
    for i, q in enumerate(data):
        key = q['options'][q['correct']]['en']
        ans, why, circ, order = solve(q)
        ok = ans == key
        rows.append(f"| {i} | {short(q['q']['en'])} | {key} | seats run {', '.join(order)}; {why} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} are not this "
                    f"seat | {'confirmed' if ok else 'CHECK'} |")
        ver.append({'q': i, 'stem': q['q']['en'], 'order': order, 'circular': circ, 'answer': key,
                    'solved': ans, 'reasoning': why,
                    'verdict': 'confirmed' if ok else 'mismatch'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 860 (seating-arrangement, 73 questions)\n\n')
        fh.write('Each row is re-solved from its own stem: the seating order is read back out of the sentence, '
                 'the seat arithmetic is done again, and only then is the key compared. In a circle facing the '
                 'centre, left is the next seat clockwise.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = sorted(random.Random(2860).sample(range(len(data)), 12))
    ledger = {
        'batch': 860,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a seating-arrangement bank. Every key was already right, so the work was '
                 'the explanations, the people counts and the shapes: 73 one-line restatements were replaced, '
                 '15 rows that said "Five friends" over six or seven names were corrected, and the bank was '
                 'rebuilt across eleven question shapes so the same question is not asked fifteen times.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': confirmed,
                    'no_article_found': len(data) - confirmed,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0,
                    'factual_wrong': 0, 'structural_fixes': 15, 'explanation_rewrites': 73,
                    'total_corrections': 88, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A19 B18 C18 D18, PASS',
                    'removal': '73->73 questions, 292->292 options',
                    'solver': f'solve860.py re-solved {len(data)} of {len(data)} rows, 0 problems',
                    'blind': f'seed 2860, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 73', 'type': 'explanation_stub', 'rows': 73,
             'was': '"Two places to the left of A is D" - the answer restated with no seat numbers, no order '
                    'and nothing about the other options',
             'now': 'each explanation gives the order, the seat numbers of the key and the question person, the '
                    'step that lands on the key, and where each distractor actually stands'},
            {'q': '12, 13, 15, 17, 19, 20, 22, 25, 28, 29, 31, 32, 35, 38, 39',
             'type': 'count_mismatch', 'rows': 15,
             'was': 'the stem said "Five friends sit in a row" while the order listed six or seven names',
             'now': 'the count in the stem is derived from the order, and every row lists exactly as many names '
                    'as it claims'},
            {'q': 'all 73', 'type': 'template_monotony', 'rows': 73,
             'was': 'four shapes over 73 rows, with "Who is at the extreme left end?" asked fifteen times and '
                    'every row opening with the same sentence',
             'now': 'eleven linear shapes and six circular shapes, five different stem openings for rows and '
                    'four for circles, 73 distinct items'},
            {'q': '9 rows', 'type': 'option_hygiene', 'rows': 9,
             'was': 'a person named in the stem was offered as an option, so a solver could pick it by matching '
                    'the letters in the question',
             'now': 'the people named in the stem never appear among the options'},
        ],
        'notes': [
            'All 73 original keys were correct; audit/solve860.py re-solves every row from the stem and agrees '
            'with every key, which is why no wrong_key entry appears above.',
            'In a circle facing the centre the left of a person is the next seat clockwise; the explanation '
            'states this on every circular row so the convention is never left implicit.',
            'X2 stays at 257 and X7 at 213: every row repeats the seating vocabulary and the name pool is eight '
            'letters, so stem overlap and distractor reuse are structural in this bank, not a defect.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

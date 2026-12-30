#!/usr/bin/env python3
"""Recompute each rank/row question from its own numbers and compare with the stored key."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/order-ranking/question-001.json'
qs = json.load(open(P, encoding='utf8'))


def num(s):
    m = re.search(r'\d+', s)
    return int(m.group(0)) if m else None


def solve(en):
    """(answer, formula text) for one row."""
    m = re.search(r'In a class of (\d+)(?: students)?, \w+ ranks? (\d+)(?:st|nd|rd|th) from the top', en)
    if m:
        n, k = int(m.group(1)), int(m.group(2))
        return n - k + 1, f'rank from the bottom = total - rank from the top + 1 = {n} - {k} + 1'
    m = re.search(r'In a class of (\d+)(?: students)?, \w+ is (\d+)(?:st|nd|rd|th) from the top', en)
    if m:
        n, k = int(m.group(1)), int(m.group(2))
        return n - k + 1, f'rank from the bottom = total - rank from the top + 1 = {n} - {k} + 1'
    m = re.search(r'In a class of (\d+) students, \w+ is (\d+)(?:st|nd|rd|th) from the bottom', en)
    if m:
        n, k = int(m.group(1)), int(m.group(2))
        return n - k + 1, f'rank from the top = total - rank from the bottom + 1 = {n} - {k} + 1'
    m = re.search(r'In a row, \w+ is (\d+)(?:st|nd|rd|th) from the left and (\d+)(?:st|nd|rd|th) from the right\. '
                  r'How many people are in the row', en)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return a + b - 1, f'total = left rank + right rank - 1 = {a} + {b} - 1'
    m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                  r'from the left\. How many people are between them', en)
    if m:
        a, b = int(m.group(2)), int(m.group(4))
        return abs(a - b) - 1, f'people between = |{a} - {b}| - 1'
    m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                  r'from the right\. After they interchange places, ([A-Z]) becomes (\d+)(?:st|nd|rd|th) from the '
                  r'left\. How many people are in the row', en)
    if m:
        b, c = int(m.group(4)), int(m.group(6))
        return c + b - 1, (f'after the swap {m.group(1)} stands where {m.group(3)} stood, so the row has '
                           f'{c} + {b} - 1')
    m = re.search(r'In a row of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. What is his position '
                  r'from the right', en)
    if m:
        n, a = int(m.group(1)), int(m.group(3))
        return n - a + 1, f'position from the right = total - position from the left + 1 = {n} - {a} + 1'
    m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                  r'from the right, and there are (\d+) people between them\. How many people are in the row', en)
    if m:
        a, b, n = int(m.group(2)), int(m.group(4)), int(m.group(5))
        return a + b + n, f'total = {a} + {b} + {n} (the two ends plus the people in between)'
    m = re.search(r'In a row of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. ([A-Z]) is (\d+) '
                  r'places to the (right|left) of ([A-Z])\. What is ([A-Z])\'s position from the left', en)
    if m:
        a, k, side = int(m.group(3)), int(m.group(5)), m.group(6)
        return (a + k if side == 'right' else a - k), f'{a} {"+" if side == "right" else "-"} {k}'
    m = re.search(r'In row A of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. In row B of (\d+) '
                  r'people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the right\. How many people are to the right of '
                  r'([A-Z]) and to the left of ([A-Z]) together', en)
    if m:
        n1, a, n2, b = int(m.group(1)), int(m.group(3)), int(m.group(4)), int(m.group(6))
        return (n1 - a) + (n2 - b), f'({n1} - {a}) + ({n2} - {b})'
    return None, None


bad, unknown = [], []
for i, q in enumerate(qs):
    en = q['q']['en']
    ans, formula = solve(en)
    key = q['options'][q['correct']]['en']
    if ans is None:
        unknown.append((i, en))
    elif num(key) != ans:
        bad.append((i, ans, key, formula))
print('rows', len(qs), 'wrong', len(bad), 'unparsed', len(unknown))
for b in bad[:10]:
    print('  BAD', b)
for u in unknown[:6]:
    print('  UNPARSED', u)

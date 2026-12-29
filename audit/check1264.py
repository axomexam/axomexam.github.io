#!/usr/bin/env python3
"""Batch 1264, RRB NTPC input-output: recompute every key from the machine it describes."""
import json
import re

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/input-output/question-001.json'

RULES = {
    'Multiply by 5': lambda x: x * 5,
    'Double the sum of the digits': lambda x: 2 * sum(int(d) for d in str(x)),
    'Square the number': lambda x: x * x,
    'Multiply by 2 and add 1': lambda x: 2 * x + 1,
    'Add the squares of the digits': lambda x: sum(int(d) ** 2 for d in str(x)),
    'Reverse the digits': lambda x: int(str(x)[::-1]),
    'Cube the number': lambda x: x ** 3,
    'Multiply by 3 and subtract 2': lambda x: 3 * x - 2,
    'Add 10': lambda x: x + 10,
    'Square the number and add 1': lambda x: x * x + 1,
}


def numbers(text):
    return [int(x) for x in re.findall(r'\d+', text)]


def pairs(stem):
    head, tail = stem.split(' for the input ')
    return list(zip(numbers(tail), numbers(head.split('output')[-1])))


def selection(arr, ascending=True):
    cur = list(arr)
    out = [cur]
    for k in range(len(cur) - 1):
        tail = cur[k:]
        pick = min(tail) if ascending else max(tail)
        tail.remove(pick)
        cur = cur[:k] + [pick] + tail
        out.append(list(cur))
    return out


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [o['en'].strip() for o in q['options']]
        if i <= 9:
            ps = pairs(stem)
            fits = [o for o in opts if all(RULES[o](a) == b for a, b in ps)]
            if fits != [key]:
                bad.append((i, 'rule', fits, key))
        elif i <= 19:
            x = numbers(stem.split('input is ')[1])[0]
            rule = stem.split("rule '")[1].split("'")[0]
            table = {
                'Square the input and add 3': x * x + 3,
                'Multiply the input by 4 and subtract 1': 4 * x - 1,
                'Cube the input and subtract 1': x ** 3 - 1,
                'Add 7, then double the result': (x + 7) * 2,
                'Reverse the digits, then add 5': int(str(x)[::-1]) + 5,
                'Multiply the input by 3 and add 2': 3 * x + 2,
                'Subtract 4 from the input, then square': (x - 4) ** 2,
                'Multiply the input by itself, then subtract 10': x * x - 10,
                'Multiply the input by 6 and add 1': 6 * x + 1,
                'Add the digits of the input, then multiply by 3': sum(int(d) for d in str(x)) * 3,
            }
            if str(table[rule]) != key:
                bad.append((i, 'apply', table[rule], key))
        elif 20 <= i <= 35:
            roman = {'I': 1, 'II': 2, 'III': 3}
            label = re.search(r'output of Step (\w+)', stem).group(1)
            want = roman.get(label) or int(label)
            steps = {roman[r]: numbers(t) for r, t in
                     re.findall(r'Step (I{1,3}): (.*?)(?=Step I{1,3}:|What is|$)', stem, re.S)}
            if steps[want] != numbers(key):
                bad.append((i, 'step', steps[want], numbers(key)))
        elif 36 <= i <= 43:
            inp = numbers(stem.split('Input: ')[1].split('.')[0])
            target = ' '.join(stem.split('output ')[1].split('?')[0].split())
            seq = [' '.join(str(x) for x in row) for row in selection(inp, 'ascending' in stem)]
            got = f'Step {seq.index(target)}' if target in seq else 'not a step'
            if got != key:
                bad.append((i, 'whichstep', got, key))
        elif 44 <= i <= 46:
            inp = stem.split('Input: ')[1].split('→')[0].split()
            out = stem.split('→ Output: ')[1].split('.')[0].split()
            words = sorted(w for w in inp if w.isalpha())
            nums = sorted(int(x) for x in inp if x.isdigit())
            if ' '.join(words + [str(x) for x in nums]) != ' '.join(out):
                bad.append((i, 'mixed', words, out))
            if key != 'Places all words first in alphabetical order, then all numbers in ascending order':
                bad.append((i, 'mixed-key', words, key))
        elif 47 <= i <= 52:
            desc = 'descending' in stem
            final = sorted(numbers(stem.split('is ')[1].split('.')[0]), reverse=desc)
            good = [' '.join(o.split()) for o in opts
                    if sorted(numbers(o), reverse=desc) == final]
            if good != [key]:
                bad.append((i, 'could-be', good, key))
        elif 53 <= i <= 60:
            inp = numbers(stem.split('Input: ')[1].split('.')[0])
            k = int(re.search(r'after Step (\d)', stem).group(1))
            got = ' '.join(str(x) for x in selection(inp, 'ascending' in stem)[k])
            if got != key:
                bad.append((i, 'stepk', got, key))
        else:
            inp = numbers(stem.split('input ')[-1])
            if 'even' in stem:
                keep = [x for x in inp if x % 2 == 0]
            elif 'odd' in stem:
                keep = [x for x in inp if x % 2 == 1]
            else:
                keep = [x for x in inp if x > 1 and all(x % d for d in range(2, int(x ** .5) + 1))]
            got = ' '.join(str(x) for x in sorted(keep))
            if got != key:
                bad.append((i, 'filter', got, key))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Verify a Venn-diagram row: the circle relation, or the two-set count.

The relation rows name two sets and the answer is one of four pictures — the circles cross, the circles stand apart, the
first lies inside the second, the second lies inside the first. Which of the four is right is fixed by what the pair
means, so the table below records the relation each pair is built on and the row is checked against it. The counting
rows are recomputed from the numbers printed: the union is A + B − both, "only" is one side minus both, "exactly one" is
each side minus both added, and "neither" is the group minus the union.
"""
import re

TEXT = {'intersect': 'The two circles intersect', 'separate': 'The two circles are separate',
        'first-inside': 'The first circle lies inside the second',
        'second-inside': 'The second circle lies inside the first'}

REL = {
    'Doctors|Men': 'intersect', 'Flowers|Roses': 'second-inside', 'Cats|Dogs': 'separate',
    'Teachers|Musicians': 'intersect', 'Fruits|Mangoes': 'second-inside', 'Boys|Girls': 'separate',
    'Engineers|Indians': 'intersect', 'Birds|Parrots': 'second-inside', 'Odd numbers|Even numbers': 'separate',
    'Squares|Rectangles': 'first-inside', 'Doctors|Patients': 'intersect', 'Rivers|Ganga': 'second-inside',
    'Men|Women': 'separate', 'Singers|Dancers': 'intersect', 'Trees|Banyan': 'second-inside',
    'Pens|Books': 'separate', 'Students|Players': 'intersect', 'Mammals|Whales': 'second-inside',
    'Doctors|Engineers': 'intersect', 'Furniture|Tables': 'second-inside', 'Cats|Rats': 'separate',
    'Painters|Poets': 'intersect', 'Cereals|Rice': 'second-inside', 'Sun|Moon': 'separate',
    'Politicians|Writers': 'intersect', 'Mammals|Humans': 'second-inside', 'Chairs|Tables': 'separate',
    'Teachers|Writers': 'intersect', 'Vehicles|Cars': 'second-inside', 'Cricket|Football': 'separate',
    'Scientists|Mathematicians': 'intersect', 'Metals|Gold': 'second-inside', 'Boys|Players': 'intersect',
    'Flowers|Lotus': 'second-inside', 'Mountains|Rivers': 'separate', 'Doctors|Teachers': 'intersect',
    'Trees|Pines': 'second-inside', 'Pens|Ink': 'separate',
}


def check_relation(q):
    m = re.search(r"between '([^']+)' and '([^']+)'", q['q']['en'])
    if not m:
        return None, 'relation form not recognised'
    pair = f'{m.group(1)}|{m.group(2)}'
    want = REL.get(pair)
    if want is None:
        return None, f'pair not in the table: {pair}'
    said = q['options'][q['correct']]['en']
    pair = pair.replace('|', ' and ')
    return said == TEXT[want], (f'{pair} stands in the "{want}" relation, so the picture is "{TEXT[want]}", and the '
                                f'answer says "{said}"')


def check_count(q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    only = re.search(r'(\d+) \w+ only (\w+), (\d+) \w+ only (\w+) and (\d+) \w+ both', s, re.I)
    if only:
        a, name_a, b, name_b, c = (int(only.group(1)), only.group(2), int(only.group(3)),
                                   only.group(4), int(only.group(5)))
        if 'at least one' in s:
            return said == str(a + b + c), f'{a} + {b} + {c} = {a + b + c}, answer says {said}'
        asked = re.search(r'how many \w+ (\w+)\?', s, re.I)
        if asked:
            which = asked.group(1)
            want = a + c if which == name_a else b + c
            return said == str(want), f'only {which} plus both = {want}, answer says {said}'
        return None, 'only-form question not recognised'
    nums = [int(x) for x in re.findall(r'\b\d+\b', s)]
    if len(nums) == 4:
        total, a, b, both = nums
    elif len(nums) == 3:
        total, (a, b, both) = None, nums
    else:
        return None, f'expected three or four numbers, found {nums}'
    union = a + b - both
    if 'at least one' in s:
        return said == str(union), f'{a} + {b} − {both} = {union}, answer says {said}'
    if 'neither' in s:
        if total is None:
            return None, 'neither asked without a group size'
        return said == str(total - union), f'{total} − ({a} + {b} − {both}) = {total - union}, answer says {said}'
    if 'exactly one' in s:
        want = (a - both) + (b - both)
        return said == str(want), f'({a} − {both}) + ({b} − {both}) = {want}, answer says {said}'
    asked = re.search(r'how many \w+ only (\w+)', s, re.I)
    if asked:
        which = asked.group(1)
        data = s[:re.search(r'how many', s, re.I).start()]
        left, _, right = data.rpartition(' and ')
        in_left = re.search(rf'\b{re.escape(which)}\b', left, re.I)
        in_right = re.search(rf'\b{re.escape(which)}\b', right, re.I)
        if in_left and not in_right:
            return said == str(a - both), (f'only {which} = {a} − {both} = {a - both}, while the other side stands at '
                                           f'{b}, answer says {said}')
        if in_right and not in_left:
            return said == str(b - both), (f'only {which} = {b} − {both} = {b - both}, while the other side stands at '
                                           f'{a}, answer says {said}')
        return None, f'could not tell which side "{which}" is on'
    return None, 'question form not recognised'


def check(i, q):
    if 'Venn diagram' in q['q']['en']:
        return check_relation(q)
    return check_count(q)


def main():
    import json
    import sys
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            bad += 1
            print(f'[{i}] UNRECOGNISED: {why}')
        elif ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()

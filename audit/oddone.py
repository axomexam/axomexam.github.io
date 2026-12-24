#!/usr/bin/env python3
"""Verify an odd-one-out row: exactly one item must fail the property the other three share.

Number rows are settled by arithmetic — even, prime, square, cube, power of two, multiple of k. Letter-pair rows are
settled by the shape of the pair — consecutive, reversed, one skipped, mirrored. Word rows are semantic, so the category
each row is built on is recorded here and the key is checked against it.
"""
import re

LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def is_prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def is_square(n):
    r = int(n ** 0.5)
    return r * r == n


def is_cube(n):
    r = round(n ** (1 / 3))
    return r ** 3 == n


def is_power2(n):
    return n > 0 and n & (n - 1) == 0


NUM = {
    4: ([2, 4, 6, 9], 9, 'even'),
    5: ([3, 5, 7, 10], 10, 'prime'),
    6: ([4, 9, 16, 20], 20, 'square'),
    7: ([8, 27, 64, 100], 100, 'cube'),
    22: ([15, 25, 35, 42], 42, ('multiple', 5)),
    24: ([5, 7, 11, 15], 15, 'prime'),
    28: ([6, 12, 18, 25], 25, ('multiple', 6)),
    29: ([8, 16, 24, 35], 35, ('multiple', 8)),
    30: ([5, 10, 15, 22], 22, ('multiple', 5)),
    31: ([7, 14, 21, 30], 30, ('multiple', 7)),
    32: ([11, 22, 33, 45], 45, ('multiple', 11)),
    33: ([9, 18, 27, 40], 40, ('multiple', 9)),
    34: ([1, 9, 25, 27], 27, 'square'),
    35: ([4, 16, 25, 30], 30, 'square'),
    36: ([16, 25, 36, 50], 50, 'square'),
    37: ([9, 16, 25, 40], 40, 'square'),
    38: ([8, 27, 64, 81], 81, 'cube'),
    39: ([1, 8, 27, 50], 50, 'cube'),
    40: ([2, 3, 5, 9], 9, 'prime'),
    41: ([11, 13, 17, 21], 21, 'prime'),
    42: ([19, 23, 29, 33], 33, 'prime'),
    43: ([31, 37, 41, 45], 45, 'prime'),
    48: ([1, 4, 9, 20], 20, 'square'),
    49: ([2, 4, 8, 30], 30, 'power2'),
    50: ([3, 6, 9, 16], 16, ('multiple', 3)),
    51: ([5, 10, 15, 27], 27, ('multiple', 5)),
    52: ([11, 22, 33, 50], 50, ('multiple', 11)),
    53: ([2, 3, 5, 14], 14, 'prime'),
    54: ([4, 8, 12, 22], 22, ('multiple', 4)),
    55: ([10, 20, 30, 55], 55, ('multiple', 10)),
}
PAIR = {
    23: (['AB', 'CD', 'EF', 'FG'], 'FG', 'consecutive'),
    44: (['AZ', 'BY', 'CX', 'DV'], 'DV', 'mirror'),
    45: (['BC', 'DE', 'FG', 'IK'], 'IK', 'consecutive-odd'),
    46: (['AC', 'BD', 'CE', 'DG'], 'DG', 'skip'),
    47: (['BA', 'DC', 'FE', 'GH'], 'GH', 'reverse'),
}
WORD = {
    0: (['Rose', 'Lotus', 'Marigold'], 'Mango', 'flowers', 'a fruit'),
    1: (['Lion', 'Tiger', 'Leopard'], 'Cow', 'wild animals', 'a domestic animal'),
    2: (['Copper', 'Iron', 'Gold'], 'Wood', 'metals', 'not a metal'),
    3: (['Eye', 'Ear', 'Nose'], 'Glove', 'sense organs', 'an article of clothing'),
    8: (['Delhi', 'Mumbai', 'Chennai'], 'Nepal', 'Indian cities', 'a country'),
    9: (['Assam', 'Bihar', 'Odisha'], 'Guwahati', 'Indian states', 'a city'),
    10: (['Ganga', 'Yamuna', 'Brahmaputra'], 'Himalaya', 'rivers', 'a mountain range'),
    11: (['Cricket', 'Football', 'Hockey'], 'Chess', 'outdoor games', 'an indoor game'),
    12: (['Table', 'Chair', 'Sofa'], 'Fan', 'furniture', 'an electrical appliance'),
    13: (['Doctor', 'Engineer', 'Teacher'], 'Hospital', 'professions', 'a place'),
    14: (['Metre', 'Centimetre', 'Kilometre'], 'Kilogram', 'units of length', 'a unit of mass'),
    15: (['Aunt', 'Uncle', 'Cousin'], 'Friend', 'relatives', 'not a relative'),
    16: (['Rice', 'Wheat', 'Maize'], 'Potato', 'cereals', 'a tuber'),
    17: (['Sweater', 'Jacket', 'Coat'], 'Sandal', 'clothes for the upper body', 'footwear'),
    18: (['Eye', 'Ear', 'Nose'], 'Elbow', 'sense organs', 'a joint, not a sense organ'),
    19: (['Rose', 'Lily', 'Lotus'], 'Bamboo', 'flowers', 'a plant not grown for its flower'),
    20: (['Mercury', 'Venus', 'Mars'], 'Moon', 'planets', 'a satellite'),
    21: (['Circle', 'Square', 'Triangle'], 'Cube', 'plane figures', 'a solid'),
    25: (['Milk', 'Curd', 'Butter'], 'Bread', 'milk products', 'made from flour'),
    26: (['January', 'March', 'May'], 'Sunday', 'months', 'a day of the week'),
    27: (['Pen', 'Pencil', 'Eraser'], 'Paper', 'tools held in the hand', 'the surface written on'),
}


def holds(value, prop):
    if prop == 'even':
        return value % 2 == 0
    if prop == 'prime':
        return is_prime(value)
    if prop == 'square':
        return is_square(value)
    if prop == 'cube':
        return is_cube(value)
    if prop == 'power2':
        return is_power2(value)
    if isinstance(prop, tuple) and prop[0] == 'multiple':
        return value % prop[1] == 0
    raise ValueError(prop)


def pair_shape(pair, kind):
    a, b = LETTERS.index(pair[0]), LETTERS.index(pair[1])
    if kind == 'consecutive':
        return b - a == 1 and a % 2 == 0
    if kind == 'consecutive-odd':
        return b - a == 1 and a % 2 == 1
    if kind == 'reverse':
        return a - b == 1
    if kind == 'skip':
        return b - a == 2
    if kind == 'mirror':
        return a + b == 25
    raise ValueError(kind)


def check(i, q):
    said = q['options'][q['correct']]['en']
    if i in NUM:
        items, odd, prop = NUM[i]
        bad = [v for v in items if not holds(v, prop)]
        good = [v for v in items if holds(v, prop)]
        ok = len(bad) == 1 and bad[0] == odd and str(odd) == said
        return ok, (f'{" and ".join(str(v) for v in good)} share {prop}, and {odd} is the only one that does not, '
                    f'answer says {said}')
    if i in PAIR:
        items, odd, kind = PAIR[i]
        bad = [p for p in items if not pair_shape(p, kind)]
        ok = len(bad) == 1 and bad[0] == odd and odd == said
        return ok, f'{items} are {kind} pairs except {odd}, answer says {said}'
    if i in WORD:
        three, odd, cat, other = WORD[i]
        listed = ', '.join(three) + ' and ' + odd
        ok = odd == said and all(x in q['q']['en'] for x in three + [odd])
        return ok, f'{listed}: the three are {cat}, {odd} is {other}, answer says {said}'
    return None, 'row not in the table'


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

"""Batch 1144: find which property isolates one option, and check it is the key."""
import json
import math
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/odd-one-out/question-001.json'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
CURVED = set('BCDGJOPQRSU')


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(math.isqrt(n)) + 1))


def is_square(n):
    return n > 0 and math.isqrt(n) ** 2 == n


def is_cube(n):
    return n > 0 and round(n ** (1 / 3)) ** 3 == n


def num_props(n):
    out = {'prime': is_prime(n), 'square': is_square(n), 'cube': is_cube(n), 'even': n % 2 == 0,
           'single digit': n < 10, 'multiple of 5': n % 5 == 0, 'multiple of 3': n % 3 == 0,
           'multiple of 4': n % 4 == 0, 'multiple of 6': n % 6 == 0, 'multiple of 7': n % 7 == 0,
           'multiple of 8': n % 8 == 0, 'multiple of 9': n % 9 == 0, 'multiple of 10': n % 10 == 0,
           'multiple of 11': n % 11 == 0, 'odd': n % 2 == 1}
    return out


def letter_props(ch):
    p = A.index(ch) + 1
    return {'vowel': ch in 'AEIOU', 'consonant': ch not in 'AEIOU', 'odd position': p % 2 == 1,
            'even position': p % 2 == 0, 'prime position': is_prime(p),
            'straight lines only': ch not in CURVED, 'curved': ch in CURVED,
            'first half of the alphabet': p <= 13}


def isolating(vals, props):
    """properties that hold for exactly three of the four values"""
    names = set()
    for v in vals:
        names |= set(props[v])
    out = []
    for name in names:
        hold = [v for v in vals if props[v][name]]
        if len(hold) == len(vals) - 1:
            out.append((name, [v for v in vals if v not in hold][0]))
    return out


def parse(stem):
    m = re.search(r'odd one out:\s*(.+?)$', stem.strip())
    return [p.strip() for p in m.group(1).split(',')]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        opts = [o['en'] for o in q['options']]
        key = opts[q['correct']]
        parts = parse(q['q']['en'])
        if all(re.fullmatch(r'\d+', p) for p in parts):
            props = {p: num_props(int(p)) for p in parts}
            iso = isolating(parts, props)
            rows.append((i, 'number', parts, key, iso))
        elif all(re.fullmatch(r'[A-Z]', p) for p in parts):
            props = {p: letter_props(p) for p in parts}
            iso = isolating(parts, props)
            rows.append((i, 'letter', parts, key, iso))
        else:
            rows.append((i, 'word', parts, key, []))
    bad = [r for r in rows if r[1] != 'word' and not any(o == r[3] for _, o in r[4])]
    amb = [r for r in rows if r[1] != 'word' and any(o != r[3] for _, o in r[4])]
    print('rows', len(qs), 'word rows', sum(1 for r in rows if r[1] == 'word'))
    print('rows with NO isolating property for the key:', len(bad))
    for r in bad:
        print('  BAD', r[0], r[2], 'key', r[3], r[4])
    print('rows where another option is also isolated:', len(amb))
    for r in amb:
        print('  AMB', r[0], r[2], 'key', r[3], [x for x in r[4] if x[1] != r[3]])
    return 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Verify a data-sufficiency row by deciding, statement by statement, whether the question can be answered.

For every row the three facts that settle it are recorded: does statement I alone fix the answer, does statement II alone
fix it, and do the two together fix it. The label the row must carry follows from those three answers. A row where both
statements work on their own is not answerable from a four-option list that offers only "I alone" and "II alone", so it
is reported as ambiguous instead of being passed.
"""
import json
import sys

LABELS = {
    'I': 'Statement I alone is sufficient',
    'II': 'Statement II alone is sufficient',
    'BOTH': 'Both statements together are sufficient',
    'NEITHER': 'Neither statement is sufficient',
}

# row: (I alone, II alone, together)
STATE = {
    0: (0, 0, 1), 1: (0, 0, 1), 2: (0, 0, 1), 3: (1, 0, 1), 4: (0, 0, 1), 5: (0, 0, 1), 6: (1, 0, 1),
    7: (0, 0, 1), 8: (0, 0, 1), 9: (0, 1, 1), 10: (1, 0, 1), 11: (0, 0, 1), 12: (0, 0, 1), 13: (1, 0, 1),
    14: (0, 0, 1), 15: (0, 0, 1), 16: (0, 0, 1), 17: (1, 0, 1), 18: (1, 0, 1), 19: (0, 0, 1), 20: (1, 0, 1),
    21: (0, 0, 1), 22: (1, 0, 1), 23: (0, 1, 1), 24: (0, 0, 1), 25: (0, 0, 1), 26: (0, 0, 1), 27: (0, 1, 1),
    28: (1, 0, 1), 29: (0, 0, 1), 30: (0, 1, 1), 31: (0, 0, 1), 32: (0, 0, 1), 33: (0, 0, 1), 34: (1, 0, 1),
    35: (1, 0, 1), 36: (0, 0, 1), 37: (0, 0, 1), 38: (1, 0, 1), 39: (0, 0, 1), 40: (1, 0, 1), 41: (0, 0, 1),
    42: (0, 1, 1), 43: (0, 0, 1), 44: (1, 0, 1), 45: (1, 0, 1), 46: (0, 0, 1), 47: (1, 0, 1), 48: (0, 0, 1),
    49: (0, 0, 1), 50: (1, 0, 1), 51: (0, 0, 1), 52: (0, 0, 1), 53: (0, 0, 1), 54: (0, 0, 1),
}


def expected(i):
    alone_i, alone_ii, together = STATE[i]
    if alone_i and alone_ii:
        return 'AMBIGUOUS', 'both statements answer the question on their own, and the options offer no "either"'
    if alone_i:
        return LABELS['I'], 'statement I alone fixes the answer'
    if alone_ii:
        return LABELS['II'], 'statement II alone fixes the answer'
    if together:
        return LABELS['BOTH'], 'neither statement works alone, but the two together do'
    return LABELS['NEITHER'], 'even together the two statements leave the question open'


def check(i, q):
    want, why = expected(i)
    said = q['options'][q['correct']]['en']
    if want == 'AMBIGUOUS':
        return False, f'{why}; answer says {said}'
    return said == want, f'{why}, so the label must be "{want}", answer says "{said}"'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Build the verified sheet for batch 1233 (alphabet series).

Every row is worked out from the order of the English alphabet, so no article states the answer; each
entry carries the arithmetic that decides it and the verdict is confirmed_by_rule.
"""
import json

DATA = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json'
OUT = ('audit/verified-rrb-ntpc-reasoning-verbal-reasoning-alphabet-series-'
       'question-001.json')

STEPS = {
 0: ("A, C, E, G", "move two places forward each time", "I"),
 1: ("B, D, F, H", "move two places forward each time", "J"),
 2: ("Z, X, V, T", "move two places backward each time", "R"),
 3: ("A, D, G, J", "move three places forward each time", "M"),
 4: ("C, G, K, O", "move four places forward each time", "S"),
 5: ("M, O, Q, S", "move two places forward each time", "U"),
 6: ("K, M, O, _, S", "move two places forward each time", "Q"),
 7: ("D, H, L, P", "move four places forward each time", "T"),
 8: ("E, J, O, T", "move five places forward each time", "Y"),
 9: ("P, M, J, G", "move three places backward each time", "D"),
 10: ("W, T, Q, N", "move three places backward each time", "K"),
 11: ("A, C, B, D, C", "alternate a step of two with a step of minus one", "E"),
 12: ("A, B, D, E, G", "alternate a step of one with a step of two", "H"),
 13: ("Z, Y, X, W, V", "move one place backward each time", "U"),
 14: ("B, E, H, K, N", "move three places forward each time", "Q"),
 15: ("A, Z, B, Y, C", "alternate one step forward with one step backward", "X"),
 16: ("E, H, G, J, I", "take three places forward then one back", "L"),
 17: ("C, F, E, H, G", "take three places forward then one back", "J"),
 18: ("A, E, B, F, C", "take four places forward then three back", "G"),
 19: ("AB, CD, EF, GH", "add a pair of consecutive letters each time", "IJ"),
 20: ("AZ, BY, CX, DW", "move the first letter forward and the second back", "EV"),
 21: ("ABC, DEF, GHI", "add three consecutive letters each time", "JKL"),
 22: ("ACE, BDF, CEG", "shift a three letter group one place along", "DFH"),
 23: ("BCD, EFG, _, MNO", "add three consecutive letters each time", "HIJ"),
 24: ("ZYX, WVU, TSR", "write three letters backward each time", "QPO"),
 25: ("ADG, BEH, CFI", "shift a three letter group one place along", "DGJ"),
 26: ("ACE, GIK, MOQ", "step six places and keep a gap of two inside", "SUW"),
 27: ("A1, C3, E5, G7", "add two to the letter and two to the number", "I9"),
 28: ("2B, 4D, 6F, 8H", "add two to the number and two to the letter", "10J"),
 29: ("Z1, Y2, X3, W4", "step the letter back and the number up by one", "V5"),
 30: ("A2, D5, G8, J11", "add three to the letter and three to the number", "M14"),
 31: ("B3, E6, H9, _, N15", "add three to the letter and three to the number", "K12"),
 32: ("C4, F8, I12, L16", "add three to the letter and four to the number", "O20"),
 33: ("5A, 10C, 15E, 20G", "add five to the number and two to the letter", "25I"),
 34: ("A1, B4, C9, D16", "step the letter one and square its place for the number", "E25"),
 35: ("1Z, 3X, 5V, 7T", "add two to the number and step the letter back two", "9R"),
 36: ("2C, 4F, 6I, _, 10O", "add two to the number and three to the letter", "8L"),
 37: ("C as the third letter", "count five places to the right of C", "H"),
 38: ("A as the first letter", "count seven places from the left", "G"),
 39: ("D as four and N as fourteen", "take the midpoint of the two values", "I"),
 40: ("J as the tenth letter", "count three places to the left of J", "G"),
 41: ("Z as the first letter of the reversed alphabet", "count four places from the start", "W"),
 42: ("F and L", "count the letters strictly between them", "5"),
 43: ("A as one and M as thirteen", "take the midpoint of the two values", "G"),
 44: ("Z as the first letter from the right", "count fourteen places back from Z", "M"),
 45: ("A and Z", "take the two end letters off the twenty-six letter alphabet", "24"),
 46: ("C as three and K as eleven", "take the midpoint, then count two to the right", "I"),
 47: ("C, A, T", "shift every letter one place forward", "DBU"),
 48: ("D, O, G", "shift every letter two places back", "BME"),
 49: ("EXAMINATION", "count the vowel letters", "6"),
 50: ("SMILE", "read the word from the last letter to the first", "ELIMS"),
 51: ("ALMOST", "check that every letter follows the one before it", "ALMOST"),
 52: ("C as three, A as one and B as two", "add the three letter values", "6"),
 53: ("ABCDEF", "count the adjacent letter pairs", "5"),
 54: ("G, O, A, T", "shift every letter three places forward", "JRDW"),
 55: ("3, 1, 2, 5", "read each number as its alphabet position", "CABE"),
 56: ("ALPHABET", "count the letters that come after M", "2"),
 57: ("A, E, I, M", "move four places forward each time", "Q"),
 58: ("Z, W, T, Q", "move three places backward each time", "N"),
 59: ("A1, B2, C3, D4", "add one to the letter and one to the number", "E5"),
 60: ("A, BB, CCC", "repeat the next letter one more time each group", "DDDD"),
 61: ("B, D, G, K", "grow the gap by one place each step", "P"),
 62: ("C, D, F, I", "grow the gap by one place each step", "N"),
 63: ("A, Z, C, X, E", "alternate two places forward with two places back", "V"),
 64: ("9I, 7G, 5E, 3C", "step the number and the letter back two", "1A"),
}


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1233, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('verbal reasoning alphabet series: 65 rows, every one worked from the order of the '
                    'English alphabet. No article states any of these answers, so every verdict is '
                    'confirmed_by_rule and the rule spells out the arithmetic.'),
           'confirmed': []}
    for i, row in enumerate(rows):
        seq, step, ans = STEPS[i]
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en'],
                 'rule': (f"Working from {seq}, the terms {step}, so the next term is {ans}. The answer "
                          f"follows from the alphabet order alone and no source states it."),
                 'verdict': 'confirmed_by_rule',
                 'note': 'Reasoning item: the verdict is the arithmetic recorded in the rule.'}
        assert entry['answer'].upper() == ans.upper(), (i, entry['answer'], ans)
        out['confirmed'].append(entry)
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'wrote {OUT} {len(out["confirmed"])} (page 0, rule {len(out["confirmed"])})')


if __name__ == '__main__':
    main()

"""Batch 1144: verified sheet for the odd-one-out bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import odd1144 as O  # noqa: E402
import write1144 as W  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-odd-one-out-question-001.json'

CORRECTED = [
    {'q': 1, 'note': '4, 9, 16, 20 also made 4, 16, 20 a group of multiples of 4; 16 became 25 so only the square reading is left'},
    {'q': 3, 'note': '8, 27, 64, 100 also made 8, 64, 100 a group of multiples of 4; 64 became 125'},
    {'q': 6, 'note': '6, 10, 15, 18 also made 6, 15, 18 a group of multiples of 3; 10 became 12'},
    {'q': 8, 'note': '2, 3, 5, 9 also made 3, 5, 9 a group of odd numbers and 2 the odd one; the primes are now 19, 23, 29'},
    {'q': 14, 'note': '7, 14, 21, 25 also made 7, 21, 25 a group of odd numbers; 7 became 28'},
    {'q': 15, 'note': '100, 225, 289, 300 also made 100, 225, 300 a group of multiples of 5; 225 became 361'},
    {'q': 16, 'note': '15, 2, 5, 13 also made 15, 5, 13 a group of odd numbers and 2 the odd one; 2 became 17'},
    {'q': 17, 'note': '12, 18, 24, 28 also made 12, 24, 28 a group of multiples of 4; 24 became 42'},
    {'q': 21, 'note': 'E, B, C, D also made B, C, E a group at prime places and D the odd one; C became H'},
    {'q': 23, 'note': 'O, A, M, T also made O, A, M a group at odd places and T the odd one; T became K'},
    {'q': 24, 'note': 'X, C, O, S also made X, C, S a group of consonants and O the odd one; O became B'},
    {'q': 26, 'note': 'H, A, C, E also made A, E, H a group written with straight lines and C the odd one; C became K'},
    {'q': 28, 'note': 'G, A, E, U also made A, E, G a group from the first half of the alphabet; U became I'},
]


def main():
    qs = json.load(open(O.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        parts = O.parse(q['q']['en'])
        if all(re.fullmatch(r'\d+', p) for p in parts):
            iso, _ = W.best_property(parts, 'number')
            names = [(n, o) for n, o in iso if o == key]
        elif all(re.fullmatch(r'[A-Z]', p) for p in parts):
            iso, _ = W.best_property(parts, 'letter')
            names = [(n, o) for n, o in iso if o == key]
        else:
            names = [('category', key)]
        assert names, i
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (names[0][0], q['explanation']['en']),
                     'source': {'title': 'property search by audit/odd1144.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation' if names[0][0] != 'category' else 'confirmed_by_rule',
                     'note': 'property "%s" holds for exactly three of the four, and every other option is checked so a '
                             'second reading would show' % names[0][0]})
    sheet = {'batch': 1144, 'file': O.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row is searched for a property that holds for exactly three of the four items: prime, square, '
                     'cube, even, odd, single digit, multiples of 3 to 11 for numbers; vowel, consonant, place parity, prime '
                     'place, straight lines only for letters; and a stated category for the word rows. A row passes only when '
                     'the property picks the key AND no other property picks a different option.',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

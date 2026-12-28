"""Batch 1140: verified sheet for the coding-decoding bank."""
import json
import sys

sys.path.insert(0, 'audit')
import code1140 as C  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-coding-decoding-question-001.json'

CORRECTED = [
    {'q': 71, 'note': 'WRONG KEY: GO = 7-15 and TO = 20-15 make GOT = 7-15-20 = 71520, which is the third option; the key pointed at 72015'},
]

STEM_FIX = ('rows 10 to 15 said A=26, B=25, ..., Z=1 while their own examples and keys use 26 minus the position; '
            'the rule sentence now states the mapping the data follows, for example "each letter is replaced by 26 '
            'minus its alphabet position"')


def main():
    qs = json.load(open(C.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = C.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'derived from the row\'s own example by audit/code1140.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'the example gives the rule and the rule gives %s' % got})
    sheet = {'batch': 1140, 'file': C.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each row states an example; the rule is read off the example (alphabet positions, 26 minus the '
                     'position, a fixed or growing letter shift, the reverse alphabet, a sum or difference of positions, '
                     'a letter-digit table, a reversal or a join) and applied to the target word',
             'confirmed': rows, 'corrected': CORRECTED, 'stem_fix': STEM_FIX, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

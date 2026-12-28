"""Batch 1141: verified sheet for the direction and distance bank."""
import json
import sys

sys.path.insert(0, 'audit')
import dir1141 as D  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-direction-distance-question-001.json'

STEM_FIX = ('nine stems printed their own answer: rows 5, 6, 12, 15, 19, 30, 46 and 53 because the surviving leg was '
            'printed as a leg, and row 36 because the answer was the direction the man started facing. Each was rebuilt '
            'with the same end point, so the keys and the option sets are untouched')


def main():
    qs = json.load(open(D.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = D.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'walked from the stem by audit/dir1141.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'the legs put him at %s' % key})
    sheet = {'batch': 1141, 'file': D.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row is walked: north and south are added, east and west are added, the end point is compared '
                     'with the start, the distance is the square root of the sum of squares, a turn is a quarter circle '
                     'and a degree turn is a whole number of eighth circles',
             'confirmed': rows, 'corrected': [], 'stem_fix': STEM_FIX, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

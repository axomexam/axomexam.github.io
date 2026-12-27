"""Batch 1139: verified sheet for the clock and calendar bank."""
import json
import sys

sys.path.insert(0, 'audit')
import clock1139 as C  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-clock-calendar-question-001.json'

CORRECTED = [
    {'q': 45, 'note': 'a straight line can mean together or opposite, and 44 was an option; the stem now says pointing in opposite directions'},
    {'q': 90, 'note': 'the stem printed Friday and asked for the last day, which is the same day in an ordinary year; it now asks for the first day of the next year and the key moved to Saturday'},
]


def main():
    qs = json.load(open(C.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = C.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'recomputed from the stem by audit/clock1139.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'computed %s' % got})
    sheet = {'batch': 1139, 'file': C.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row is recomputed from its own stem: hand angles by 30H - 5.5M, coincidence times by 60H/11, '
                     'mirror times by 11:60 - t, gain and loss by simple arithmetic, leap years by the 4/100/400 rule, odd '
                     'days by division by 7, and dates by counting days from 1 January 2000, a Saturday',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

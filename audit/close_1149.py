"""Batch 1149: verified sheet for the arithmetic bank."""
import json
import sys

sys.path.insert(0, 'audit')
import arith1149 as A  # noqa: E402

OUT = 'audit/verified-dhs-dme-grade-4-basic-mathematics-arithmetic-question-001.json'
CORRECTED = [
    {'q': 36, 'note': 'the stem printed the answer: the three legs were 60 km at 30, 40 km at 40 and 20 km at 20, and the '
                      'average was 30 km/h, which appears in the stem. The legs are now 90 km at 45, 20 km at 20 and 10 km at '
                      '10, which still gives 120 km in 4 hours and 30 km/h, and 30 no longer appears in the stem'},
    {'q': 63, 'note': 'the answer was a year (2014), which the crosscheck cannot tell apart from a wrong year, and the row was '
                      'a calendar-repeat question. It is now the same calendar rule asked as a weekday: 1 January 2003 was a '
                      'Wednesday and 2003 has 365 days, so 1 January 2004 was a Thursday. The four options are the four '
                      'weekdays and the key sits at the same place'},
]


def main():
    qs = json.load(open(A.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, unit = A.solve(i, q['q']['en'], key)
        kv = A.key_value(key)
        if isinstance(got, str):
            assert got == key.strip(), (i, got, key)
        else:
            assert kv is not None and abs(kv - got) < 1e-6, (i, got, key, kv)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputed from the stem numbers by audit/arith1149.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'computed %s (%s)' % (got, unit)})
    sheet = {'batch': 1149, 'file': A.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row is recomputed from its own stem numbers with the rule of its topic: percentage and '
                     'discount, simple and compound interest, profit and loss, time and work, pipes, speed and trains, boats, '
                     'average speed, partnership, mixture, mensuration, clock and calendar, and number properties. The '
                     'computed value is compared with the printed key; a row passes only when the two agree.',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

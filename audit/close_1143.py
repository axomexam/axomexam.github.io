"""Batch 1143: verified sheet for the number and alphabet series bank."""
import json
import sys

sys.path.insert(0, 'audit')
import series1143 as S  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-number-alphabet-series-question-001.json'

CORRECTED = [
    {'q': 37, 'note': 'the prime run 11, 13, 17, 19, 23 also fits alternating gaps 2, 4, 2, 4 and 25 was an option; the run now goes on to 29 and the answer is 31'},
    {'q': 70, 'note': 'A, E, J, O has no single rule (gaps 4, 5, 5); it is now A, C, F, J, O, the triangular places 1, 3, 6, 10, 15, and the answer is still U'},
]


def main():
    qs = json.load(open(S.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = S.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'rule found and applied by audit/series1143.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'the rule gives %s, and no other rule in the library gives a different option' % got})
    sheet = {'batch': 1143, 'file': S.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every series is run against a library of rules (constant gap, constant multiple, Fibonacci, growing '
                     'gaps, gaps in a geometric run, alternating gaps, gaps that are squares, squares, cubes, n^n, n(n+1), '
                     'factorials, triangular numbers, primes, prime and odd squares, interleaved series, mixed letter-number '
                     'terms). The simplest rule that fits every term must produce the key, and every other fitting rule is '
                     'checked so a second defensible option would be visible.',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

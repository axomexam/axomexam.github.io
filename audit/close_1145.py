"""Batch 1145: verified sheet for the ranking and order bank."""
import json
import sys

sys.path.insert(0, 'audit')
import rank1145 as R  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-ranking-order-question-001.json'


def main():
    qs = json.load(open(R.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = R.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'recomputed from the stem by audit/rank1145.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'the stem gives %s' % got})
    sheet = {'batch': 1145, 'file': R.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'three counting formulas (total = top + bottom - 1; the other end = total - rank + 1; between = total - '
                     'left - right) and, for the comparison rows, the statements are turned into "better than" pairs, closed '
                     'transitively, and the asked place is read off the partial order. A place is accepted only when exactly '
                     'one person can hold it.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

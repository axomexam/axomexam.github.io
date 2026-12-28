"""Batch 1142: verified sheet for the mathematical-operations bank."""
import json
import sys

sys.path.insert(0, 'audit')
import ops1142 as O  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-mathematical-operations-question-001.json'


def main():
    qs = json.load(open(O.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = O.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': '%s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'recomputed from the stem by audit/ops1142.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'the expression works out to %s' % got})
    sheet = {'batch': 1142, 'file': O.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each stem states a swap of operators, or a plain expression, or a missing number. The swap is applied '
                     'once, left to right, and the new line is evaluated by BODMAS with exact fractions; a missing number is '
                     'found by solving the equation. No row was left unread.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

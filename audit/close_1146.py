"""Batch 1146: verified sheet for the syllogism bank."""
import json
import sys

sys.path.insert(0, 'audit')
import syllo1146 as S  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-syllogism-question-001.json'


def main():
    qs = json.load(open(S.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = S.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'venn: %s' % q['explanation']['en'],
                     'source': {'title': 'all regions of the two or three terms enumerated by audit/syllo1146.py',
                                'url': '', 'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': '%d model(s) satisfy the premises; the conclusion was checked in every one' % n['models']})
    sheet = {'batch': 1146, 'file': S.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'each term is a set and each premise a condition on the regions of the Venn diagram: "all X are Y" '
                     'empties X outside Y and keeps X non-empty, "no X is Y" empties X inside Y, "some X are Y" keeps X inside '
                     'Y non-empty, "some X are not Y" keeps X outside Y non-empty. Every assignment of the regions is tried; '
                     'the conclusion counts as valid only when it holds in every assignment that satisfies the premises, and '
                     'invalid rows keep the first assignment that breaks it.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

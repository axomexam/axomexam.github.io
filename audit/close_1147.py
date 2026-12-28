"""Batch 1147: verified sheet for the Venn diagram bank."""
import json
import sys

sys.path.insert(0, 'audit')
import venn1147 as V  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-venn-diagrams-question-001.json'


def main():
    qs = json.load(open(V.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, kind, n = V.solve(i, q['q']['en'], q['options'], key)
        assert got == key, (i, got, key)
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'venn %s: %s' % (kind, q['explanation']['en']),
                     'source': {'title': 'recounted from the stem numbers by audit/venn1147.py', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_computation',
                     'note': 'union = a + b - both; neither = total - union; only = a - both; exactly one = a + b - 2 both'
                             if kind == 'two' else
                             'union = a + b + c - pairs + all three; exactly one = a + b + c - 2 pairs + 3 all three; '
                             'exactly two = pairs - 3 all three; at least two = pairs - 2 all three'})
    sheet = {'batch': 1147, 'file': V.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every count in the stem is read in order (total, then one count per set, then one per pair, then the '
                     'all-three figure) and the asked region is computed from the inclusion-exclusion formulas. Two-set rows '
                     'use union = a + b - both, neither = total - union, only = a - both and exactly one = a + b - 2 both; '
                     'three-set rows use union = a + b + c - pairs + all three, exactly one = a + b + c - 2 pairs + 3 all three, '
                     'exactly two = pairs - 3 all three and at least two = pairs - 2 all three.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

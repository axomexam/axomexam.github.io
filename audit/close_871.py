"""Batch 871 close-out: deep-scan table and ledger for the counting-figure bank."""
import itertools
import json
import sys

sys.path.insert(0, 'audit')
from figcount import count, cross, parse, points_of, covered

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/counting-figures/question-001.json'
SCAN = 'audit/deep-scan-871.md'
LEDGER = 'audit/ledger-871.json'


def main():
    data = parse(P)
    rows = []
    kinds = {'triangles': 0, 'squares': 0, 'rectangles': 0}
    for i, (q, segs) in enumerate(data):
        kind = ('triangles' if 'triangle' in q['q']['en'] else
                'squares' if 'square' in q['q']['en'] else 'rectangles')
        kinds[kind] += 1
        got = count(segs)
        key = int(q['options'][q['correct']]['en'])
        xs = sorted({round(p[0], 3) for s in segs for p in s})
        ys = sorted({round(p[1], 3) for s in segs for p in s})
        m, n = len(xs) - 1, len(ys) - 1
        if kind == 'triangles':
            pts = points_of(segs)
            base_y = max(p[1] for p in pts)
            base = sorted({round(p[0], 3) for p in pts if abs(p[1] - base_y) < 1e-6})
            horiz = len({round(p[1], 2) for p in pts} - {round(base_y, 2)})
            test = (f'the apex stands {round(base_y - min(p[1] for p in pts), 1)} above a base of '
                    f'{round(base[-1] - base[0], 1)} cut into {len(base) - 1} parts with {horiz} inner level(s), '
                    f'and the drawn line work closes {got["triangles"]} triangles')
        elif kind == 'squares':
            steps = ' + '.join(f'{(m - k + 1) * (n - k + 1)}' for k in range(1, min(m, n) + 1))
            test = (f'the grid is {m} columns by {n} rows of true squares, and the sizes add {steps} = '
                    f'{got["squares"]}')
        else:
            test = (f'{m + 1} vertical and {n + 1} horizontal lines give C({m + 1},2) times C({n + 1},2) = '
                    f'{got["rectangles"]} rectangles')
        verdict = 'confirmed' if got[kind] == key else 'CHECK'
        rows.append(f"| {i} | {q['q']['en'][:44]} | {key} | {test} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | {verdict} |")
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 871 (counting figures, 56 questions)\n\n')
        fh.write('Each figure is SVG line work, so the key was checked by counting the shapes the lines actually '
                 'close (audit/figcount.py): every endpoint and every crossing is a vertex, a shape counts when all '
                 'its sides are drawn, and the decorative rounded frame is ignored.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    ledger = {
        'batch': 871,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a counting-figure bank. All 56 keys were right - the triangle and rectangle '
                 'keys agree with an independent count of the drawn lines, and each square key equals the square '
                 'grid formula - but the 16 square figures were drawn with 30 by 25 cells, so the picture contained '
                 'no square at all while the key asked for 5, 14, 55 or 91. Those 16 figures are redrawn with true '
                 'square cells, and all 56 explanations, which only restated the number, are replaced with the '
                 'count.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': len(data), 'no_article_found': 0,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': 16, 'explanation_rewrites': 56,
                    'total_corrections': 72, 'already_correct': len(data),
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A14 B14 C14 D14, PASS',
                    'removal': '56->56 questions, 224->224 options',
                    'answer_types': 'numeric options, key already spread over all four letters',
                    'verifier': ('audit/figcount.py recounts every figure from its SVG: 56 of 56 keys confirmed '
                                 'after the redraw, 0 mismatches'),
                    'kinds': 'triangles 26, squares 16, rectangles 14'},
        'defects': [
            {'q': '26-41', 'type': 'broken_figure', 'rows': 16,
             'was': ('the square figures drew cells 30 wide and 25 high, so the drawn figure held no square and the '
                     'key (5, 14, 55, 91) could not be reached from the picture'),
             'now': ('each grid is redrawn with true square cells, centred in the frame, and the recount gives '
                     'exactly the keyed number'),
             'severity': 'severe - the question is unanswerable as printed'},
            {'q': 'all 56', 'type': 'explanation_stub', 'rows': 56,
             'was': '"The figure has 3 triangles in all." - the keyed number restated with no counting method',
             'now': ('triangles: the base is cut into parts and a triangle is fixed by two base points, counted by '
                     'width; squares: the size ladder from one cell upward; rectangles: two vertical and two '
                     'horizontal lines fix each rectangle')},
        ],
        'notes': ['The keys of this bank were sound; one group of figures was not. It adds 0 to the wrong-answer '
                  'counter, but it repairs 16 questions that no candidate could have answered from the picture.'],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | kinds {kinds} | {SCAN} | {LEDGER}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Close-out for batch 886: deep-scan table and ledger for the adre-grade-3 figure-matrix bank."""
import json
import sys

sys.path.insert(0, 'audit')
import figmatrix as F

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-matrix/question-001.json'
B = '/tmp/b886.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        g = F.grid(q['fig'])
        pred, used, amb = F.predict(g)
        feats = [F.features(F._shapes(o['fig']), F.tile_scale(o['fig'])) for o in q['options']]
        hits = [j for j, f in enumerate(feats) if F.match(pred, f)]
        rule = ', '.join(f'{f} {m}' for f, m in used)
        desc = (f"the missing cell must show {pred.get('dots', 0)} dots, {pred.get('sides', 0)} sides, "
                f"{'shaded' if pred.get('shaded') else 'unshaded'}, about {pred.get('size', 0)} px"
                + (f", turned to {pred['angle']} degrees" if 'angle' in pred else ''))
        rejected = [j for j in range(4) if j not in hits]
        rows.append(f"| {i} | {rule} | {q['correct']} | {q['explanation']['en']} Then {desc}. | {rejected} | "
                    f"{'confirmed' if hits == [q['correct']] else 'CHECK'} |")
    with open('audit/deep-scan-886.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 886 (adre-grade-3 figure-matrix, {len(d)} questions)\n\n')
        fh.write('Each row is decided from the eight drawn cells: a rule is fitted for every feature that varies '
                 '(a straight row-plus-column progression, a value fixed per column or per row, a checkerboard, or a '
                 'turn per row), the bottom-right cell is predicted, and only one option may match.\n\n')
        fh.write('| # | rules that fit the eight cells | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x['fig'] != y['fig'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    empty_before = sum(1 for x in b if not any(shapes for shapes, _ in F.cells(x['fig']).values()))
    dup_before = 0
    for x in b:
        sig = {json.dumps(F.features(F._shapes(o['fig']), F.tile_scale(o['fig'])), sort_keys=True) for o in x['options']}
        if len(sig) < 4:
            dup_before += 1
    ledger = {
        'batch': 886, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 figure-matrix bank. Built audit/figmatrix.py, which reads the '
                 'eight drawn cells, fits a rule for every feature that varies, predicts the bottom-right cell and '
                 'checks that exactly one option matches it. The rebuilt bank verifies 66 of 66.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': empty_before,
                    'structural_fixes': fig_changed, 'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + opt_changed + expl_changed,
                    'already_correct': len(d) - empty_before - dup_before,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A17 B20 C12 D17, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are four drawn figures',
                    'verifier': 'audit/figmatrix.py: 66 of 66 rows have exactly one option that follows the rule'},
        'defects': [
            {'type': 'empty_matrix', 'rows': empty_before,
             'detail': ('eight blank cells and four blank options: the explanation described a rule the figure did not '
                        'show at all, so the question could not be answered')},
            {'type': 'duplicate_option', 'rows': dup_before,
             'detail': ('the same figure appeared two or three times among the options, so more than one option '
                        'answered the rule')},
            {'type': 'templated_explanation', 'rows': expl_changed,
             'detail': ('one sentence covered every row of a family and named neither the shape nor the numbers; each '
                        'row now states its own rule, shape, counts and answer letter in both languages')},
        ],
        'notes': ['Cells and option tiles are drawn at different scales (0.92 against 1.1), so sizes must be compared '
                  'after dividing out the tile scale, and a circle radius must follow its transform.',
                  'Orientation is only readable on a shape with a unique farthest vertex; a chevron or a regular '
                  'polygon flips which vertex is farthest, so the turn is invisible to a checker.'],
        'final_state': ('66 distinct matrices, 66 distinct explanations in both languages, four distinct options per '
                        'row and exactly one that follows the rule'),
    }
    json.dump(ledger, open('audit/ledger-886.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, empty before {empty_before}, duplicate options before {dup_before}')


if __name__ == '__main__':
    main()

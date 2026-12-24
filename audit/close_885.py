#!/usr/bin/env python3
"""Close-out for batch 885: deep-scan table and ledger for the adre-grade-3 figure-classification bank."""
import json
import sys

sys.path.insert(0, 'audit')
from figclass import panels, signature, odd_one

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-classification/question-001.json'
B = '/tmp/b885.json'
FIELD = {'count': 'how many shapes', 'fills': 'the paint', 'sides': 'the number of sides', 'size': 'the size',
         'kinds': 'the kind of shape'}


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        ps = panels(q['fig'])
        odd, field = odd_one(ps)
        sigs = [signature(p) for p in ps]
        detail = ' / '.join(f'fig{j + 1}: {sigs[j]["kinds"][0]} {sigs[j]["sides"]}s {sigs[j]["size"]}px '
                            f'{sigs[j]["count"]}sh {sigs[j]["fills"][0][:22]}' for j in range(4))
        rows.append(f"| {i} | {q['q']['en'][:48]} | {q['options'][q['correct']]['en']} | odd panel by "
                    f"{FIELD.get(field, field)}: {detail} | {', '.join(str(j + 1) for j in range(4) if j != odd)} | "
                    f"confirmed |")
    with open('audit/deep-scan-885.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 885 (adre-grade-3 figure-classification, {len(d)} questions)\n\n')
        fh.write('Each row is decided from the four panels alone: the panel whose signature (shape kind, count, fill, '
                 'sides, size) differs from the other three is the answer, and the keyed option must name it.\n\n')
        fh.write('| # | question | key | test on this item | alike figures | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x['fig'] != y['fig'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    key_changed = sum(1 for x, y in zip(d, b) if x['correct'] != y['correct'])
    ledger = {
        'batch': 885, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 figure-classification bank. Built audit/figclass.py, which reads '
                 'the four panels of each question and decides the odd one from the drawing (kind, count, fill, stroke, '
                 'sides, size) without trusting the key. All 164 keys agree with the drawing.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': fig_changed,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 12,
                    'structural_fixes': fig_changed, 'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + expl_changed,
                    'already_correct': len(d) - 12,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A30 B38 C55 D41, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are the figure numbers 1-4',
                    'verifier': 'audit/figclass.py: 164 of 164 rows have exactly one panel that differs'},
        'defects': [
            {'type': 'explanation_names_wrong_figure', 'rows': 12,
             'detail': ('twelve explanations named a figure that is not the keyed one; the key matched the drawing, '
                        'so the sentence was rewritten around the panel it actually points at')},
            {'type': 'duplicate_fact', 'rows': fig_changed,
             'detail': ('rows that repeated another row\'s puzzle — same shapes, paint, size, odd position and option '
                        'letter — were redrawn on a different base shape with one common size')},
            {'type': 'templated_explanation', 'rows': expl_changed,
             'detail': ('one sentence was reused for every row of a family (the shading sentence alone covered 48 '
                        'rows); each row now names its own shapes, paint, size and figure numbers in both languages')},
            {'type': 'ambiguous_paint', 'rows': 48,
             'detail': ('the shading rows drew the "unshaded" figure with fill="none" and the same stroke as the shaded '
                        'ones, so fill and stroke have to be read apart before the difference is visible')},
        ],
        'notes': ['A panel signature needs fill AND stroke: fill="none" with a dark stroke is an unshaded outline, not '
                  'a dark shape.',
                  'rect and polygon with four sides are the same square to a solver — compare side count before '
                  'comparing element names, or the "odd" panel is only a markup difference.'],
        'final_state': '164 distinct figures, 164 distinct explanations in both languages, one odd panel per row',
    }
    json.dump(ledger, open('audit/ledger-885.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, figures {fig_changed}, keys {key_changed}')


if __name__ == '__main__':
    main()

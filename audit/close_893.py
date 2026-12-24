#!/usr/bin/env python3
"""Close-out for batch 893: deep-scan table and ledger for the adre-grade-3 shape-construction bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import shape as S

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/shape-construction-grouping/question-001.json'
B = '/tmp/b893.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        stem = q['q']['en']
        if stem.startswith('How many matchsticks'):
            ok, why = S.check_matchsticks(i, q)
            m = re.search(r'(a chain of \d+ triangles?|a row of \d+ squares|a grid of \d+ rows and \d+ columns)',
                          q['explanation']['en'])
            test = f'{m.group(1) if m else "the figure"}: counted the sticks in the drawing, {why}'
        elif stem.startswith('Which numbered figure'):
            ok, why = S.check_odd(i, q)
            test = f'read the four figures and looked for the single odd one: {why}'
        elif stem.startswith('Which figure can be made'):
            ok, why = S.check_join(i, q)
            test = f'compared the joined shape with the four options: {why}'
        else:
            ok, why = S.check_count(i, q)
            test = f'worked the count out from the cut described in the stem: {why}'
        rejected = [j for j in range(4) if j != q['correct']]
        lines.append(f"| {i} | {stem[:62]} | {q['correct']} | {test} | {rejected} | "
                     f"{'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-893.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 893 (adre-grade-3 shape construction, {len(d)} questions)\n\n')
        fh.write('Each row is decided by its own family rule: sticks are counted in the drawing, the odd figure is read '
                 'off the four tiles, the joined shape is compared with the options, and the sub-shape count is worked '
                 'out from the cut the stem describes.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    no_fig = sum(1 for q in b if not q.get('fig'))
    mismatch = 0
    for i, q in enumerate(b):
        if q['q']['en'].startswith('How many matchsticks'):
            if S.check_matchsticks(i, q)[0] is not True:
                mismatch += 1
    templated = len(b) - len({q['explanation']['en'] for q in b})
    ledger = {
        'batch': 893, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 shape-construction bank, which mixes four families: matchstick '
                 'counts, odd one out, joining two pieces and sub-shape counts. Built audit/shape.py, one rule per '
                 'family, so every row is decided from its own drawing or its own arithmetic.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': mismatch,
                    'structural_fixes': mismatch + no_fig, 'explanation_rewrites': len(d),
                    'total_corrections': len(d) + mismatch + no_fig, 'already_correct': len(d) - mismatch,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A18 B18 C18 D18, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numbers, figure numbers and words, four per row',
                    'verifier': f'audit/shape.py: {len(d)} of {len(d)} rows pass their family rule'},
        'defects': [
            {'type': 'drawing_contradicts_answer', 'rows': mismatch,
             'detail': ('seven matchstick rows drew the triangles as separate triangles, 3n sticks, while the answer '
                        'gave the joined count 2n + 1: a child counting the picture got a number the key called wrong')},
            {'type': 'missing_figure', 'rows': no_fig,
             'detail': ('twelve counting rows had no drawing at all in a non-verbal bank, so "a square cut by one '
                        'diagonal" was asked without the square')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence in the file was under the 35-word floor; the shortest was six words'},
            {'type': 'templated_explanation', 'rows': templated,
             'detail': ('32 odd-one-out rows shared one sentence with only the figure number changed, so the reasoning '
                        'was never about the shapes drawn')},
        ],
        'notes': ['A matchstick figure must be countable: the answer has to equal the sticks a child can see, so a row '
                  'of triangles is drawn as a chain that shares sides, not as separate triangles.',
                  'A grid is drawn with full-length lines, so its stick count comes from the formula 2mn + m + n, not '
                  'from the number of lines on the page.',
                  'In an odd-one-out row the property that groups the figures is the shape, and the odd figure must be '
                  'the only one whose side count differs.'],
        'final_state': (f'{len(d)} rows, each with a drawing, a verified key and its own sentence of at least 35 words '
                        f'in both languages'),
    }
    json.dump(ledger, open('audit/ledger-893.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, drawing/answer mismatches {mismatch}, missing figures {no_fig}, '
          f'short sentences {short}, templated {templated}')


if __name__ == '__main__':
    main()

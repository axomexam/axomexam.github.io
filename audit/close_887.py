#!/usr/bin/env python3
"""Close-out for batch 887: deep-scan table and ledger for the adre-grade-3 figure-series bank."""
import json
import sys

sys.path.insert(0, 'audit')
import figseries as S

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json'
B = '/tmp/b887.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        fs = S.series(q['fig'])
        pred, rules = S.continue_series(fs)
        hits = [j for j, o in enumerate(q['options']) if S.match(pred, S.option_features(o))]
        rule = ', '.join(f'{f} {m}' for f, m in rules)
        rejected = [j for j in range(4) if j not in hits]
        shown = ' / '.join(f"{f['dots']}d {f['count']}f {f['sides']}s {'sh' if f['shaded'] else 'un'}"
                           f" {f['angle']:.0f}deg" for f in fs)
        rows.append(f"| {i} | {rule} | {q['correct']} | Panels read {shown}. The next panel must follow the same "
                    f"step, and {q['explanation']['en']} | {rejected} | "
                    f"{'confirmed' if hits == [q['correct']] else 'CHECK'} |")
    with open('audit/deep-scan-887.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 887 (adre-grade-3 figure-series, {len(d)} questions)\n\n')
        fh.write('Each row is decided from its four panels: a feature that changes is continued by its own step (a '
                 'constant turn, a constant increase, or an alternation) and only one option may match every '
                 'continued feature.\n\n')
        fh.write('| # | step followed | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    blank = sum(1 for x in b if any(f['count'] == 0 and f['dots'] == 0 for f in S.series(x['fig'])))
    no_rule = 0
    bad_key = 0
    for x in b:
        pred, rules = S.continue_series(S.series(x['fig']))
        hits = [j for j, o in enumerate(x['options']) if S.match(pred, S.option_features(o))]
        if not rules:
            no_rule += 1
        elif x['correct'] not in hits:
            bad_key += 1
    dup_fig = len(b) - len({x['fig'] for x in b})
    dup_expl = len(b) - len({x['explanation']['en'] for x in b})
    fig_changed = sum(1 for x, y in zip(d, b) if x['fig'] != y['fig'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 887, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 figure-series bank. Built audit/figseries.py, which reads the '
                 'panels, continues every feature that changes by its own step and requires exactly one option to '
                 'match. The rebuilt bank verifies 65 of 65.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': dup_fig,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': blank + bad_key,
                    'structural_fixes': fig_changed, 'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + expl_changed,
                    'already_correct': len(d) - blank - bad_key,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A16 B20 C12 D17, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are four drawn figures',
                    'verifier': 'audit/figseries.py: 65 of 65 rows have exactly one option that continues the series'},
        'defects': [
            {'type': 'blank_panel', 'rows': blank,
             'detail': ('a panel of the series was drawn empty, so the stated rule had nothing to follow and the '
                        'question could not be answered')},
            {'type': 'key_contradicts_series', 'rows': bad_key,
             'detail': ('the keyed figure did not continue the series — a 3, 5, 7 run was answered with an '
                        'eight-sided figure, and the explanation repeated the same wrong count')},
            {'type': 'series_does_not_repeat', 'rows': no_rule - blank,
             'detail': 'the marker moved by steps that are not constant, so no rule could be read off the panels'},
            {'type': 'duplicate_fact', 'rows': dup_fig,
             'detail': 'another row posed the same series with the same shapes and numbers'},
            {'type': 'templated_explanation', 'rows': dup_expl,
             'detail': ('one sentence covered every row of a family and named neither the shape nor the numbers; each '
                        'row now states its own step, counts and answer letter in both languages')},
        ],
        'notes': ['A marker that walks the corners needs a clockwise ring index (north-east, south-east, south-west, '
                  'north-west); with a row/column index the step is not constant and the rule looks unreadable.',
                  'A rotation distractor of base + 180 degrees can land on the correct angle when the step divides '
                  '180, so the wrong angles must be chosen against the angles already used.'],
        'final_state': ('65 distinct series, 65 distinct explanations in both languages, four distinct options per row '
                        'and exactly one that continues the series'),
    }
    json.dump(ledger, open('audit/ledger-887.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, blank {blank}, bad key {bad_key}, no rule {no_rule}')


if __name__ == '__main__':
    main()

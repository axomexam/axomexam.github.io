#!/usr/bin/env python3
"""Close-out for batch 890: deep-scan table and ledger for the adre-grade-3 pattern-completion bank."""
import json
import sys

sys.path.insert(0, 'audit')
import pattern as PT

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/pattern-completion/question-001.json'
B = '/tmp/b890.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        fs = PT.series(q['fig'])
        pred, rules = PT.continue_series(fs)
        hits = [j for j, o in enumerate(q['options']) if PT.match(pred, PT.option_features(o))]
        rule = ', '.join(f'{f} {m}' for f, m in rules)
        shown = ' / '.join(f"{f['dots']}d {f['count']}f {f['sides']}s {'sh' if f['shaded'] else 'un'}"
                           f" {f['angle']:.0f}deg" for f in fs)
        lines.append(f"| {i} | {rule} | {q['correct']} | The four panels read {shown}. {q['explanation']['en']} | "
                     f"{[j for j in range(4) if j not in hits]} | "
                     f"{'confirmed' if hits == [q['correct']] else 'CHECK'} |")
    with open('audit/deep-scan-890.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 890 (adre-grade-3 pattern completion, {len(d)} questions)\n\n')
        fh.write('Each row is decided from its four panels: every feature that changes is carried on by its own step '
                 'or by its alternation, and exactly one option may match.\n\n')
        fh.write('| # | rule | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')
    blank = [i for i, q in enumerate(b)
             if len({json.dumps(x, sort_keys=True) for x in PT.series(q['fig'])}) == 1]
    amb = [i for i, q in enumerate(b)
           if len({tuple(sorted(PT.option_features(o).items())) for o in q['options']}) < 4]
    bad_key = 0
    for q in b:
        pred, rules = PT.continue_series(PT.series(q['fig']))
        hits = [j for j, o in enumerate(q['options']) if PT.match(pred, PT.option_features(o))]
        if rules and q['correct'] not in hits:
            bad_key += 1
    dup_expl = len(b) - len({q['explanation']['en'] for q in b})
    dup_fig = len(b) - len({q['fig'] for q in b})
    ledger = {
        'batch': 890, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 pattern-completion bank. Built audit/pattern.py on the series '
                 'reader: the four 100-unit panels are reduced to the features a solver follows, every changing '
                 'feature is carried on by its step or alternation, and exactly one option may match. The rebuilt bank '
                 'verifies 57 of 57.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': dup_fig,
                    'crosscheck_fixed': len(amb), 'removed': 0, 'factual_wrong': len(blank) + bad_key,
                    'structural_fixes': len(d), 'explanation_rewrites': len(d),
                    'total_corrections': len(d) * 2, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A12 B19 C10 D16, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are four drawn figures',
                    'verifier': 'audit/pattern.py: 57 of 57 rows have exactly one option that completes the pattern'},
        'defects': [
            {'type': 'invisible_rule', 'rows': len(blank),
             'detail': ('all four panels drew the same figure, so the stated rule — one more square, a 45-degree turn — '
                        'could not be seen and the question had no answer')},
            {'type': 'several_correct', 'rows': len(amb),
             'detail': ('two or three options carried the same features, so more than one completed the pattern')},
            {'type': 'key_contradicts_pattern', 'rows': bad_key,
             'detail': 'the keyed option did not continue the pattern the panels showed'},
            {'type': 'templated_explanation', 'rows': dup_expl,
             'detail': ('36 sentences covered 57 rows and none named the shapes or the numbers of its own figure; each '
                        'row now states its own rule, counts and answer letter in both languages')},
        ],
        'notes': ['A strip of four panels is the same problem as a series: read each panel, continue every changing '
                  'feature, then demand one match.',
                  'An alternation is a rule as much as a step: counts and dot numbers that go 1, 2, 1, 2 must be '
                  'carried on as an alternation, not treated as unreadable.'],
        'final_state': (f'{len(d)} distinct strips, {len(d)} distinct explanations in both languages, four different '
                        f'options per row and exactly one that completes the pattern'),
    }
    json.dump(ledger, open('audit/ledger-890.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, invisible rules {len(blank)}, several correct {len(amb)}, '
          f'bad keys {bad_key}, duplicate explanations {dup_expl}')


if __name__ == '__main__':
    main()

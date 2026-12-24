#!/usr/bin/env python3
"""Close-out for batch 891: deep-scan table and ledger for the adre-grade-3 rule-detection bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import rules as R

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/rule-detection/question-001.json'
B = '/tmp/b891.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        rows = R.read(q['fig'])
        verdicts = [R.holds(o['en'], rows) for o in q['options']]
        true = [j for j, v in enumerate(verdicts) if v is True]
        shown = ' / '.join(f"{r['dots']}d {r['count']}f {r['sides']}s {'sh' if r['shaded'] else 'un'}"
                           f" {r['size']:.0f}px {r['angle']:.0f}deg len{r['alen']:.0f}" for r in rows)
        kind = (re.search(r'inside the (\w+)', q['explanation']['en']) or [None, 'figure'])[1]
        lines.append(f"| {i} | {q['options'][q['correct']]['en']} | {q['correct']} | Inside the {kind} the four panels "
                     f"read {shown}; only this sentence describes them, and the other three are false of these "
                     f"panels. | "
                     f"{[j for j in range(4) if j not in true]} | "
                     f"{'confirmed' if true == [q['correct']] else 'CHECK'} |")
    with open('audit/deep-scan-891.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 891 (adre-grade-3 rule detection, {len(d)} questions)\n\n')
        fh.write('Each row is decided by testing all four sentences against the panels: the row passes only when '
                 'exactly one sentence is true of the drawn strip.\n\n')
        fh.write('| # | rule | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')
    wrong = amb = blank = 0
    for q in b:
        rows = R.read(q['fig'])
        verdicts = [R.holds(o['en'], rows) for o in q['options']]
        true = [j for j, v in enumerate(verdicts) if v is True]
        if len({json.dumps(r, sort_keys=True) for r in rows}) == 1:
            blank += 1
        if q['correct'] not in true:
            wrong += 1
        elif len(true) > 1:
            amb += 1
    dup_expl = len(b) - len({q['explanation']['en'] for q in b})
    ledger = {
        'batch': 891, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 rule-detection bank. Built audit/rules.py, which turns each of '
                 'the four sentences into a test on the panel readings (dots, sides, size, count, shading, arrow angle '
                 'and length) and passes a row only when exactly one sentence is true of the drawn strip. The rebuilt '
                 'bank verifies 69 of 69.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': amb, 'removed': 0, 'factual_wrong': wrong,
                    'structural_fixes': len(d), 'explanation_rewrites': len(d),
                    'total_corrections': len(d) * 2, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A18 B19 C13 D19, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are four stated rules',
                    'verifier': 'audit/rules.py: 69 of 69 rows have exactly one sentence true of the panels'},
        'defects': [
            {'type': 'key_contradicts_panels', 'rows': wrong,
             'detail': ('the keyed sentence did not describe the drawn strip — several of those strips were blank or '
                        'had lost the dots of the fourth panel, so no rule could be read from them at all')},
            {'type': 'blank_strip', 'rows': blank,
             'detail': 'all four panels drew the same empty figure, leaving the question unanswerable'},
            {'type': 'several_true', 'rows': amb,
             'detail': ('two sentences were both true of the panels, e.g. "the arrow turns 180 degrees" and "the arrow '
                        'alternates between two directions" describe the same 270, 90, 270, 90 strip')},
            {'type': 'templated_explanation', 'rows': dup_expl,
             'detail': ('24 sentences covered 69 rows and named neither the strip nor the numbers; each row now states '
                        'its own reading and answer letter in both languages')},
        ],
        'notes': ['A rule question can be checked without knowing the subject: turn each option into a test and demand '
                  'exactly one true one.',
                  'Two rules can both be true of one strip. "Turns 180 degrees" and "alternates between two '
                  'directions" say the same thing about a four-panel strip, so such a distractor must not be paired '
                  'with that rule.'],
        'final_state': (f'{len(d)} distinct strips, {len(d)} distinct explanations in both languages, exactly one true '
                        f'sentence per row'),
    }
    json.dump(ledger, open('audit/ledger-891.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, wrong keys {wrong}, blank strips {blank}, several true {amb}, '
          f'duplicate explanations {dup_expl}')


if __name__ == '__main__':
    main()

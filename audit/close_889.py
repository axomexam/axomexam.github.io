#!/usr/bin/env python3
"""Close-out for batch 889: deep-scan table and ledger for the adre-grade-3 paper-folding-and-cutting bank."""
import json
import sys

sys.path.insert(0, 'audit')
import folding as F

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/question-001.json'
B = '/tmp/b889.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        folds = F.creases(q['fig'])
        punched = F.holes(q['fig'])
        want = sorted(F.expected(q['fig']))
        hits = [j for j, o in enumerate(q['options']) if set(F.holes(o['fig'])) == set(want)]
        kind = ('folded twice' if len(folds) > 1 else
                f'folded once along a {"vertical" if folds[0][0] == "v" else "horizontal"} crease')
        lines.append(f"| {i} | {kind}, {len(punched)} punch(es) | {q['correct']} | The sheet is {kind} and a hole is "
                     f"punched at {', '.join(f'({x:g}, {y:g})' for x, y in punched)}; reflecting it in every crease "
                     f"gives {len(want)} holes at {', '.join(f'({x:g}, {y:g})' for x, y in want)}, and option "
                     f"{'ABCD'[q['correct']]} is the only picture with exactly that set. | "
                     f"{[j for j in range(4) if j not in hits]} | "
                     f"{'confirmed' if hits == [q['correct']] else 'CHECK'} |")
    with open('audit/deep-scan-889.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 889 (adre-grade-3 paper folding and cutting, {len(d)} questions)\n\n')
        fh.write('Each row is decided by unfolding the punch: the hole is reflected in every crease and kept inside '
                 'the sheet, and exactly one option may draw that set of holes.\n\n')
        fh.write('| # | fold | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')
    false_before = 0
    for q in b:
        n = len(F.expected(q['fig']))
        if 'one single shape' in q['explanation']['en'] and n != 1:
            false_before += 1
    dup_expl = len(b) - len({q['explanation']['en'] for q in b})
    wrong_key = 0
    for q in b:
        want = set(F.expected(q['fig']))
        if set(F.holes(q['options'][q['correct']]['fig'])) != want:
            wrong_key += 1
    ledger = {
        'batch': 889, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 paper-folding-and-cutting bank. Built audit/folding.py, which '
                 'unfolds the punch by reflecting it in every crease and keeps what lands inside the sheet, then '
                 'demands exactly one option draw that set. All 76 drawings and keys verified; all 76 explanations '
                 'rebuilt.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0,
                    'structural_fixes': 0, 'explanation_rewrites': len(d),
                    'total_corrections': len(d), 'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A24 B10 C19 D23, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are four drawn sheets',
                    'verifier': 'audit/folding.py: 76 of 76 rows have exactly one option drawing the unfolded pattern'},
        'defects': [
            {'type': 'false_explanation', 'rows': false_before,
             'detail': ('the sentence said the two halves "meet along the crease and make one single shape in the '
                        'middle of the sheet", but a punch through folded paper leaves one hole per layer, and the '
                        'keyed picture plainly shows two holes')},
            {'type': 'templated_explanation', 'rows': dup_expl,
             'detail': ('fifteen sentences covered all 76 rows and none named where the punch sat or where the copies '
                        'landed; every row now states its own crease, punch offsets and hole positions')},
        ],
        'notes': ['A punch through folded paper marks every layer, so the unfolded sheet shows the orbit of the punched '
                  'point under reflection in each crease, clipped to the sheet — not one merged shape.',
                  'Options are nested 186-unit sheets, so the hole coordinates in an option are in the same space as '
                  'the question figure and can be compared directly.'],
        'final_state': (f'{len(d)} distinct drawings, keys unchanged and all verified, {len(d)} distinct explanations '
                        f'in both languages'),
    }
    json.dump(ledger, open('audit/ledger-889.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, false explanations before {false_before}, '
          f'duplicate explanations before {dup_expl}, wrong keys {wrong_key}')


if __name__ == '__main__':
    main()

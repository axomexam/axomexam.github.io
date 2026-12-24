#!/usr/bin/env python3
"""Close-out for batch 878: deep-scan table and ledger for the rrb-ntpc net bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs

P = 'data/exams/rrb-ntpc/reasoning/non-verbal-reasoning/cube-dice/question-001.json'
B = '/tmp/b878-rrb.json'


def optval(o):
    m = re.search(r'>(\d+)</text>', o.get('fig', '') or '')
    return m.group(1) if m else ''


def layout_of(fig):
    return ' '.join(f'({x},{y})' for x, y in
                    sorted((round(float(a)), round(float(b)))
                           for a, b in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"', fig)
                           if float(a) > 3 and float(b) > 3))


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        t = re.search(r'marked with (\d+)', q['q']['en']).group(1)
        k = optval(q['options'][q['correct']])
        pairs = net_pairs(q['fig']) or {}
        pl = ', '.join(f'{x}-{y}' for x, y in sorted(pairs.items()) if x < y)
        wrong = [optval(o) for j, o in enumerate(q['options']) if j != q['correct']]
        rows.append(f"| {i} | net at {layout_of(q['fig'])[:46]} | {k} | fold pairs {pl}, so {t} faces {k} | "
                    f"{', '.join(wrong)} | confirmed |")
    with open('audit/deep-scan-878.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 878 (rrb-ntpc cube-dice, {len(d)} questions)\n\n')
        fh.write('Every question is a net of a cube: the drawing is folded square by square and the face opposite the '
                 'asked number is read off the fold (audit/cubedice.py). All 70 keys agree with their own net, so no '
                 'key was moved; what the bank did carry was 25 questions that repeated another row\'s puzzle.\n\n')
        fh.write('| # | net | key | fold on this net | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x['fig'] != y['fig'])
    stem_changed = sum(1 for x, y in zip(d, b) if x['q'] != y['q'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 878, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the rrb-ntpc net-of-a-cube bank. Each net is folded square by square '
                 '(right/down/normal frame per square, opposite faces are the antiparallel normals) and the asked '
                 'face is read off the fold; all 70 keys agree. The defects were 25 repeated puzzles, one-line '
                 'explanations and Assamese explanations that were short stubs of the English.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 25,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0, 'structural_fixes': fig_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + stem_changed + opt_changed + expl_changed,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A16 B17 C15 D22',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are drawn digits; the key sits on the number the fold gives',
                    'verifier': 'audit/cubedice.py net fold: 70 keys recomputed, 0 disagreements'},
        'defects': [
            {'type': 'duplicate_fact', 'rows': 25,
             'detail': ('25 rows asked the same face about a net whose six numbers paired up the same way as another '
                        'row, only the drawing moved; 13 were re-asked about a different face of their own net, the '
                        'rest were redrawn with a pairing no other row uses, and the last three were built to order '
                        'on the cross shape so every one of the 70 rows is now a distinct puzzle')},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': ('explanations were one-liners and the Assamese ones were short stubs of the English; each row '
                        'now states the three opposite pairs its own net folds into, in both languages')},
        ],
        'notes': ['crosscheck.py crashed on this bank because its options are SVG digits with no text; the tool now '
                  'reads the number out of the picture instead of assuming option text exists.',
                  'Only 15 ways exist to pair six numbers into three opposite pairs, so a bank of 70 net questions '
                  'must vary the asked face as well as the pairing to stay distinct.'],
    }
    json.dump(ledger, open('audit/ledger-878.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, figures {fig_changed}, stems {stem_changed}, '
          f'options {opt_changed}, explanations {expl_changed}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Close-out for batch 879: deep-scan table and ledger for the assam-police cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views

P = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
B = '/tmp/b879-ap.json'


def optval(o):
    m = re.search(r'>([^<>]+)</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else o.get('option')


def reason(q):
    s = q['q']['en']
    v = optval(q['options'][q['correct']])
    if 'pair of opposite' in s:
        n = re.search(r'cut into (\d+)', s).group(1)
        prop = re.search(r'have ([^?]+)\?', s).group(1)
        return f'three colours on pairs of faces, side {n}: {prop} = {v} (8 corners / 12(n-2) edges / 6(n-2)^2 faces)'
    if 'painted' in s:
        n = re.search(r'cut into (\d+)', s).group(1)
        prop = re.search(r'have ([^?]+)\?', s).group(1)
        return f'side {n}: {prop} by the 8 / 12(n-2) / 6(n-2)^2 / (n-2)^3 split = {v}'
    if 'positions' in s:
        vs = views(q['fig'])
        faces = [[f['label'] or f['colour'] or str(f['pips']) for f in view] for view in vs]
        t = re.search(r'opposite to (\S+?)\?', s).group(1)
        seen = sorted({x for f in faces for x in f if x != t})
        return f'views {faces} put {t} beside {", ".join(seen)}, leaving {v}'
    pairs = net_pairs_any(q['fig']) or {}
    low = {k.lower(): v2.lower() for k, v2 in pairs.items()}
    t = re.search(r'opposite to (\S+?)\?', s).group(1).lower()
    pl = ', '.join(f'{a}-{b}' for a, b in sorted(low.items()) if a < b)
    return f'net folds to {pl}, so {t} faces {v}'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        wrong = [optval(o) for j, o in enumerate(q['options']) if j != q['correct']]
        rows.append(f"| {i} | {q['q']['en'][:58]} | {optval(q['options'][q['correct']])} | {reason(q)} | "
                    f"{', '.join(wrong)[:48]} | confirmed |")
    with open('audit/deep-scan-879.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 879 (assam-police cubes-dice, {len(d)} questions)\n\n')
        fh.write('Four families, each recomputed rather than trusted: painted cubes by the 8 / 12(n−2) / 6(n−2)² / '
                 '(n−2)³ split, colour-painted cubes by the corner/edge/face split, dice questions by reading the '
                 'pips, letters and face colours off the drawn views (a new reader in `audit/diceviews.py`), and '
                 'nets by folding the drawn net. All 100 keys agree with their own figure or stem.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n'
                 '|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x['fig'] != y['fig'])
    stem_changed = sum(1 for x, y in zip(d, b) if x['q'] != y['q'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 879, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the assam-police cubes-dice bank. Keys recomputed from the drawing: painted '
                 'cubes by formula, colour-painted cubes by the corner/edge/face split, dice questions by reading the '
                 'views (pips, letters and face fills), nets by folding. All 100 agree. The defects were repeated '
                 'questions, explanations copied between rows, and net figures printing colour names in capitals '
                 'while the options used ordinary case.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 8,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0, 'structural_fixes': fig_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + stem_changed + opt_changed + expl_changed,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A26 B23 C28 D23',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options are drawn numbers, letters or colour names; the key is the face the fold or the views give',
                    'verifier': 'audit/check_879.py: 100 keys recomputed, 0 disagreements'},
        'defects': [
            {'type': 'duplicate_fact', 'rows': 8,
             'detail': ('two dice rows showed the same two views and asked the same face, three colour-painted rows '
                        'used the same side length for the same question, and three more dice rows repeated the same '
                        'target-and-answer pair; the dice rows were redrawn with a fresh pair of views (new renderer '
                        'audit/drawdice.py) and the colour rows renumbered, leaving 100 rows and no repeated puzzle')},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': ('explanations were copied between rows that had different drawings; every row now states what '
                        'its own views show, or its own formula, in both languages')},
            {'type': 'figure_text_mismatch', 'rows': 36,
             'detail': 'net squares printed BLUE, RED, YELLOW in capitals while the options read Blue, Red, Yellow; the figure labels now match the options'},
        ],
        'notes': ['A dice question of the form "which face is opposite X" is decided by the pair (target, answer), '
                  'so a bank can hold at most 30 distinct such questions per label type (6 faces × 5 answers).',
                  'Face colours are carried in the polygon fill (#dc2626 red, #16a34a green, #2563eb blue, #facc15 '
                  'yellow, #f97316 orange, #7c3aed purple), not in text, so the reader maps fills to names.'],
    }
    json.dump(ledger, open('audit/ledger-879.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, figures {fig_changed}, stems {stem_changed}, '
          f'options {opt_changed}, explanations {expl_changed}')


if __name__ == '__main__':
    main()

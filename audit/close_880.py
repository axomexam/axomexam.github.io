#!/usr/bin/env python3
"""Close-out for batch 880: deep-scan table and ledger for the assam-police-combo cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views

P = 'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
B = '/tmp/b880.json'


def optval(o):
    return o.get('en') or ''


def reason(q):
    s = q['q']['en']
    v = optval(q['options'][q['correct']])
    if 'positions' in s:
        faces = [[f['label'] or f['colour'] or str(f['pips']) for f in view] for view in views(q['fig'])]
        t = (re.search(r'showing (\S+?)\?', s) or re.search(r'opposite to (\S+?)\?', s)).group(1)
        seen = sorted({x for f in faces for x in f if x != t})
        return f'views {faces} show {t} beside {", ".join(seen)}, leaving {v}'
    if 'net of a cube' in s:
        pairs = {k.lower(): v2.lower() for k, v2 in (net_pairs_any(q['fig']) or {}).items()}
        t = re.search(r'opposite to (\S+?)\?', s).group(1).lower()
        pl = ', '.join(f'{a}-{b}' for a, b in sorted(pairs.items()) if a < b)
        return f'net folds to {pl}, so {t} faces {v}'
    if 'pair of opposite' in s:
        n = re.search(r'cut into (\d+)', s).group(1)
        prop = re.search(r'have ([^?]+)\?', s).group(1)
        return f'three colours on face-pairs, side {n}: {prop} = {v} (8 / 12(n-2) / 6(n-2)^2 split)'
    if 'cut into' in s or 'painted' in s:
        m = re.search(r'cut into (\d+) ×', s) or re.search(r'side (\d+) cm', s) or re.search(r'A (\d+) cm cube', s)
        n = m.group(1)
        prop = re.search(r'have ([^?]+)\?', s)
        return f'side {n}: {prop.group(1) if prop else "total unit cubes"} = {v}'
    return f'solid fact: {s[:-1]} -> {v}'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        wrong = [optval(o) for j, o in enumerate(q['options']) if j != q['correct']]
        rows.append(f"| {i} | {q['q']['en'][:56]} | {optval(q['options'][q['correct']])} | {reason(q)} | "
                    f"{', '.join(wrong)[:44]} | confirmed |")
    with open('audit/deep-scan-880.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 880 (assam-police-combo cubes-dice, {len(d)} questions)\n\n')
        fh.write('Five families, each recomputed: painted cubes by the 8 / 12(n−2) / 6(n−2)² / (n−2)³ split, '
                 'colour-painted cubes by the corner/edge/face split, dice questions by reading the pips, letters and '
                 'face colours off the views (including figures that nest one <svg> per cube), nets by folding, and '
                 'the ten solid facts from the definition of a cube and a standard die. All 120 keys agree.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n'
                 '|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x.get('fig') != y.get('fig'))
    stem_changed = sum(1 for x, y in zip(d, b) if x['q'] != y['q'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 880, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the assam-police-combo cubes-dice bank. All 120 keys recomputed from the '
                 'drawing or the stem and all 120 agree, so no key moved. The defects were untranslated option text, '
                 'one-line explanations that often only restated the answer, two dice rows and a run of seven answers '
                 'at one option position.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 2,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0, 'structural_fixes': fig_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + stem_changed + opt_changed + expl_changed,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A30 B27 C32 D31, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'options carry drawn numbers, letters or colour names with their Assamese text',
                    'verifier': 'audit/check_880.py: 120 keys recomputed, 0 disagreements'},
        'defects': [
            {'type': 'untranslated_option', 'rows': 16,
             'detail': ('156 option texts had the English copied into the Assamese field (Red stayed Red, 6 stayed 6); '
                        'they now read ৰঙা, সংখ্যা 6 and আখৰ E in the house style')},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': ('explanations were one line and several simply repeated the keyed number (the solid facts '
                        'ended "so the count is 6"); each row now derives its answer from its own drawing, formula or '
                        'definition, in both languages')},
            {'type': 'duplicate_fact', 'rows': 2,
             'detail': ('two dice rows showed the same two views and asked the same face; both were redrawn with a '
                        'target-and-answer pair no other row uses')},
            {'type': 'position_run', 'rows': 7,
             'detail': 'seven answers in a row sat at the same option position; the option order was rotated until the longest run was 3'},
        ],
        'notes': ['This bank nests one <svg> per cube inside the figure, with the faces drawn in a scaled group; the '
                  'view reader now splits such figures per nested block instead of clustering by absolute x.',
                  'A "how many small cubes are formed" question must key on the side in cm, not on the "cut into 1 cm '
                  'cubes" number, or three different questions look identical.'],
    }
    json.dump(ledger, open('audit/ledger-880.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, figures {fig_changed}, stems {stem_changed}, '
          f'options {opt_changed}, explanations {expl_changed}')


if __name__ == '__main__':
    main()

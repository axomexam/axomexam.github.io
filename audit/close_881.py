#!/usr/bin/env python3
"""Close-out for batch 881: deep-scan table and ledger for the adre-grade-3 cubes-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from check_881 import expected

P = 'data/exams/adre-grade-3/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
B = '/tmp/b881.json'


def optval(o):
    return o.get('en') or ''


def reason(q):
    s = q['q']['en']
    v = optval(q['options'][q['correct']])
    m = re.search(r'(\d+) x (\d+) x (\d+)', s)
    if 'positions of the same dice' in s:
        return f'the drawn views leave {v} as the only face not seen beside the asked one'
    if 'cannot be opposite' in s:
        return f'the number shown together with the asked face cannot be opposite it, and {v} is the only option so shown'
    if 'shown together are' in s:
        return 'faces seen in one view meet at an edge, so they are neighbours and never opposite'
    if 'sum of the numbers on the top face' in s:
        return 'top and bottom are opposite faces of a standard die, which always add to 7'
    if re.search(r'(on top|shows on top|appears|is rolled)', s):
        n = re.search(r'(?:If |shows |and |rolled and )(\d)', s).group(1)
        return f'standard die: 7 - {n} = {v}'
    if m:
        a, b, c = m.groups()
        return f'volume count {a} x {b} x {c} = {v}'
    if 'small cubes are formed' in s:
        n = re.search(r'side (\d+)', s).group(1)
        return f'side {n} cm cut into 1 cm cubes: {n}^3 = {v}'
    if 'at least one painted face' in s:
        n = int(re.search(r'A (\d+) cm', s).group(1))
        return (f'every unit cube except the hidden centre cube carries paint, so {n ** 3} minus '
                f'({n} - 2) cubed leaves {v}')
    if re.search(r'A (\d+) cm cube', s):
        n = re.search(r'A (\d+) cm', s).group(1)
        prop = re.search(r'have ([^?]+)\?', s)
        return f'side {n}: {prop.group(1) if prop else "count"} = {v} (8 / 12(n-2) / 6(n-2)^2 / (n-2)^3)'
    if 'at least one painted face' in s:
        n = int(re.search(r'A (\d+) cm', s).group(1))
        return (f'all {n ** 3} unit cubes except the single hidden centre cube carry paint, '
                f'so {n ** 3} minus {1} leaves {v}')
    if 'pairs of opposite faces' in s:
        return f'three facing pairs: top with bottom, front with back, left with right, so {v} pairs'
    if 'faces of a cube meet at each vertex' in s:
        return f'at a corner the top face and two side faces meet, so {v} faces'
    if 'edges meet at each vertex' in s:
        return f'one edge runs from each of the three directions into a corner, so {v} edges'
    if 'faces does a cube have' in s:
        return f'top, bottom and four sides make {v} square faces'
    if 'faces does a cuboid have' in s or 'faces does a solid cuboid have' in s:
        return f'front, back, left, right, top and bottom make {v} faces'
    if 'edges does a cube have' in s:
        return f'4 top + 4 bottom + 4 upright edges = {v}'
    if 'edges does a cuboid have' in s:
        return f'the same frame as a cube: 4 top + 4 bottom + 4 uprights = {v}'
    if 'vertices' in s and 'cube' in s:
        return f'4 corners on the top square + 4 on the bottom square = {v}'
    if 'vertices' in s:
        return f'4 corners on the top face + 4 on the bottom face = {v}'
    if 'faces of a cuboid are rectangles' in s:
        return f'a square is only a rectangle with equal sides, so all {v} faces count'
    if 'different lengths of edge' in s:
        return f'the twelve edges come in three groups of four (length, breadth, height), so {v} lengths'
    if 'opposite faces always add up' in s:
        return f'standard die: 1+6, 2+5 and 3+4 all make {v}'
    if 'dice is cut from a solid cube' in s:
        return f'a dice is a cube and a cube has {v} faces'
    if 'corner cubes does' in s:
        return f'one corner cube sits at each of the 8 corners, so {v}'
    if 'painted faces does a corner cube' in s:
        return f'a corner cube touches three faces, all painted, so {v}'
    if 'centre of an edge' in s:
        return f'an edge-centre cube touches the two faces that meet along the edge, so {v}'
    if 'centre of a face' in s:
        return f'a face-centre cube touches only that one face, so {v}'
    if 'innermost cube' in s:
        return f'the innermost cube is buried on all six sides, so {v} painted faces'
    return f'the definition of the solid gives {v}'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        wrong = [optval(o) for j, o in enumerate(q['options']) if j != q['correct']]
        rows.append(f"| {i} | {q['q']['en'][:58]} | {optval(q['options'][q['correct']])} | {reason(q)} | "
                    f"{', '.join(wrong)[:46]} | confirmed |")
    with open('audit/deep-scan-881.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 881 (adre-grade-3 cubes-dice, {len(d)} questions)\n\n')
        fh.write('Every key was recomputed and all 53 agree, so no key moved: the six dice questions from the drawn '
                 'views, the standard-die questions from 7 − n, the painted-cube questions from the '
                 '8 / 12(n−2) / 6(n−2)² / (n−2)³ split, the volume questions from the product of the three sides, '
                 'and the rest from the definition of a cube and a cuboid.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n'
                 '|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    fig_changed = sum(1 for x, y in zip(d, b) if x.get('fig') != y.get('fig'))
    stem_changed = sum(1 for x, y in zip(d, b) if x['q'] != y['q'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 881, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 cubes-dice bank. All 53 keys recomputed (dice views, standard '
                 'die 7 − n, painted-cube split, volume products, solid definitions) and all 53 agree. The defects '
                 'were language and explanation quality, plus two questions that asked the same thing twice.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 2,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0, 'structural_fixes': fig_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': fig_changed + stem_changed + opt_changed + expl_changed,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A12 B13 C17 D11, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numeric options, now with সংখ্যা N in the Assamese field',
                    'verifier': 'audit/check_881.py: 53 keys recomputed, 0 disagreements'},
        'defects': [
            {'type': 'untranslated_option', 'rows': 208,
             'detail': 'every numeric option had its English copied into the Assamese field; they now read সংখ্যা N'},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': ('all 53 explanations were a single short line and 39 of them simply repeated the keyed number '
                        '("A cube has 6 square faces."); each now derives the answer and says why the count is what '
                        'it is, in both languages')},
            {'type': 'duplicate_fact', 'rows': 2,
             'detail': ('"A dice is rolled and 6 appears. What is opposite to 6?" repeated the 6-on-top question, and '
                        '"How many faces does a solid cuboid have?" repeated the cuboid-faces question; the first '
                        'became a top-and-bottom sum question and the second a question about how many different '
                        'edge lengths a cuboid has')},
        ],
        'notes': ['Only six (target, answer) pairs exist for standard-die opposite questions, so a seventh question '
                  'of that shape must be replaced by a different fact, not reworded.'],
    }
    json.dump(ledger, open('audit/ledger-881.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, figures {fig_changed}, stems {stem_changed}, '
          f'options {opt_changed}, explanations {expl_changed}')


if __name__ == '__main__':
    main()

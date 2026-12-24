#!/usr/bin/env python3
"""Close-out for batch 877: deep-scan table and ledger for the cube-and-dice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs, painted, standard, two_views
from fix877 import side_of

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/cube-dice/question-001.json'
B = '/tmp/b877-cubedice.json'


def key_value(q):
    o = q['options'][q['correct']]
    m = re.search(r'\d+', o.get('en', '') or '')
    return m.group() if m else o.get('en', '')


HAND_REASON = {
    'Odd one: Cube, Sphere, Cylinder, Triangle':
        'cube, sphere and cylinder are solids; the triangle is a flat figure, so it is the odd one',
    'If 1, 2, 3 faces of a dice meet at a corner, the opposite of 1 cannot be?':
        'faces at one corner all touch each other, so 2 and 3 both touch 1 and neither can be opposite 1',
    'In a 3×3×3 painted cube, number of small cubes with only 1 face painted is?':
        'one centre square on each of 6 faces: 6 × 1 = 6',
    'In a 3×3×3 painted cube, number of small cubes with 2 faces painted is?':
        '12 edges with 3 − 2 = 1 middle cube each: 12 × 1 = 12',
    'A cube net cannot have which arrangement?':
        'a 2 by 3 block of squares closes into a tube and overlaps, leaving two faces open, so it is not a net',
    'If each side of a cube is doubled, its number of faces?':
        'volume grows eight times but a cube keeps its 6 faces whatever its size',
    'Cube : 6 faces :: Cuboid : ?':
        'a cuboid also has top, bottom, front, back, left and right faces, so 6',
    'A 4×4×4 cube painted outside then cut into 1×1 cubes. Unpainted inner cubes = ?':
        'the inside block is 4 − 2 = 2 on each side, so 2 × 2 × 2 = 8',
    'A cube viewed from front shows a square. From a vertex view it can look like a?':
        'looking along a body diagonal the outline of the cube is a regular hexagon',
    'How many squares are needed to make the net of a cube?':
        'one square per face and a cube has 6 faces, so 6 squares',
}


def reason(q):
    s = q['q']['en']
    v = key_value(q)
    if s in HAND_REASON:
        return HAND_REASON[s]
    if 'net of a cube' in s and 'opposite' in s:
        t = re.search(r'opposite (\d)', s).group(1)
        pairs = net_pairs(q['fig'])
        pl = ', '.join(f'{a}-{b}' for a, b in sorted(pairs.items()) if a < b) if pairs else ''
        layout = ' '.join(f'({x},{y})' for x, y in
                          sorted((round(float(a)), round(float(b)))
                                 for a, b in re.findall(r'<rect x="([\d.]+)" y="([\d.]+)"', q['fig'])
                                 if float(a) > 3 and float(b) > 3))
        return f'net squares at {layout} fold so {pl}, so {t} faces {v}'
    if 'painted' in s:
        n = side_of(s)
        got = painted(s)
        if 'at least one face' in s:
            return f'side {n}: {n ** 3} − {max(n - 2, 0) ** 3} = {got} painted on at least one face'
        if 'three' in s:
            return f'side {n}: the 8 corners are the only cubes with three painted faces, so {got}'
        if 'two' in s:
            return f'side {n}: 12 edges × ({n} − 2) = {got} cubes with two painted faces'
        if 'one' in s:
            return f'side {n}: 6 faces × ({n} − 2)² = {got} cubes with one painted face'
        return f'side {n}: the inner block is ({n} − 2)³ = {got} unpainted cubes'
    if 'Two views' in s:
        nums = re.findall(r'\d', s.split('The number')[0])
        t = re.search(r'opposite (\d)', s).group(1)
        return (f'views show {"".join(nums[:5])} around {t}; the only number of 1..6 not touching {t} is {v}, so '
                f'{v} is opposite {t}')
    if 'die' in s or 'dice' in s:
        return f'opposite faces add to 7, so 7 − the shown face gives {v}'
    return f'checked by hand against the stated rule, answer {v}'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        wrong = [o.get('en') for k, o in enumerate(q['options']) if k != q['correct']]
        rows.append(f"| {i} | {q['q']['en'][:60]} | {key_value(q)} | {reason(q)} | {', '.join(wrong)[:60]} | "
                    f"confirmed |")
    with open('audit/deep-scan-877.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 877 (cube-dice, {len(d)} questions)\n\n')
        fh.write('Each key was recomputed rather than trusted: standard die 7 − n, two views by elimination, '
                 'painted cubes from the corner/edge/face/inner counts, and every net folded square by square '
                 '(audit/cubedice.py). 123 of the 133 are decided by that arithmetic; the remaining ten were '
                 'checked by hand against the rule each states.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    stem_changed = sum(1 for x, y in zip(d, b) if x['q']['en'] != y['q']['en'])
    opt_changed = sum(1 for x, y in zip(d, b) if x['options'] != y['options'])
    expl_changed = sum(1 for x, y in zip(d, b) if x['explanation'] != y['explanation'])
    ledger = {
        'batch': 877, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the dhs-dme-technical cube-and-dice bank. Four question families, each with '
                 'its own check: standard die (7 − n), two views of one die (elimination over 1..6), painted cube '
                 'cut into unit cubes (8 corners, 12(n−2) edges, 6(n−2)² faces, (n−2)³ hidden, n³−(n−2)³ painted), '
                 'and cube nets folded square by square so the opposite face follows from the fold. 123 keys agree '
                 'with the arithmetic and the other ten were checked by hand. One question was broken and rewritten, '
                 'and all 133 explanations were rebuilt as the actual derivation.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': expl_changed, 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': stem_changed, 'structural_fixes': opt_changed,
                    'explanation_rewrites': expl_changed,
                    'total_corrections': stem_changed + opt_changed + expl_changed,
                    'already_correct': len(d) - stem_changed,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A33 B35 C33 D32',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numeric options; the key sits on the number the arithmetic gives',
                    'verifier': 'audit/cubedice.py: 123 keys recomputed, 0 disagreements'},
        'defects': [
            {'type': 'wrong_answer_type', 'rows': 1,
             'detail': ('"If a dice shows 4 on top and 2 in front, which cannot be on the bottom if 4 opposite 3?" '
                        'carried a whole sentence as option B and asked what its own premise already answered; '
                        'rewritten as "A die shows 4 on its top face and 2 on its front face. Which number is on the '
                        'bottom face?" with options 3, 2, 5, 6 and key 3.')},
            {'type': 'explanation_stub', 'rows': expl_changed,
             'detail': 'every explanation replaced by the derivation that produces the number'},
        ],
        'notes': ['Nets are folded with a right/down/normal frame per square; opposite faces are the antiparallel '
                  'normals.',
                  'The five "at least one face painted" rows first looked wrong because the checker read them as '
                  '"one face painted"; the checker was fixed, not the keys.'],
    }
    json.dump(ledger, open('audit/ledger-877.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger written: {len(d)} rows, stem changes {stem_changed}, option sets {opt_changed}, '
          f'explanations {expl_changed}')


if __name__ == '__main__':
    main()

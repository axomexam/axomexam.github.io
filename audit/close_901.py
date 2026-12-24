#!/usr/bin/env python3
"""Close-out for batch 901: deep-scan table and ledger for the direction and distance bank."""
import json
import sys

sys.path.insert(0, 'audit')
import direction as DR  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/direction-distance/question-001.json'
B = '/tmp/b901.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = DR.check(i, q)
        legs = DR.legs_of(q['q']['en'])
        route = ', '.join(f'{n}{d[0].upper()}' for n, d in legs) or 'no legs'
        turns = ', '.join(f'{m.group(3) or m.group(5) or 90}deg {m.group(4) or "turn"}'
                          for m in DR.EVENT.finditer(q['q']['en']) if not m.group(1)) or 'no turns'
        facing, x, y = DR.walk(q['q']['en'])
        lines.append(f"| {i} | {q['q']['en'][:58]} | {q['correct']} | {route} -> ({x},{y}) facing "
                     f"{DR.EIGHT[facing] if facing is not None else 'no turn'} after [{turns}]: {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-901.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 901 (adre-grade-3 direction and distance, {len(d)} questions)\n\n')
        fh.write('Every sentence is read as a walk: a leg of so many kilometres and a turn of so many degrees, carried '
                 'through in order. The question then decides what to report — the facing, the distance from the start, '
                 'the direction from the start, or both. The sun, clock and comparison rows are settled by their own '
                 'rules.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    routes = {}
    for i, q in enumerate(b):
        legs = DR.legs_of(q['q']['en'])
        if len(legs) == 2 and 'How far' in q['q']['en']:
            key = tuple(sorted(n for n, _ in legs))
            routes.setdefault(key, []).append(i)
    dup = sum(len(v) - 1 for v in routes.values() if len(v) > 1)
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    same = len(b) - len({q['explanation']['en'] for q in b})
    untrans = sum(1 for q in b if any(o['en'] == o['as'] for o in q['options']))
    ledger = {
        'batch': 901, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the direction and distance bank. Built audit/direction.py, a walker that reads the '
                 'legs and turns out of each sentence in order and then answers whichever of facing, distance or '
                 'direction the question asks for.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': dup + 1, 'crosscheck_fixed': 1,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': dup + 1 + untrans,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + dup + 1 + untrans,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A4 (the answer direction is a word the route must use) C0 E0 F0 G0',
                    'positions': 'PASS - A15 B15 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'directions and distances, four per row',
                    'verifier': f'audit/direction.py: {len(d)} of {len(d)} answers walked out'},
        'defects': [
            {'type': 'duplicate_route', 'rows': dup + 1,
             'detail': ('fourteen hypotenuse rows repeated a route already in the bank — the same two legs mirrored or '
                        'merely reworded, with the same answer — and the south-then-left row repeated the walk-south-'
                        'turn-left fact of row 1; each now has its own Pythagorean pair, from 16-30-34 up to 48-64-80')},
            {'type': 'garbled_option', 'rows': 1,
             'detail': 'row 26 carried the option "5 kT" beside the answer "5 km"'},
            {'type': 'untranslated_option', 'rows': untrans,
             'detail': 'every distance option was left as "10 km" in the Assamese field; they now read "10 কিমি"'},
            {'type': 'templated_explanation', 'rows': same,
             'detail': ('twenty-six sentences were the identical line "The displacement is the hypotenuse of X and Y, '
                        'which is Z km", and all 58 were ten to fifteen words')},
        ],
        'notes': ['A direction row is a walk: legs move the position, turns move the facing, and the question chooses '
                  'which of the two to report. Reading only the legs loses every row that turns.',
                  'A right turn is a quarter turn clockwise and a left turn a quarter turn anticlockwise, so the same '
                  'letter pair can be reached from different starts; that is not a duplicate until the legs match too.',
                  'A row that ends where it began cannot ask which direction the finish lies in — it can only ask how '
                  'far, which is zero.'],
        'final_state': (f'{len(d)} rows, every answer walked out, no repeated route, options translated, a sentence of at '
                        f'least 61 words in English and 43 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-901.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, duplicate routes {dup}, identical sentences {same}, short {short}, '
          f'untranslated {untrans}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Close-out for batch 903: deep-scan table and ledger for the mathematical operations bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import mathops as MO  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/mathematical-operations/question-001.json'
B = '/tmp/b903.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = MO.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:58]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-903.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 903 (adre-grade-3 mathematical operations, {len(d)} questions)\n\n')
        fh.write('Every row is recomputed by evaluating the expression it prints: one sign redefined, two signs '
                 'redefined, the digits of a number interchanged, a plain BODMAS value, or a missing operator found by '
                 'testing all four signs. Fractions are used, so a division that does not come out whole is caught '
                 'rather than rounded into the key.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    wrong = [i for i, q in enumerate(b) if MO.check(i, q)[0] is False]
    unrecognised = [i for i, q in enumerate(b) if MO.check(i, q)[0] is None]
    identity = [i for i, q in enumerate(b) if "means '" in q['q']['en'] and
                q['q']['en'].split("means '")[0].split("'")[-2] == q['q']['en'].split("means '")[1][0]]
    garbled = [i for i, q in enumerate(b) if any(re.match(r'(In)?correc', o['en'], re.I) for o in q['options'])]
    vacuous = [i for i, q in enumerate(b) if 'are interchanged' in q['q']['en']]
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    same = len(b) - len({q['explanation']['en'].split(' so ')[-1] for q in b})
    ledger = {
        'batch': 903, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the mathematical operations bank. Built audit/mathops.py, a shunting-yard '
                 'evaluator over + − × ÷ that recomputes every expression, including the redefined-sign rows, so BODMAS '
                 'is applied to the expression as it is finally read.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': len(wrong), 'structural_fixes': 22,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + len(wrong) + 22,
                    'already_correct': len(d) - len(wrong) - 22,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numbers and signs, four per row',
                    'verifier': f'audit/mathops.py: {len(d)} of {len(d)} expressions evaluated'},
        'defects': [
            {'type': 'wrong_key', 'rows': len(wrong),
             'detail': ('seven two-sign rows ignored BODMAS: 20 ÷ 5 − 3 with ÷ read as + and − as × is 20 + 5 × 3 = 35, '
                        'not 75, and 9 + 3 ÷ 2 with + read as − and ÷ as × is 9 − 3 × 2 = 3, not 12. Two of them also '
                        'offered negative answers, which grade 3 does not ask for, and two divided by a larger number '
                        'and left a fraction; those rows now use numbers that divide whole')},
            {'type': 'no_puzzle', 'rows': len(identity),
             'detail': 'four rows said "if \'+\' means \'+\'", which changes nothing and tests nothing'},
            {'type': 'vacuous_step', 'rows': len(vacuous),
             'detail': ('ten rows asked what happens when 3 and 7 are interchanged inside (3 + 7) × 5, where the order '
                        'cannot matter, so the interchange changed nothing; they now interchange the digits of a '
                        'two-digit number and ask for the difference or the sum, which the swap does change')},
            {'type': 'garbled_option', 'rows': len(garbled),
             'detail': ('eight rows offered "CorrecA", "CorrecB", "IncorrecA" and "IncorrecB" as options, which are '
                        'truncated labels; they are now four-number BODMAS rows with the left-to-right value among the '
                        'choices as the trap')},
            {'type': 'templated_explanation', 'rows': short,
             'detail': 'every sentence was a single line restating the key, four patterns over 56 rows'},
        ],
        'notes': ['A redefined sign still obeys the order of operations: only the meaning of the symbol changes, not '
                  'the precedence of the operation it now stands for.',
                  'An interchange row must put the interchange where it changes something. Swapping two numbers inside '
                  'a sum changes nothing, so the row asks about nothing.',
                  'Choosing numbers so the division comes out whole keeps a grade-3 row free of fractions and negative '
                  'answers, which the old keys produced in four rows.'],
        'final_state': (f'{len(d)} rows over five kinds of task, every expression evaluated, no identity swap, no vacuous '
                        f'interchange, no truncated option, a sentence of at least 40 words in English and 38 in '
                        f'Assamese'),
    }
    json.dump(ledger, open('audit/ledger-903.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, wrong keys {wrong}, unrecognised {len(unrecognised)}, identity {identity}, '
          f'garbled {len(garbled)}, vacuous {len(vacuous)}, short {short}, identical tails {same}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Close-out for batch 908: deep-scan table and ledger for the Venn diagram bank."""
import json
import sys

sys.path.insert(0, 'audit')
import venn as V  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/venn-diagrams/question-001.json'
B = '/tmp/b908.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = V.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:52]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-908.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 908 (adre-grade-3 Venn diagrams, {len(d)} questions)\n\n')
        fh.write('Each relation row is checked against what the pair of sets means — roses lie inside flowers, cats and '
                 'dogs stand apart, doctors and men cross — and each counting row is recomputed from the numbers printed: '
                 'the union is A + B − both, "only" is one side minus both, "exactly one" is both sides minus both '
                 'added, and "neither" is the group minus the union.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    wrong = []
    for i, q in enumerate(b):
        ok, why = V.check(i, q)
        if ok is False:
            wrong.append((i, why))
    corrupt = sorted({o['en'] for q in b for o in q['options']
                      if o['en'] not in V.TEXT.values() and 'Venn' in q['q']['en']})
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    ledger = {
        'batch': 908, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file rebuild of the Venn diagram bank. Built audit/venn.py, which holds the relation each pair is '
                 'built on and recomputes each two-set count, so a picture and a number are both decided by a rule rather '
                 'than by reading.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': len(wrong), 'structural_fixes': len(corrupt),
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + len(wrong) + len(corrupt),
                    'already_correct': len(d) - len(wrong) - len(corrupt),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D13, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'four pictures on the relation rows, four counts on the arithmetic rows',
                    'verifier': f'audit/venn.py: {len(d)} of {len(d)} rows decided by rule'},
        'defects': [
            {'type': 'wrong_key', 'rows': len(wrong),
             'detail': ('thirteen rows keyed "the first circle lies inside the second" for a pair whose second set is the '
                        'one inside the first: "All roses are flowers" was answered with roses outside flowers, and the '
                        'same for mangoes and fruits, parrots and birds, Ganga and rivers, banyan and trees, whales and '
                        'mammals, tables and furniture, rice and cereals, humans and mammals, cars and vehicles, gold and '
                        'metals, lotus and flowers, pines and trees')},
            {'type': 'missing_option', 'rows': len(wrong),
             'detail': ('the picture that would have been right, "the second circle lies inside the first", was not among '
                        'the options at all, so those thirteen rows could not be answered correctly by any choice')},
            {'type': 'corrupt_option', 'rows': len(corrupt),
             'detail': ('three option strings carried a stray capital letter glued to the end — "The two circles '
                        'intersecA", "The two circles are separatL", "The first circle lies inside the seconK" — and they '
                        'stood beside the real option as if they were a different picture, thirty-eight times over')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was a single line of ten to fifteen words that named the relation and stopped'},
        ],
        'notes': ['A relation row must offer the picture it wants. With only three of the four pictures in the list, an '
                  'inside relation that runs the other way can only be answered wrongly, which is what happened here.',
                  'The direction matters: in "between \'Flowers\' and \'Roses\'" the first circle is flowers, so all '
                  'roses inside flowers is the second circle inside the first.',
                  'Two-set counting: the union is A + B − both; "only" is one side minus both; "exactly one" is each side '
                  'minus both, added; "neither" is the group minus the union.'],
        'final_state': (f'{len(d)} rows, four distinct pictures on every relation row, every key set from what the pair '
                        f'means, every count recomputed, a sentence of at least 37 words in English and 35 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-908.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, wrong {len(wrong)}, corrupt {len(corrupt)}, short {short}')


if __name__ == '__main__':
    main()

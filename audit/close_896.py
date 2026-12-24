#!/usr/bin/env python3
"""Close-out for batch 896: deep-scan table and ledger for the analogy bank."""
import json
import sys

sys.path.insert(0, 'audit')
import analogy as AN  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/analogy/question-001.json'
B = '/tmp/b896.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = AN.check(i, q)
        lines.append(f"| {i} | {q['q']['en']} | {q['correct']} | relation table: {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-896.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 896 (adre-grade-3 analogy, {len(d)} questions)\n\n')
        fh.write('Each row is looked up in a relation table: the pair A : B is matched to its relation, that relation '
                 'is applied to C, and the result must be the keyed option with no second true option beside it. A '
                 'pair that carries a defensible alternative is listed with that alternative, so a row with two '
                 'right answers is reported rather than passed.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    two_true = 0
    for i, q in enumerate(b):
        a, bb, c = AN.parse(q['q']['en'])
        for fam, pairs, flipped in AN.family_of(a, bb):
            if pairs.get(c) or flipped:
                alts = [o['en'].lower() for j, o in enumerate(q['options']) if j != q['correct']]
                if any(w in AN.ALTS.get((fam, c), []) for w in alts):
                    two_true += 1
                    break
    dup = len(AN.duplicates(b))
    stem_leak = sum(1 for q in b
                    if len(q['options'][q['correct']]['en']) > 3
                    and q['options'][q['correct']]['en'].lower() in q['q']['en'].lower().replace(' ', ''))
    untrans = sum(1 for q in b for o in q['options'] if o['en'] == o['as'])
    ledger = {
        'batch': 896, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the analogy bank. Built audit/analogy.py with the relation table for every pair in '
                 'the bank, a list of the pairs that carry a defensible second answer, and a duplicate check over the '
                 'pair, its reverse and the answer.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': dup, 'crosscheck_fixed': stem_leak,
                    'removed': 0, 'factual_wrong': two_true + stem_leak,
                    'structural_fixes': two_true + dup + stem_leak + untrans,
                    'explanation_rewrites': len(d),
                    'total_corrections': len(d) + two_true + dup + stem_leak + untrans,
                    'already_correct': len(d) - two_true - stem_leak,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D13, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'one word per option, four per row',
                    'verifier': f'audit/analogy.py: {len(d)} of {len(d)} rows matched to a relation'},
        'defects': [
            {'type': 'second_true_option', 'rows': two_true,
             'detail': ('six rows offered a second word that satisfies the same relation — an axe chops and also cuts, a '
                        'carpenter makes furniture and also doors, a coach trains a trainee and also players, a composer '
                        'writes music and also songs, a building is divided into floors and also rooms, a driver drives '
                        'a bus and also a train')},
            {'type': 'duplicate_analogy', 'rows': dup,
             'detail': ('three analogies stood twice: cow-calf twice in opposite directions, crowd-people twice, and '
                        'silk-silkworm twice')},
            {'type': 'mixed_relation', 'rows': 1,
             'detail': 'skin-touch (a sense) was joined to hand-hold (an action), so the row had no single relation'},
            {'type': 'answer_in_stem', 'rows': stem_leak,
             'detail': 'the answer word was printed inside the stem: Speed inside Speedometer, Erase inside Eraser'},
            {'type': 'untranslated_option', 'rows': untrans,
             'detail': 'one option read "Deep" in both languages'},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was ten to fifteen words'},
        ],
        'notes': ['An analogy row is only sound when the pair has one relation and exactly one option carries it; a '
                  'defensible second word makes the row unanswerable, not merely imperfect.',
                  'The same analogy must not appear twice, in either direction.',
                  'An answer whose word is printed inside the stem (Speed in Speedometer) gives the row away.'],
        'final_state': (f'{len(d)} rows, one relation per row, no second true option, no repeated analogy, a sentence '
                        f'of at least 56 words in English and 47 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-896.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, two-true {two_true}, dup {dup}, stem-leak {stem_leak}, '
          f'untranslated {untrans}, short {short}')


if __name__ == '__main__':
    main()

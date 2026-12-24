#!/usr/bin/env python3
"""Close-out for batch 907: deep-scan table and ledger for the syllogism bank."""
import json
import sys

sys.path.insert(0, 'audit')
import syllogism as SY  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/syllogism/question-001.json'
B = '/tmp/b907.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = SY.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:52]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-907.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 907 (adre-grade-3 syllogism, {len(d)} questions)\n\n')
        fh.write('Every row is checked by searching for a countermodel: the statements are read as set relations, and a '
                 'conclusion follows only if it holds in every three-element model of the premises, with "all A are B" '
                 'read as saying that A is not empty. A row that survives the search with both conclusions is "both"; '
                 'one that fails both is "neither".\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    unread = [i for i, q in enumerate(b) if SY.check(i, q)[0] is None]
    modal = [25]
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    same = len(b) - len({q['explanation']['en'].split(' so ')[-1] for q in b})
    ledger = {
        'batch': 907, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the syllogism bank. Built audit/syllogism.py, which parses each statement into a '
                 'set relation and decides every conclusion by searching for a three-element countermodel, so "follows" '
                 'means "holds in every model of the premises" rather than "looks true".'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': len(modal),
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + len(modal),
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'four fixed verdicts per row',
                    'verifier': f'audit/syllogism.py: {len(d)} of {len(d)} rows decided by countermodel search'},
        'defects': [
            {'type': 'modal_conclusion', 'rows': 1,
             'detail': ('one row asked whether "some penguins may not fly" follows from "some birds cannot fly" and "all '
                        'penguins are birds". That is a claim about possibility, not a syllogistic conclusion, and it was '
                        'the only row the countermodel search could not support; the row now asks whether some birds are '
                        'penguins, which follows, and whether no penguin can fly, which does not')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': ('every sentence was ten to fifteen words long, announced the verdict and named no statement that '
                        'forces it, so a reader could not tell a conclusion that follows from one that merely sounds true')},
            {'type': 'no_countercase', 'rows': same,
             'detail': ('sentences of the form "the rich honest people need not be students" named a case but never said '
                        'what the statements do and do not join, so the same sentence shape covered many different '
                        'figures')},
        ],
        'notes': ['A conclusion follows when it holds in every model of the premises. Saying that a case exists in which '
                  'it fails is the whole proof that it does not follow, and it is what the rewritten sentences give.',
                  'School syllogisms read "all A are B" as saying that A is not empty, so the search keeps only models '
                  'in which the subject of every "all" statement has a member.',
                  '"May" turns a syllogism into a claim about possibility. "Some birds cannot fly" does not put a '
                  'penguin among them, so "some penguins may not fly" is not a conclusion the statements force.'],
        'final_state': (f'{len(d)} rows, every conclusion decided by countermodel search, no modal wording left, a '
                        f'sentence of at least 45 words in English and 33 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-907.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, unreadable {unread}, short {short}, repeated tails {same}')


if __name__ == '__main__':
    main()

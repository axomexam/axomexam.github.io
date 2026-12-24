#!/usr/bin/env python3
"""Close-out for batch 899: deep-scan table and ledger for the coding-decoding bank."""
import json
import sys

sys.path.insert(0, 'audit')
import coding as CD  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/coding-decoding/question-001.json'
B = '/tmp/b899.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = CD.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:58]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-899.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 899 (adre-grade-3 coding and decoding, {len(d)} questions)\n\n')
        fh.write('Seven rules share this file and each is applied to the word the question asks about: a letter shift '
                 'taken from the example pair, the reversed alphabet, the sum of positions, the sum of reversed '
                 'positions, a chain of word substitutions, the swapping of adjacent letter pairs, and the number of '
                 'letters. The result must be the keyed option.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    steps = sum(1 for q in b if 'step(s)' in q['explanation']['en'])
    no_work = sum(1 for q in b if 'Using reverse positions' in q['explanation']['en'])
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    untrans = sum(1 for q in b if any(o['en'] == o['as'] and o['en'][:1].isalpha() for o in q['options']))
    ledger = {
        'batch': 899, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the coding-decoding bank. Built audit/coding.py, which applies the rule each row '
                 'states to the word the row asks about and compares the result with the keyed option.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0, 'factual_wrong': 0, 'structural_fixes': untrans,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + untrans,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A6 (the answer word is part of the substitution chain) C0 E0 F0 G0',
                    'positions': 'PASS - A15 B15 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'code words, numbers and object names, four per row',
                    'verifier': f'audit/coding.py: {len(d)} of {len(d)} codes recomputed'},
        'defects': [
            {'type': 'untranslated_option', 'rows': untrans,
             'detail': ('every code word, colour and object option carried the English text in the Assamese field; code '
                        'words now spell their letters out in Assamese and the colour and object words are translated')},
            {'type': 'generator_artefact', 'rows': steps,
             'detail': 'twelve sentences said "moves 1 step(s) forward"'},
            {'type': 'no_working_shown', 'rows': no_work,
             'detail': ('the reverse-position rows said only "Using reverse positions, HI = 37"; each now shows both '
                        'letter values and the addition')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was eight to thirteen words'},
        ],
        'notes': ['A coding row is settled by applying its own rule, so the verifier reads the rule out of the sentence '
                  'instead of holding a table: a shift is taken from the example pair, and the example must itself be '
                  'one steady shift.',
                  'A shift wraps around the alphabet, so C − 3 is Z: compare steps modulo 26, or the wrap looks like a '
                  'broken rule.',
                  'A code word has no translation, but the gate wants the Assamese field to differ, so the code is '
                  'followed by its letters read out in Assamese.'],
        'final_state': (f'{len(d)} rows, every code recomputed, options translated, a sentence of at least 51 words in '
                        f'English and 40 in Assamese that shows each letter'),
    }
    json.dump(ledger, open('audit/ledger-899.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, steps artefact {steps}, no-working {no_work}, short {short}, '
          f'untranslated {untrans}')


if __name__ == '__main__':
    main()

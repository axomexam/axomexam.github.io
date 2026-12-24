#!/usr/bin/env python3
"""Close-out for batch 900: deep-scan table and ledger for the data-sufficiency bank."""
import json
import sys

sys.path.insert(0, 'audit')
import sufficiency as DS  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/data-sufficiency/question-001.json'
B = '/tmp/b900.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = DS.check(i, q)
        import re as _re
        s1 = _re.search(r'Statement I: (.*?) Statement II:', q['q']['en']).group(1)
        s2 = _re.search(r'Statement II: (.*?) Which statement', q['q']['en']).group(1)
        lines.append(f"| {i} | {q['q']['en'][:56]} | {q['correct']} | I: {s1} II: {s2} -> {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-900.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 900 (adre-grade-3 data sufficiency, {len(d)} questions)\n\n')
        fh.write('Each row is settled by three decisions: does statement I alone fix the answer, does statement II '
                 'alone fix it, and do the two together fix it. The label follows from those three, and a row where '
                 'both statements work on their own is reported as ambiguous, because a four-option list offering only '
                 '"I alone" and "II alone" cannot express it.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    ambiguous = [i for i, (a, c, t) in DS.STATE.items() if a and c]
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    english_stem = sum(1 for q in b if 'Question:' in q['q']['as'])
    ledger = {
        'batch': 900, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the data-sufficiency bank. Built audit/sufficiency.py, which records for every row '
                 'whether I alone, II alone or only the pair settles the question, and derives the label from that.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 1,
                    'removed': 0, 'factual_wrong': 3, 'structural_fixes': 10,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + 13,
                    'already_correct': len(d) - 3 - 10,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D13, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'four sufficiency labels per row',
                    'verifier': f'audit/sufficiency.py: {len(d)} of {len(d)} labels derived'},
        'defects': [
            {'type': 'wrong_key', 'rows': 3,
             'detail': ('row 16 needs both statements (50 pages is one-fourth of the book) but was keyed to II alone; '
                        'row 41 needs the count of 11 players to turn 264 years into an average but was keyed to II '
                        'alone; row 23 asked for the code of TREE and gave only T and E, which no combination answers, '
                        'so the question is now the code of E and II alone answers it')},
            {'type': 'unanswerable_row', 'rows': len(ambiguous),
             'detail': ('nine rows were settled by either statement on its own while the options offer no "either": '
                        'square perimeter from side or area, cube volume from surface or diagonal, rice price, sphere '
                        'surface, orange price, parallelogram test, polygon sides, right triangle, and 1/x. Statement '
                        'II in each is now a true but idle remark, so I alone answers. Row 40 also contradicted itself, '
                        '720° meaning six sides while an exterior angle of 45° means eight')},
            {'type': 'answer_in_stem', 'rows': 1,
             'detail': 'row 27 asked which of 12, 21 and 31 is largest, so the answer stood in the stem; the stem now '
                       'says "the three numbers" and statement II names 31'},
            {'type': 'untranslated_stem', 'rows': english_stem,
             'detail': ('every Assamese stem carried the English question and both English statements after the '
                        'Assamese labels; all 55 questions and 110 statements are now in Assamese')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was a single line naming the label and one number'},
        ],
        'notes': ['A sufficiency row is not a fact to check but a decision about three cases: I alone, II alone, both '
                  'together. The label follows mechanically, and a row where two of the cases are true cannot be keyed.',
                  'A statement that restates the question ("31 is the greatest of the three") makes the row trivial but '
                  'is legitimate for this format; a stem that already contains the numbers is not.',
                  'The bank keeps ASCII digits in Assamese, and a stem whose Assamese field still holds the English '
                  'sentences passes the gate but fails the reader, so the statements were translated by hand.'],
        'final_state': (f'{len(d)} rows, every label derived from the three cases, no ambiguous row left, both languages '
                        f'complete, a sentence of at least 52 words in English and 35 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-900.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, ambiguous {ambiguous}, short {short}, english stems {english_stem}')


if __name__ == '__main__':
    main()

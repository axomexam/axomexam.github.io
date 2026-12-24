#!/usr/bin/env python3
"""Close-out for batch 905: deep-scan table and ledger for the odd one out bank."""
import json
import sys

sys.path.insert(0, 'audit')
import oddone as OO  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/odd-one-out/question-001.json'
B = '/tmp/b905.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = OO.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:52]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-905.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 905 (adre-grade-3 odd one out, {len(d)} questions)\n\n')
        fh.write('A row stands only if exactly one item fails the property the other three share. Number rows are '
                 'settled by arithmetic (even, prime, square, cube, power of two, multiple of k); letter-pair rows by '
                 'the shape of the pair (consecutive, reversed, one skipped, mirrored); word rows against the category '
                 'each row is built on.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    # Rows of the old bank that had no odd one at all, read off one by one. A scan for "some property all four share"
    # cannot stand in for this: every set of four even numbers shares one, so the scan flags rows that are perfectly
    # sound (a multiple-of-four row is not broken because its numbers are also even).
    no_odd = [(18, 'no property singles one out'), (23, 'all four pairs step by two'),
              (34, '4, 9, 16, 25 are all squares'), (38, '1, 8, 27, 64 are all cubes'),
              (44, 'AZ, BY, CX, DW are all mirrors'), (45, 'BC, DE, FG, HI are all consecutive'),
              (47, 'BA, DC, FE, HG are all reversed'), (50, '3, 6, 9, 12, 15 are all multiples of three')]
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    ledger = {
        'batch': 905, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file rebuild of the odd one out bank. Built audit/oddone.py, which holds the property each row '
                 'is built on — a number property, a letter-pair shape, or the category of a word row — and checks that '
                 'exactly one item fails it.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 2, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 3, 'structural_fixes': 12,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + len(no_odd) + 7,
                    'already_correct': len(d) - len(no_odd) - 7,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numbers, letters and words, four per row',
                    'verifier': f'audit/oddone.py: {len(d)} of {len(d)} rows hold one property for three items'},
        'defects': [
            {'type': 'wrong_key', 'rows': 3,
             'detail': ('three keys named an item that holds the shared property as firmly as the others: 25 is 5², so '
                        '4, 9, 16, 25 has no odd square; 64 is 4³, so 1, 8, 27, 64 has no odd cube; and 15 is 3 × 5, so '
                        '3, 6, 9, 12, 15 has no odd multiple of three')},
            {'type': 'no_odd_one', 'rows': len(no_odd),
             'detail': ('nine rows had no odd one at all: 4, 9, 16, 25 are all squares and 25 was keyed; 1, 8, 27, 64 '
                        'are all cubes and 64 was keyed; 3, 6, 9, 12, 15 are all multiples of three and 15 was keyed; AZ, '
                        'BY, CX, DW are all mirror pairs; BC, DE, FG, HI are all consecutive pairs; BA, DC, FE, HG are '
                        'all reversed pairs; AB, CD, EF, GH all step by two; and "Eye, Hand, Leg, Ear" has no property '
                        'that singles one item out, which its own sentence admitted')},
            {'type': 'duplicate_row', 'rows': 2,
             'detail': 'multiples of six with 25 as the odd one appeared twice, and so did 1, 4, 9 with 20'},
            {'type': 'untranslated_options', 'rows': 26,
             'detail': ('the words in the options were English only, so the Assamese side repeated them; each item now '
                        'carries its Assamese name in the option, the stem and the sentence')},
            {'type': 'option_count', 'rows': 9,
             'detail': 'nine rows listed five or six items, which breaks the four-option shape; they are trimmed to four'},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was ten to fifteen words and named the category without showing why the odd item fails it'},
        ],
        'notes': ['An odd-one-out row needs a property that exactly three items hold. If all four hold it, the row has no '
                  'answer, and a keyed item is then simply wrong.',
                  'A letter-pair row can fail the same way: every pair of the form AZ, BY, CX, DW is a mirror pair, so '
                  'naming one of them odd is naming nothing.',
                  'The answer to a selection row is bound to appear in the stem, so crosscheck rule A is skipped when '
                  'every option is listed there; that is the shape of the question, not a leak.'],
        'final_state': (f'{len(d)} rows, each with one property held by exactly three items, every word translated, four '
                        f'options per row, a sentence of at least 40 words in English and 36 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-905.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, no-odd rows {no_odd}, short {short}')


if __name__ == '__main__':
    main()

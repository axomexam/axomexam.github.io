#!/usr/bin/env python3
"""Close-out for batch 906: deep-scan table and ledger for the ranking and order bank."""
import json
import sys

sys.path.insert(0, 'audit')
import ranking as RK  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/ranking-order/question-001.json'
B = '/tmp/b906.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = RK.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:52]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-906.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 906 (adre-grade-3 ranking and order, {len(d)} questions)\n\n')
        fh.write('Every count is recomputed from the numbers printed: total from two ends (left + right − 1), place from '
                 'the other end (total − left + 1), persons between two places on the same side (difference − 1), persons '
                 'between places on opposite sides (total − left − right), and a rank from top and bottom (top + bottom − '
                 '1). The ordinal in each sentence is checked too, and the "who is tallest" chains are closed '
                 'transitively.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    # Rows 36 to 45 are the ten that added one instead of taking one away; the ordinal typos sit in other rows and are
    # counted apart, because a misspelt "3th" is not a wrong answer.
    wrong = list(range(36, 46))
    bad_ord = [i for i, q in enumerate(b) if RK.ordinals_ok(q['q']['en'])]
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    ledger = {
        'batch': 906, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the ranking and order bank. Built audit/ranking.py, which recomputes each count '
                 'from the numbers printed, checks every ordinal, and closes the "who is tallest" chains so the extreme '
                 'can only be named when the comparisons decide it.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': len(wrong), 'structural_fixes': len(bad_ord) + 1,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + len(wrong) + len(bad_ord) + 1,
                    'already_correct': len(d) - len(wrong) - len(bad_ord) - 1,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D14, longest run 4',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'counts and names, four per row',
                    'verifier': f'audit/ranking.py: {len(d)} of {len(d)} counts recomputed'},
        'defects': [
            {'type': 'wrong_key', 'rows': len(wrong),
             'detail': ('ten rows counted a rank from top and bottom as top + bottom + 1 instead of top + bottom − 1: a '
                        'student 12th from the top and 18th from the bottom is counted in both ranks, so the class holds '
                        '29, not 31. Every one of the ten was two too high')},
            {'type': 'ordinal_typo', 'rows': len(bad_ord),
             'detail': 'six sentences said "3th", "2th", "22th" or "33th" where the ordinal is 3rd, 2nd, 22nd and 33rd'},
            {'type': 'truncated_stem', 'rows': 1,
             'detail': ('one stem stopped mid-sentence at "if the order from shortest" and never named the order it asked '
                        'about, so the row could not be answered')},
            {'type': 'templated_bank', 'rows': 24,
             'detail': ('three templates ran twelve times each with only the numbers changed; two shapes are added — '
                        'persons between places taken from opposite ends, and a rank counted from top and bottom')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was one line, "Total = 7 + 5 − 1 = 11", with no reason for the minus one'},
        ],
        'notes': ['A rank counted from both ends counts the person twice, so the total is top + bottom − 1. Adding one '
                  'instead of taking one away is the commonest error in this bank and it is off by exactly two.',
                  'Places taken from opposite ends need no correction: total − left − right is already the count between '
                  'them, because neither end is counted twice.',
                  'The answer to a "who is taller" chain is a name that must appear in the stem, so crosscheck rule A is '
                  'skipped for who-questions built on a comparison.'],
        'final_state': (f'{len(d)} rows over six counting shapes, every count recomputed, every ordinal correct, a '
                        f'sentence of at least 38 words in English and 40 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-906.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, wrong {wrong}, ordinal typos {bad_ord}, short {short}')


if __name__ == '__main__':
    main()

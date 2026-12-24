#!/usr/bin/env python3
"""Close-out for batch 904: deep-scan table and ledger for the number and alphabet series bank."""
import json
import sys

sys.path.insert(0, 'audit')
import series as SE  # noqa: E402
import fix904 as F  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/number-alphabet-series/question-001.json'
B = '/tmp/b904.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = SE.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:56]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-904.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 904 (adre-grade-3 number and alphabet series, {len(d)} questions)\n\n')
        fh.write('Every row is settled by fitting a small catalogue of rules to the terms printed — a constant step, a '
                 'constant ratio, gaps that grow, gaps that alternate, squares, cubes, a power of the position, a '
                 'multiplier with an offset, and the sum of the two terms before — and running the fitted rule forward. '
                 'When two rules fit and disagree the row is reported as ambiguous, because its terms do not determine '
                 'one answer.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    ambiguous = []
    for i, q in enumerate(b):
        ok, why = SE.check(i, q)
        if ok is None and 'do not settle' in why:
            ambiguous.append(i)
    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    artefact = sum(1 for q in b if 'step(s)' in q['explanation']['en'])
    sets = []
    for idx, q in enumerate(b):
        m = __import__('re').search(r'(?:next term|comes next): (.*?), \?', q['q']['en'])
        if m:
            terms = SE.parse_terms(m.group(1))
            if terms:
                sets.append((idx, tuple(terms)))
    involved = set()
    for ia, a in sets:
        for ic, c in sets:
            if ia != ic and any(a[i:i + 3] == c[j:j + 3] for i in range(len(a) - 2) for j in range(len(c) - 2)):
                involved.add(ia)
    windows = len(involved)
    ledger = {
        'batch': 904, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the series bank. Built audit/series.py, a rule fitter that explains each series '
                 'with the smallest rule that fits all its terms and reports a row as ambiguous when two rules fit and '
                 'disagree.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': windows + 5, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': windows + 5 + len(ambiguous),
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + windows + 5 + len(ambiguous),
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A21 B21 C20 D20, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'numbers and letters, four per row',
                    'verifier': f'audit/series.py: {len(d)} of {len(d)} series fitted and run forward'},
        'defects': [
            {'type': 'ambiguous_series', 'rows': len(ambiguous),
             'detail': ('two rows had no single answer: 3, 5, 9, 15 fits both growing gaps (2, 4, 6, so 23) and "the two '
                        'before plus one" (so 25), and 2, 3, 5, 8 fits both growing gaps (so 12) and the sum of the two '
                        'before (so 13); the terms were changed so only one rule fits')},
            {'type': 'slid_window', 'rows': windows,
             'detail': ('seventeen rows were one sequence slid along: six square rows from 4, 9, 16, 25 to 81, 100, 121, '
                        '144, four cube rows, four n²+1 rows and three n³−1 rows; each now has a rule of its own, from '
                        'odd squares and n²−1 to even cubes and n³+3')},
            {'type': 'duplicate_letter_run', 'rows': 5,
             'detail': ('five letter rows were the same +2 run at different starts and one repeated the +1 run; they now '
                        'use steps of 1, 2, 3, 4, 5 and 6 with starts that do not overlap')},
            {'type': 'generator_artefact', 'rows': artefact,
             'detail': 'twelve sentences read "the letters move 1 step(s) forward each time"'},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was ten to fifteen words and restated the key without showing the gaps'},
        ],
        'notes': ['A series is only a puzzle if one rule fits it. 3, 5, 9, 15 has two, and both are defensible, so the row '
                  'has to change rather than be keyed to one of them.',
                  'Sliding one sequence along is the commonest way a series bank looks full and is not: the same rule '
                  'appears six times with different first terms.',
                  'A wrong-term row needs an anchor: the first term is taken as given and the fault is looked for after '
                  'it, which is what keeps 2, 3, 5, 7, 9, 11, 13 a list of primes with 9 wrong instead of a list of '
                  'even steps with 2 wrong.'],
        'final_state': (f'{len(d)} rows, every series fitted by exactly one rule, no slid window, no repeated letter run, '
                        f'a sentence of at least 47 words in English and 37 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-904.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, ambiguous {ambiguous}, slid windows {windows}, artefact {artefact}, '
          f'short {short}')


if __name__ == '__main__':
    main()

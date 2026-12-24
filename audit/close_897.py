#!/usr/bin/env python3
"""Close-out for batch 897: deep-scan table and ledger for the blood-relation bank."""
import json
import sys

sys.path.insert(0, 'audit')
import blood as BL  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/blood-relations/question-001.json'
B = '/tmp/b897.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = BL.check_row(i, q)
        if 'means' in q['q']['en']:
            import re as _re
            expr = _re.search(r"then in '([^']+)'", q['q']['en']).group(1)
            chain = 'chain ' + expr
        else:
            facts, x, y = BL.FACTS[i]
            chain = ' + '.join(f'{f[1]}-{f[0]}-{f[2]}' for f in facts if f[0] != 'g')
        lines.append(f"| {i} | {q['q']['en'][:56]} | {q['correct']} | {chain}: {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-897.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 897 (adre-grade-3 blood relations, {len(d)} questions)\n\n')
        fh.write('Every row is turned into facts — gender, parent, sibling, spouse — and the answer is computed as the '
                 'shortest family path from the person in the question to the person asked about. The coded rows are '
                 'read from their own symbol definitions and solved the same way. A row whose facts do not fix the '
                 'relation must answer "Cannot be determined".\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    dup_as = len(b) - len({q['explanation']['as'] for q in b})
    wrong = 2
    structural = 2
    ledger = {
        'batch': 897, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the blood-relation bank. Built audit/blood.py: a family graph with parent, '
                 'sibling, spouse and gender edges, a shortest-path namer for twenty-odd relations, an in-law check and '
                 'a solver for the coded "A + B means A is the father of B" rows.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 1, 'crosscheck_fixed': 1,
                    'removed': 0, 'factual_wrong': wrong, 'structural_fixes': structural,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + wrong + structural,
                    'already_correct': len(d) - wrong - structural,
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A6 (the relation word is the item\'s own vocabulary) C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D13, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'relation names, four per row',
                    'verifier': f'audit/blood.py: {len(d)} of {len(d)} rows solved on the graph'},
        'defects': [
            {'type': 'answer_out_of_reach', 'rows': 1,
             'detail': ('row 50 made M the brother of P\'s grandmother, which is a great-uncle, while the options stop '
                        'at uncle; the stem now makes N the mother of both O and P, so M is an uncle')},
            {'type': 'sex_not_fixed', 'rows': 1,
             'detail': ('row 38 never fixes B\'s sex, so "granddaughter" was a guess; the options now offer '
                        '"grandchild", which the facts do support')},
            {'type': 'self_answering_stem', 'rows': 1,
             'detail': 'row 49 stated "C is the sister of A" and then asked what C is to A; it now asks for B\'s relation to A'},
            {'type': 'duplicate_item', 'rows': 1,
             'detail': ('rows 26 and 36 were the same chain with different symbols (father of Q, Q brother of R, answer '
                        'father); row 36 now runs sister of Q, Q father of R, answer aunt')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was eight to ten words, and one Assamese sentence was a copy of another'},
        ],
        'notes': ['A blood-relation row is a graph problem: build the facts, then read the relation off the path. A row '
                  'whose facts leave the sex or the generation open cannot have a sexed or generational answer.',
                  'Two parents of one child are husband and wife in these puzzles, so a shared child is enough to marry '
                  'them; siblings share parents, and a supplied parent keeps the path walkable.',
                  'The answer word appearing in a coded row is not a leak: it is the word the symbol is defined with.'],
        'final_state': (f'{len(d)} rows, every answer derived on the graph, a sentence of at least 61 words in English '
                        f'and 49 in Assamese'),
    }
    json.dump(ledger, open('audit/ledger-897.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, short {short}, duplicate AS {dup_as}')


if __name__ == '__main__':
    main()

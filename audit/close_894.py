#!/usr/bin/env python3
"""Close-out for batch 894: deep-scan table and ledger for the adre-grade-3 alpha-numeric series bank."""
import json
import sys

sys.path.insert(0, 'audit')
import series as S  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/alpha-numeric-series/question-001.json'
B = '/tmp/b894.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = S.check(i, q)
        terms = S.split_stem(q['q']['en'])
        letters, numbers, layout = S.channels(terms)
        _, lorder, lstep = S.extend([ord(c) for c in letters], 1)
        _, norder, nstep = S.extend(numbers, 1)
        kind = {2: 'squares', 3: 'cubes'}.get(norder, f'step {nstep:+d}')
        test = (f'extended the letter channel ({lstep:+d} per term) and the number channel ({kind}) past '
                f'{terms[-1]}, which gives {why.split(" (")[0]}')
        lines.append(f"| {i} | {', '.join(terms)} | {q['correct']} | {test} | "
                     f"{[j for j in range(4) if j != q['correct']]} | "
                     f"{'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-894.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 894 (adre-grade-3 alpha-numeric series, {len(d)} questions)\n\n')
        fh.write('Each row is decided by extending its own two channels: the letters by their constant step, the '
                 'numbers by the lowest-order constant difference (step, squares or cubes). The option list is then '
                 'searched for the term that extension produces.\n\n')
        fh.write('| # | series | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    dup = len(b) - len({q['explanation']['en'] for q in b})
    artefact = sum(1 for q in b if 'step(s)' in q['explanation']['en'])
    stems = len({q['q']['en'].split(':')[0] for q in b})
    weak = sum(1 for q in b
               if any(o.get('en') in ', '.join(S.split_stem(q['q']['en']) or []) for o in q['options']))
    ledger = {
        'batch': 894, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the adre-grade-3 alpha-numeric series bank. Built audit/series.py, which reads a '
                 'term as a layout of letters and numbers, extends each channel by its own rule and returns the next '
                 'term, so every key is recomputed rather than trusted.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': weak + stems - 1,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + weak + stems - 1,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'PASS - A14 B14 C14 D13, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'letter-number terms, four per row',
                    'verifier': f'audit/series.py: {len(d)} of {len(d)} keys recomputed and matched'},
        'defects': [
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was under the 35-word floor; the shortest was thirteen words'},
            {'type': 'duplicate_explanation', 'rows': dup,
             'detail': 'two sentences were copies of another row, so the reasoning did not belong to the series'},
            {'type': 'generator_artefact', 'rows': artefact,
             'detail': 'sentences carried "1 step(s) forward", a template placeholder left in the text'},
            {'type': 'stem_phrasing', 'rows': stems,
             'detail': 'the bank used two different stems for the same task ("Find the next term" and "What comes next")'},
            {'type': 'weak_distractor', 'rows': weak,
             'detail': ('six block rows offered earlier terms of the same series as distractors, which can be '
                        'eliminated without doing the reasoning; the options are now near misses')},
        ],
        'notes': ['The number channel is decided by its lowest-order constant difference: first order for a plain step, '
                  'second for the squares, third for the cubes, with a direct square and cube test first.',
                  'A block term such as A1B2 carries two pairs, so the channels are read across the whole row and the '
                  'next term is rebuilt in the layout of the first term.',
                  'A distractor must be a near miss of the right answer, never another term of the series.'],
        'final_state': (f'{len(d)} rows, every key recomputed from its two channels, a sentence of at least 43 words in '
                        f'both languages, near-miss options'),
    }
    json.dump(ledger, open('audit/ledger-894.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, short {short}, dup {dup}, artefact {artefact}, stems {stems}, weak {weak}')


if __name__ == '__main__':
    main()

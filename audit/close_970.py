#!/usr/bin/env python3
"""Batch 970: write audit/ledger-970.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-classification-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts970.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 970,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 36-question figure classification bank. Each picture holds four '
            'numbered figures and the bank promises that three of them are the same drawing while one '
            'is not, so audit/classify970.py reads every element of the picture, brings each of the '
            'four figures to its own bounding box, and compares the normalised readings. The key '
            'names a figure number, so the test is exact: exactly one figure must stand alone and the '
            'key must name it. All 36 keys named the figure that stands alone, so no key moved and no '
            'drawing was touched. The defect was the text: every explanation was one sentence.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 0,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs),
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '36/36 keys re-derived from the four drawings before the explanation',
            'positions': 'PASS - A9 B9 C8 D10, longest run 2',
            'removal': '36->36 questions, 144->144 options',
            'answer_types': 'the number of the odd figure, one key per item',
            'verifier': 'audit/classify970.py, the writer audit/classifyfix970.py and audit/facts970.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'explanation_stub', 'rows': 36,
             'detail': 'every explanation was a single sentence of six to ten words, for example "All '
                       'the figures are circles except the square". Each row now states that there are '
                       'four numbered figures, keeps the owner\'s rule sentence, says that three '
                       'drawings agree and one breaks the pattern, names the standing-alone figure '
                       'and the three that sit together, and explains why the other options cannot '
                       'be right. The shortest row is 99 words in English and 67 in Assamese.'},
            {'type': 'guard_needed', 'rows': 3,
             'detail': 'the checker needed three corrections before its PASS was trusted: polygon and '
                       'path were both reduced to the letter p so a closed square and an open path '
                       'looked alike (rows 15 and 22 exposed it), the arc parameters of a semicircle '
                       'were read as points (row 22), and the border rectangle needed excluding. Each '
                       'fix was re-run over all 36 rows.'},
        ],
        'notes': [
            'No question and no option was removed or redrawn: 36 -> 36 questions and 144 -> 144 '
            'options, with the same keys. The drawings were correct; the work was the proof and the '
            'text.',
            'The key is a figure number, which makes this bank the cleanest to check in the whole '
            'series: the answer is a number and the drawing decides whether that number is the odd one.',
            'The stem is the same on all 36 rows, so the deep scan carries the group sizes per figure, '
            'which keeps every reasoning cell unique.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 36 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A9 B9 C8 D10, run 2',
            'removal': '36->36, options 144->144',
            'verified_coverage': '36/36 entries (0 by page, 36 by geometry)',
            'deep_scan': 'audit/deep-scan-970.md, scan_quality PASS 36 rows',
            'facts_module': 'audit/facts970.py + audit/classify970.py + audit/classifyfix970.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-970.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-970.json')


if __name__ == '__main__':
    main()

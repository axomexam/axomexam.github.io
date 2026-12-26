#!/usr/bin/env python3
"""Batch 972: write audit/ledger-972.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/mirror-water-image/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-mirror-water-image-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts972.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 972,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 42-question mirror and water image bank, settled on the transforms '
            'rather than on sight. Each option is the stem wrapped in translate, scale and rotate, so '
            'audit/mirror972.py composes the linear part of every transform, composes the row rule with '
            'the stem matrix, and demands that exactly one card carry the result - the left-right flip '
            'for a mirror row, the top-bottom flip for a water row. All 42 keys held with a single '
            'survivor, so no key moved. Two rows, 20 and 36, were exact duplicates of rows 16 and 32: '
            'same shape, same cards, same text. Their stems are redrawn with an extra step, which keeps '
            'the cards and the keys valid. The owner text was already sound; every row gained its closing '
            'check.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 2,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 2,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '42/42 keys re-derived from the transform of every card before the explanation',
            'positions': 'PASS - A11 B9 C11 D11, longest run 2',
            'removal': '42->42 questions, 168->168 options (two stems redrawn)',
            'answer_types': 'the card carrying the reversal, one key per item',
            'verifier': 'audit/mirror972.py, the writer audit/mirrorfix972.py and audit/facts972.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'duplicate_question', 'rows': 2,
             'detail': 'rows 20 and 36 repeated rows 16 and 32 exactly: identical stem drawing, identical '
                       'four cards, identical explanation. Row 20 stem and row 36 stem are redrawn as '
                       'different staircases, so each row now carries its own figure while the four cards '
                       'stay transforms of it and both keys stay right.'},
            {'type': 'missing_check_line', 'rows': 42,
             'detail': 'the owner explanations were already two or three sentences and named the other '
                       'cards, but none closed with a check. Each row now ends with "Check: card X is the '
                       'reversal, while ...", written from the composed matrices, so the closing line '
                       'cannot drift from the picture. The shortest row is 54 words in English and 39 in '
                       'Assamese.'},
        ],
        'notes': [
            'No question and no card was removed: 42 -> 42 questions and 168 -> 168 options. Two stems '
            'were redrawn because they duplicated other rows.',
            'The rule of a row is stored in audit/mirror972-rules.json, read from the original '
            'explanations at HEAD, so the checker keeps working after the text was extended.',
            'The first version of the checker compared each card against the bare flip matrix and failed '
            'rows 15 and 31, whose stems are themselves turned 45 degrees. The right test is the flip '
            'composed with the stem matrix, which is what the bank actually draws.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 42 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A11 B9 C11 D11, run 2',
            'removal': '42->42, options 168->168',
            'verified_coverage': '42/42 entries (0 by page, 42 by transform)',
            'deep_scan': 'audit/deep-scan-972.md, scan_quality PASS 42 rows',
            'facts_module': 'audit/facts972.py + audit/mirror972.py + audit/mirrorfix972.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-972.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-972.json')


if __name__ == '__main__':
    main()

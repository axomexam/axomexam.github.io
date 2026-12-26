#!/usr/bin/env python3
"""Batch 975: write audit/ledger-975.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/number-alphabet-series/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-number-alphabet-series-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts975.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 975,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 52-question number and letter series bank, settled by fitting a rule '
            'to every drawn term. audit/series975.py knows arithmetic, geometric, perfect squares, '
            'perfect cubes, a constant second step, a geometric step, an arithmetic ratio, a repeating '
            'step, two interleaved runs, a Fibonacci style sum, primes, constant letter steps, letter '
            'steps that grow or repeat, and mixed letter-number terms read component by component with '
            'the letter face chosen by the run that owns the next index. A rule may speak only if it '
            'fits every term, and exactly one option may follow it. All 52 keys held: no key changed and '
            'no option was touched. The owner sentence already named the step, so each row kept it and '
            'gained a closing check.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 1,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 1,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '52/52 keys re-derived by fitting a rule to every term before the explanation',
            'positions': 'PASS - A13 B13 C13 D13, longest run 2',
            'removal': '52->52 questions, 208->208 options, none touched',
            'answer_types': 'the next number, the next letter or the next mixed term, one key per item',
            'verifier': 'audit/series975.py, the writer audit/seriesfix975.py and audit/facts975.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'gate_exemption_missing', 'rows': 1,
             'detail': 'row 37, the two-letter series AZ BY CX DW, carries two-letter options, and the '
                       'language gate read them as untranslated text. The options are the material of '
                       'the puzzle, so the row is marked type "letter", which is the gate\'s own '
                       'exemption for letter -series options. No option text changed.'},
            {'type': 'missing_check_line', 'rows': 52,
             'detail': 'the owner explanations named the step but none closed with a check. Each row now '
                       'ends with the run written out and the next term it forces, so the closing line '
                       'cannot drift from the data.'},
        ],
        'notes': [
            'No question and no option was removed or altered: 52 -> 52 questions and 208 -> 208 '
            'options. Only row 37 gained a type marker for the language gate.',
            'Eight rule families had to be added before the checker could speak on every row: a '
            'geometric step, an arithmetic ratio, a repeating step, interleaved runs on either side, '
            'letter steps that grow, and mixed terms read component by component.',
            'The checker never reads the explanation to decide an answer, so its PASS is independent of '
            'the text that was written afterwards.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 52 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A13 B13 C13 D13, run 2',
            'removal': '52->52, options 208->208',
            'verified_coverage': '52/52 entries (0 by page, 52 by rule)',
            'deep_scan': 'audit/deep-scan-975.md, scan_quality PASS 52 rows',
            'facts_module': 'audit/facts975.py + audit/series975.py + audit/seriesfix975.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-975.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-975.json')


if __name__ == '__main__':
    main()

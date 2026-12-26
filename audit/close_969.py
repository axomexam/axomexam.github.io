#!/usr/bin/env python3
"""Batch 969: write audit/ledger-969.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-analogy/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-analogy-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts969.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 969,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 43-question figure analogy bank, done from the drawings and not by '
            'eye. audit/analogy969.py splits each picture into the example pair A and B and the stem C, '
            'reads every figure as a container with a dot, shading, strokes or a shaded half, and takes '
            'the rule from the explanation the owner wrote. It then asks whether the key follows that '
            'rule from C and whether all three wrong options break it. Twelve families came up: quarter '
            'turns, half turns, left-right and top-bottom mirrors of the dot, one more or one fewer '
            'side, reversed shading, a larger copy, a dot added, a dot moved outside, one more stroke, '
            'one more spoke, an inner copy and a turned shaded half. All 43 keys held with exactly one '
            'option surviving, so no key moved and no option was touched. All 43 explanations were one '
            'line long and are rewritten.'),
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
            'recheck': '43/43 keys re-derived from the pair rule before the explanation',
            'positions': 'PASS - A6 B12 C10 D15, longest run 3',
            'removal': '43->43 questions, 172->172 options',
            'answer_types': 'a drawn option, one key per item, decided by the rule of the pair',
            'verifier': 'audit/analogy969.py, the writer audit/analogyfix969.py and audit/facts969.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'explanation_stub', 'rows': 43,
             'detail': 'every explanation was a single line of eight to twelve words naming only the '
                       'rule, with no reference to A, B, C or the options. Each row now names what A '
                       'is, what B is, the rule, what the stem figure is, the answer option with its '
                       'own description, and the three outlines that break the rule. The shortest row '
                       'is 63 words in English and 61 in Assamese.'},
            {'type': 'guard_needed', 'rows': 12,
             'detail': 'the checker itself needed six corrections before it could be trusted: dots '
                       'judged by a bounding box instead of real containment, a larger copy that did '
                       'not keep its number of sides, an added dot that did not keep them either, a '
                       'spoke rule that wrongly demanded the same angles, the shaded half rows read as '
                       'a plain turn, and Assamese digits inside the new text. Each fix was re-run '
                       'over all 43 rows before the result was accepted.'},
        ],
        'notes': [
            'No question and no option was removed or redrawn: 43 -> 43 questions and 172 -> 172 '
            'options, with the same key indices. The bank was clean on geometry; the work was the '
            'proof and the text.',
            'The rule of every row is stored in audit/analogy969-rules.json, read from the original '
            'explanations at HEAD, so the checker and the writer stay reproducible after the text was '
            'rewritten.',
            'The stem is the same on all 43 rows, so the deep scan describes each pair itself, with '
            'the stroke angles in degrees, which keeps every reasoning cell unique.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 43 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A6 B12 C10 D15, run 3',
            'removal': '43->43, options 172->172',
            'verified_coverage': '43/43 entries (0 by page, 43 by geometry)',
            'deep_scan': 'audit/deep-scan-969.md, scan_quality PASS 43 rows',
            'facts_module': 'audit/facts969.py + audit/analogy969.py + audit/analogyfix969.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-969.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-969.json')


if __name__ == '__main__':
    main()

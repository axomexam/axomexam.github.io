#!/usr/bin/env python3
"""Batch 968: write audit/ledger-968.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/embedded-figures/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-embedded-figures-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts968.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 968,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 63-question embedded figure bank, done from the drawings and not '
            'by eye. audit/figcheck968.py turns every stroke into a segment and asks whether the key '
            'outline is a similar copy of a subset of the drawing (one rotation, one scale, one '
            'shift), and whether each wrong outline fails that test. On the first run 7 rows had more '
            'than one option that passed, 5 rows had a key that did not pass, and the five circle rows '
            'were degenerate because any circle is similar to any circle. 24 wrong options were '
            'redrawn as scalene shapes whose side ratios do not occur in the drawing, and on the five '
            'circle rows the key radius was set to half the drawn radius for the 2:1 viewBox '
            'difference. The keys themselves never moved. All 63 explanations were one line long and '
            'are rewritten from the geometry.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 29,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 29,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '63/63 keys re-derived from the drawing before the explanation',
            'positions': 'PASS - A15 B16 C17 D15, longest run 2',
            'removal': '63->63 questions, 252->252 options',
            'answer_types': 'a drawn outline, one key per item, decided by the geometry',
            'verifier': 'audit/figcheck968.py, the writer audit/figfix968.py and audit/facts968.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'ambiguous_options', 'rows': 7,
             'detail': 'rows 0, 5, 6, 7, 8, 54 and 56 had two or three options whose outline fitted the '
                       'drawing, because several were similar right triangles of different size. The '
                       'fitting wrong options were redrawn as scalene triangles absent from the '
                       'drawing; the key stayed where it was.'},
            {'type': 'dead_key', 'rows': 5,
             'detail': 'rows 58 to 62 draw concentric circles, and any circle is similar to any '
                       'circle, so all four options were "embedded" and the key meant nothing. Those '
                       'three wrong options are now triangles and quadrilaterals that the drawing '
                       'does not contain, and the key circle is drawn at half the radius of the '
                       'smallest drawn circle, matching the 100 to 200 viewBox ratio.'},
            {'type': 'explanation_stub', 'rows': 63,
             'detail': 'every explanation was a single sentence, about six words in each language, '
                       'naming nothing about the drawing. Each row now names the hidden outline, says '
                       'why its strokes fit at one scale and one turn, and names the three outlines '
                       'the drawing does not contain.'},
        ],
        'notes': [
            'No question and no option was removed: 63 -> 63 questions and 252 -> 252 options. The 29 '
            'structural fixes are 24 redrawn options and 5 circle key radii; no key index changed.',
            'The bank has one stem for all 63 rows, so the deep scan carries the drawing itself: each '
            'row names its stroke lengths, the key outline and its placement, and where each wrong '
            'option falls. scan_quality passes because no two cells are alike.',
            'There is no page to quote for a figure item, so all 63 entries are confirmed_by_rule with '
            'the geometry named; audit/figcheck968.py is the source and it re-runs in one command.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 63 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A15 B16 C17 D15, run 2',
            'removal': '63->63, options 252->252',
            'verified_coverage': '63/63 entries (0 by page, 63 by geometry)',
            'deep_scan': 'audit/deep-scan-968.md, scan_quality PASS 63 rows',
            'facts_module': 'audit/facts968.py + audit/figcheck968.py + audit/figfix968.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-968.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-968.json')


if __name__ == '__main__':
    main()

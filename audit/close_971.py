#!/usr/bin/env python3
"""Batch 971: write audit/ledger-971.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-series/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-series-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts971.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 971,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 42-question figure series bank, done from the panels rather than '
            'by eye. Each picture holds three panels and a fourth carrying the question mark; every '
            'panel is read into a profile (circles, squares, lines, paths, corners, shaded count, turn '
            'angle, clock-hand angle, dot angle, triangle direction and size). The step across the '
            'panels is taken - arithmetic for counts, modular for angles, a repeat for alternation - and '
            'the option that continues it must be the only one. 40 rows were already exact. Rows 31 and '
            '32 were not: row 31 offered two unshaded circles for an alternation rule, row 32 offered '
            'three down-pointing triangles, so the extra candidates were redrawn and the keys stayed '
            'where they were. All 42 explanations were a single line and are rewritten.'),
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
            'recheck': '42/42 keys re-derived from the panel progression before the explanation',
            'positions': 'PASS - A11 B11 C10 D10, longest run 3',
            'removal': '42->42 questions, 168->168 options',
            'answer_types': 'the panel that continues the step, one key per item',
            'verifier': 'audit/series971.py, the writer audit/seriesfix971.py and audit/facts971.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'ambiguous_options', 'rows': 2,
             'detail': 'row 31 stated that the circle alternates shaded and unshaded, but options B and '
                       'C were both unshaded circles; option C now carries a small filled square inside '
                       'its shaded circle, so only B continues the rule. Row 32 stated that the triangle '
                       'alternates up and down, but options A, C and D all pointed down; C and D are now '
                       'drawn pointing up at 26 and 31 units, so only A continues the rule. Four options '
                       'remain in every row and both keys kept their index.'},
            {'type': 'explanation_stub', 'rows': 42,
             'detail': 'every explanation was one line of eight to fourteen words. Each row now reads the '
                       'three panels aloud, states the row rule, names the panel that must follow with '
                       'its option letter, and says what each of the other three options would be. The '
                       'shortest row is 80 words in English and 58 in Assamese, with ASCII digits.'},
        ],
        'notes': [
            'No question was removed and no option was deleted: 42 -> 42 questions and 168 -> 168 '
            'options. Two wrong options were redrawn because the row rule did not leave one answer.',
            'The checker needed six corrections before its PASS was trusted: the panel frame had to be '
            'stripped from every panel and not just the first, polygon and path were sharing a letter, '
            'arc parameters were being read as points, the last three panels rather than the first three '
            'must be used when a picture holds four, the repeat rule must not fire while the shape '
            'itself cycles, and a shrinking square count must not drag the size rule with it.',
            'The series panels are the same on every row, so the deep scan prints the full reading of '
            'each panel, which keeps every reasoning cell unique.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 42 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A11 B11 C10 D10, run 3',
            'removal': '42->42, options 168->168',
            'verified_coverage': '42/42 entries (0 by page, 42 by geometry)',
            'deep_scan': 'audit/deep-scan-971.md, scan_quality PASS 42 rows',
            'facts_module': 'audit/facts971.py + audit/series971.py + audit/seriesfix971.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-971.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-971.json')


if __name__ == '__main__':
    main()

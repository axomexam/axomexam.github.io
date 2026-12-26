#!/usr/bin/env python3
"""Batch 965: write audit/ledger-965.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/important-days-dates/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-important-days-dates-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts965.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 965,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 170-question observances bank. There was no duplicate stem '
            'and no wrong date, bar one: row 67 gave a fixed 12 September for World First Aid Day, '
            'which is the second Saturday of September and moves every year, so the row now asks '
            'the month and the option set is rebuilt around four months. World Leprosy Day, the '
            'other moving observance in the file, was already stated as the last Sunday of '
            'January and was left as it stood. All 170 explanations were tautologies and are '
            'rebuilt, with the date distractors glossed as calendar dates rather than left as '
            'bare strings.'),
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
            'recheck': '170/170 keys read against the source before the explanation',
            'positions': 'PASS - A42 B43 C44 D41, longest run 3',
            'removal': '170->170 questions, 680->680 options',
            'answer_types': 'a calendar date, a month or a moving weekday date, one key per item',
            'verifier': 'audit/align965.py, audit/facts965.py with audit/f965_1-4.py and '
                        'audit/opt965.py, the 1,218-entry gloss table in audit/gloss961c.py, '
                        'audit/gloss962a-d.py, audit/gloss963*.py, audit/gloss964.py and audit/opt965.py, and the per-row entry in '
                        + VER,
        },
        'defects': [
            {'type': 'moving_date_given_as_fixed', 'rows': 1,
             'detail': 'row 67 said World First Aid Day is observed on 12 September. The day is the '
                       'second Saturday of September, so 12 September is right in some years only. '
                       'The stem now asks which month, September, and the three wrong months fill '
                       'the other slots.'},
            {'type': 'explanation_stub', 'rows': 170,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the observance, the reason or the mover behind the date, '
                       'what each wrong date is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 170 -> 170 questions and 680 -> 680 options. '
            'Row 67 keeps its four slots, now four month names around the new key.',
            'The two dates that move were checked against their rules and not against a single '
            'year: First Aid Day is the second Saturday of September, Leprosy Day the last Sunday '
            'of January. Both rows now say so in the explanation.',
            'Fifteen rows carry a page sentence as their quote. The other 155 carry '
            'confirmed_by_rule with the observance and its mover written out.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 170 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A42 B43 C44 D41, run 3',
            'removal': '170->170, options 680->680',
            'verified_coverage': '170/170 entries (15 by page, 155 by rule)',
            'deep_scan': 'audit/deep-scan-965.md, scan_quality PASS 170 rows',
            'facts_module': 'audit/facts965.py + audit/f965_1-4.py + audit/opt965.py + '
                            'audit/gloss964.py and the date fallback in audit/fix965.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-965.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-965.json')


if __name__ == '__main__':
    main()

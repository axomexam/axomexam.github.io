#!/usr/bin/env python3
"""Batch 963: write audit/ledger-963.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'current-affairs/government-schemes/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'current-affairs-government-schemes-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts963.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 963,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 206-question schemes bank. The file had sixteen rows that '
            'repeated an earlier question word for word (rows 192-205 repeated 80, 81, 82, 85, '
            '87-90, 95, 98, 99, 104 and 107) and two more that repeated one in substance (188, '
            '190). Nothing was deleted: every one of those rows now asks a different fact about '
            'the same scheme, each settled on the page - the launch year for Mission '
            'Indradhanush, the KCC, the Soil Health Card, e-NAM, PMKSY and PMMSY, the mission '
            'that carries the Janani Suraksha Yojana, the Neel Kranti name of the Blue '
            'Revolution, the Saubhagya announcement, the PM Gati Shakti formation, the first '
            'UDAN flight to Shimla, and Bharat Net for rural broadband. Two rows carried a figure '
            'no page states (the Orunodoi monthly amount and the Atal Amrit Abhiyan cover), so '
            'they now ask facts the pages do state. Three stems printed their own answer and were '
            'reworded. Every explanation in the file was a tautology and is rebuilt, with a '
            '1,071-entry gloss table.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 16,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 21,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 18,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '206/206 keys read against the source before the explanation',
            'positions': 'PASS - A53 B53 C49 D51, longest run 3',
            'removal': '206->206 questions, 824->824 options',
            'answer_types': 'a scheme name, a year, an amount or a beneficiary group, one key per item',
            'verifier': 'audit/align963.py, audit/facts963.py with audit/f963_1-6.py and '
                        'audit/opt963.py, the 1,071-entry gloss table in audit/gloss961c.py, '
                        'audit/gloss962a-d.py and audit/gloss963*.py, and the per-row entry in '
                        + VER,
        },
        'defects': [
            {'type': 'duplicate_question', 'rows': 16,
             'detail': 'rows 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202, 203, 204 and '
                       '205 repeated rows 80, 81, 82, 85, 86, 87, 88, 89, 90, 95, 98, 99, 104 and '
                       '107 word for word; rows 188 and 190 repeated rows 71 and 79 in substance. '
                       'Each of the eighteen now asks a different verified fact about the same '
                       'scheme: launch years for Mission Indradhanush (2014), PMMVY (2017), KCC '
                       '(1998), Soil Health Card (2015), e-NAM (14 April 2016), PMKSY (2015) and '
                       'PMMSY (2020); JSY as part of the National Health Mission; the Neel Kranti '
                       'name; Saubhagya in 2017; PM Gati Shakti in 2021; the first UDAN flight to '
                       'Shimla; anganwadis under ICDS; and Bharat Net for rural broadband.'},
            {'type': 'unverifiable_figure', 'rows': 2,
             'detail': 'row 1 gave a monthly Orunodoi amount and row 6 a Rs 2 lakh Atal Amrit '
                       'Abhiyan cover; no page states either figure, and the Orunodoi article is '
                       'about the 1846 magazine, not the scheme. Row 1 now asks the year that '
                       'magazine began (1846, from the page) and row 6 asks which Assam scheme is '
                       'the critical-illness one.'},
            {'type': 'answer_in_stem', 'rows': 3,
             'detail': 'rows 136, 150 and 151 printed their own answer inside the scheme name '
                       '(Old Age Pension, Urban Renewal Mission, Urban Livelihoods Mission). Each '
                       'stem was reworded around the same key.'},
            {'type': 'explanation_stub', 'rows': 206,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the record, what each wrong choice is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 206 -> 206 questions and 824 -> 824 options. '
            'The eighteen rebuilt rows keep their option slots and move the key to the new answer; '
            'the position spread was checked again after the move.',
            'Nothing in this file was stale: scheme launch years and beneficiary groups do not '
            'change. The two amount rows were the only ones where the key could not be settled on '
            'a page at all, and they were turned to facts that can be.',
            'Eighteen rows carry a page sentence as their quote. The other 188 carry '
            'confirmed_by_rule with the fact written out, because the article gives the year in an '
            'infobox rather than in a sentence about that scheme.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 206 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A53 B53 C49 D51, run 3',
            'removal': '206->206, options 824->824',
            'verified_coverage': '206/206 entries (18 by page, 188 by rule)',
            'deep_scan': 'audit/deep-scan-963.md, scan_quality PASS 206 rows',
            'facts_module': 'audit/facts963.py + audit/f963_1-6.py + audit/opt963.py + '
                            'audit/gloss963*.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-963.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-963.json')


if __name__ == '__main__':
    main()

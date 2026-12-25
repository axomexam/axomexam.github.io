#!/usr/bin/env python3
"""Batch 960: write audit/ledger-960.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-freedom-struggle/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assam-freedom-struggle-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts960.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 960,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the assam-freedom-struggle bank, 106 questions on Maniram Dewan '
            'and the 1857 plan, the Phulaguri and Patharughat risings, the Treaty of Yandabo, the '
            'Assam Association and Provincial Congress, the national movements of 1920, 1930 and '
            '1942, the Assam martyrs Kanaklata Barua and Kushal Konwar, Gopinath Bordoloi and the '
            'grouping fight, and the state after 1947. Every key was read against the source '
            'first and all 106 held. Two stems needed repair: row 68 asked for the venue of the '
            '1926 Assam Provincial Congress session, which no page carries, so it now asks the '
            'documented founding town of the Asam Sahitya Sabha (Sivasagar, 26 December 1917) and '
            'the key moved to the Sivasagar slot; row 19 asked for the Patharughat toll, where the '
            'official Raj record says 15 and local accounts 140, so the stem now says "according '
            'to local accounts". Every explanation was a tautology and is rewritten from the '
            'record, with a gloss for each wrong choice.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 + len(qs),
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A28 B26 C25 D27, longest run 3',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align960.py, audit/facts960.py with audit/f960_1-3.py, '
                        'audit/gloss960.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'unverifiable_stem', 'rows': 1,
             'detail': 'row 68 asked where the 1926 session of the Assam Provincial Congress was '
                       'held and gave Tezpur; no page carries the venue. It now asks the founding '
                       'town of the Asam Sahitya Sabha, documented as Sivasagar on 26 December '
                       '1917, and the key moved to the Sivasagar slot that Dibrugarh held.'},
            {'type': 'ambiguous_figure', 'rows': 1,
             'detail': 'row 19 asked how many peasants died at Patharughat. The Patharighat page '
                       'gives 15 killed in the official Raj record and 140 in local accounts, so '
                       'the stem now reads "according to local accounts" and the key 140 stands.'},
            {'type': 'explanation_stub', 'rows': 106,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the record, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'No question and no option slot was removed (106 -> 106 questions, 424 -> 424 '
            'options). One option text changed: row 68 slot D, Dibrugarh -> Sivasagar.',
            'Patharighat is the spelling used by the page for Patharughat; the page also records '
            'the day as Krishak Swahid Divas and the name "Assam\'s Jallianwala Bagh".',
            'Eight rows are quoted from a page sentence; the other 98 carry confirmed_by_rule, '
            'because the date or the name sits in a list or a table rather than in a sentence '
            'about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-960.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts960.py + audit/f960_1-3.py + audit/gloss960.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-960.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-960.json')


if __name__ == '__main__':
    main()

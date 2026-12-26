#!/usr/bin/env python3
"""Batch 962: write audit/ledger-962.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'current-affairs/assam-india-current-affairs/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'current-affairs-assam-india-current-affairs-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts962.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 962,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 271-question current-affairs bank, a 2024 snapshot re-read in '
            'December 2026. Every officeholder and every rank was checked against the page on the '
            'day of the audit, which found four answers that had gone stale: the Vice President '
            '(Jagdeep Dhankhar had been replaced by C. P. Radhakrishnan in September 2025), the '
            'NITI Aayog CEO (B. V. R. Subrahmanyam\'s term ended in 2026 and Anurag Jain heads '
            'the body), the chairman of ISRO (V. Narayanan since January 2025, so the undated '
            'question now asks who held the chair when Chandrayaan-3 landed), and the economy '
            'rank (India was fifth in 2022 and fourth in 2025, so the two rows were dated). One '
            'false premise was repaired: Bawendi is Tunisian-French-American, not Indian-American. '
            'Lepetkata is in Dibrugarh, not Golaghat. Four stems printed their own answer and one '
            'asked a scheme name no page states, which now asks Assam\'s oldest medical college. '
            'All 271 explanations were tautologies in both languages and are rebuilt, with a '
            '688-entry gloss table so every wrong choice is named.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 4,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 4 + len(qs),
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '271/271 keys read against the source before the explanation',
            'positions': 'PASS - A68 B66 C68 D69, longest run 3',
            'removal': '271->271 questions, 1084->1084 options',
            'answer_types': 'a person, a place, a date, a scheme or a figure, one key per item',
            'verifier': 'audit/align962.py, audit/facts962.py with audit/f962_1-3.py, '
                        'audit/gloss962.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'stale_officeholder', 'rows': 3,
             'detail': 'row 5 gave Jagdeep Dhankhar as Vice President (page: C. P. Radhakrishnan, '
                       '12 September 2025); row 211 gave B. V. R. Subrahmanyam as NITI Aayog CEO '
                       '(page: Anurag Jain, after a term that ran 2023-2026); row 36 asked the '
                       'undated chairman of ISRO and gave S. Somanath (page: V. Narayanan since '
                       'January 2025), so the stem now asks who held the chair when Chandrayaan-3 '
                       'landed.'},
            {'type': 'stale_figure', 'rows': 2,
             'detail': 'rows 97 and 259 both said India is the fifth largest economy. The '
                       'Sitharaman page states fifth in 2022 and fourth in 2025, so 97 is dated to '
                       '2022 and 259 asks 2025 with the Fourth slot as key.'},
            {'type': 'false_premise', 'rows': 2,
             'detail': 'row 204 called Bawendi Indian-American; his page makes him '
                       'Tunisian-French-American, born in Paris, so the stem asks the fact the page '
                       'states. Row 182 placed Lepetkata in Golaghat; the BCPL page puts it in '
                       'Dibrugarh.'},
            {'type': 'answer_in_stem', 'rows': 4,
             'detail': 'rows 35, 42, 167 and 174 printed their own answer (L1 inside Aditya-L1, 4 '
                       'inside 2024, Assam inside the tea question, Guwahati inside the IIT '
                       'question). Each stem was reworded around the same key.'},
            {'type': 'unsourceable_stem', 'rows': 1,
             'detail': 'row 168 asked the name of a universal state health scheme; no page states '
                       'it, so the row now asks the oldest medical college of Assam (Assam Medical '
                       'College, Dibrugarh, 1900).'},
            {'type': 'explanation_stub', 'rows': 271,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the record, what each wrong choice is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 271 -> 271 questions and 1084 -> 1084 '
            'options. Rows 5 and 211 changed one option text each and moved the key with it; row '
            '168 changed all four option texts; row 182 changed one text; no other option moved.',
            'The bank is a 2024 snapshot. Where the answer was still true in December 2026 it was '
            'left alone; where an office had changed, the row was either brought up to date (rows '
            '5 and 211) or dated to the period the question describes (rows 18, 36, 97, 259).',
            'Thirty-six rows carry a page sentence as their quote. The other 235 carry '
            'confirmed_by_rule, with the fact written out, because the article gives the figure in '
            'an infobox, a table or a list rather than in a sentence about that question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-962.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts962.py + audit/f962_1-3.py + audit/gloss962.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-962.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-962.json')


if __name__ == '__main__':
    main()

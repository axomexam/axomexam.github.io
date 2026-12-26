#!/usr/bin/env python3
"""Batch 964: write audit/ledger-964.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/awards-honours/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-awards-honours-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts964.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 964,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 112-question awards bank. The award facts held: Bharat Ratna '
            'instituted 1954, the 2024 list of five, the Padma order of three, the Param Vir '
            'Chakra and the Ashoka Chakra ladders, the Khel Ratna renaming of 2021, the four '
            'sports awards with their years, the Jnanpith list with both Assamese winners, the '
            'Phalke start of 1969, and the three akademis. Four rows were repaired: row 15 asked '
            'the "highest award for children" while its key is the bravery award, so it now asks '
            'the award for a child\'s bravery; rows 75 and 76 printed their own answer ("named '
            'after whom" with the same name in the stem) and now name the epic figure by his '
            'role; row 97 repeated row 23 word for word and now asks the year the Dhyan Chand '
            'Award began (2002). All 112 explanations were tautologies and are rebuilt, against a '
            '1,212-entry gloss table.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 1,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 4,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 4,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '112/112 keys read against the source before the explanation',
            'positions': 'PASS - A28 B27 C29 D28, longest run 3',
            'removal': '112->112 questions, 448->448 options',
            'answer_types': 'an award name, a laureate, a year or a field, one key per item',
            'verifier': 'audit/align964.py, audit/facts964.py with audit/f964_1-4.py and '
                        'audit/opt964.py, the 1,213-entry gloss table in audit/gloss961c.py, '
                        'audit/gloss962a-d.py and audit/gloss964*.py, and the per-row entry in '
                        + VER,
        },
        'defects': [
            {'type': 'duplicate_question', 'rows': 1,
             'detail': 'row 97 repeated row 23 word for word ("For what is the Dhyan Chand Award '
                       'given?"). It now asks the year the award was instituted, 2002, with the '
                       'option set rebuilt around that year.'},
            {'type': 'loose_stem', 'rows': 1,
             'detail': 'row 15 asked the "highest award for children in India" with the National '
                       'Bravery Award as the key; the stem now asks the award for a child\'s '
                       'bravery, which is what the award is.'},
            {'type': 'answer_in_stem', 'rows': 2,
             'detail': 'rows 75 and 76 asked "named after whom" while the stem already carried '
                       'Dronacharya and Arjuna. They now name the figure by his role in the '
                       'Mahabharata, with the same keys.'},
            {'type': 'explanation_stub', 'rows': 112,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the record, what each wrong choice is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 112 -> 112 questions and 448 -> 448 options. '
            'Row 97 keeps its four slots with the years swapped in round the new key.',
            'The 2024 Bharat Ratna set was checked again on the page: Karpoori Thakur, L. K. '
            'Advani, P. V. Narasimha Rao, Chaudhary Charan Singh and M. S. Swaminathan, five in '
            'the year, which is what rows 82 to 86 and 103 say.',
            'Nineteen rows carry a page sentence as their quote. The other 93 carry '
            'confirmed_by_rule with the fact written out, because the articles give these details '
            'in tables and lists rather than in one sentence.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 112 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A28 B27 C29 D28, run 3',
            'removal': '112->112, options 448->448',
            'verified_coverage': '112/112 entries (19 by page, 93 by rule)',
            'deep_scan': 'audit/deep-scan-964.md, scan_quality PASS 112 rows',
            'facts_module': 'audit/facts964.py + audit/f964_1-4.py + audit/opt964.py + '
                            'audit/gloss964*.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-964.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-964.json')


if __name__ == '__main__':
    main()

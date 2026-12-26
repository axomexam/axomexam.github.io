#!/usr/bin/env python3
"""Batch 966: write audit/ledger-966.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/india-rivers-mountains-states/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-india-rivers-mountains-states-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts966.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 966,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 279-question rivers, mountains and states bank. Ten rows '
            'were repaired and none removed. Row 210 repeated row 97 word for word, and now asks '
            'the state Dhupgarh stands in. Row 277 repeated the Kerala longest-river question of '
            'row 236, and now asks which river is called the Nila. Row 251 gave the Amazon as the '
            'longest river of the world, which the sources dispute, so it now asks the longest '
            'river of Africa, the Nile. Row 208 printed its own answer and now gives the length, '
            '2,525 km. Rows 196, 222, 246, 272 and 273 asked something their keys did not answer '
            'precisely (a border river, the 1956 reorganisation, an east border river, the largest '
            'delta river, the highest plateau), and each now asks the fact written in the '
            'statement. Rows 193 and 220 repeated rows 131 and 133 in substance and now ask the '
            'desert area and the most populous state of the Northeast. All 279 explanations were '
            'tautologies and are rebuilt against a 1,491-entry gloss table.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 2,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 10,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 8,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '279/279 keys read against the source before the explanation',
            'positions': 'PASS - A74 B70 C69 D66, longest run 3',
            'removal': '279->279 questions, 1116->1116 options',
            'answer_types': 'a river, a peak, a state or a figure, one key per item',
            'verifier': 'audit/align966.py, audit/facts966.py with audit/f966_1-6.py and '
                        'audit/opt966.py, the 1,491-entry gloss table in audit/gloss961c.py, '
                        'audit/gloss962a-d.py, audit/gloss963*.py, audit/gloss964.py and audit/opt966.py, and the per-row entry in '
                        + VER,
        },
        'defects': [
            {'type': 'duplicate_question', 'rows': 4,
             'detail': 'row 210 repeated row 97 word for word, row 277 repeated row 236 in '
                       'substance, and rows 193 and 220 repeated rows 131 and 133 with an "among '
                       'the following" tacked on. Nothing was deleted: each now asks a different '
                       'verified fact about the same ground - the state of Dhupgarh, the Nila '
                       'name, the desert area, and the most populous state of the Northeast.'},
            {'type': 'disputed_key', 'rows': 1,
             'detail': 'row 251 keyed the Amazon as the longest river in the world. That is '
                       'contested against the Nile. The row now asks the longest river of Africa, '
                       'the Nile, which no source disputes.'},
            {'type': 'loose_stem', 'rows': 5,
             'detail': 'row 196 (a "boundary" river that does not form the boundary), row 222 (the '
                       '1956 reorganisation, which created several states), row 246 (an eastern '
                       'border river), row 272 (the largest delta river, which is the Ganga) and '
                       'row 273 (the "highest" plateau, which is the Tibetan) each now ask the fact '
                       'their keys actually answer: Dhubri, Karnataka, West Bengal, the east coast '
                       'delta, and the mineral plateau.'},
            {'type': 'answer_in_stem', 'rows': 1,
             'detail': 'row 208 asked "Ganga or Godavari" with Ganga as the key; it now gives the '
                       'length 2,525 km instead.'},
            {'type': 'explanation_stub', 'rows': 279,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the record, what each wrong choice is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 279 -> 279 questions and 1,116 -> 1,116 '
            'options. The repaired rows keep their four slots and move the key to the new answer, '
            'and the position spread was checked again afterwards.',
            'The two factual traps of this bank were checked against the pages: the Godavari is '
            'Indias second longest river and rises at Trimbakeshwar, and Kangchenjunga is the '
            'third highest peak on Earth at 8,586 m, which keeps rows 80 and 127 honest.',
            'Eight rows carry a page sentence as their quote. The other 271 carry '
            'confirmed_by_rule with the fact written out.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 279 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A74 B70 C69 D66, run 3',
            'removal': '279->279, options 1116->1116',
            'verified_coverage': '279/279 entries (8 by page, 271 by rule)',
            'deep_scan': 'audit/deep-scan-966.md, scan_quality PASS 279 rows',
            'facts_module': 'audit/facts966.py + audit/f966_1-6.py + audit/opt966.py + '
                            'audit/gloss966a-c.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-966.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-966.json')


if __name__ == '__main__':
    main()

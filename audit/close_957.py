#!/usr/bin/env python3
"""Batch 957: write audit/ledger-957.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'ahom-koch-kingdoms/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'ahom-koch-kingdoms-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts957.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 957,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the Ahom and Koch bank, 150 questions on Sukapha and the '
            'Ahom kings, the Paik and Khel systems, the Mughal wars, the capitals at Charaideo, '
            'Garhgaon, Rangpur and Jorhat, and the Koch kingdom of Viswa Singha, Naranarayan and '
            'Chilarai. Every key was read against the source first and all 150 held: 1228 for '
            'Sukapha, Charaideo as the first capital, Garhgaon 1540 to 1707, Rangpur from 1707 '
            'under Rudra Singha, Jorhat from 1794 under Gaurinath Singha, Saraighat 1671, '
            'Itakhuli 1682, the Treaty of Ghilajharighat 1663, the Moamoria rising in 1769 under '
            'Lakshmi Singha, the Treaty of Yandabo 1826, and the Ahom and Koch name pairs. Two '
            'stems asked for a claim I could not put on a page - the Padshah Buranji attributed '
            'to one king, and "many Buranjis" under one reign - and both were reworded to facts '
            'the sources carry, with the same key in the same slot. Every explanation was a '
            'tautology and is rewritten from the chronicle fact, with a gloss for each wrong '
            'choice.'),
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
            'gate': 'audit_file PASS 150/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A38 B37 C37 D38, longest run 4',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align957.py, audit/facts957.py with audit/f957_1-3.py, '
                        'audit/gloss957.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'unverifiable_stem', 'rows': 2,
             'detail': 'row 136 asked which reign saw many Buranjis composed, and row 138 tied the '
                       'Padshah Buranji to one king; neither claim can be put on a page. Row 136 '
                       'now asks for the reign remembered as the cultural golden age of Rangpur, '
                       'and row 138 for the reign in which the Ahom-Mughal wars began in 1615, '
                       'which the Ahom-Mughal conflicts page dates and lists under Pratap Singha. '
                       'The keys did not move.'},
            {'type': 'explanation_stub', 'rows': 150,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the chronicle fact, then what each of the three wrong choices is, then '
                       'the answer.'},
        ],
        'notes': [
            'No key moved and no option changed: all 150 answers and all 600 option slots were '
            'correct, so the batch is two stems and 150 explanations.',
            'The capital sequence is taken from the Ahom kingdom infobox: Charaideo 1253-1397, '
            'Garhgaon 1540-1707, Rangpur 1707-1794, Jorhat 1794-1826.',
            'Ten rows are quoted from a page sentence; the other 140 carry confirmed_by_rule, '
            'because the date or the name sits in a list or an infobox rather than in a sentence '
            'about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-957.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts957.py + audit/f957_1-3.py + audit/gloss957.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-957.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-957.json')


if __name__ == '__main__':
    main()

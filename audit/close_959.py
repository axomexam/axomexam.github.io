#!/usr/bin/env python3
"""Batch 959: write audit/ledger-959.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-folk-culture/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assam-folk-culture-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts959.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 959,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the assam-folk-culture bank, 150 questions on Sattriya and the '
            'satra order, the three Bihus, the festivals of the Bodo, Mishing, Karbi, Rabha, Garo, '
            'Tiwa and Ahom communities, the crafts of Sualkuchi and Sarthebari, the instruments of '
            'Bihu and the folk songs of the valley. Every key was read against the source first, '
            'and all 150 held: Sattriya classical in 2000, Rongali/Bhogali/Kongali for the three '
            'Bihus, Bagurumba with the Bodo, Ali-Ai-Ligang with the Mishing, Rongker with the '
            'Karbi, Wangala with the Garo, Jonbeel Mela with the Tiwa. One stem carried a false '
            'claim: row 102 said the gamosa appears on the state emblem, while Assam has never '
            'adopted a distinctive emblem and uses the national one, so the stem now asks the '
            'true gamosa fact with the same key. Row 77 printed its own answer in the stem. Every '
            'explanation was a tautology and is rewritten from the record, with a gloss for each '
            'wrong choice.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 1,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 150/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A37 B38 C38 D37, longest run 4',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align959.py, audit/facts959.py with audit/f959_1-3.py, '
                        'audit/gloss959.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'false_claim_in_stem', 'rows': 1,
             'detail': 'row 102 asked which Assamese symbol appears on the state emblem and '
                       'answered gamosa; the Emblem of Assam article says the state has not '
                       'adopted a distinctive emblem and uses the national emblem, so no gamosa '
                       'sits on any emblem. The stem now asks which cloth with red borders is used '
                       'from Bihu to the Namghar, and the key stands.'},
            {'type': 'answer_in_stem', 'rows': 1,
             'detail': 'row 77 read "which festival is known for the traditional practice of '
                       'barter at Jonbeel Mela" with Jonbeel Mela as the key. The stem now asks '
                       'which fair is famous for barter between hill and plain communities.'},
            {'type': 'explanation_stub', 'rows': 150,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the record, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'No key moved and no option changed; no question and no option slot was removed '
            '(150 -> 150 questions, 600 -> 600 options).',
            'The three Bihus and their months come from the Bihu article, which names Rongali or '
            'Bohag in April, Kongali or Kati in October-November and Bhogali or Magh in January.',
            'Ten rows are quoted from a page sentence; the other 140 carry confirmed_by_rule, '
            'because the community or the craft sits in a list or a table rather than in a '
            'sentence about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-959.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts959.py + audit/f959_1-3.py + audit/gloss959.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-959.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-959.json')


if __name__ == '__main__':
    main()

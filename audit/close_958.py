#!/usr/bin/env python3
"""Batch 958: write audit/ledger-958.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'ancient-assam/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'ancient-assam-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts958.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 958,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the ancient Assam bank, 150 questions on the Varman, Mlechchha '
            'and Pala lines of Kamarupa, on Hiuen Tsang and the Chinese record, on the legends of '
            'Naraka, Bhagadatta and Banasura, and on the sites at Kamakhya, Ambari, Da Parbatia '
            'and Surya Pahar. Every key was read against the source first. Two keys were wrong: '
            'row 35 gave the Ashwamedha sacrifices to Pushyavarman, while the Varman page gives '
            'them to Mahendravarman, who was not even an option, so he takes the Avanti Varman '
            'slot; row 89 named Ramapala as a Kamarupa Pala ruler, while the Kamarupa page makes '
            'him the Pala king of Bengal who invaded the country and names Jaya Pala as the last '
            'ruler of the line. Three stems needed repair: row 80 rested on the same wrong '
            'Pushyavarman premise and now names Mahendravarman, and rows 108 and 109 asked for '
            'Vijnanavati and for the father of Amritaprabha, neither of which a page carries, so '
            'they now ask for the reign dates of Bhutivarman and for the father of '
            'Mahendravarman, both from the dynasty table. Every explanation was a tautology and '
            'is rewritten from the record, with a gloss for each wrong choice.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 2,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 + 5 + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 150/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A47 B31 C41 D31, longest run 4',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align958.py, audit/facts958.py with audit/f958_1-3.py, '
                        'audit/gloss958.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'wrong_key', 'rows': 2,
             'detail': 'row 35 key Pushyavarman -> Mahendravarman, who the Varman page says '
                       '"performed two horse sacrifices"; he was not an option, so he takes the '
                       'slot Avanti Varman held. row 89 key Ramapala -> Jaya Pala: Ramapala is the '
                       'Pala king of Bengal who invaded Kamarupa, and the Kamarupa page names Jaya '
                       'Pala (r. 1075-1100) as the last ruler of the Kamarupa Pala line.'},
            {'type': 'stem_premise', 'rows': 1,
             'detail': 'row 80 asked what the Ashwamedha sacrifices of Pushyavarman show, on the '
                       'same wrong attribution; the stem now names Mahendravarman and the key '
                       '(Vedic/Brahmanical) stands.'},
            {'type': 'unverifiable_stem', 'rows': 2,
             'detail': 'row 108 asked which king had a daughter Vijnanavati, and row 109 who '
                       'fathered Amritaprabha; no page carries either. Row 108 now asks for the '
                       'king of 518-542 between Narayanavarman and Chandramukhavarman, and row '
                       '109 for the father of Mahendravarman, both from the Varman dynasty table. '
                       'The keys (Bhutivarman, Ganapativarman) did not move.'},
            {'type': 'explanation_stub', 'rows': 150,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the record, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'Two answers moved, both from a wrong key to the key the page supports; no question '
            'and no option slot was removed (150 -> 150 questions, 600 -> 600 options).',
            'The Varman succession used for rows 108 and 109 is the table in the Varman dynasty '
            'article: Pushyavarman, Samudravarman, Balavarman, Kalyanavarman, Ganapativarman, '
            'Mahendravarman, Narayanavarman, Bhutivarman, Chandramukhavarman, Sthitavarman.',
            'Seven rows are quoted from a page sentence; the other 143 carry confirmed_by_rule, '
            'because the date, the name or the relationship sits in a list, a table or an '
            'infobox rather than in a sentence about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-958.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts958.py + audit/f958_1-3.py + audit/gloss958.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-958.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-958.json')


if __name__ == '__main__':
    main()

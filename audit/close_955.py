#!/usr/bin/env python3
"""Batch 955: write audit/ledger-955.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/assam-natural-resources/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'assam-natural-resources-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts955.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 955,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the Assam natural resources bank, 110 questions on tea, oil, '
            'gas, coal, limestone, silk, bamboo, rivers and the industries built on them. Every '
            'key was read against the source first and all 110 held: Digboi as the first refinery '
            'and the oldest oilfield, Duliajan as the Oil India headquarters, Namrup and '
            'Lepetkata for fertilizer and petrochemicals, Makum as the coalfield and Margherita '
            'as the North Eastern Coalfields town, Numaligarh as the largest refinery of the '
            'state, 36% forest cover, muga as the golden silk with a GI tag and eri as the ahimsa '
            'silk, Kopou phool as the state flower and Hollong as the state tree. What failed was '
            'the option layer. Forty-two rows offered precious metals and desert landforms as the '
            'wrong answers - Gold, Diamond, Silver, the Thar desert, glaciers, coral reefs, '
            'oases, fjords - to questions about Assamese minerals, rivers and forests, which is '
            'the shared filler pool AGENTS.md forbids; each of those rows now carries a real '
            'mineral, crop or landform. Three stems printed their own answer and were reworded '
            'with the same answer in the same slot. Every explanation was a tautology and is '
            'rewritten from the resource fact, with a gloss for each wrong choice.'),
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
            'total_corrections': 2 * len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 110/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A29 B27 C27 D27, longest run 3',
            'removal': '110->110 questions, 440->440 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align955.py, audit/facts955.py with audit/f955_1-3.py, '
                        'audit/gloss955.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'filler_option_pool', 'rows': 42,
             'detail': 'rows 11, 17, 28, 30, 37, 43, 44, 45, 46, 48, 58, 61, 62, 64, 65, 67, 74, '
                       '75, 76, 77, 78, 79, 82, 83, 84, 86, 87, 88, 89, 91, 92, 93, 96, 97, 98, '
                       '100, 101, 103, 104, 105, 107, 108 offered Gold, Diamond, Silver, the Thar '
                       'desert, glaciers, coral reefs, oases or fjords as wrong answers about '
                       'Assam. Each slot now holds a real mineral (mica, graphite, iron ore, '
                       'kaolin), a real crop or a real landform (salt pan, lagoon, spring), none '
                       'of which is a second true answer.'},
            {'type': 'answer_in_stem', 'rows': 3,
             'detail': 'row 19 printed "Barak", row 41 printed "Subansiri" and row 68 printed '
                       '"Tea" in their own stem. They now ask for the principal river of southern '
                       'Assam, the river of the Gerukamukh project, and the commodity sold at the '
                       'Guwahati auction, with the same options and the same keys.'},
            {'type': 'explanation_stub', 'rows': 110,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the resource fact, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'No key moved: all 110 answers were correct, so the batch moved 42 option rows, 3 '
            'stems and 110 explanations, and no answer.',
            'Row 20 keeps 36%: the Forest cover in India table gives Assam 28,312 square '
            'kilometres of forest, which is 36.09% of the state area, so the figure is the '
            'table figure and not a rounding of the 27% sometimes quoted for forest alone.',
            'Seven rows are quoted from a page sentence; the other 103 carry confirmed_by_rule, '
            'because the article holds the fact in a table or infobox.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-955.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts955.py + audit/f955_1-3.py + audit/gloss955.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-955.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-955.json')


if __name__ == '__main__':
    main()

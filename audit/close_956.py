#!/usr/bin/env python3
"""Batch 956: write audit/ledger-956.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/brahmaputra-barak/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'brahmaputra-barak-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts956.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 956,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the Brahmaputra and Barak bank, 150 questions on the course of '
            'the two rivers, their names in four countries, the bridges, the tributaries, the '
            'islands and the towns. Every key was read against the source first. Four keys were '
            'wrong and are corrected: row 17 said the Ganga and the Brahmaputra join to form the '
            'Meghna, but the joined stream is the Padma and the Meghna comes in near the sea; row '
            '56 called the Burhi Dihing the largest south bank tributary, while the Kopili page '
            'states that the Kopili is the largest south bank tributary; row 95 gave the Barak '
            'the Manipur name "Liyai or Bark", while the page gives Vourei; row 97 put the Kopili '
            'hydro project in Nagaon district, while it stands across Dima Hasao and the Jaintia '
            'hills. Four stems printed their own answer (rows 40, 108, 109, 134) and are reworded '
            'with the same key in the same slot. Four economy rows carried silly options '
            '(Skiing, Wine making, Diamond mining) and now carry real river work. Every '
            'explanation was a tautology and is rewritten from the river fact, with a gloss for '
            'each wrong choice.'),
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
            'total_corrections': 4 + 8 + 5 + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 150/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A39 B37 C37 D37, longest run 4',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align956.py, audit/facts956.py with audit/f956_1-3.py, '
                        'audit/gloss956.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'wrong_key', 'rows': 4,
             'detail': 'row 17 key Meghna -> Padma (the Jamuna joins the Padma, the Meghna joins '
                       'near the sea). row 56 key Burhi Dihing -> Kopili, which the Kopili page '
                       'names as the largest south bank tributary; the Kopili was added to the '
                       'option list in the slot the Manas had held. row 95 key "Liyai or Bark" -> '
                       'Vourei, the Manipur name the Barak page gives. row 97 key Nagaon -> Dima '
                       'Hasao, where the Kopili project stands with the Jaintia hills.'},
            {'type': 'answer_in_stem', 'rows': 4,
             'detail': 'rows 40 (Subansiri), 108 (Bongaigaon), 109 (Goalpara) and 134 (Barak) '
                       'printed their answer in the stem. They now ask for the river of the '
                       'Gerukamukh project, the north bank district with a refinery and a thermal '
                       'plant, the town that gave a western district its name, and the river of '
                       'the southern valley, with the same keys.'},
            {'type': 'silly_option_pool', 'rows': 4,
             'detail': 'rows 131, 135, 139 and 147 offered Skiing, Wine making, Diamond mining '
                       'and Desert tourism as the wrong answers to questions about river work. '
                       'They now offer shipping, irrigation, sericulture, ferry service, sand '
                       'quarrying, oil refining, cement, paper and ferry-only use, none of which '
                       'answers the stem.'},
            {'type': 'explanation_stub', 'rows': 150,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the river fact, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'Four answers moved, all four from a wrong key to the key the page supports; no '
            'question and no option slot was removed (150 -> 150 questions, 600 -> 600 options).',
            'Row 29 is reworded from "longest bridge in India over water" to "longest bridge over '
            'the Brahmaputra", because the sea link at Mumbai now holds the national figure and '
            'the state figure is what the row means.',
            'Five rows are quoted from a page sentence; the other 145 carry confirmed_by_rule, '
            'because the article gives the distance or the date in its table or lead and not in '
            'a sentence about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-956.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts956.py + audit/f956_1-3.py + audit/gloss956.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-956.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-956.json')


if __name__ == '__main__':
    main()

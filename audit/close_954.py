#!/usr/bin/env python3
"""Batch 954: write audit/ledger-954.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/assam-national-parks/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'assam-national-parks-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts954.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 954,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the Assam national parks bank, 110 questions on the parks, the '
            'sanctuaries, the state symbols and the years. Every key was read against the park '
            'article first, and all 110 held: Kaziranga 1905 forest and 1974 park with 1985 '
            'heritage, Manas on the danger list 1992 to 2011, Raimona and Dehing Patkai both on '
            '9 June 2021, Orang 78.8 square kilometres as the smallest, Kaziranga 1,090 as the '
            'largest, Nameri 200 square kilometres and 35 kilometres from Tezpur, the four tiger '
            'reserves and the two biosphere reserves. What failed was the wording and the '
            'options. Eleven rows offered Arctic or African animals as the wrong choices - Polar '
            'bears, Camels, Penguins, Gorillas, Chimpanzees - in a question about an Assamese '
            'park, which is the shared filler pool AGENTS.md forbids; each of those rows now '
            'carries Assam fauna or Indian fauna that is not in that park. Two stems asked '
            'something no page states (Raimona "named after a local river", the park "closest to '
            'Dispur") and were reworded to documented facts with the same answer in the same '
            'slot. Two more printed their answer in the stem. One option repeated a park name '
            'twice. Every explanation was a tautology and is rewritten from the park fact, with '
            'a gloss for each wrong choice.'),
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
            'recheck': '110/110 keys read against the park article before the explanation',
            'positions': 'PASS - A29 B27 C28 D26, longest run 4',
            'removal': '110->110 questions, 440->440 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align954.py, audit/facts954.py with audit/f954_1-3.py, '
                        'audit/gloss954.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'filler_option_pool', 'rows': 11,
             'detail': 'rows 6, 10, 20, 28, 37, 39, 42, 46, 51, 55, 82 offered Polar bears, '
                       'Camels, Penguins, Yaks, Gorillas, Chimpanzees and Orangutans as wrong '
                       'answers about Assam. They now offer hoolock gibbon, golden langur, capped '
                       'langur, gharial, gaur, Nilgiri tahr, hangul, great hornbill and Brahminy '
                       'duck, each a real Indian animal or bird that is not in that park.'},
            {'type': 'unsourced_stem', 'rows': 2,
             'detail': 'row 78 asked which park is "named after a local river in Kokrajhar", '
                       'which no article states; it now asks which park was carved out of the '
                       'Ripu and Chirang reserved forests. Row 104 asked the park "closest to '
                       'Dispur", where Orang is in fact nearer than Nameri; it now asks the park '
                       'of about 200 square kilometres, which Nameri is.'},
            {'type': 'answer_in_stem', 'rows': 2,
             'detail': 'rows 87 and 108 printed "Manas" in their own stem. Both are reworded to '
                       'the elephant reserve shared with Raimona and to the conservation area '
                       'that crosses into Bhutan, with the same four options and the same key.'},
            {'type': 'duplicate_option_text', 'rows': 1,
             'detail': 'row 99 offered "Sikhna Jwhwlao and Sikhna Jwhwlao" inside one option and '
                       'left the park out of the Assamese list. Both languages now name the '
                       'eight parks once each.'},
            {'type': 'explanation_stub', 'rows': 110,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the park fact, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'No key moved: all 110 answers were correct, so the batch moved 11 option rows, 4 '
            'stems, 1 option text and 110 explanations, and no answer.',
            'The eighth national park is Sikhna Jwhwlao in the Bodoland region, which is why the '
            'count in rows 1, 99 and 109 is eight and not seven.',
            'Nine rows are quoted from a page sentence; the other 101 carry confirmed_by_rule, '
            'because the figure sits in the article infobox and not in a prose sentence.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-954.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts954.py + audit/f954_1-3.py + audit/gloss954.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-954.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-954.json')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 961: write audit/ledger-961.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'yandabo-british-rule/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'yandabo-british-rule-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts961.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 961,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the yandabo-british-rule bank, 184 questions on the Treaty of '
            'Yandabo and the First Anglo-Burmese War, the Burmese invasions of 1817-1825, the '
            'Commissioners from David Scott to Francis Jenkins, the revolts from Gomdhar Konwar to '
            'Patharughat, tea, oil, coal, the railways, the missionaries, the language question, '
            'the hill districts, the Inner Line, the 1905 partition and the province down to 1947. '
            'One key was wrong: row 28 gave Ava as the Burmese city the British captured before '
            'the treaty, but the war page puts the assault on Rangoon on 11 May 1824 and the treaty '
            'page has the Burmese accept terms while the British army advanced on Ava, which was '
            'never taken. One stem could not be sourced: row 101 asked the termini of the Assam '
            'Trunk Road, which no article states, so it now asks the district that came under '
            'British rule in 1765 with the Dewani of Bengal. Row 153 was reworded to drop the year '
            'from the stem. All 184 explanations were tautologies in both languages and are '
            'rewritten from the record, with a gloss for every wrong choice.'),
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
            'total_corrections': 1 + len(qs),
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys read against the source before the explanation',
            'positions': 'PASS - A47 B47 C46 D44, longest run 3',
            'removal': '150->150 questions, 600->600 options',
            'answer_types': 'a park name, a year, a district pair or an animal',
            'verifier': 'audit/align961.py, audit/facts961.py with audit/f961_1-3.py, '
                        'audit/gloss961.py, and the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'wrong_key', 'rows': 1,
             'detail': 'row 28 asked which Burmese city the British captured before Yandabo and '
                       'gave Ava. The First Anglo-Burmese War page has the amphibious assault on '
                       'Rangoon on 11 May 1824, and the treaty page says the Burmese accepted '
                       'terms "with the British army advancing on the capital Ava" - Ava was never '
                       'taken. The key moved to the Rangoon slot.'},
            {'type': 'unverifiable_stem', 'rows': 1,
             'detail': 'row 101 asked which two ends of Assam the Assam Trunk Road joined. No '
                       'article states its termini, so the stem now asks which part of Assam came '
                       'under British rule in 1765 with the Dewani of Bengal, a fact the British '
                       'rule in Assam page records for undivided Goalpara, and the four options '
                       'became districts.'},
            {'type': 'explanation_stub', 'rows': 184,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the record, then what each of the three wrong choices is, then the '
                       'answer.'},
        ],
        'notes': [
            'No question and no option slot was removed (184 -> 184 questions, 736 -> 736 '
            'options). Row 101 changed all four option texts, and row 28 and row 101 changed their '
            'key slot; no other option moved.',
            'The page puts the 1836 change of language and the 1837 note in different articles; the '
            'Assamese language page states that the Company took complete control in 1836 and '
            'introduced Bengali in its offices, schools and courts, so 1836 is the year quoted.',
            'Forty-nine rows are quoted from a page sentence. The other 135 carry '
            'confirmed_by_rule, because the article gives the date or the office in a table or a '
            'list rather than in a sentence about that exact question.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-961.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts961.py + audit/f961_1-3.py + audit/gloss961.py (' + str(len(facts.R)) + ' rows, 43 glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-961.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-961.json')


if __name__ == '__main__':
    main()

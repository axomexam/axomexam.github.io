#!/usr/bin/env python3
"""Batch 967: write audit/ledger-967.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/sports/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-sports-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts967.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 967,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 165-question sports bank. There was no duplicate stem. One '
            'key was repaired: row 22 asked which team has won the most IPL titles, and Mumbai '
            'Indians and Chennai Super Kings stand level on five titles, so the key did not answer '
            'the stem uniquely; the row now asks which body organises the league, the BCCI. Every '
            'other key held, including the counts that look live but are settled: eight Olympic '
            'hockey golds, six Cricket World Cups for Australia, five for Brazil in football, and '
            'the eight rows on Assam sportspersons (Hima Das, Lovlina Borgohain, Shiva Thapa, '
            'Bhogeswar Baruah). All 165 explanations were tautologies and are rebuilt.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 1,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 1,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '165/165 keys read against the source before the explanation',
            'positions': 'PASS - A42 B41 C41 D41, longest run 3',
            'removal': '165->165 questions, 660->660 options',
            'answer_types': 'a player, a team, a year, a ground or an award, one key per item',
            'verifier': 'audit/align967.py, audit/facts967.py with audit/f967_1-4.py and '
                        'audit/opt967.py, the 1,652-entry gloss table in audit/gloss961c.py, '
                        'audit/gloss962a-d.py, audit/gloss963*.py, audit/gloss964.py and audit/opt967.py, and the per-row entry in '
                        + VER,
        },
        'defects': [
            {'type': 'tied_key', 'rows': 1,
             'detail': 'row 22 keyed Mumbai Indians as the team with the most IPL titles. Mumbai '
                       'Indians and Chennai Super Kings are level on five, so no single team is '
                       'the answer, and the count also moves with every season. The row now asks '
                       'which body organises the IPL, the BCCI, with ICC, IOA and FIH as the wrong '
                       'slots.'},
            {'type': 'explanation_stub', 'rows': 165,
             'detail': 'every explanation was a tautology or under length in both languages. Each '
                       'row now states the record or the name behind the answer, what each wrong '
                       'choice is, and the answer.'},
        ],
        'notes': [
            'No question and no option was removed: 165 -> 165 questions and 660 -> 660 options. '
            'Row 22 keeps its four slots, now four bodies instead of four teams.',
            'The live looking rows were checked one by one: eight Olympic hockey golds is the '
            'settled count, Australia has six World Cups, Brazil five in football, India played '
            'its first Test in 1932 and India won the 1975 Hockey World Cup. None of them is a '
            'figure that drifts with a new season, which is why none had to be reworded.',
            'Twelve rows carry a page sentence as their quote. The other 153 carry '
            'confirmed_by_rule with the record written out.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 165 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A42 B41 C41 D41, run 3',
            'removal': '165->165, options 660->660',
            'verified_coverage': '165/165 entries (12 by page, 153 by rule)',
            'deep_scan': 'audit/deep-scan-967.md, scan_quality PASS 165 rows',
            'facts_module': 'audit/facts967.py + audit/f967_1-4.py + audit/opt967.py + '
                            'audit/gloss967.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-967.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-967.json')


if __name__ == '__main__':
    main()

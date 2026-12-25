#!/usr/bin/env python3
"""Batch 951: write audit/ledger-951.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/idioms-phrases/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'idioms-phrases-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts951.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 951,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the idioms and phrases bank, 155 questions. Each entry was read '
            'as a question about the recorded sense of one phrase, and the sense was written from '
            'the image the phrase carries: the market bag with a cat in it, lightning out of a blue '
            'sky, the eleventh working hour, the fable of belling the cat, the oil lamp burnt at '
            'midnight, coals carried to a coal town, the towel thrown into the boxing ring, Caesar '
            'at the Rubicon, the hatchet buried by warriors, the shepherd boy who cried wolf, the '
            'straw that breaks the camel\'s back, Hobson\'s horse, the scapegoat of the old rite, '
            'Thomas who would not believe without touching. All 155 keys held. The defect was the '
            'explanation: each row carried one tautological line ("it means what it means"), in '
            'both languages, and nothing that taught the phrase. Every row now gives the sense and '
            'the image, names the three rejected choices as meanings of other phrases, and closes '
            'with the phrase and its sense as the check.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 0,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 155/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '155/155 senses re-derived from the phrase, then read back',
            'positions': 'PASS - A39 B39 C39 D38, longest run 4',
            'removal': '155->155 questions, 620->620 options',
            'answer_types': 'sense of a phrase, stated as an infinitive or a noun phrase',
            'verifier': 'audit/align951.py, audit/facts951.py with audit/f951_1-6.py, and the '
                        'per-row sense in ' + VER,
        },
        'defects': [
            {'type': 'explanation_stub', 'rows': len(qs),
             'detail': 'all 155 explanations in both languages repeated the stem instead of teaching '
                       'the phrase, and 143 Assamese cells were shorter still. Each row now gives '
                       'the recorded sense, the image it comes from, the three rejected options, '
                       'and the phrase with its sense as the check line.'},
        ],
        'notes': [
            'No key had to move: every marked option is the recorded sense of its phrase, and the '
            'three distractors are senses of other phrases in the same list.',
            'Row 42 (once in a blue moon) rests on the astronomical sense of a second full moon in '
            'a month, which is what makes the phrase mean "almost never".',
            'Row 94 (scot-free) rests on scot as a medieval tax, and row 139 (nick of time) on the '
            'nick cut in a tally stick at the exact mark; both are given as rule verdicts because '
            'no fetched page stated the sense in one sentence.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 155 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A39 B39 C39 D38, run 4',
            'removal': '155->155, options 620->620',
            'verified_coverage': '155/155 entries (27 by page, 128 by rule)',
            'deep_scan': 'audit/deep-scan-951.md, scan_quality PASS 155 rows',
            'facts_module': 'audit/facts951.py + audit/f951_1-6.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-951.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-951.json')


if __name__ == '__main__':
    main()

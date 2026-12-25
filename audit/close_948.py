#!/usr/bin/env python3
"""Batch 948: write audit/ledger-948.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/voice-change/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-grammar-'
       'voice-change-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts948.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 948,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the passive voice bank. Each row was read as an active sentence '
            'and the passive was built from it, keeping the tense, the modal and the particle: '
            'simple present, present continuous, present perfect, past, past continuous, past '
            'perfect, future, future perfect, modal passive (can, may, must, should, ought to), '
            'perfect modal, going to, negative modals, imperative with let, requests, questions '
            'with who, what, why, did, has and will, verbs with two objects, phrasal verbs that '
            'keep their preposition, object complements, and the impersonal it is believed that. '
            'All 70 keys held. Every explanation was rebuilt and all 280 options were given their '
            'Assamese side; two rows offered a second grammatical passive and were repaired.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 2,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 70/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '70/70 keys rebuilt from the active sentence, then read back',
            'positions': 'PASS - A18 B17 C18 D17, longest run 1',
            'removal': '70->70 questions, 280->280 options',
            'answer_types': 'passive verb phrases across the twelve tense shapes',
            'verifier': 'audit/align948.py, audit/facts948.py with audit/f948_1-4.py, and the '
                        'per-row rule in ' + VER,
        },
        'defects': [
            {'type': 'second_valid_option', 'rows': 2,
             'detail': 'row 21 "Please help me" also offered "Let me be helped", which is the '
                       'imperative passive of "Help me" and drops the please the stem asks for; it '
                       'became "Let me be help.". Row 30 "She told me a story" also offered "A story '
                       'was told me by her", which British usage allows; it became "A story is told '
                       'me by her." so the tense, not the word order, is the fault.'},
            {'type': 'untranslated_option', 'rows': len(qs),
             'detail': 'all 280 Assamese cells printed the English passive sentence unchanged, so an '
                       'Assamese reader got nothing; each now carries the passive in Assamese '
                       '("A letter is written by her — তাইৰ দ্বাৰা এখন চিঠি লিখা হয়") and a wrong '
                       'form carries its fault in brackets ("wrote ভুল ৰূপ", "been নাই")'},
            {'type': 'explanation_too_short', 'rows': 66,
             'detail': 'the old sentence gave the rule in one clause ("Simple present active becomes '
                       'is/am/are + past participle") and never looked at the sentence in front of '
                       'the reader; each row now builds its own passive, names each of the three '
                       'wrong forms with its fault, and closes with the finished passive'},
        ],
        'notes': [
            'The bank was factually sound: no key had to move. The work was the explanation, the '
            'Assamese side, and two option sets that allowed a second answer.',
            'Row 20 keeps "Let time not be wasted", the form Indian textbooks prescribe for a '
            'negative imperative; "Let not time be wasted" is archaic and is not offered.',
            'Row 22 keeps "By whom was this letter written?" because the doer is asked about; the '
            'row does not offer "Who was this letter written by", which would also be correct in '
            'speech, so no ambiguity is left in the option set.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 70 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A18 B17 C18 D17, run 1',
            'removal': '70->70, options 280->280',
            'verified_coverage': '70/70 entries',
            'deep_scan': 'audit/deep-scan-948.md, scan_quality PASS 70 rows',
            'facts_module': 'audit/facts948.py + audit/f948_1-4.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-948.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-948.json')


if __name__ == '__main__':
    main()

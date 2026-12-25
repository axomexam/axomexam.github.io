#!/usr/bin/env python3
"""Batch 949: write audit/ledger-949.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/error-detection/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'error-detection-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts949.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 949,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the error-detection bank. Each of the 110 sentences was read on '
            'its own and the marked word was tested against the rule it breaks: subject-verb '
            'agreement (do/does, have/has, was/were, each, neither, one of, the number of, a '
            'number of), tense and participle (has came, have saw, is knowing, since morning with '
            'a present verb, present perfect with yesterday), article and noun number (a umbrella, '
            'an European, furnitures, informations, advices, scenery, news, mathematics), '
            'comparatives (more taller, most best, senior than, superior than, prefer than, less '
            'and fewer), fixed prepositions (good at, married to, angry with, suffer from, '
            'apologize to, discuss, reach, order, prevent from, capable of, used to, excuse for, '
            'look forward to), double negatives, pronoun case (Me and him, to she, himself for '
            'herself), question tags, correlatives (although ... but, because ... so, hardly ... '
            'when, no sooner ... than, not only ... but also), reported speech, subjunctive were, '
            'uncountable nouns and Indianisms (cousin brother, returned back). All 110 keys held. '
            'Three stems repeated another row word for word and were given sentences of their own; '
            'all 440 option cells were glossed in Assamese; every explanation was rebuilt so it '
            'names the rule, corrects the sentence and says which word to mark.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 3,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 3 + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 110/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys re-derived from the sentence, then read back',
            'positions': 'PASS - A28 B28 C27 D27, longest run 4',
            'removal': '110->110 questions, 440->440 options',
            'answer_types': 'single words and phrases lifted from the sentence',
            'verifier': 'audit/align949.py, audit/facts949.py with audit/f949_1-5.py, and the '
                        'per-row rule in ' + VER,
        },
        'defects': [
            {'type': 'duplicate_row', 'rows': 3,
             'detail': 'row 15 and row 86 asked "One of my friend is a doctor", row 21 and row 43 '
                       'asked "She is married with a doctor", and row 24 and row 91 asked "I / He '
                       'discussed about the matter". The later row of each pair keeps its own fault '
                       'word but got a sentence of its own: 43 "Rita is married with a teacher", '
                       '86 "One of my friend lives in Delhi", 91 "We discussed about the problem", '
                       'so three errors are taught instead of two being taught twice.'},
            {'type': 'untranslated_option', 'rows': len(qs),
             'detail': 'all 440 Assamese cells printed the English word, so an Assamese reader got '
                       'nothing. Each now gives the word\'s sense or its work in the sentence: '
                       '"does — সহায়ক ক্ৰিয়া does (একবচন)", "furnitures — আচবাববোৰ (ভুল বহুবচন)", '
                       '"with — সৈতে".'},
            {'type': 'explanation_too_short', 'rows': 85,
             'detail': 'the old line repeated the sentence ("He do not like tea — do is wrong") and '
                       'taught nothing. Each row now states the rule, gives the corrected sentence, '
                       'says which word to mark, and closes with the corrected sentence as a check.'},
            {'type': 'tautology', 'rows': 45,
             'detail': 'those 45 explanations repeated the stem words without giving a rule; all '
                       'were rebuilt on the rule behind the row (agreement, participle, article, '
                       'preposition pair, correlative, tag, subjunctive).'},
        ],
        'notes': [
            'No key had to move: every marked word does break its sentence. The bank was sound in '
            'fact and weak in teaching.',
            'Row 50 ("a very unique painting") rests on the textbook rule that unique has no '
            'degrees; some modern usage allows "very unique", so the row is defensible only as an '
            'exam convention and is kept as the board asks it.',
            'Row 54 ("I only have two rupees") turns on placement, not on a wrong word, and the '
            'corrected sentence moves only to "I have only two rupees".',
            'Row 103 keeps his after each, the form the boards prescribe; "their" is accepted in '
            'modern usage but the row asks for the formal agreement.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 110 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A28 B28 C27 D27, run 4',
            'removal': '110->110, options 440->440',
            'verified_coverage': '110/110 entries',
            'deep_scan': 'audit/deep-scan-949.md, scan_quality PASS 110 rows',
            'facts_module': 'audit/facts949.py + audit/f949_1-5.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-949.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-949.json')


if __name__ == '__main__':
    main()

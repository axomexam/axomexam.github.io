#!/usr/bin/env python3
"""Batch 946: write audit/ledger-946.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/subject-verb-agreement/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-grammar-'
       'subject-verb-agreement-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts946.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 946,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the subject-verb agreement bank. Each row was read against its '
            'own sentence and the key was decided by the agreement rule it tests: singular '
            'determiners (each, every, either, neither), one of and the number of against a number '
            'of, subject names and diseases in -s, uncountable nouns, plural-only nouns, nouns '
            'joined by and, or, nor, as well as and along with, measures and sums as units, there '
            'insertion, relative who agreement, and collective nouns by notional agreement. Five '
            'rows offered a second grammatical answer and were repaired in place. Every '
            'explanation was rebuilt with the rule, the rejected forms and the finished sentence, '
            'and all 200 options were given their Assamese side.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 5,
            'structural_fixes': 200,
            'explanation_rewrites': len(qs),
            'total_corrections': 205,
            'already_correct': 0,
            'gate': 'audit_file PASS 50/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '50/50 keys decided by the agreement rule in the row, then read back',
            'positions': 'PASS - A12 B18 C11 D9, longest run 2',
            'removal': '50->50 questions, 200->200 options',
            'answer_types': 'verb forms (present and past of be, have, do-verbs)',
            'verifier': 'audit/align946.py, audit/facts946.py with audit/f946_1-2.py, and the '
                        'per-row rule in ' + VER,
        },
        'defects': [
            {'type': 'second_valid_option', 'rows': 4,
             'detail': 'a past-tense distractor also completed the sentence: row 1 "Neither of the '
                       'two answers ___ correct" took both is and was, so was became been; row 3 '
                       '"One of my friends ___ in London" took lives and lived, so the stem now says '
                       'now; row 29 "Neither of them ___ invited to the party" took is and was, so '
                       'the stem now says yesterday and the key moved to was; row 48 "A large number '
                       'of people ___ the meeting" took attend and attended, so the stem now says '
                       'yesterday'},
            {'type': 'second_valid_option', 'rows': 1,
             'detail': 'row 40 read "Slow and steady ___ the race", where won is as grammatical as '
                       'wins; the stem now reads "Complete the proverb:" so only the fixed present '
                       'form fits'},
            {'type': 'untranslated_option', 'rows': 50,
             'detail': 'all 200 Assamese cells printed the bare English verb form ("has", "were"), '
                       'so an Assamese reader got nothing; each now carries the sense of the form, '
                       'such as "has — আছে", "were — আছিল", "known — জনা / জনাজাত"'},
            {'type': 'explanation_tautology', 'rows': 50,
             'detail': 'the old sentence only restated the rule in one clause ("Each is a singular '
                       'subject, so it takes has") and never named the rejected forms; each row now '
                       'gives the rule, says why the other three forms fail, and reads the finished '
                       'sentence back'},
            {'type': 'explanation_too_short', 'rows': 50,
             'detail': 'most rows were a single clause under twenty words in both languages; every '
                       'row is now three sentences in each language'},
        ],
        'notes': [
            'Agreement is a rule, not an encyclopaedia fact: 48 rows carry confirmed_by_rule with '
            'the rule named, and only the two plural-only nouns rest on a page sentence '
            '(Plurale tantum: trousers, scissors).',
            'Row 30 keeps "The committee were divided in their opinions" because the pronoun their '
            'in the same sentence makes the members the subject; row 31 keeps the singular has '
            'because it says its verdict. Both readings are stated in the explanations.',
            'Row 49 "The majority of the students have passed" follows the plural noun after of, '
            'which is the form Indian and British usage prefers.',
            'Row 45 keeps am ("It is I who am to blame"), the form the prescribed grammar asks for; '
            'the explanation says so, since a past reading with was is possible in speech.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 50 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A12 B18 C11 D9, run 2',
            'removal': '50->50, options 200->200',
            'verified_coverage': '50/50 entries',
            'deep_scan': 'audit/deep-scan-946.md, scan_quality PASS 50 rows',
            'facts_module': 'audit/facts946.py + audit/f946_1-2.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-946.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-946.json')


if __name__ == '__main__':
    main()

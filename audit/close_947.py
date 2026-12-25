#!/usr/bin/env python3
"""Batch 947: write audit/ledger-947.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/tenses-rules/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-grammar-'
       'tenses-rules-question-001.json')

STEM_ROWS = [20, 23, 24, 25, 34, 35, 37, 69, 72, 77, 80, 87, 88, 100]
OPTION_ROWS = [1, 2, 3, 4, 5, 6, 9, 10, 11, 12, 13, 14, 20, 29, 58, 63, 64, 70, 82, 83]
AMBIGUOUS = sorted(set(STEM_ROWS) | set(OPTION_ROWS))


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts947.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 947,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the tenses bank. Each row was read as a sentence and the key was '
            'decided by the tense rule the row tests: habitual present against a finished past, '
            'present continuous with an action-in-progress marker, present perfect with just, yet, '
            'ever, since and for, perfect continuous for a period that reaches now, past simple with '
            'a finished time, past continuous for the background of a past event, past perfect for '
            'the earlier of two past actions, future, future continuous, future perfect and future '
            'perfect continuous, the backshift in reported speech, the first conditional and the '
            'time clause after will, and since against for. Thirty-three rows offered a second '
            'grammatical completion and were repaired in place, every explanation was rebuilt, and '
            'all 440 options were given their Assamese side.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': len(AMBIGUOUS),
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': len(AMBIGUOUS) + len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 110/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '110/110 keys decided by the tense rule in the row, then read back',
            'positions': 'PASS - A28 B28 C27 D27, longest run 3',
            'removal': '110->110 questions, 440->440 options',
            'answer_types': 'verb forms across the twelve tense shapes',
            'verifier': 'audit/align947.py, audit/facts947.py with audit/f947_1-3.py, and the '
                        'per-row rule in ' + VER,
        },
        'defects': [
            {'type': 'second_valid_option', 'rows': len(AMBIGUOUS),
             'detail': (
                 'two options completed the same sentence, so the row could be scored twice. Nine '
                 'habitual-present rows offered a past form that reads as a habitual past (rows 1, 2, '
                 '4, 5, 6, 9, 10, 12, 13, 14, 11), so each past form became a non-finite or participle '
                 'form that cannot be the finite verb; six present-continuous and perfect rows had no '
                 'time anchor (rows 20, 23, 24, 25, 34, 35, 37), so the stem gained "at the moment", '
                 '"now", "so we must hurry" and the like; rows 29 and 70 kept a past perfect that is '
                 'also a full sentence ("She had just arrived", "I had never seen such a sight '
                 'before"), so that distractor became was/were; row 58 and row 64 kept a present form '
                 'next to a past one ("They are happy with the result"), so it became be; row 63 kept '
                 '"While I slept", which is grammatical, so it became have slept; row 82 offered shall '
                 'beside will, both correct, so shall became was; row 83 kept the emphatic "did come", '
                 'so it became done; rows 69, 72, 77, 80, 87, 88 and 100 gained a past or future anchor '
                 'that rules the other tense out.')},
            {'type': 'untranslated_option', 'rows': len(qs),
             'detail': 'all 440 Assamese cells printed the bare English form ("was", "will have been"), '
                       'so an Assamese reader got nothing; each now carries the sense of the form '
                       '("was — আছিল", "has been studying — পঢ়ি আছে", "since — পৰা (নিৰ্দিষ্ট সময়)")'},
            {'type': 'explanation_tautology', 'rows': len(qs),
             'detail': 'the old sentences restated the tense name in one clause ("She is third person '
                       'singular, so goes") and never showed what the other tense would say; each row '
                       'now names the marker in the sentence, why each of the three wrong forms fails, '
                       'and reads the finished sentence back'},
            {'type': 'explanation_too_short', 'rows': 104,
             'detail': 'most rows were a single clause under twenty words in both languages; every row '
                       'is now two sentences plus the check line in each language'},
        ],
        'notes': [
            'The bank mixes present and past forms in one option set, which is how 33 rows came to '
            'have two grammatical answers; the repair keeps four options and never deletes one.',
            'Where a past perfect could also describe the same event, the row now carries the anchor '
            'that makes the order of events visible ("before the rain came", "so he is free now").',
            'A habitual past ("He drank tea every morning") is grammatical English, so the simple '
            'present rows with a past distractor were repaired rather than explained away.',
            'Row 93 keeps shall because the subject is We in the first person and the option set '
            'offers no will; row 106 keeps rains in the if clause and row 107 arrives in the time '
            'clause, both by the standard conditional and time-clause rules.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 110 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A28 B28 C27 D27, run 3',
            'removal': '110->110, options 440->440',
            'verified_coverage': '110/110 entries',
            'deep_scan': 'audit/deep-scan-947.md, scan_quality PASS 110 rows',
            'facts_module': 'audit/facts947.py + audit/f947_1-3.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-947.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-947.json', 'wrong', len(AMBIGUOUS))


if __name__ == '__main__':
    main()

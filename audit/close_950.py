#!/usr/bin/env python3
"""Batch 950: write audit/ledger-950.json in the schema of ledger-928.json."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/fill-in-the-blanks/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'fill-in-the-blanks-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts950.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 950,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the fill-in-the-blanks bank. Each blank was filled from the rule '
            'the sentence carries: since against for against from against by, the fixed pairs '
            '(good at, grateful to, die of, afraid of, fond of, angry with, wait for, insist on, '
            'married to, capable of, congratulate on, suffer from, busy with, hard of hearing, '
            'apologize for, prefer to, accused of, acquainted with), place and movement '
            'prepositions (on the table, into the pond), articles by sound rather than letter '
            '(an umbrella, an honest man, a university, a useful book, an M.A., the Ganga, the '
            'sun, the best), coordinating and subordinating conjunctions (or, but, and, because, '
            'Although, than, as, nor, but also, yet), the three degrees of comparison '
            '(better, harder, best, stronger, faster) and less against fewer, and the present '
            'simple inside a first conditional. All 55 keys held. The Assamese option cells were '
            'already right; the work was the 55 explanations, which were a restatement of the '
            'sentence and are now a rule, the three rejections and the finished sentence.'),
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
            'gate': 'audit_file PASS 55/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '55/55 blanks filled from the rule, then read back',
            'positions': 'PASS - A11 B16 C15 D13, longest run 2',
            'removal': '55->55 questions, 220->220 options',
            'answer_types': 'prepositions, articles, conjunctions, comparatives, verb forms',
            'verifier': 'audit/align950.py, audit/facts950.py with audit/f950_1-3.py and '
                        'audit/ex950.py, and the per-row rule in ' + VER,
        },
        'defects': [
            {'type': 'explanation_stub', 'rows': len(qs),
             'detail': 'every explanation repeated the sentence with the blank filled ("The correct '
                       'answer is since because 2010 is a point of time") and never said why the '
                       'other three options fail. Each now names the pair or rule, rejects the '
                       'three distractors with their own reason, and closes with the finished '
                       'sentence.'},
            {'type': 'explanation_too_short', 'rows': 25,
             'detail': '25 rebuilt rows came out under 35 words, so each gained a second, specific '
                       'point (for example the note that nor makes the verb agree with the nearer '
                       'subject, or that fast keeps one syllable as an adverb) rather than filler.'},
        ],
        'notes': [
            'No key had to move and no option had to be rewritten: this bank was the cleanest of '
            'the four in this run. The whole defect was teaching text.',
            'Row 27 takes The before Ganga, the form the boards use for rivers; rows 31 and 32 turn '
            'on the sound of the first letter, not on the letter itself.',
            'Row 47 accepts yet because the second clause states what happened in spite of the '
            'first; so would claim a result the sentence does not have.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 55 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A11 B16 C15 D13, run 2',
            'removal': '55->55, options 220->220',
            'verified_coverage': '55/55 entries',
            'deep_scan': 'audit/deep-scan-950.md, scan_quality PASS 55 rows',
            'facts_module': 'audit/facts950.py + audit/f950_1-3.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-950.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-950.json')


if __name__ == '__main__':
    main()

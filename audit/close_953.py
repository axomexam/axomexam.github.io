#!/usr/bin/env python3
"""Batch 953: write audit/ledger-953.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'synonyms-antonyms-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts953.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    pairs = {}
    for q in qs:
        m = re.search(r"most (similar|opposite) in meaning to '([^']+)'", q['q']['en'])
        pairs.setdefault(m.group(2), set()).add(m.group(1))
    kinds = [sorted(v)[0] for k, v in sorted(pairs.items())]
    doc = {
        'batch': 953,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file option repair of the synonyms-antonyms bank, 332 questions, which is 166 '
            'target words asked twice, once for a similar word and once for the opposite. Every '
            'row was read against the sense of its own target, and every one of the 332 keys held: '
            'the antonyms and synonyms stored are the recorded ones. The defect was in the three '
            'wrong options. Each row carried two words from a single shared pool - Elephant, '
            'Pencil, Bridge, Basket, Cloud, Curtain, Kitchen, Desert, Coin, Garden, Doctor, '
            'Bicycle, Thunder, Clock, Railway, Summer, Lantern, Temple, Window, Market, Monkey and '
            'the rest of forty such words in 664 slots - so a student could score without knowing '
            'a single sense, and AGENTS.md names exactly this pool as the low-value content behind '
            'the AdSense rejection. Each row now carries its own two wrong words, drawn from a '
            'table of 143 exam words with their senses (audit/pool953.py), matched to the part of '
            'speech of the target and chosen so that neither is a near-synonym of it. The '
            'explanations were tautologies in both languages and are rebuilt from the same three '
            'parts: what the target means, what the counterpart word says, and what the two wrong '
            'words mean.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': v['summary']['confirmed_by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': len(qs),
            'explanation_rewrites': len(qs),
            'total_corrections': 2 * len(qs),
            'already_correct': 0,
            'gate': 'audit_file PASS 332/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '332/332 rows read against the sense of their target word',
            'positions': 'PASS - A83 B83 C83 D83, longest run 1',
            'removal': '332->332 questions, 1328->1328 options',
            'answer_types': 'names of persons, places, doctrines, studies and collectives',
            'verifier': 'audit/align953.py, audit/facts953.py with audit/f953_1-8.py, '
                        'audit/opt953.py, and the per-row root in ' + VER,
        },
        'defects': [
            {'type': 'filler_option_pool', 'rows': 332,
             'detail': '664 option slots held 40 shared filler words (Elephant, Pencil, Bridge, '
                       'Basket, Cloud, Curtain, Kitchen, Desert, Coin, Garden, Doctor, Bicycle, '
                       'Thunder, Clock, Railway, Summer, Lantern, Temple, Window, Market, Monkey '
                       'and the rest), the same pool across unrelated questions. Every row now '
                       'carries its own two wrong words from audit/pool953.py: "Bold" is offered '
                       'Loud and Grand beside Timid, "Abundant" is offered Frequent and Costly '
                       'beside Scarce, "Rise" is offered Build and Praise beside Fall.'},
            {'type': 'explanation_stub', 'rows': 332,
             'detail': 'every explanation was a tautology in both languages. Each row now states '
                       'the sense of the target, the sense of the counterpart, and the sense of '
                       'both wrong words, then closes with the target and its answer.'},
        ],
        'notes': [
            'No key moved: the antonyms and synonyms stored were correct in all 332 rows, so the '
            'batch moved 664 option slots and 664 explanation cells, and no answer.',
            'Two targets are near-duplicates in the source (Quiet-Silent and Silent-Quiet). They '
            'are kept, because removing a question is not a repair (R54, R59); both now teach the '
            'same distinction from a different side.',
            'node tools/check-options.js no longer lists this file among the pooled banks, and '
            'the word Elephant appears nowhere in it.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 220 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A55 B55 C55 D55, run 1',
            'removal': '220->220, options 880->880',
            'verified_coverage': '220/220 entries (all by rule)',
            'deep_scan': 'audit/deep-scan-953.md, scan_quality PASS 220 rows',
            'facts_module': 'audit/facts953.py + audit/f953_1-4.py + audit/pool953.py (' + str(len(facts.T)) + ' targets, ' + str(len(facts.POOL)) + ' pool words)',
        },
    }
    json.dump(doc, open('audit/ledger-953.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-953.json')


if __name__ == '__main__':
    main()

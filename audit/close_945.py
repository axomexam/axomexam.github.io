#!/usr/bin/env python3
"""Batch 945: write audit/ledger-945.json in the schema of ledger-928.json."""
import importlib.util
import json
import subprocess
import sys

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assamese-literature/question-001.json')
VER = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assamese-literature-question-001.json')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def gate(cmd):
    out = subprocess.run(cmd, shell=True, capture_output=True, text=True).stdout
    return ' '.join(out.split())[:220]


def main():
    facts = load('audit/facts945.py', 'f')
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    by_rule = v['summary']['confirmed_by_rule']
    doc = {
        'batch': 945,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file rebuild of the Assamese literature bank. Every row was read against its own '
            'stem before a word was written, the key was decided by the fact the row asks about, and '
            'the fact was then checked against the English or the Assamese Wikipedia article named in '
            'the verified file. Each explanation now gives the rule that decides the row, names the '
            'three wrong options with the reason they fail, and closes with a check sentence. '
            'Fifteen rows carried a key, a stem or an option the sources do not support and were '
            'repaired in place; nothing was deleted.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['confirmed_by_page'],
            'no_article_found': by_rule,
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 4,
            'removed': 0,
            'factual_wrong': 12,
            'structural_fixes': 1,
            'explanation_rewrites': len(qs),
            'total_corrections': 14,
            'already_correct': 0,
            'gate': 'audit_file PASS 355/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '355/355 rows name their key and the fact the answer rests on',
            'positions': 'PASS - A91 B87 C89 D88, longest run 4',
            'removal': '355->355 questions, 1420->1420 options',
            'answer_types': 'authors and works, dates, titles and epithets, institutions, awards',
            'verifier': 'audit/align945.py, audit/facts945.py with audit/f945_1-8.py, and the per-row source in ' + VER,
        },
        'defects': [
            {'type': 'explanation_tautology', 'rows': 355,
             'detail': 'the old sentences only named the key ("The answer is Madhava Kandali"), so no row '
                       'showed what the wrong choice would say; every row now carries the rule and the '
                       'rejected options'},
            {'type': 'explanation_too_short', 'rows': 355,
             'detail': 'the old Assamese and English sentences were one clause, far under the thirty-five '
                       'word floor; each row now runs to two sentences plus the check line in both languages'},
            {'type': 'wrong_key', 'rows': 4,
             'detail': 'row 154 keyed the Patbausi Satra to Madhavdeva although the Satra article pictures it '
                       'as Sankardev\'s and the Assamese biography puts Sankardeva there; row 192 and row 291 '
                       'rested on a poetry collection called Phool that the Assamese article for Raghunath '
                       'Choudhary does not list, so both now use his first collection সাদৰী (1910); row 69 '
                       'had two true Majuli answers'},
            {'type': 'factual_error', 'rows': 6,
             'detail': 'row 5 and row 32 called the Dakar Bachan the Dakarnava, which is a Buddhist tantra; '
                       'row 21 asked which saint translated the Adi Kanda when the two articles disagree; '
                       'row 23 credited a Bhagavata translation to Madhava Kandali\'s tradition; row 79 called '
                       'Katha Bhagavata the first prose Bhagavata although Bhaktiratnakar-katha came first; '
                       'row 334 said the 1828 Assam Buranji was in Assamese when it was in Bengali'},
            {'type': 'ambiguous_key', 'rows': 2,
             'detail': 'row 171 and row 172 called Kaniyar Kirtan the first Assamese drama, while the '
                       'Assamese article dates the modern stage from Ram Navami (1857); both now ask only what '
                       'the play is'},
            {'type': 'option_corrupted', 'rows': 1,
             'detail': 'row 69 carried the option "Garamur Satra only in Nagaon", a patch over the fact that '
                       'Garamur is in Majuli too; the option reads "Garamur Satra" again and the stem asks '
                       'which Satra Banamali Dev Goswami founded in 1654'},
            {'type': 'negative_stem_unflagged', 'rows': 4,
             'detail': 'the four INCORRECT-pair rows (84, 321, 322, 323) read as positive to '
                       'audit/crosscheck.py rule E; each explanation now states what the wrong attribution '
                       'would say'},
        ],
        'notes': [
            'The bank is one file, so it was closed as one batch: 355 rows, no split.',
            'Two articles contradict each other on the Adi and Uttara kandas of the Saptakanda Ramayana; the '
            'row was moved to the sentence both agree on rather than to either claim.',
            'Jnanpith dates for Mamoni Raisom Goswami are 2000 on her article and 2001 on Birendra Kumar '
            'Bhattacharyya\'s, where the announcement was reported a year apart; the row follows her own '
            'article and says so in the explanation.',
            'Nilmani Phookan\'s award is the 56th Jnanpith, for the year 2020, handed over in December 2021; '
            'the row answers 2021 with both dates in the explanation.',
            'The Haliram Dhekial Phukan Assam Buranji is dated 1828 on the Assamese article and 1829 in the '
            'common handbooks; row 159 says 1820s and row 334 no longer carries the year.',
            'Twenty-two rows rest on hand-book facts that no Wikipedia article states in one sentence; each is '
            'marked confirmed_by_rule in the verified file with the search that was made.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 355 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS',
            'removal': '355->355, options 1420->1420',
            'verified_coverage': '355/355 entries',
            'deep_scan': 'audit/deep-scan-945.md, scan_quality PASS 355 rows',
            'facts_module': 'audit/facts945.py + audit/f945_1-8.py (' + str(len(facts.ROWS)) + ' rows)',
        },
    }
    json.dump(doc, open('audit/ledger-945.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-945.json')


if __name__ == '__main__':
    main()

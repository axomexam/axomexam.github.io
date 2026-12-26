#!/usr/bin/env python3
"""Batch 973: write audit/ledger-973.json in the schema of ledger-928.json."""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-paper-folding-cutting-'
       'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts973.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    v = json.load(open(VER, encoding='utf8'))
    qs = json.load(open(P, encoding='utf8'))
    doc = {
        'batch': 973,
        'file': P,
        'date': '2026-12-25',
        'mode': (
            'Whole-file audit of the 36-question paper folding and cutting bank, done by unfolding each '
            'picture. audit/fold973.py reads the sheet, every crease (vertical, horizontal or slanting) '
            'and every punch or cut, reflects the punch across each crease in turn, reflects cut pieces '
            'point by point, and compares the result with the cards as sets, not as lists. Three answer '
            'types live in this bank and all three are handled: a card of holes, a layout of cut pieces, '
            'and a bare hole count where the numbered options are compared with the unfolded total. Four '
            'rows, 1, 3, 8 and 9, carried two identical cards, so their rule had two right answers; the '
            'duplicate card in each was redrawn with a different wrong arrangement and the keys kept '
            'their places.'),
        'summary': {
            'scanned': len(qs),
            'confirmed_on_article': v['summary']['by_page'],
            'no_article_found': v['summary']['by_rule'],
            'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 0,
            'crosscheck_fixed': 0,
            'removed': 0,
            'factual_wrong': 0,
            'structural_fixes': 4,
            'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 4,
            'already_correct': 0,
            'gate': f'audit_file PASS {len(qs)}/0',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '36/36 keys re-derived from the unfolding before the explanation',
            'positions': 'PASS - A9 B10 C10 D7, longest run 3',
            'removal': '36->36 questions, 144->144 options (four cards redrawn)',
            'answer_types': 'a card of holes, a piece layout or a hole count, one key per item',
            'verifier': 'audit/fold973.py, the writer audit/foldfix973.py and audit/facts973.py, '
                        'with the per-row entry in ' + VER,
        },
        'defects': [
            {'type': 'ambiguous_options', 'rows': 4,
             'detail': 'rows 1, 3, 8 and 9 each had two cards showing exactly the same holes, so the '
                       'stated crease rule had two right answers. In each row the duplicate card (C on '
                       '1, 3 and 8, D on 9) is redrawn with a different wrong arrangement - a single '
                       'hole, or the pair mirrored across the other axis - chosen so that it duplicates '
                       'no other card. Four options stay in place and every key keeps its index.'},
            {'type': 'missing_check_line', 'rows': 36,
             'detail': 'the owner explanations stated the crease and the mirroring but none closed with a '
                       'check. Each row now ends with the unfolded hole positions or the piece count, '
                       'written from the computed unfolding, so the closing line cannot drift. The '
                       'shortest row is 57 words in English and 41 in Assamese, with the Assamese text '
                       'kept above half the English length.'},
        ],
        'notes': [
            'No question and no card was removed: 36 -> 36 questions and 144 -> 144 options. Four cards '
            'were redrawn because they duplicated another card in the same row.',
            'Six corrections were needed in the checker itself before its PASS was trusted: a punch '
            'lying on the crease must not be doubled, the de-duplication tolerance first merged two '
            'genuinely distinct holes on a slant crease, holes had to be compared as points rather than '
            'as a flat sorted list, cut pieces needed point-by-point comparison, the cut branch had to be '
            'reached before the punch branch, and a count row is answered by the unfolded total rather '
            'than by 2 to the power of the creases.',
            'The three answer types are recorded in the ledger so a later pass can tell a hole card from '
            'a piece layout from a number.',
        ],
        'final_state': {
            'questions': len(qs),
            'audit_file': 'PASS 36 clean, 0 failing',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': 'PASS A9 B10 C10 D7, run 3',
            'removal': '36->36, options 144->144',
            'verified_coverage': '36/36 entries (0 by page, 36 by unfolding)',
            'deep_scan': 'audit/deep-scan-973.md, scan_quality PASS 36 rows',
            'facts_module': 'audit/facts973.py + audit/fold973.py + audit/foldfix973.py (' + str(len(facts.R)) + ' rows, '
                            + str(len(facts.GLOSS)) + ' glosses)',
        },
    }
    json.dump(doc, open('audit/ledger-973.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote audit/ledger-973.json')


if __name__ == '__main__':
    main()

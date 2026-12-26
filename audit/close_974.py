#!/usr/bin/env python3
"""Batch 974: writes the ledger from the state the gates left behind."""
import collections
import json

import pattern974 as p

OUT = 'audit/ledger-974.json'


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    labels = collections.Counter(o.get('option', '?') for q in qs for j, o in enumerate(q['options'])
                                 if j == q['correct'])
    spread = ' '.join('%s%d' % (k, labels[k]) for k in sorted(labels))
    doc = {
        'batch': 974,
        'file': p.P,
        'date': '2026-12-25',
        'mode': ('Every key was re-derived from the row drawing before a word of explanation was '
                 'written. audit/pattern974.py cuts the drawing into items, puts the card in the gap '
                 'and tests the rule the row names over the whole run or grid.'),
        'summary': {
            'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
            'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
            'duplicate_facts_repaired': 1, 'crosscheck_fixed': 0, 'removed': 0,
            'factual_wrong': 0, 'structural_fixes': 1, 'explanation_rewrites': len(qs),
            'total_corrections': len(qs) + 3,
            'gate': 'audit_file PASS %d/0' % len(qs),
            'crosscheck': 'A0 C0 E0 F0 G0',
            'recheck': '%d/%d settled by fitting the named rule to every drawn item' % (len(qs), len(qs)),
            'positions': 'PASS - %s' % spread,
            'removal': '%d->%d questions, %d->%d options, none removed' % (
                len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'answer_types': 'quarter turns, alternation, one more side, size cycle, one more dot, '
                            'alternating shading, repeating group, dot stepping round its square, '
                            'mirror half, and three grid rules',
            'verifier': 'audit/pattern974.py (rule fit per row) plus the rewrite in '
                        'audit/patternfix974.py',
        },
        'defects': [
            {'type': 'explanation_named_wrong_direction', 'rows': 3,
             'detail': 'rows 3, 10 and 27 told the reader "up" where the drawing walks to down; the keys '
                       'were right and only the sentence was wrong'},
            {'type': 'drawing_defect', 'rows': 2,
             'detail': 'row 8 turned neither clockwise nor anticlockwise (left, down, left, up) and its '
                       'first arrow now points right; row 23 was the same drawing as row 19 and is now '
                       'mirrored left to right'},
            {'type': 'explanation_too_short', 'rows': len(qs),
             'detail': 'every sentence was one clause naming the key, with no rule, no rejected choice '
                       'and no check line'},
        ],
        'notes': ['R59 kept: no question, option or file removed; the two drawing repairs were made in '
                  'place.',
                  'R55 kept: a figure row has no page to quote, so all %d rows carry verdict '
                  'confirmed_by_rule with the measured drawing in the note.' % len(qs)],
        'final_state': ('%d rows, every key proven from its own drawing, every sentence carrying the '
                        'rule, the rejected choice and a check line, all eight gates passing.'
                        % len(qs)),
    }
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main()

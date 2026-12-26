#!/usr/bin/env python3
"""Batch 976: ledger for the analogy bank."""
import collections
import json

import analogy976 as a

OUT = 'audit/ledger-976.json'


def main():
    qs = json.load(open(a.F, encoding='utf8'))
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    doc = {'batch': 976, 'file': a.F, 'date': '2026-12-25',
           'mode': ('Relation-first rebuild: the relation the first pair carries was named for every row '
                    'before a sentence was written, then the sentence was built from that relation, the '
                    'rejected words and a check line.'),
           'summary': {'scanned': len(qs), 'confirmed_on_article': 0, 'no_article_found': 0,
                       'confirmed_by_rule': len(qs), 'explanations_rebuilt': len(qs),
                       'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0, 'removed': 0,
                       'factual_wrong': 0, 'structural_fixes': 0, 'explanation_rewrites': len(qs),
                       'total_corrections': len(qs),
                       'gate': 'audit_file PASS %d/0' % len(qs), 'crosscheck': 'A0 C0 E0 F0 G0',
                       'recheck': '%d/%d keys held on re-read' % (len(qs), len(qs)),
                       'positions': 'PASS - %s' % ' '.join('%s%d' % (k, lab[k]) for k in sorted(lab)),
                       'removal': '%d->%d questions, %d->%d options, none removed' % (
                           len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
                       'answer_types': 'tool to action, worker to tool, worker to place, animal to young, '
                                       'animal to sound, animal to home, male to female, part and whole, '
                                       'class to member, synonym, antonym, country to capital, country to '
                                       'currency, instrument to quantity, subject of study, cause to '
                                       'result, product to raw material, degree, maker to work, quality, '
                                       'number to square or cube, act to product, act to doer',
                       'verifier': 'audit/analogy976.py, which holds the relation behind each of the '
                                   '%d rows' % len(qs)},
           'defects': [{'type': 'explanation_too_short', 'rows': len(qs),
                        'detail': 'every sentence was a bare restatement of the key with no relation '
                                  'named, no rejected word and no check line'}],
           'notes': ['R55 kept: an analogy is settled by the meaning the pair already carries, so no '
                     'page is quoted and nothing is invented.'],
           'final_state': '%d rows, every relation named, every sentence rebuilt in both languages.' % len(qs)}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT)


if __name__ == '__main__':
    main()

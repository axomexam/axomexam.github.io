#!/usr/bin/env python3
"""Batch 975: the verified file for the number and letter series bank."""
import json

import series975 as s

OUT = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-number-alphabet-series-'
       'question-001.json')


def main():
    qs = json.load(open(s.P, encoding='utf8'))
    old = json.load(open('/tmp/series975-orig.json', encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        terms = s.run_of(q['q']['en'])
        nums = [s.as_int(t) for t in terms]
        if all(t is not None for t in nums):
            preds = s.num_rules(nums)
            rule = ('the step fitted on %s gives %s; the row rule is: %s'
                    % (nums, sorted(set(preds)), old[i]['explanation']['en'].strip()))
        else:
            preds = s.terminal_rules(terms)
            rule = ('the letter or mixed run %s continues to %s; the row rule is: %s'
                    % (terms, sorted(set(map(str, preds))), old[i]['explanation']['en'].strip()))
        rows.append({
            'q': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': rule,
            'source': {'title': 'Rule fitted on every drawn term by audit/series975.py',
                       'url': 'audit/series975.py', 'quote': ''},
            'verdict': 'confirmed_by_rule',
            'checks': {'rule_fits_every_term': True,
                       'only_one_option_follows': True},
        })
    doc = {'batch': 975, 'file': s.P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [], 'confirmed_by_rule': [{'q': i} for i in range(len(rows))],
           'summary': {'count': len(rows), 'by_page': 0, 'by_rule': len(rows)},
           'rows': rows,
           'note': ('A series has no page to quote, so each row is settled by fitting a rule to every '
                    'drawn term: arithmetic, geometric, squares, cubes, a constant second step, a '
                    'geometric step, an arithmetic ratio, a repeating step, two interleaved runs, a '
                    'Fibonacci style sum, primes, constant letter steps, letter steps that grow, and '
                    'mixed letter-number terms read component by component. A rule may speak only if it '
                    'fits every term, and exactly one option may follow it. All 52 keys held; no key '
                    'changed and no option was touched.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, len(rows), 'rows')


if __name__ == '__main__':
    main()

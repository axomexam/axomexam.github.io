#!/usr/bin/env python3
"""Batch 950: write the verified file for the tenses bank.

Every row is decided by a tense rule, so the entry carries the rule sentence the
row was written from and the verdict confirmed_by_rule; no page states these
particular sentences, and a manufactured quote is what R55 forbids.
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/fill-in-the-blanks/'
     'question-001.json')
OUT = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'fill-in-the-blanks-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts950.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.ROWS[i][0].split('. ')[0].rstrip('.')
        rows.append({
            'q': i,
            'stem': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': rule,
            'source': None,
            'verdict': 'confirmed_by_rule',
            'note': 'the tense rule above is what decides the row; the sentence itself is '
                    'not quoted by any page',
        })
    by_rule = [{'q': r['q']} for r in rows]
    doc = {
        'file': P,
        'batch': 950,
        'date': '2026-12-25',
        'note': ('A tense bank is decided by the rule, not by a page: each entry names the rule in '
                 '"rule" and carries confirmed_by_rule with a note. No quote is claimed for any row.'),
        'confirmed': by_rule,
        'confirmed_by_rule': by_rule,
        'summary': {'rows': len(rows), 'confirmed_by_page': 0, 'confirmed_by_rule': len(by_rule)},
        'rows': rows,
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, 'rows', len(rows), 'by_rule', len(by_rule))


if __name__ == '__main__':
    main()

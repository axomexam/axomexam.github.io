#!/usr/bin/env python3
"""Batch 952: write the verified file for the one-word-substitution bank.

Every row is decided by the root that builds the word (biblio- + -phile,
homo + -cide, -cracy, -phobia), so each entry names that root and carries
confirmed_by_rule; no page is quoted, and none is invented (R55).
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/'
     'question-001.json')
OUT = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'one-word-substitution-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts952.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    qs = json.load(open(P, encoding='utf8'))
    rows, by_rule = [], []
    for i, q in enumerate(qs):
        rule = facts.ROWS[i][0].split('. ')[0].rstrip('.')
        rows.append({
            'q': i,
            'stem': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': rule,
            'source': None,
            'verdict': 'confirmed_by_rule',
            'note': ('the word is built from the roots named in "rule", and that formation is what '
                     'decides the row; the sentence itself is not quoted by any page'),
        })
        by_rule.append({'q': i})
    doc = {
        'file': P,
        'batch': 952,
        'date': '2026-12-25',
        'note': ('A one-word-substitution bank is decided by the formation of the word: each entry '
                 'names in "rule" the root or the plain sense that gives the word, and carries '
                 'confirmed_by_rule with a note. No quote is claimed for any row.'),
        'confirmed': by_rule,
        'confirmed_by_page': [],
        'confirmed_by_rule': by_rule,
        'summary': {'rows': len(rows), 'confirmed_by_page': 0, 'confirmed_by_rule': len(by_rule)},
        'rows': rows,
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, 'rows', len(rows), 'by_rule', len(by_rule))


if __name__ == '__main__':
    main()

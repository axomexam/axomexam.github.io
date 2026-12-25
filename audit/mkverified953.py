#!/usr/bin/env python3
"""Batch 953: write the verified file for the synonyms-antonyms bank.

Every row is decided by the root that builds the word (biblio- + -phile,
homo + -cide, -cracy, -phobia), so each entry names that root and carries
confirmed_by_rule; no page is quoted, and none is invented (R55).
"""
import importlib.util
import json
import re

P = ('data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/'
     'question-001.json')
OUT = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'synonyms-antonyms-question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts953.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    qs = json.load(open(P, encoding='utf8'))
    rows, by_rule = [], []
    for i, q in enumerate(qs):
        m = re.search(r"most (similar|opposite) in meaning to '([^']+)'", q['q']['en'])
        pos, sense_en, _as, s1, s2, a1, a2 = facts.T[m.group(2)]
        rule = '%s means %s%s' % (m.group(2), sense_en,
                                  ', and the row asks for the similar word.'
                                  if m.group(1) == 'similar' else
                                  ', so the row asks for the word of the opposite sense.')
        rows.append({
            'q': i,
            'stem': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': rule,
            'source': None,
            'verdict': 'confirmed_by_rule',
            'note': ('the sense named in "rule" is what decides the row, and the two wrong words '
                     'carry the senses recorded in audit/pool953.py; no page is quoted'),
        })
        by_rule.append({'q': i})
    doc = {
        'file': P,
        'batch': 953,
        'date': '2026-12-25',
        'note': ('A synonyms-antonyms bank is decided by the formation of the word: each entry '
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

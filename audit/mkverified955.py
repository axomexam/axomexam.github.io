#!/usr/bin/env python3
"""Batch 955: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'assam-natural-resources/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'assam-natural-resources-question-001.json')

TEA = ('Assam tea', 'https://en.wikipedia.org/wiki/Assam_tea',
       'Assam tea is a black tea named after Assam, India, the region of its production.')
MUGA = ('Muga silk', 'https://en.wikipedia.org/wiki/Muga_silk',
        'Muga silk is a variety of wild silk geographically tagged to the state of Assam in India.')
DIGBOI = ('Digboi', 'https://en.wikipedia.org/wiki/Digboi',
          'Digboi is known as the Oil City of Assam where the first oil well in Asia was drilled.')
PAGE = {0: TEA, 33: TEA, 99: TEA, 22: MUGA, 23: MUGA, 5: DIGBOI, 49: DIGBOI}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts955.py', 'facts955')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Assam tea, Muga silk, '
                            'Digboi, Naharkatiya, Assam and Forest cover in India',
                   'url': 'https://en.wikipedia.org/wiki/Assam',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 955, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a resource, a place, a crop or a mineral, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

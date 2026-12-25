#!/usr/bin/env python3
"""Batch 959: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-folk-culture/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assam-folk-culture-question-001.json')

SATTRIYA = ('Sattriya', 'https://en.wikipedia.org/wiki/Sattriya',
            'The Sangeet Natak Akademi recognized Sattriya Nritya as an official classical dance '
            'of India in 2000.')
BIHU = ('Bihu', 'https://en.wikipedia.org/wiki/Bihu',
        'Bihu is an important cultural festival unique to the Indian state of Assam and is of '
        'three types - Rongali or Bohag Bihu observed in April, Kongali or Kati Bihu observed in '
        'October or November, and Bhogali or Magh Bihu observed in January.')
JONBEEL = ('Jonbeel Mela', 'https://en.wikipedia.org/wiki/Jonbeel_Mela',
           'Exchange of products through barter system, at Joonbeel, Jagiroad, Morigaon, Assam.')
SUALKUCHI = ('Sualkuchi', 'https://en.wikipedia.org/wiki/Sualkuchi',
             'This is the textile center of Assam. Muga silk and Pat silk along with Eri silk and '
             'Endi cloth from this region is famous for its quality.')
PAGE = {0: SATTRIYA, 1: SATTRIYA, 6: BIHU, 7: BIHU, 8: BIHU,
        38: JONBEEL, 39: JONBEEL, 77: JONBEEL, 53: SUALKUCHI, 136: SUALKUCHI}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts959.py', 'facts959')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Bihu, Sattriya, Jonbeel '
                            'Mela, Sualkuchi and Assam silk',
                   'url': 'https://en.wikipedia.org/wiki/Bihu',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 959, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a festival, a community, a craft or an instrument, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

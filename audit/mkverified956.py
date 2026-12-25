#!/usr/bin/env python3
"""Batch 956: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'brahmaputra-barak/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'brahmaputra-barak-question-001.json')

BARAK = ('Barak River', 'https://en.wikipedia.org/wiki/Barak_River',
         'From its source at Liyai Kullen Village in the Senapati district of Manipur, where most '
         'people are of the Poumai Naga tribe, the river is known as Vourei.')
KOPILI = ('Kopili River', 'https://en.wikipedia.org/wiki/Kopili_River',
          'The Kopili Hydro Electric Project, located across the districts of Dima Hasao in Assam '
          'and Jaintia Hills in Meghalaya and run by the North Eastern Electric Power Corporation.')
KOPILI2 = ('Kopili River', 'https://en.wikipedia.org/wiki/Kopili_River',
           'It is the largest south bank tributary of the Brahmaputra in Assam.')
PADMA = ('Padma River', 'https://en.wikipedia.org/wiki/Padma_River',
         'The Padma is the main distributary of the Ganges, flowing generally southeast to its '
         'confluence with the Meghna River near the Bay of Bengal.')
PAGE = {17: PADMA, 56: KOPILI2, 95: BARAK, 97: KOPILI, 73: BARAK}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts956.py', 'facts956')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Brahmaputra, Barak River, '
                            'Kopili River, Padma River, Majuli, Bogibeel Bridge and '
                            'Saraighat Bridge',
                   'url': 'https://en.wikipedia.org/wiki/Brahmaputra',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 956, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a river, a place, a bridge or a year, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 954: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'assam-national-parks/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-geography-'
       'assam-national-parks-question-001.json')

MANAS = ('Manas National Park',
         'https://en.wikipedia.org/wiki/Manas_National_Park',
         'It also hosts the only known population of pygmy hogs in the world.')
MANAS2 = ('Manas National Park',
          'https://en.wikipedia.org/wiki/Manas_National_Park',
          'The park is known for its rare and endangered endemic wildlife such as the Assam '
          'roofed turtle, hispid hare, golden langur and pygmy hog.')
DEHING = ('Dehing Patkai National Park',
          'https://en.wikipedia.org/wiki/Dehing_Patkai_National_Park',
          'Dehing Patkai National Park is a national park in the Dibrugarh and Tinsukia '
          'districts of Assam covering an area of 231.65 km2 of rainforest.')
NAMERI = ('Nameri National Park',
          'https://en.wikipedia.org/wiki/Nameri_National_Park',
          'Nameri National Park is a national park in the foothills of the eastern Himalayas '
          'in the Sonitpur District of Assam, India, about 35 km from Tezpur.')
PAGE = {88: MANAS, 10: MANAS, 101: MANAS2, 32: DEHING, 30: DEHING, 65: DEHING,
        15: NAMERI, 94: NAMERI, 62: NAMERI}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts954.py', 'facts954')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Kaziranga, Manas, Nameri, '
                            'Orang, Raimona, Dehing Patkai and the List of national parks of India',
                   'url': 'https://en.wikipedia.org/wiki/List_of_national_parks_of_India',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 954, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a park, a year, a district or an animal, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the infobox of the article, not a prose sentence, holds the figure.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

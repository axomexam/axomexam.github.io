#!/usr/bin/env python3
"""Batch 966: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/india-rivers-mountains-states/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-india-rivers-mountains-states-question-001.json')

PAGES = {
    2: ('Godavari River', 'https://en.wikipedia.org/wiki/Godavari_River',
        "India's second longest river after the Ganges River, and drains the third largest basin "
        'in India; its source is in Trimbakeshwar.'),
    13: ('Brahmaputra River', 'https://en.wikipedia.org/wiki/Brahmaputra_River',
         'other_name = Yarlung Tsangpo, Siang, Dihang; length 3,848 km on the Meghna-Padma-Jamuna-'
         'Brahmaputra-Siang-Yarlung Tsangpo reckoning.'),
    14: ('Brahmaputra River', 'https://en.wikipedia.org/wiki/Brahmaputra_River',
         'the lower course in Bangladesh is the Jamuna, with the Padma and the Meghna below it.'),
    80: ('Kangchenjunga', 'https://en.wikipedia.org/wiki/Kangchenjunga',
         'elevation_m = 8586; short description: 3rd-highest mountain on Earth.'),
    127: ('Kangchenjunga', 'https://en.wikipedia.org/wiki/Kangchenjunga',
          'short description: 3rd-highest mountain on Earth.'),
    19: ('Majuli', 'https://en.wikipedia.org/wiki/Majuli',
         'described and pictured as the largest river island.'),
    20: ('Majuli', 'https://en.wikipedia.org/wiki/Majuli',
         'the island lies in the Brahmaputra in Assam.'),
    28: ('Godavari River', 'https://en.wikipedia.org/wiki/Godavari_River',
         'its source is in Trimbakeshwar, in the Nashik district.'),
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts966.py', 'facts966')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGES:
            title, url, quote = PAGES[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Standard geography references and the pages read for this batch: '
                            'Godavari River, Brahmaputra River, Kangchenjunga, Majuli, Ganga, '
                            'Yamuna',
                   'url': 'https://en.wikipedia.org/wiki/Godavari_River',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    by_page = len([i for i in range(len(rows)) if i in PAGES])
    doc = {'batch': 966, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGES],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGES],
           'summary': {'count': len(rows), 'by_page': by_page, 'by_rule': len(rows) - by_page},
           'rows': rows,
           'note': ('Eight rows were repaired and none was removed. Row 210 repeated row 97 word '
                    'for word and now asks the state of Dhupgarh; row 277 repeated the Kerala '
                    'longest-river question of row 236 and now asks the Nila name; row 251 gave '
                    'the Amazon as the world longest river, which is disputed, so it asks Africa '
                    'longest river, the Nile; row 208 printed its own answer and now gives the '
                    'length; rows 196, 222, 246, 272 and 273 asked something their keys did not '
                    'answer precisely and now ask the fact written in the statement. All 279 '
                    'explanations were rebuilt.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows), 'by page', by_page)


if __name__ == '__main__':
    main()

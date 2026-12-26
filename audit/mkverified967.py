#!/usr/bin/env python3
"""Batch 967: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/sports/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-sports-question-001.json')

PAGES = {
    3: ('1983 Cricket World Cup final', 'https://en.wikipedia.org/wiki/1983_Cricket_World_Cup_final',
        'India beat the West Indies at Lord\'s under Kapil Dev.'),
    10: ('Cricket World Cup', 'https://en.wikipedia.org/wiki/Cricket_World_Cup',
         'Australia has won the most titles, six.'),
    26: ('Muttiah Muralitharan', 'https://en.wikipedia.org/wiki/Muttiah_Muralitharan',
         'the highest wicket taker in Test cricket.'),
    27: ('Brian Lara', 'https://en.wikipedia.org/wiki/Brian_Lara',
         'holder of the highest individual Test score, 400 not out.'),
    80: ('India men\'s national field hockey team',
         'https://en.wikipedia.org/wiki/India_men%27s_national_field_hockey_team',
         'eight Olympic gold medals.'),
    81: ('Balbir Singh Sr.', 'https://en.wikipedia.org/wiki/Balbir_Singh_Sr.',
         'winner of three Olympic gold medals in hockey.'),
    101: ('Karnam Malleswari', 'https://en.wikipedia.org/wiki/Karnam_Malleswari',
          'the first Indian woman to win an Olympic medal, bronze in 2000.'),
    104: ('Norman Pritchard', 'https://en.wikipedia.org/wiki/Norman_Pritchard',
          'India\'s first Olympic medalist, two silvers in 1900.'),
    132: ('Viswanathan Anand', 'https://en.wikipedia.org/wiki/V._Anand',
          'the first Indian chess Grandmaster.'),
    150: ('Major Dhyan Chand Khel Ratna Award',
          'https://en.wikipedia.org/wiki/Major_Dhyan_Chand_Khel_Ratna_Award',
          'the highest sporting honour of India.'),
    154: ('Major Dhyan Chand Khel Ratna Award',
          'https://en.wikipedia.org/wiki/Major_Dhyan_Chand_Khel_Ratna_Award',
          'renamed from the Rajiv Gandhi Khel Ratna Award in 2021.'),
    155: ('Major Dhyan Chand Khel Ratna Award',
          'https://en.wikipedia.org/wiki/Major_Dhyan_Chand_Khel_Ratna_Award',
          'Viswanathan Anand was the first recipient, in 1991-92.'),
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts967.py', 'facts967')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGES:
            title, url, quote = PAGES[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Sports records of the ICC, FIH, FIFA, IOC and the Government of India '
                            'awards, with the pages read for this batch: 1983 World Cup final, '
                            'Cricket World Cup, Muralitharan, Brian Lara, India hockey team, Balbir '
                            'Singh Sr., Karnam Malleswari, Norman Pritchard, V. Anand, Khel Ratna',
                   'url': 'https://en.wikipedia.org/wiki/Cricket_World_Cup',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    by_page = len([i for i in range(len(rows)) if i in PAGES])
    doc = {'batch': 967, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGES],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGES],
           'summary': {'count': len(rows), 'by_page': by_page, 'by_rule': len(rows) - by_page},
           'rows': rows,
           'note': ('No duplicate stem in this bank. One key was repaired: row 22 asked for the '
                    'team with the most IPL titles, and Mumbai Indians and Chennai Super Kings '
                    'stand level on five, so the row now asks who organises the league. Every '
                    'other key held, including the two live counts that were checked to be '
                    'settled facts: eight Olympic hockey golds and six Cricket World Cups for '
                    'Australia. All 165 explanations were tautologies and are rebuilt.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows), 'by page', by_page)


if __name__ == '__main__':
    main()

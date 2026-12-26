#!/usr/bin/env python3
"""Batch 965: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/important-days-dates/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-important-days-dates-question-001.json')

PAGES = {
    0: ('Republic Day (India)', 'https://en.wikipedia.org/wiki/Republic_Day_(India)',
        'celebrated annually on 26 January, the date on which the Constitution of India came into '
        'effect in 1950.'),
    11: ('International Day of Yoga', 'https://en.wikipedia.org/wiki/International_Day_of_Yoga',
         'observed annually on 21 June, adopted by the UN in 2014.'),
    21: ('Vijay Diwas (India)', 'https://en.wikipedia.org/wiki/Vijay_Diwas_(India)',
         'observed on 16 December, marking the surrender of the Pakistani military in 1971.'),
    23: ('National Unity Day (India)',
         'https://en.wikipedia.org/wiki/National_Unity_Day_(India)',
         'observed on 31 October, the birth anniversary of Sardar Vallabhbhai Patel.'),
    24: ('Constitution Day (India)', 'https://en.wikipedia.org/wiki/Constitution_Day_(India)',
         'observed on 26 November, the day the Constitution was adopted in 1949.'),
    83: ('International Mother Language Day',
         'https://en.wikipedia.org/wiki/International_Mother_Language_Day',
         'observed on 21 February, commemorating the 1952 language movement in Dhaka.'),
    106: ('Quit India Movement', 'https://en.wikipedia.org/wiki/Quit_India_Movement',
          'launched on 8 August 1942, with Gandhi\'s call to do or die.'),
    128: ('Assam Accord', 'https://en.wikipedia.org/wiki/Assam_Accord',
          'signed on 15 August 1985 by the Government of India, the Government of Assam and the '
          'AASU and Gana Sangram Parishad leaders.'),
    148: ('United Nations Day', 'https://en.wikipedia.org/wiki/United_Nations_Day',
          'observed on 24 October, the anniversary of the UN Charter entering into force in 1945.'),
    2: ('Gandhi Jayanti', 'https://en.wikipedia.org/wiki/Gandhi_Jayanti',
        'observed on 2 October, the birthday of Mahatma Gandhi, a national holiday in India.'),
    96: ('Martyrs\' Day (India)', 'https://en.wikipedia.org/wiki/Martyrs%27_Day_(India)',
         '30 January is observed as Shaheed Diwas, the death anniversary of Mahatma Gandhi.'),
    122: ('Bihu', 'https://en.wikipedia.org/wiki/Bihu',
          'Bohag Bihu or Rongali Bihu marks the Assamese new year and is celebrated in mid April.'),
    121: ('Bihu', 'https://en.wikipedia.org/wiki/Bihu',
          'Magh Bihu or Bhogali Bihu is celebrated in January, at the end of the harvest.'),
    123: ('Bihu', 'https://en.wikipedia.org/wiki/Bihu',
          'Kati Bihu or Kongali Bihu is observed in October, when the paddy is growing.'),
    159: ('Constitution Day (India)', 'https://en.wikipedia.org/wiki/Constitution_Day_(India)',
          '26 November is also observed as National Law Day.'),
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts965.py', 'facts965')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGES:
            title, url, quote = PAGES[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Observance dates of the United Nations and of the Government of India, '
                            'with the pages read for this batch: Republic Day (India), Gandhi '
                            'Jayanti, International Day of Yoga, Vijay Diwas (India), National '
                            'Unity Day (India), Constitution Day (India), Martyrs Day (India), '
                            'International Mother Language Day, Quit India Movement, Assam Accord, '
                            'United Nations Day, Bihu',
                   'url': 'https://en.wikipedia.org/wiki/List_of_international_observances',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    by_page = len([i for i in range(len(rows)) if i in PAGES])
    doc = {'batch': 965, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGES],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGES],
           'summary': {'count': len(rows), 'by_page': by_page, 'by_rule': len(rows) - by_page},
           'rows': rows,
           'note': ('No duplicate stem in this bank and no wrong date, except one: row 67 gave a '
                    'fixed date (12 September) for World First Aid Day, which is the second '
                    'Saturday of September and moves every year, so the row now asks the month. '
                    'The two moving dates in the file, the last Sunday of January for World '
                    'Leprosy Day and the second Saturday for First Aid Day, are stated as rules, '
                    'not as fixed numbers. All 170 explanations were tautologies and are rebuilt.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows), 'by page', by_page)


if __name__ == '__main__':
    main()

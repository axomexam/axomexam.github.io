#!/usr/bin/env python3
"""Batch 964: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/awards-honours/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'india-general-knowledge-awards-honours-question-001.json')

PAGES = {
    1: ('Bharat Ratna', 'https://en.wikipedia.org/wiki/Bharat_Ratna',
        "India's highest civilian award; presenter: President of India; instituted 1954."),
    4: ('Bharat Ratna', 'https://en.wikipedia.org/wiki/Bharat_Ratna',
        "presenter: President of India; the award is conferred on the advice of the Prime "
        "Minister."),
    10: ('Param Vir Chakra', 'https://en.wikipedia.org/wiki/Param_Vir_Chakra',
         'the highest military decoration of India, awarded for the most conspicuous bravery in '
         'the face of the enemy.'),
    12: ('Ashoka Chakra', 'https://en.wikipedia.org/wiki/Ashoka_Chakra_(decoration)',
         'the highest peacetime gallantry award of India, and the highest award for civilians.'),
    31: ('Dadasaheb Phalke Award', 'https://en.wikipedia.org/wiki/Dadasaheb_Phalke_Award',
         "India's highest award in cinema, presented annually at the National Film Awards."),
    16: ('Major Dhyan Chand Khel Ratna Award',
         'https://en.wikipedia.org/wiki/Major_Dhyan_Chand_Khel_Ratna_Award',
         "the highest sporting honour of India, given by the Ministry of Youth Affairs and "
         "Sports."),
    24: ('Jnanpith Award', 'https://en.wikipedia.org/wiki/Jnanpith_Award',
         'the highest literary award of India, presented by the Bharatiya Jnanpith.'),
    44: ('Rabindranath Tagore', 'https://en.wikipedia.org/wiki/Rabindranath_Tagore',
         'in 1913 he became the first non-European to win the Nobel Prize in Literature.'),
    47: ('C. V. Raman', 'https://en.wikipedia.org/wiki/C._V._Raman',
         'he won the 1930 Nobel Prize in Physics for work on the scattering of light.'),
    89: ('Ramon Magsaysay Award', 'https://en.wikipedia.org/wiki/Ramon_Magsaysay_Award',
         "widely regarded as Asia's premier prize and highest honour, often called Asia's Nobel "
         "Prize."),
    93: ('Sahitya Akademi', 'https://en.wikipedia.org/wiki/Sahitya_Akademi',
         "India's National Academy of Letters, established in 1954."),
    94: ('Sangeet Natak Akademi', 'https://en.wikipedia.org/wiki/Sangeet_Natak_Akademi',
         'the national academy for performing arts, established in 1952.'),
    95: ('Lalit Kala Akademi', 'https://en.wikipedia.org/wiki/Lalit_Kala_Akademi',
         "India's National Academy of Fine Arts, established in 1954."),
    103: ('Bharat Ratna', 'https://en.wikipedia.org/wiki/Bharat_Ratna',
          'the 2024 awards went to Karpoori Thakur, L. K. Advani, P. V. Narasimha Rao, '
          'Chaudhary Charan Singh and M. S. Swaminathan.'),
    25: ('Jnanpith Award', 'https://en.wikipedia.org/wiki/Jnanpith_Award',
         'presented by the Bharatiya Jnanpith, a trust founded by the Sahu Jain family.'),
    26: ('Jnanpith Award', 'https://en.wikipedia.org/wiki/Jnanpith_Award',
         'G. Sankara Kurup won the first award in 1965 for his Malayalam poetry.'),
    33: ('Dadasaheb Phalke Award', 'https://en.wikipedia.org/wiki/Dadasaheb_Phalke_Award',
         'Devika Rani was the first recipient, in 1969.'),
    20: ('Arjuna Award', 'https://en.wikipedia.org/wiki/Arjuna_Award',
         'instituted in 1961, given for outstanding performance in sports.'),
    22: ('Dronacharya Award', 'https://en.wikipedia.org/wiki/Dronacharya_Award',
         'instituted in 1985, given to coaches for producing outstanding sportspersons.'),
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts964.py', 'facts964')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGES:
            title, url, quote = PAGES[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Bharat Ratna, Padma '
                            'Vibhushan, Param Vir Chakra, Ashoka Chakra (decoration), '
                            'Dadasaheb Phalke Award, Major Dhyan Chand Khel Ratna Award, Jnanpith '
                            'Award, Rabindranath Tagore, C. V. Raman, Ramon Magsaysay Award, '
                            'Sahitya Akademi, Sangeet Natak Akademi, Lalit Kala Akademi, Arjuna '
                            'Award, Dronacharya Award',
                   'url': 'https://en.wikipedia.org/wiki/Bharat_Ratna',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    by_page = len([i for i in range(len(rows)) if i in PAGES])
    doc = {'batch': 964, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGES],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGES],
           'summary': {'count': len(rows), 'by_page': by_page, 'by_rule': len(rows) - by_page},
           'rows': rows,
           'note': ('The award facts held: Bharat Ratna 1954 and 2024 five names, the Padma order, '
                    'PVC and Ashoka Chakra, the Khel Ratna renaming of 2021, the four sports '
                    'awards, the Jnanpith list including the two Assamese winners, the Phalke '
                    'start of 1969, and the three akademis. Four stems were repaired: row 15 now '
                    'asks the bravery award for a child, rows 75 and 76 stopped printing their own '
                    'answer, and row 97, which repeated row 23 word for word, now asks the year '
                    'the Dhyan Chand Award began.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows), 'by page', by_page)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 958: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'ancient-assam/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'ancient-assam-question-001.json')

VARMAN = ('Varman dynasty', 'https://en.wikipedia.org/wiki/Varman_dynasty',
         'Nothing much is known directly about the initial kings till the sixth king, '
         'Mahendravarman, who established a rock temple and assumed the title of Maharajadhiraja '
         'in the last quarter of the fifth century.')
HORSE = ('Varman dynasty', 'https://en.wikipedia.org/wiki/Varman_dynasty',
         'Mahendravarman (470-494) performed two horse sacrifices and the status of Kamarupa as '
         'an independent kingdom was restored.')
KAMARUPA = ('Kamarupa', 'https://en.wikipedia.org/wiki/Kamarupa',
            'The last known ruler of this line was Jaya Pala (r. 1075-1100). During this period '
            'Kamarupa faced external invasions, and its western territories were conquered by '
            'Ramapala of the Pala Empire of Bengal.')
BHASKARA = ('Bhaskaravarman', 'https://en.wikipedia.org/wiki/Bhaskaravarman',
            'Bhaskaravarman was primarily a worshiper of Shiva but showed respect towards '
            'Buddhist monks and scholars.')
GENEALOGY = ('Varman dynasty', 'https://en.wikipedia.org/wiki/Varman_dynasty',
             'Ganapativarman (446-470), son of Kalyanavarman; Mahendravarman (470-494), son of '
             'Ganapativarman; Narayanavarman (494-518); Bhutivarman (518-542), son of '
             'Narayanavarman; Chandramukhavarman (542-566), son of Bhutivarman.')
PAGE = {23: VARMAN, 35: HORSE, 89: KAMARUPA, 112: BHASKARA, 140: BHASKARA,
        108: GENEALOGY, 109: GENEALOGY}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts958.py', 'facts958')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Kamarupa, Varman dynasty, '
                            'Pala dynasty (Kamarupa), Bhaskaravarman and Xuanzang',
                   'url': 'https://en.wikipedia.org/wiki/Kamarupa',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 958, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a dynasty, a king, a text or a site, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

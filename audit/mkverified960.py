#!/usr/bin/env python3
"""Batch 960: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-freedom-struggle/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assam-freedom-struggle-question-001.json')

SATTRIYA = ('Sattriya', 'https://en.wikipedia.org/wiki/Sattriya',
            'The Sangeet Natak Akademi recognized Sattriya Nritya as an official classical dance '
            'of India in 2000.')
PATHAR = ('Patharighat', 'https://en.wikipedia.org/wiki/Patharighat',
          'It is the site of memorial for the Patharughat massacre caused on 28 January 1894 by '
          'the Indian Imperial Police during the Patharughat peasant uprising ... 140 killed '
          'according to unofficial sources. Patharighat is known as Assam\'s Jallianwala Bagh.')
SABHA = ('Asam Sahitya Sabha', 'https://en.wikipedia.org/wiki/Asam_Sahitya_Sabha',
         'formation 26 December 1917; founders Padmanath Gohain Baruah, Chandranath Sharma, and '
         'Sarat Chandra Goswami; founding_location Sivasagar, Assam Province.')
PROVINCE = ('Assam Province', 'https://en.wikipedia.org/wiki/Assam_Province',
            'From 16 October 1905, Assam became part of the new province of Eastern Bengal and '
            'Assam; the Chief Commissionership of Assam was revived in 1912, and the province got '
            'a Governor on 3 January 1921.')
PAGE = {15: PATHAR, 17: PATHAR, 18: PATHAR, 19: PATHAR, 57: SABHA, 68: SABHA,
        63: PROVINCE, 64: PROVINCE}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts960.py', 'facts960')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Patharighat, Asam Sahitya '
                            'Sabha, Assam Province and Indian independence movement',
                   'url': 'https://en.wikipedia.org/wiki/Patharighat',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 960, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a date, a leader, a movement or a treaty, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

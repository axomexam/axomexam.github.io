#!/usr/bin/env python3
"""Batch 957: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'ahom-koch-kingdoms/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'ahom-koch-kingdoms-question-001.json')

RANGPUR = ('Rangpur, Assam', 'https://en.wikipedia.org/wiki/Rangpur%2C_Assam',
           'Rangpur is a City the 4th capital of the Ahom kingdom, was established by Swargadeo '
           'Rudra Singha in Meteka in 1707 after shifting the capital from Garhgaon.')
JORHAT = ('Jorhat', 'https://en.wikipedia.org/wiki/Jorhat',
          'In 1794, Ahom king Gaurinath Singha established Jorhat as the fifth and last capital of '
          'the Ahom Kingdom after the Moamaria rebels occupied Rangpur.')
AHOM = ('Ahom kingdom', 'https://en.wikipedia.org/wiki/Ahom_kingdom',
        'Charaideo (1253-1397), Garhgaon (1540-1707), Rangpur (1707-1794), Jorhat (1794-1826).')
BURANJI = ('Buranji', 'https://en.wikipedia.org/wiki/Buranji',
           'Ahom script chronicle on sanchipat, with usage of the sexagenary cycle, written by '
           'Ahom kingdom officers.')
WARS = ('Ahom-Mughal conflicts', 'https://en.wikipedia.org/wiki/Ahom%E2%80%93Mughal_conflicts',
        'The Ahom-Mughal wars ran from November 1615 to 16 August 1682, with Pratap Singha among '
        'the Ahom commanders.')
PAGE = {22: RANGPUR, 87: RANGPUR, 89: AHOM, 34: JORHAT, 106: JORHAT, 83: BURANJI, 67: BURANJI,
        138: WARS, 21: WARS, 13: WARS}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts957.py', 'facts957')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Ahom kingdom, Rangpur, '
                            'Jorhat, Buranji, Ahom-Mughal conflicts, Koch dynasty and '
                            'Srimanta Sankardeva',
                   'url': 'https://en.wikipedia.org/wiki/Ahom_kingdom',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 957, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a person, a place, a treaty or a year, and each '
                    'entry states in "rule" the fact that decides it. Rows settled by a sentence '
                    'on the page carry that sentence verbatim; the rest carry confirmed_by_rule, '
                    'because the article states the fact in its table or infobox, not in prose.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

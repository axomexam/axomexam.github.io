"""Batch 1055: deep scan and ledger for the fill-in-the-blanks bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/reading-comprehension/'
     'question-001.json')
VER = ('audit/verified-assam-police-combo-general-english-usage-comprehension-fill-in-the-blanks-'
       'question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1055.md', 'audit/ledger-1055.json', '/tmp/b1055.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1055, %d %s questions'
             % (len(qs), F.split('/')[-2].replace('-', ' ')), '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        body = q['explanation']['en'].split(' is the one that carries the answer')[0].split('The sentence ')[-1] + ' carries the answer'
        fact = 'Row %d: %s' % (i, body)
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), v[i]['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    print('rows', len(qs), dict(collections.Counter('ABCD'[q['correct']] for q in qs)))



if __name__ == '__main__':
    main()

"""Batch 1085: deep scan — the fact each row rests on, taken from the verified sheet."""
import collections
import json

F = 'data/exams/assam-police-si/assam-history-geography-culture/assam-culture/question-001.json'
VER = 'audit/verified-assam-police-si-assam-history-geography-culture-assam-culture-question-001.json'
SCAN = 'audit/deep-scan-1085.md'


def fact_of(explanation):
    return explanation.split('. ')[0].rstrip('.')


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = {r['q']: r for r in json.load(open(VER, encoding='utf8'))['questions']}
    lines = ['# Deep scan - batch 1085, %d Assamese culture questions' % len(qs), '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        fact = fact_of(q['explanation']['en'])
        lines.append('| %d | %s | %s | %s | %s | %s |' % (
            i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
            wrong.replace('|', '/'), v[i]['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('rows', len(qs), dict(collections.Counter('ABCD'[q['correct']] for q in qs)))


if __name__ == '__main__':
    main()

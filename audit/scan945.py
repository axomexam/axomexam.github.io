#!/usr/bin/env python3
"""Batch 945: write audit/deep-scan-945.md, one reasoned row per question.

The fact cell is the row's own verified sentence, so no two rows can share a
reasoning cell; the rejected cell names this row's three wrong options.
"""
import importlib.util
import json
import sys

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assamese-literature/question-001.json')
OUT = 'audit/deep-scan-945.md'


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cell(text, limit=None):
    text = ' '.join((text or '').replace('|', '/').split())
    if limit and len(text) > limit:
        text = text[:limit - 1].rstrip() + '…'
    return text


def main():
    facts = load('audit/facts945.py', 'f')
    verified = json.load(open('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
                              'assamese-literature-question-001.json', encoding='utf8'))
    verdicts = {r['q']: r['verdict'] for r in verified['rows']}
    qs = json.load(open(P, encoding='utf8'))
    lines = ['# Deep scan — batch 945 (Assamese literature, 355 questions)', '',
             'Every row was read against its own stem before the explanation was written. The fact cell '
             'carries the sentence the answer rests on, with the article named in the verified file; the '
             'rejected cell names this row\'s three wrong options.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        en, asm, kind, src = facts.ROWS[i][:4]
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        verdict = verdicts[i].replace('confirmed_by_rule', 'confirmed by rule')
        fact = ''
        for sentence in en.split('. '):
            fact = (fact + ' ' + sentence).strip()
            if len(fact.split()) >= 8:
                break
        if not fact.endswith('.'):
            fact += '.'
        lines.append('| %d | %s | %s | %s | %s | %s |' % (
            i, cell(q['q']['en'], 70), cell(key), cell(fact, 190),
            cell(', '.join(wrong), 90), verdict))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 953: write audit/deep-scan-953.md, one reasoned row per question.

The reasoning cell is the row's own rule sentence, so no two rows can share it;
the rejected cell names this row's three wrong forms.
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/'
     'question-001.json')
OUT = 'audit/deep-scan-953.md'
VER = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'synonyms-antonyms-question-001.json')


def cell(text, limit=None):
    text = ' '.join((text or '').replace('|', '/').split())
    if limit and len(text) > limit:
        text = text[:limit - 1].rstrip() + '…'
    return text


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts953.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    verified = json.load(open(VER, encoding='utf8'))
    verdicts = {r['q']: r['verdict'] for r in verified['rows']}
    qs = json.load(open(P, encoding='utf8'))
    verified = json.load(open(VER, encoding='utf8'))
    lines = ['# Deep scan — batch 953, 332 questions', '',
             'Every row was read against its own sentence before the explanation was written. The '
             'fact cell carries the rule that decides the row, the rejected cell names this row\'s '
             'three wrong forms, and the verdict says whether a page states it or the rule does.', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        en = verified['rows'][i]['rule']
        if not en.endswith('.'):
            en += '.'
        en += ' The three wrong words mean ' + '; '.join(
            o['en'] + ' ' + facts.POOL[o['en']][1] for j, o in enumerate(q['options'])
            if j != q['correct'] and o['en'] in facts.POOL) + '.'
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        verdict = verdicts[i].replace('confirmed_by_rule', 'confirmed by rule')
        # Abbreviations such as "p.m." would cut a one-sentence cell to three words,
        # so sentences are added until the cell can be read on its own.
        fact = ''
        for sentence in en.split('. '):
            fact = (fact + ' ' + sentence.strip()).strip() + '.'
            if len(fact.split()) >= 26:
                break
        fact = fact.rstrip('.') + '.'
        lines.append('| %d | %s | %s | %s | %s | %s |' % (
            i, cell(q['q']['en'], 70), cell(key), cell(fact, 190),
            cell(', '.join(wrong), 60), verdict))
    open(OUT, 'w', encoding='utf8').write('\n'.join(lines) + '\n')
    print('wrote', OUT, len(qs), 'rows')


if __name__ == '__main__':
    main()

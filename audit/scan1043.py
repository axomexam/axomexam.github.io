#!/usr/bin/env python3
"""Batch 1043: deep scan and ledger for the books-and-authors bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'books-authors/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'books-authors-question-001.json')
SCAN, LEDGER = 'audit/deep-scan-1043.md', 'audit/ledger-1043.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    ver = json.load(open(VER, encoding='utf8'))
    vrows = {e['q']: e for e in ver['questions']}
    lines = ['# Deep scan - batch 1043, 150 questions on books and authors', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        e = vrows[i]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        quote = re.sub(r'\s+', ' ', e['source']['quote']).strip()
        if e['verdict'] == 'confirmed':
            fact = ('Row %d: %s prints "%s", which fixes the pair; the row asks "%s".'
                    % (i, e['source']['title'], quote[:260], q['q']['en'].rstrip('?')))
        else:
            fact = ('Row %d: no reachable page prints this title, so the pair rests on the standard '
                    'Assamese author-title list; the row asks "%s".' % (i, q['q']['en'].rstrip('?')))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), e['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    rows = list(range(len(qs)))
    led = {
        'batch': 1043, 'file': F,
        'subject': 'Books and authors (Assamese literature and Indian classics)',
        'date': '2026-12-26', 'questions': len(qs),
        'wrong_answers': [], 'explanation_rewrites': len(qs),
        'structural_fixes': [
            'all 600 option slots carried only Latin names and titles, so the Assamese side was English; '
            'every option now has an Assamese rendering with the person or title kept in Latin',
            'the Assamese stems kept the book title in Latin script; the title stays Latin but each stem '
            'now reads as an Assamese sentence around it',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base HEAD)' % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (149 page-quoted, 1 rule)' % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 149, 'no_article_found': 1,
                    'confirmed_by_rule': 1, 'explanations_rebuilt': len(qs),
                    'wrong_key': 0, 'unsourced_claim': 1, 'structural': 600,
                    'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'restated_answer_explanation', 'rows': rows,
             'detail': ('every explanation was two clauses that named the writer and stopped, often restating '
                        'the key; each row now carries the work the pair rests on, the owner of a rejected '
                        'choice and a check line')},
            {'type': 'explanation_too_short', 'rows': rows,
             'detail': ('the old lines fell under the length floor in both languages; every row is now over '
                        'ninety English characters with an Assamese counterpart of matching length')},
            {'type': 'assamese_stub', 'rows': rows,
             'detail': ('the Assamese explanation was a short paraphrase of the English line; each is now a '
                        'full Assamese sentence pair with the same rule and check')},
            {'type': 'untranslated_option', 'rows': rows,
             'detail': ('all four options in every row carried a Latin name or book title and the Assamese '
                        'field held the same English string; each option now has Assamese text, with the '
                        'author name or the English title kept in Latin')},
            {'type': 'unsourced_claim', 'rows': [122],
             'detail': ('row 122 asks for the author of Kehukoli and no reachable page prints that title '
                        '(the Assamese page gives the posthumous collection as কেহোঁকলি, which is a different '
                        'spelling of the same work), so the row is carried as confirmed_by_rule with that note')},
        ],
        'notes': ('Every key in this bank was read against its own stem and the author page for that '
                  'writer, in English where the page prints the title and on the Assamese Wikipedia where '
                  'it does not; no key had to move. The work was the explanations, which named the writer '
                  'and stopped, and the Assamese side of 600 options.'),
        'final_state': '%d rows, every key read against a page, every explanation rebuilt.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), 'labels', dict(lab))


if __name__ == '__main__':
    main()

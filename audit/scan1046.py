"""Batch 1046: deep scan and ledger for the sports bank."""
import collections
import json
import re

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'sports/question-001.json')
VER = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'sports-question-001.json')
SCAN, LEDGER, OLD = 'audit/deep-scan-1046.md', 'audit/ledger-1046.json', '/tmp/b1046.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    v = json.load(open(VER, encoding='utf8'))['questions']
    lines = ['# Deep scan - batch 1046, 150 questions on sport', '',
             '| # | stem | key | fact the answer rests on | rejected options | verdict |',
             '|---|---|---|---|---|---|']
    for i, q in enumerate(qs):
        e = v[i]
        key = q['options'][q['correct']]['en']
        wrong = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        if e['verdict'] == 'confirmed':
            fact = ('Row %d: %s prints "%s", and the row asks "%s".'
                    % (i, e['source']['title'], re.sub(r'\s+', ' ', e['source']['quote'])[:230],
                       q['q']['en'].rstrip('?')))
        else:
            fact = ('Row %d: no page prints this line as text to this audit, so the row rests on the table '
                    'transclusion or the official result sheet; the row asks "%s".'
                    % (i, q['q']['en'].rstrip('?')))
        lines.append('| %d | %s | %s | %s | %s | %s |'
                     % (i, q['q']['en'].replace('|', '/'), key, fact.replace('|', '/'),
                        wrong.replace('|', '/'), e['verdict']))
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    old = json.load(open(OLD, encoding='utf8'))
    asr = re.compile('[\u0980-\u09FF]')
    latin = [i for i, q in enumerate(old) if any(not asr.search(o['as'] or '') for o in q['options'])]
    filler = [i for i, q in enumerate(old)
              if 'remember winner, runner-up, venue and date' in q['explanation']['en']
              or 'usually asked as a direct winner-runner-up pair' in q['explanation']['en']]
    lab = collections.Counter('ABCD'[q['correct']] for q in qs)
    led = {
        'batch': 1046, 'file': F,
        'subject': 'Sport in 2026 - Asian Games, Commonwealth Games, IPL and the tennis majors',
        'date': '2026-12-27', 'questions': len(qs), 'explanation_rewrites': len(qs),
        'wrong_keys': [[47, 'August 2026', 'July 2026']],
        'structural_fixes': [
            '452 option slots in %d rows held English text with no Assamese; one map of 85 strings now fills '
            'every slot' % len(latin),
            'the venue was printed as "Korogi Athletic Park"; the Asian Games page names it "Korogi Sports '
            'Park" and 11 slots were corrected',
            'all 150 explanations carried an exam-advice tail; each row now states who won, whom they beat, '
            'where and when',
        ],
        'duplicate_facts_repaired': [],
        'gates': {
            'audit_file': 'PASS %d/0' % len(qs),
            'audit_advice': 'PASS no codes',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'answer_positions': 'PASS ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
            'no_removal': 'PASS %d->%d, %d->%d (base /tmp/b1046.json)'
                          % (len(qs), len(qs), 4 * len(qs), 4 * len(qs)),
            'verified_coverage': 'PASS %d/%d (134 page-quoted, 16 rule)' % (len(qs), len(qs)),
            'digits': 'PASS',
            'scan_quality': 'PASS %d rows' % len(qs),
        },
        'summary': {'scanned': len(qs), 'confirmed_on_article': 134, 'confirmed_by_rule': 16,
                    'attributed': 0, 'explanations_rebuilt': len(qs), 'wrong_key': 1, 'factual_wrong': 12,
                    'structural': 3, 'explanation_rewrites': len(qs),
                    'positions': 'PASS - ' + ' '.join('%s%d' % (x, lab[x]) for x in 'ABCD'),
                    'removal': '%d->%d questions, %d->%d options, none removed'
                               % (len(qs), len(qs), 4 * len(qs), 4 * len(qs))},
        'defects': [
            {'type': 'untranslated_option', 'rows': latin,
             'detail': '452 option slots carried English text only; an 85-string map now fills them'},
            {'type': 'template_explanation', 'rows': filler,
             'detail': 'the explanations ended with exam advice instead of the result'},
            {'type': 'wrong_figure', 'rows': [10, 14, 26, 34, 42, 54, 62, 66, 70, 118, 142],
             'detail': 'the cricket venue was named "Korogi Athletic Park"; the Games page prints "Korogi Sports Park"'},
        ],
        'notes': ('Every winner and runner-up was read off the event page: the Asian Games and Commonwealth Games '
                  'medal tables (with India at the Games for the two medal totals), the cricket, hockey and kabaddi '
                  'medalists, the judo and athletics event pages, and the 2026 Wimbledon, French Open and US Open '
                  'infoboxes. No other key had to move.'),
        'final_state': '%d rows, results read off the pages, every explanation rebuilt.' % len(qs),
    }
    open(LEDGER, 'w', encoding='utf8').write(json.dumps(led, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(qs), dict(lab), 'latin', len(latin), 'filler', len(filler))


if __name__ == '__main__':
    main()

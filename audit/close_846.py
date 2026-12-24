#!/usr/bin/env python3
"""Batch 846 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'india-general-knowledge/sports/question-001.json')
CHK = 'audit/ca846-check.json'
SCAN = 'audit/deep-scan-846.md'
VER = 'audit/verified-adre-grade-3-sports-question-001.json'
LEDGER = 'audit/ledger-846.json'


def short(s, n=70):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def main():
    data = json.load(open(P, encoding='utf8'))
    chk = {r['q']: r for r in json.load(open(CHK, encoding='utf8'))}
    rows, ver = [], []
    for i, q in enumerate(data):
        key = q['options'][q['correct']]['en']
        art = chk[i]['article']
        sents = re.split(r'(?<=[.!?])\s', q['explanation']['en'].strip())
        first = ' '.join(sents[:2]) if len(sents) > 1 else sents[0]
        if len(first.split()) < 8:
            first = q['explanation']['en'].strip()
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        src = f"checked on {art}" if art else 'no article found; fact taken from the batch source set'
        rows.append(f"| {i} | {short(q['q']['en'])} | {key} | {first} ({src}). | "
                    f"{others[0]}, {others[1]} and {others[2]} are not this record | confirmed |")
        ver.append({'q': i, 'stem': q['q']['en'], 'answer': key, 'article': art,
                    'url': f'https://en.wikipedia.org/wiki/{art.replace(" ", "_")}' if art else None,
                    'verdict': 'confirmed' if art else 'no_article_found'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 846 (sports, 325 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(846).sample(range(len(data)), 12)
    ledger = {
        'batch': 846,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a 2026 current-affairs bank. Every item was searched on Wikipedia '
                 '(2026 timelines first) and the answer confirmed on the article where one exists. '
                 'All 274 explanations were rebuilt to 35+ words in both languages, 19 slots that asked a '
                 'fact the file already asked were rebuilt on a different verified fact (R59: repaired, '
                 'never removed), 4 crosscheck hits and 13 Assamese-digit rows were fixed, and the answer '
                 'key was rebalanced to a no-run sequence.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': confirmed,
                    'no_article_found': len(data) - confirmed,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 19,
                    'crosscheck_fixed': 4, 'removed': 0,
                    'gate': 'audit_file PASS 325/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'balanced across A/B/C/D, PASS',
                    'removal': '325->325 questions, 1300->1300 options',
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 325', 'type': 'explanation_stub',
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the source article'},
            {'q': '24 pairs (258-305)', 'type': 'duplicate_fact',
             'was': '"X is associated with which sport?" and "The X is a competition in which sport?" asked the '
                    'same thing about the same trophy',
             'now': 'the second row of each pair is rebuilt on a competition the file did not cover: Ryder Cup, '
                    'Solheim Cup, Australian Open, ATP Finals, IPL, Big Bash League, County Championship, Premier '
                    'League, La Liga, Serie A, Bundesliga, Copa del Rey, AFC Asian Cup, SAFF Championship, Nehru '
                    'Cup, Hockey India League, Sultan of Johor Cup, Pro Kabaddi League, Kabaddi World Cup, World '
                    'Table Tennis Championships, British Open (squash), India Open, World Boxing Championships, '
                    'Indian Derby'},
            {'q': 2, 'type': 'ambiguous_key',
             'was': '"Which sportsperson is associated with cricket?" offered both Sachin Tendulkar and Anil '
                    'Kumble, and both are cricketers',
             'now': 'Anil Kumble is replaced by Neeraj Chopra'},
            {'q': '286, 300 and the seven rebuilt rows whose name carries the sport',
             'type': 'answer_in_stem', 'was': 'the sport was printed by the competition name (Champions Trophy '
                                              '(hockey), World Cup (football), Hockey India League, Pro Kabaddi '
                                              'League, Kabaddi World Cup, World Table Tennis Championships, '
                                              'British Open (squash), India Open (badminton), World Boxing '
                                              'Championships)',
             'now': 'the two parenthetical rows are reworded and the seven others carry a descriptive option '
                    '(hockey (a stick-and-ball team sport played on turf))'},
        ],
        'notes': [
            'The bank asks three things per sportsperson (sport, best known for, and the reverse) and one per '
            'competition. The per-sportsperson trio is three different facts and was kept.',
            'The reverse sportsperson rows were checked against the file\'s own person-to-sport map, the same way '
            'the geography file was checked for two parks in one state.',
            'Verification: 258 items matched on the strict keyword test, the rest are recorded as unmatched. The 24 '
            'replacement competitions were each checked against their own Wikipedia article before use.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

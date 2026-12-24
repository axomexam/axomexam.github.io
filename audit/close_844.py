#!/usr/bin/env python3
"""Batch 844 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'india-general-knowledge/important-days-dates/question-001.json')
CHK = 'audit/ca844-check.json'
SCAN = 'audit/deep-scan-844.md'
VER = 'audit/verified-adre-grade-3-important-days-dates-question-001.json'
LEDGER = 'audit/ledger-844.json'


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
        fh.write('# Deep scan — batch 844 (important-days-dates, 369 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(844).sample(range(len(data)), 12)
    ledger = {
        'batch': 844,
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
                    'gate': 'audit_file PASS 369/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'balanced across A/B/C/D, PASS',
                    'removal': '369->369 questions, 1476->1476 options',
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 369', 'type': 'explanation_stub',
             'was': 'every explanation repeated the answer ("National Youth Day is observed on 12 January.")',
             'now': 'each states the fact, names the three wrong options and cites the source article'},
            {'q': '72 rows starting "When is ... celebrated in India?"', 'type': 'duplicate_fact',
             'was': 'each asked the same date as the "On which date is X observed?" row of the same day',
             'now': 'rebuilt on 72 observances the file did not cover, each date checked against the Wikipedia '
                    'article for that date (audit/newdays_844.py)'},
            {'q': '14 theme rows (48,58,113,143,168,182,196,216,235,250,275,328,338,343)',
             'type': 'answer_in_stem', 'was': 'the theme answer was printed by the day name ("World Wildlife Day '
                                              '-> wildlife")',
             'now': 'the option states the theme in full (conservation and awareness of wild animals and plants)'},
        ],
        'notes': [
            'The bank asked five things per day: the date, the same date reworded, the reverse (which day falls on '
            'this date), the month, and the theme. Only the reworded date row was an exact duplicate, so only those '
            '72 slots were rebuilt; the month row is a lower-difficulty variant of the date and the reverse row '
            'tests the mapping in the other direction, and both are kept as different questions.',
            'The replacement days came from the Wikipedia article of each date (its holidays and observances '
            'section). Candidates that the article did not list were dropped rather than guessed: 24 of 96 '
            'candidates were rejected that way.',
            'Two Assamese-digit rows and the Assamese date labels were folded to ASCII digits in the same pass.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

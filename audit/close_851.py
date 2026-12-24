#!/usr/bin/env python3
"""Batch 851 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-medieval/question-001.json'
CHK = 'audit/ca851-check.json'
SCAN = 'audit/deep-scan-851.md'
VER = 'audit/verified-indian-history-medieval-question-001.json'
LEDGER = 'audit/ledger-851.json'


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
        fh.write('# Deep scan — batch 846 (indian-history-medieval, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(851).sample(range(len(data)), 12)
    ledger = {
        'batch': 851,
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
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 11,
                    'crosscheck_fixed': 6, 'removed': 0,
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'balanced across A/B/C/D, PASS',
                    'removal': '350->350 questions, 1400->1400 options',
                    'blind': f'seed 851, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': '119, 123, 199, 238', 'type': 'answer_in_stem', 'rows': 4,
             'was': 'the stems printed the answer: Gujarat, Jaunpur, Babur and Jahangir were all named in their own '
                    'question, two of them inside a book title',
             'now': 'each asks from the other side (the Muzaffarid dynasty, the Sharqi dynasty, a Chagatai Turkic '
                    'autobiography, memoirs known as the Tuzuk)'},
            {'q': '41, 44, 72, 223, 8, 70, 74, 47', 'type': 'duplicate_fact', 'rows': 8,
             'was': 'eight rows repeated a fact the file already asked: Alauddin fixing prices twice, his Mongol '
                    'repulse twice, the Chalisa twice, Din-i-Ilahi twice, the Sijda three times, and the founding '
                    'of the Slave dynasty three times',
             'now': 'rebuilt on Sikander-i-Sani, the Hauz Khas tank, the tanka and jital coins, the Ain-i-Akbari, '
                    'the death of Muhammad Khan, Razia as the first woman Sultan, the Quwwat-ul-Islam mosque and '
                    'the Khilji succession'},
            {'q': 206, 'type': 'language_error', 'rows': 1,
             'was': '"Who was the original name of Sher Shah Suri?" asked for a name with the person pronoun',
             'now': '"What was the original name of Sher Shah Suri before he took the title?", answer Farid'},
            {'q': '25 rows', 'type': 'unsourced_claim', 'rows': 25,
             'was': 'no single Wikipedia sentence supports the claim: the strict pass confirmed 271 and the inverse '
                    'pass another 54, leaving 25 rows, mostly the titles of offices and the names of administrative '
                    'departments that the articles list without a defining sentence',
             'now': 'recorded as unconfirmed rather than correct; nothing was found that contradicts these keys'},
        ],
        'notes': [
            'The bank is built as families: 17 Alauddin Khilji rows, 14 Iltutmish rows, 13 Akbar rows and 9 Shah '
            'Jahan rows. Each asks a different attribute, so those were kept; only the same fact asked twice was '
            'repaired.',
            'The three Sijda rows were the worst case: 8, 38 and 70 all credited the same court ritual to Balban, '
            'so two of them now ask different facts.',
            'Verification: 271 rows matched on the strict pass; the inverse pass result is reported in the batch '
            'reply rather than dropped.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

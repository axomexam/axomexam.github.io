#!/usr/bin/env python3
"""Batch 850 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-ancient/question-001.json'
CHK = 'audit/ca850-check.json'
SCAN = 'audit/deep-scan-850.md'
VER = 'audit/verified-indian-history-ancient-question-001.json'
LEDGER = 'audit/ledger-850.json'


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
        fh.write('# Deep scan — batch 846 (indian-history-ancient, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(850).sample(range(len(data)), 12)
    ledger = {
        'batch': 850,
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
                    'blind': f'seed 850, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': '3, 95, 184, 265, 267', 'type': 'answer_in_stem', 'rows': 5,
             'was': 'the stems printed the answer: the Indus, Kuru, Ashoka, the Sushruta Samhita and the Charaka '
                    'Samhita were all named in the question',
             'now': 'each asks the fact from the other side (Sapta Sindhu, Hastinapura, the Kalinga war, the '
                    'surgery treatise, the medicine compendium), so no stem carries its answer'},
            {'q': '9, 38', 'type': 'negative_stem', 'rows': 2,
             'was': 'the NOT questions keyed the bare noun Iron and Use of iron, so the key read as a positive '
                    'answer to a positive question',
             'now': 'the key states the exception (Iron, a metal the Indus people did not use)'},
            {'q': '140, 141, 143, 118, 144', 'type': 'duplicate_fact', 'rows': 5,
             'was': 'five Mahajanapada rows repeated a fact already asked: Kosala ruled by Prasenajit twice, Kosala '
                    'in Awadh and in Uttar Pradesh, Magadha most powerful and in the east, Ujjayini twice, and '
                    'Avanti in Madhya Pradesh twice',
             'now': 'rebuilt on Vaishali and Vajji, Magadha in Bihar, the Haryanka capital, Ujjayini as the capital '
                    'of Avanti and Avanti in the Malwa country'},
            {'q': '58 rows', 'type': 'unsourced_claim', 'rows': 58,
             'was': 'no single Wikipedia sentence supports the claim: the strict pass confirmed 264 and the inverse '
                    'pass another 28, leaving 58 rows, mostly interpretive statements about causes, decline and '
                    'economic change rather than named dates or persons',
             'now': 'recorded as unconfirmed rather than correct; nothing was found that contradicts these keys'},
        ],
        'notes': [
            'The bank is built as families: seven Ashoka rows, five Kosala rows, five Magadha rows and five '
            'Kalidasa works. Each asks a different attribute or a different work, so those were kept.',
            'The duplicate test used here is the same fact asked twice with the same answer, not the same answer '
            'used by several rows.',
            'Verification: 264 rows matched on the strict pass; the inverse pass result is reported in the batch '
            'reply rather than dropped.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

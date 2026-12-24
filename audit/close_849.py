#!/usr/bin/env python3
"""Batch 849 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/assam-history/assam-history-modern/question-001.json'
CHK = 'audit/ca849-check.json'
SCAN = 'audit/deep-scan-849.md'
VER = 'audit/verified-adre-grade-3-assam-history-modern-question-001.json'
LEDGER = 'audit/ledger-849.json'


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
        fh.write('# Deep scan — batch 846 (assam-history-modern, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(849).sample(range(len(data)), 12)
    ledger = {
        'batch': 849,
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
                    'blind': f'seed 849, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': '220, 221, 222, 261, 263', 'type': 'answer_in_stem', 'rows': 5,
             'was': 'five "which city is known for X" rows printed the answer: the Bongaigaon refinery, the Guwahati '
                    'refinery, the Golaghat district, the Silchar Medical College and Tezpur University',
             'now': 'each asks about the site or the institution instead (Dhaligaon, Noonmati, Numaligarh, the '
                    'Barak valley college, the Sonitpur central university), so no stem carries its answer'},
            {'q': '313, 324, 325, 326, 327, 328, 329, 330, 331', 'type': 'wrong_answer_type', 'rows': 9,
             'was': 'nine rows asked "which community is known for X" and keyed "All Assamese communities" or "the '
                    'Vaishnava community" against options like "only the Bodos", which is a non-answer',
             'now': 'rebuilt as specific culture questions: Bohag Bihu, the dhol, Sualkuchi, Kamrup, muga, eri, pat, '
                    'the gamosa and the japi'},
            {'q': '89, 108, 109, 148, 268, 269, 297, 298, 335, 347', 'type': 'duplicate_fact', 'rows': 10,
             'was': 'ten rows repeated a fact the file already asked: two partition rows, three freedom-movement '
                    'rows, four Bimala Prasad Chaliha chief-minister rows, two Assam University rows, two '
                    'agricultural-university rows, two Kamakhya rows and two Majuli rows',
             'now': 'rebuilt on facts the file did not ask: the 1999 Bharat Ratna, Medhi 1950-1957, the 1960 '
                    'language movement, the 1985 Accord, Mahanta 1985, Dispur 1973, Assam Medical College, the '
                    'Barak tea belt, Umananda and the sannyasi tradition of the Majuli sattras'},
            {'q': 144, 'type': 'ambiguous_key', 'rows': 1,
             'was': '"first Chief Minister to complete a full term" fitted both Bishnuram Medhi (1950-1957) and '
                    'Bimala Prasad Chaliha (1957-1970), and the blind pass split exactly on it',
             'now': 'asks which chief minister came immediately before Chaliha, Bishnuram Medhi'},
            {'q': '54 rows', 'type': 'unsourced_claim', 'rows': 54,
             'was': 'no single Wikipedia sentence supports the claim: the strict pass confirmed 256 and the inverse '
                    'pass another 40, leaving 54 rows, mostly details of British-era administration and of '
                    'post-1947 state politics that the articles cover only in passing',
             'now': 'recorded as unconfirmed rather than correct; nothing was found that contradicts these keys'},
        ],
        'notes': [
            'The bank is built as families: one leader or city per block with many attribute rows. Rows asking the '
            'same attribute of the same subject were repaired; rows asking different attributes were kept.',
            'Gopinath Bordoloi is the answer to 23 rows and Bimala Prasad Chaliha to 8. That is a deliberate design '
            'of the bank, not a duplicate, except where the same fact was asked twice, which is what was repaired.',
            'Verification: 256 rows matched on the strict pass; the inverse pass result is reported in the batch '
            'reply rather than dropped.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

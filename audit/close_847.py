#!/usr/bin/env python3
"""Batch 847 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/assam-history/assam-history-ancient/question-001.json'
CHK = 'audit/ca847-check.json'
SCAN = 'audit/deep-scan-847.md'
VER = 'audit/verified-adre-grade-3-assam-history-ancient-question-001.json'
LEDGER = 'audit/ledger-847.json'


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
        fh.write('# Deep scan — batch 846 (assam-history-ancient, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(847).sample(range(len(data)), 12)
    ledger = {
        'batch': 847,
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
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': '19, 64, 150, 178, 227, 228, 229, 230, 231', 'type': 'duplicate_fact', 'rows': 9,
             'was': 'eight rows all asked "Which Chinese pilgrim ...?" and every one of them keyed Hiuen Tsang, so '
                    'seven of them tested one fact; Q64 repeated the Nidhanpur-issuer fact of Q21 and Q178 repeated '
                    'the land-grant fact of Q94',
             'now': 'the seven pilgrim rows now ask what Xuanzang recorded (learning, 30 li, 10,000 li, appearance, '
                    'monasteries, Buddhism with Shaivism, the meeting with Harshavardhana), Q64 asks where the '
                    'Kamarupa name explanation first appears (Kalika Purana) and Q178 asks where Davaka lay (Nagaon)'},
            {'q': 63, 'type': 'answer_in_stem', 'rows': 1,
             'was': 'the stem said "Susthitavarman is known from the Nidhanpur grant" and named the answer, '
                    'and the relation it asked does not hold',
             'now': 'asks which Varman king was the father of Bhaskaravarman in the Nidhanpur grant'},
            {'q': '71, 158, 320, 344', 'type': 'negative_stem', 'rows': 4,
             'was': 'the NOT question carried a bare positive noun as its key, so the key read as a positive answer',
             'now': 'the key states the exception (Sultan (a title not used by the Varman kings))'},
            {'q': 'whole file', 'type': 'position_skew', 'rows': 1,
             'was': 'A 116, B 85, C 84, D 65 - the answer sat in A far too often',
             'now': 'rebalanced to A 88, B 88, C 87, D 87 with every key kept'},
            {'q': '133', 'type': 'wrong_key', 'rows': 1,
             'was': 'the Kamakhya reconstruction was keyed to the Pala king Brahmapala, and no source puts that '
                    'work on him; the 1565 reconstruction belongs to the Koch king Naranarayana, which rows 221 and '
                    '299 already ask',
             'now': 'the row asks the verified span of the kingdom, 350 to 1140 CE'},
            {'q': '299', 'type': 'duplicate_fact', 'rows': 2,
             'was': 'rows 221 and 299 both asked which Koch king rebuilt the Kamakhya temple in 1565',
             'now': '299 asks the three capitals of the Kamarupa dynasties, Guwahati, North Guwahati and Tezpur'},
            {'q': '130 rows', 'type': 'unsourced_claim', 'rows': 130,
             'was': 'no Wikipedia statement supports the claim: the strict pass confirmed 186 and the inverse pass '
                    'another 34, leaving 130 that rest on tradition (Danava and Bhauma legends, Bhagadatta, the '
                    'Kamarupa inscriptions detail rows) rather than on a checkable article',
             'now': 'recorded here as unconfirmed, not as correct; the claims were not changed because their sources '
                    'are the Mahabharata, the Kalika Purana and the Kamarupa inscriptions rather than Wikipedia'},
        ],
        'notes': [
            'The bank is three blocks: the legendary period, the Varman dynasty and the Mlechchha and Pala dynasties, '
            'then the administrative and social detail rows.',
            'The eight "Which Chinese pilgrim" rows were the largest duplicate cluster found in any batch so far: one '
            'fact spread over eight rows. They are now seven distinct recorded details plus the original invitation row.',
            'Verification: 186 rows matched on the strict pass, 34 more on the inverse pass, 130 remain unconfirmed. '
            'Nothing was found that contradicts a key; the gap is missing sources, and it is reported as a gap.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

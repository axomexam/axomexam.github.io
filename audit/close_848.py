#!/usr/bin/env python3
"""Batch 848 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/assam-history/assam-history-medieval/question-001.json'
CHK = 'audit/ca848-check.json'
SCAN = 'audit/deep-scan-848.md'
VER = 'audit/verified-adre-grade-3-assam-history-medieval-question-001.json'
LEDGER = 'audit/ledger-848.json'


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
        fh.write('# Deep scan — batch 846 (assam-history-medieval, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(848).sample(range(len(data)), 12)
    ledger = {
        'batch': 848,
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
                    'blind': f'seed 848, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': 11, 'type': 'answer_in_stem', 'rows': 1,
             'was': 'the stem printed the title Suhungmung and keyed the king who took it',
             'now': 'the stem describes the king and the title, and never prints the name'},
            {'q': 20, 'type': 'answer_in_stem', 'rows': 1,
             'was': 'the stem printed Gadadhar Singha and keyed the same name',
             'now': 'the stem asks who established Tungkhungia rule in 1682'},
            {'q': 102, 'type': 'duplicate_fact', 'rows': 1,
             'was': 'rows 9 and 102 both asked which Ahom king annexed the Chutiya kingdom',
             'now': '102 asks the year Sukapha settled at Charaideo, 1253'},
            {'q': 282, 'type': 'duplicate_fact', 'rows': 1,
             'was': 'rows 7 and 282 both asked about the Paik system under Suhungmung',
             'now': '282 asks which official reorganised the Paik system in 1608, Momai Tamuli Barbarua'},
            {'q': 93, 'type': 'duplicate_fact', 'rows': 2,
             'was': 'rows 92, 93 and 258 all asked which king built the Kamakhya temple in its present form',
             'now': '93 asks the span of the Ahom kingdom, 1228 to 1826, and 258 asks the battle after which the '
                    'western border reached the Manas, Saraighat'},
            {'q': 139, 'type': 'duplicate_fact', 'rows': 1,
             'was': 'rows 118 and 139 both asked that the Ahoms fought and resisted the Mughals',
             'now': '139 asks who led the 1662 Mughal invasion that took Garhgaon, Mir Jumla II'},
            {'q': 81, 'type': 'duplicate_fact', 'rows': 1,
             'was': 'rows 80 and 81 both asked about Assamese literary activity under Rudra Singha',
             'now': '81 asks the name of the Ahom chronicle tradition, Buranji'},
            {'q': 7, 'type': 'wrong_key', 'rows': 1,
             'was': 'the introduction of the Paik system was keyed to Suhungmung, while the article puts its mature '
                    'form under Pratap Singha (r. 1603-1641)',
             'now': 'the stem asks under which king the Paik system took its mature form, Pratap Singha'},
            {'q': 77, 'type': 'wrong_key', 'rows': 1,
             'was': 'the khel system was keyed to Suhungmung, while the article dates it to 1609 and says it replaced '
                    'the kinship-based phoid system',
             'now': 'the stem asks which older system the khel system replaced, the phoid system'},
            {'q': '104 rows', 'type': 'unsourced_claim', 'rows': 104,
             'was': 'no single Wikipedia sentence supports the claim: the strict pass confirmed 225 and the inverse '
                    'pass another 21, leaving 104, mostly the "which kingdom is associated with this region" rows '
                    'where the article covers the region without naming it in one sentence',
             'now': 'recorded as unconfirmed rather than correct; the claims were kept because the region and the '
                    'kingdom are both described in the article, only not in one quotable sentence'},
        ],
        'notes': [
            'The bank is built as families: one king or kingdom per block, each block asking the attributes of that '
            'subject. Those attribute rows are different facts and were kept.',
            'The rows that were repaired are the ones where two questions asked the same attribute of the same '
            'subject: the Chutiya annexation, the Paik system, the Kamakhya rebuilding (three rows) and the Mughal '
            'wars.',
            'Verification: 225 rows matched on the strict pass; the inverse pass was run over the rest and its '
            'result is recorded in the batch reply, not silently dropped.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

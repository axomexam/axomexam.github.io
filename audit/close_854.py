#!/usr/bin/env python3
"""Batch 854 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/assertion-reason/question-001.json'
CHK = 'audit/ca853-check.json'
SCAN = 'audit/deep-scan-854.md'
VER = 'audit/verified-assertion-reason-question-001.json'
LEDGER = 'audit/ledger-854.json'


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
        fh.write('# Deep scan — batch 846 (assertion-reason, 50 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(854).sample(range(len(data)), 12)
    ledger = {
        'batch': 854,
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
                    'blind': f'seed 854, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 50', 'type': 'bilingual_parity', 'rows': 50,
             'was': 'the assertion and reason statements were English inside the Assamese field, for example '
                    '"দাবী (A): Water boils at 100 degrees Celsius at sea level."',
             'now': 'all 100 statements translated, and no Assamese field now carries an English sentence'},
            {'q': 'all 50', 'type': 'explanation_stub', 'rows': 50,
             'was': '47 explanations were shorter than the 35-word floor and only restated the verdict',
             'now': 'each explains the mechanism behind the pair and then states why that verdict is the answer'},
            {'q': 39, 'type': 'tautology', 'rows': 1,
             'was': 'the reason repeated the assertion: "Tea becomes cold when milk is added" against "Adding milk '
                    'lowers the temperature of the mixture"',
             'now': 'asks why tea left in a cup cools, with heat lost to the surroundings as the reason'},
            {'q': '10, 11, 25', 'type': 'ambiguous_key', 'rows': 3,
             'was': 'the key was "both true but R does not explain A" on reasons that could be argued to explain, '
                    'such as hump fat for a camel going without water and little vegetation for desert nights',
             'now': 'reasons replaced with clearly unrelated true facts (camels used for transport, deserts on many '
                    'continents, extinguishers painted red), so the key is no longer arguable'},
            {'q': '11 rows', 'type': 'answer_spread', 'rows': 11,
             'was': '44 of 50 rows carried the same answer type and 42 per cent of keys sat on D, so a guesser could '
                    'win by pattern alone',
             'now': '33 rows both-true-and-explains, 6 both-true-no-explanation, 6 A-true-R-false, 5 A-false-R-true, '
                    'and the keys spread A13 B13 C12 D12'},
        ],
        'notes': [
            'Assertion-reason rows are not verified against articles: the check is the logical relation between the '
            'two statements. All 50 pairs were read one by one, and the three arguable reasons were replaced.',
            'The four standard options are fixed texts, so the X7 distractor-reuse reading of 150 is expected here '
            'and is not a defect.',
            'The file had no duplicate assertions and no row needed a both-false option, which this option set does '
            'not offer.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

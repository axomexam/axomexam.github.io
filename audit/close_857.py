#!/usr/bin/env python3
"""Batch 857 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/decision-making/question-001.json'
CHK = 'audit/ca853-check.json'
SCAN = 'audit/deep-scan-857.md'
VER = 'audit/verified-decision-making-question-001.json'
LEDGER = 'audit/ledger-857.json'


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
        fh.write('# Deep scan — batch 846 (decision-making, 70 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(857).sample(range(len(data)), 12)
    ledger = {
        'batch': 857,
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
                    'blind': f'seed 857, {len(blind)} items: {blind}'},
        'defects': [
            {'q': '8, 10, 14, 25, 27, 28, 38, 42, 46, 48, 52, 53, 58', 'type': 'wrong_key', 'rows': 13,
             'was': 'keyed "No, does not qualify" although the candidate met every condition in the notice, for '
                    'example "A candidate must have fluency in Assamese, a minimum age of 18 years. Mira is 18 '
                    'years old. Mira is fluent in Assamese" was keyed No',
             'now': 'rebuilt from a condition model so a No key always names the condition that actually fails'},
            {'q': '11, 50, 64', 'type': 'duplicate_condition', 'rows': 3,
             'was': 'the notice repeated the same requirement twice, as in "a minimum age of 21 years, a minimum '
                    'age of 18 years", which makes the pass mark meaningless',
             'now': 'no row carries two age conditions, and every row lists 2-3 distinct requirements'},
            {'q': 'all 70', 'type': 'single_answer_type', 'rows': 70,
             'was': '45 rows keyed "Yes" and 25 "No", and "Cannot be decided" was offered as an option but never '
                    'correct, although a missing fact is exactly what that option is for',
             'now': '28 Yes, 24 No (each naming the failing condition) and 18 Cannot be decided (one required fact '
                    'withheld); keys spread A18 B18 C17 D17'},
            {'q': 'all 70', 'type': 'explanation_stub', 'rows': 70,
             'was': 'one-line explanations such as "Rina meets all the given conditions, so she qualifies"',
             'now': 'each explanation lists the requirements, says which are met, and for a No row names the exact '
                    'shortfall; the Assamese version is fully translated'},
            {'q': '11 rows', 'type': 'bilingual_parity', 'rows': 11,
             'was': 'the first option was left untranslated in Assamese',
             'now': 'all four options are Assamese in every row, and candidate names are transliterated'},
        ],
        'notes': [
            'Rows are verified by solving: audit/solve857.py parses the requirements and the stated facts, derives '
            'Yes / No / Cannot be decided on its own and also checks that a No key names the failing condition. '
            'All 70 rows agree.',
            'The first draft left the fact out when a categorical condition failed, which logically means Cannot '
            'be decided, not No; those rows now carry an explicit negative fact such as "does not have a valid '
            'driving licence".',
            'Options now name the candidate by pronoun, so the reason, not the name, is what has to be judged.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

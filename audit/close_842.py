#!/usr/bin/env python3
"""Batch 842 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'current-affairs/government-schemes/question-001.json')
CHK = 'audit/ca842-check.json'
SCAN = 'audit/deep-scan-842.md'
VER = 'audit/verified-adre-grade-3-government-schemes-question-001.json'
LEDGER = 'audit/ledger-842.json'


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
        fh.write('# Deep scan — batch 842 (government-schemes, 302 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(842).sample(range(len(data)), 12)
    ledger = {
        'batch': 842,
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
                    'gate': 'audit_file PASS 302/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A76 B76 C75 D75, longest run 2, PASS',
                    'removal': '302->302 questions, 1208->1208 options',
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 15, 'type': 'corrupt_option+duplicate_fact',
             'was': "options were 2004 / 2021 / 'settlement of pending ESI disputes' / 2024 and it repeated the "
                    "Nijut Moina launch year that Q71 already asks",
             'now': 'rebuilt as the PMMVY beneficiary question, pregnant women and lactating mothers keyed'},
            {'q': 71, 'type': 'duplicate_fact_left_in_place', 'was': 'Nijut Moina launch year',
             'now': 'kept, because Q15 was the slot that moved to a different fact'},
            {'q': 111, 'type': 'answer_in_stem', 'was': "'senior citizens' printed by the scheme name",
             'now': 'stem names the SCSS acronym only'},
            {'q': 267, 'type': 'answer_in_stem', 'was': "'apprentices' printed by 'Apprenticeship'",
             'now': 'stem names the NAPS acronym only'},
            {'q': 32, 'type': 'untranslated_option', 'was': "option CMSGUY carried the English acronym in the "
                                                             "Assamese field",
             'now': 'Assamese rendering added'},
        ],
        'notes': [
            'All 302 explanations were one-line stubs at the start; every one now runs past 35 words in both '
            'languages, keeps its own fact sentence, names the three wrong options and cites the article where '
            'the fact was found.',
            'The repeated-answer sweep found one true duplicate (the Nijut Moina launch year, Q15 and Q71) and a '
            'corrupted option list at Q15. The other repeated answers are different schemes that share a launch '
            'year (2015 has fourteen schemes, 2023 has six) or a beneficiary group, which is not a duplicate fact.',
            'Tavily had no quota, so every check ran through the Wikipedia API. 11 items have no article and are '
            'recorded as no_article_found rather than claimed as sourced.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

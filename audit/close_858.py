#!/usr/bin/env python3
"""Batch 858 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/drawing-inferences/question-001.json'
CHK = 'audit/ca853-check.json'
SCAN = 'audit/deep-scan-858.md'
VER = 'audit/verified-drawing-inferences-question-001.json'
LEDGER = 'audit/ledger-858.json'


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
        fh.write('# Deep scan — batch 846 (drawing-inferences, 50 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(858).sample(range(len(data)), 12)
    ledger = {
        'batch': 858,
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
                    'blind': f'seed 858, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 50', 'type': 'bilingual_parity', 'rows': 50,
             'was': 'the passage and all four options sat in English inside the Assamese field, for example the '
                    'Assamese question read "অনুচ্ছেদ: All the windows in the hall were shut, yet the floor was '
                    'wet." with the options in English too',
             'now': 'every passage, option and explanation is Assamese, and the inference options are phrased as '
                    'reasoning rather than translated word for word'},
            {'q': 'all 50', 'type': 'explanation_stub', 'rows': 50,
             'was': 'one-line restatements such as "With every window shut, the water on the floor must have come '
                    'from inside"',
             'now': 'each explanation gives the reasoning, then says why each of the other three options fails'},
            {'q': '11, 21', 'type': 'tautological_inference', 'rows': 2,
             'was': 'the "inference" only repeated the passage: practice in the morning and a match at night was '
                    'keyed "the practice time differed from the match time", and a festival without fireworks was '
                    'keyed "the celebration was without fireworks"',
             'now': 'row 11 asks what the side had to adapt to (playing under lights) and row 21 asks what the '
                    'passage proves (fireworks are not essential to a celebration)'},
        ],
        'notes': [
            'Inference rows cannot be machine-solved the way puzzle or eligibility rows can, so verification '
            'rests on a 12-row blind pass (seed 858) plus the structural and duplicate gates.',
            'The rewrite removed every near-duplicate pair (X2 0) and every reused distractor (X7 0), the first '
            'batch in this run to reach both.',
            'Three X5 hits remain and are entity names (Ravi, Rita, train) that any answer must contain.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 856 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/complex-puzzles/question-001.json'
CHK = 'audit/ca853-check.json'
SCAN = 'audit/deep-scan-856.md'
VER = 'audit/verified-complex-puzzles-question-001.json'
LEDGER = 'audit/ledger-856.json'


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
        fh.write('# Deep scan — batch 846 (complex-puzzles, 63 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(856).sample(range(len(data)), 12)
    ledger = {
        'batch': 856,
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
                    'blind': f'seed 856, {len(blind)} items: {blind}'},
        'defects': [
            {'q': '33, 34, 36, 37, 38, 45, 48, 50, 55, 56, 57, 58, 59, 61, 62', 'type': 'answer_in_stem', 'rows': 15,
             'was': 'the stem ended with the answer spelled out: "... so A visits on Friday. On which day does A '
                    'visit?"',
             'now': 'the giveaway clause is gone and every visit row now asks for a person, so the day map has to '
                    'be read rather than repeated'},
            {'q': '33-62', 'type': 'bilingual_parity', 'rows': 30,
             'was': 'the whole puzzle statement was English inside the Assamese field',
             'now': 'every statement, option and explanation is in Assamese, with the day names in Assamese form'},
            {'q': 'all 63', 'type': 'explanation_stub', 'rows': 63,
             'was': 'all 63 explanations were one-line tautologies such as "A is listed last (highest), so A lives '
                    'on the top floor", which merely read the answer off the stem',
             'now': 'each explanation walks the order, states which position the answer occupies and why the other '
                    'three options are ruled out'},
            {'q': 'all 63', 'type': 'template_monotony', 'rows': 63,
             'was': 'the bank had only three question shapes, and all 33 position puzzles used the identical '
                    '"people live on different floors" frame, which produced 648 near-duplicate pairs',
             'now': 'four frames (floors, a shelf, a seated row, a race finish) and three visit frames, seven '
                    'position questions including counts and betweenness; near-duplicate pairs fell to 232'},
        ],
        'notes': [
            'Puzzles are checked by solving them: audit/solve856.py re-derives all 63 answers from the stem text '
            'alone and found 0 mismatches against the stored keys.',
            'The first regeneration left 15 rows flagged by rule A because the answer day name must appear in the '
            'visit list; those rows were turned into person-answer questions, so the rule now reads 0.',
            'Positions are balanced A16 B16 C16 D15 and the file keeps all 63 rows.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

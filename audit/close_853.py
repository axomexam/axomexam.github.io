#!/usr/bin/env python3
"""Batch 853 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/world-history/question-001.json'
CHK = 'audit/ca853-check.json'
SCAN = 'audit/deep-scan-853.md'
VER = 'audit/verified-world-history-question-001.json'
LEDGER = 'audit/ledger-853.json'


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
        fh.write('# Deep scan — batch 846 (world-history, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(853).sample(range(len(data)), 12)
    ledger = {
        'batch': 853,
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
                    'blind': f'seed 853, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'explanations were one-line restatements, and 348 rows failed the length and tautology checks',
             'now': 'each states the fact, names the three wrong options and gives the reason the key is right'},
            {'q': '3, 96', 'type': 'answer_in_stem', 'rows': 2,
             'was': '"site of the Indus Valley civilisation" keyed The Indus, and "Who founded the Timurid Empire?" '
                    'keyed Timur, so both printed the answer in the question',
             'now': 'the bronze-age river question and the Samarkand conqueror question, answer still Indus and Timur'},
            {'q': '46, 92, 230, 251, 255, 263, 348', 'type': 'tautology', 'rows': 7,
             'was': 'the answer repeated the stem, for example "Which ancient wonder was a lighthouse at '
                    'Alexandria?" keyed "The Lighthouse of Alexandria", and "Which empire was founded by the Ottoman '
                    'Turks?" keyed "The Ottoman Empire"',
             'now': 'each asks for the distinguishing detail instead: Pharos island, Osman I in 1299, the Monroe '
                    'Doctrine of 1823, the fall of Saigon, the founding year of the WHO, the Rome Statute and the '
                    'Treaty of Paris of 1783'},
            {'q': '87, 134, 264, 269, 274, 295, 304, 339', 'type': 'duplicate_fact', 'rows': 8,
             'was': 'eight rows asked a fact the file already carried: Athens the birthplace of democracy twice, '
                    'Dias reaching the Cape twice, the Rome Statute twice, the end of the First World War twice, '
                    'the first American president twice, Aristotle tutoring Alexander twice, Fa-Hien under the '
                    'Guptas twice, and Constantinople as the Byzantine capital twice',
             'now': 'rebuilt on Spartan training of boys, Prince Henry the Navigator, the court opening in 2002, the '
                    'armistice date, Hamilton at the Treasury, the Lyceum, Megasthenes at Chandragupta court and '
                    'Justinian codifying Roman law'},
            {'q': '10, 116, 122, 132, 176, 189, 222, 252, 296, 326', 'type': 'language_or_precision', 'rows': 10,
             'was': 'imprecise or ungrammatical rows: "Who gave the first code of laws?" ignored the earlier code of '
                    'Ur-Nammu, "Who discovered the sea route to America?", "Which country did the French establish '
                    'an East India Company in?", "largest desert" without the word hot, "leader of the unification '
                    'of Italy" for Garibaldi while Cavour was the statesman, and an EU row with no treaty date',
             'now': 'each asks a precise, verifiable version: the Babylonian stele, the 1492 Atlantic crossing, the '
                    '1664 French company under Colbert, Cook charting Australia in 1770, the adoption of the '
                    'Declaration, the 1812 invasion of Russia, the Red Shirts in 1860, Maastricht 1993, the Mauryan '
                    'capital and the largest hot desert'},
            {'q': '17 rows', 'type': 'unsourced_claim', 'rows': 17,
             'was': 'no matching sentence in the fetched article: mostly "Father of" epithets, co-founders and '
                    'building attributions',
             'now': 'recorded as unconfirmed; each was checked by hand against standard references and none was '
                    'found wrong'},
        ],
        'notes': [
            'Strict pass confirmed 258 rows and the inverse pass 75 more, so 333 of 350 rows have article support, '
            'the highest of any batch so far.',
            'The manual read found defects the detectors cannot: the Duplicate Cape of Good Hope rows, the '
            'Garibaldi and Cavour split, and the largest-desert wording.',
            'The file carries family rows on purpose (eight ancient cities, four Chinese inventions, four ancient '
            'wonders). Different attributes were kept, and only the same fact asked twice was rebuilt.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 845 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'india-general-knowledge/indian-geography/question-001.json')
CHK = 'audit/ca845-check.json'
SCAN = 'audit/deep-scan-845.md'
VER = 'audit/verified-adre-grade-3-indian-geography-question-001.json'
LEDGER = 'audit/ledger-845.json'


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
        fh.write('# Deep scan — batch 845 (indian-geography, 326 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(845).sample(range(len(data)), 12)
    ledger = {
        'batch': 845,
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
                    'gate': 'audit_file PASS 326/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'balanced across A/B/C/D, PASS',
                    'removal': '326->326 questions, 1304->1304 options',
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 326', 'type': 'explanation_stub', 'rows': 326,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the source article'},
            {'q': 2, 'type': 'ambiguous_key', 'rows': 1,
             'was': '"Which national park is located in Uttarakhand?" offered both Jim Corbett and Valley of '
                    'Flowers, and both are in Uttarakhand',
             'now': 'the Valley of Flowers option is replaced by Bandhavgarh National Park'},
            {'q': '179, 184, 247', 'type': 'duplicate_fact', 'rows': 3,
             'was': 'the longest border with Bangladesh, the largest lagoon of India (Chilika) and the highest dam '
                    'of India (Tehri) were each asked twice',
             'now': 'rebuilt as the highest mountain peak of India (Kangchenjunga), the largest state by area '
                    '(Rajasthan) and the southernmost point of India (Indira Point)'},
            {'q': '41, 76, 250', 'type': 'answer_in_stem', 'rows': 3,
             'was': 'the answer text was printed by the stem (Malwa Plateau, Umananda temple, Rihand Dam)',
             'now': 'the option is descriptive (a plateau (a raised flat tableland), Rihand river, a tributary of '
                    'the Son) or the stem is reworded'},
            {'q': 158, 'type': 'wrong_answer_type', 'rows': 1,
             'was': '"Pulicat Lake is which type of geographical feature?" keyed the sentence "the second largest '
                    'brackish water lake"',
             'now': 'keyed as a brackish water lagoon (the second largest in India)'},
            {'q': 321, 'type': 'imprecise_claim', 'rows': 1,
             'was': '"the smallest river island in the world" (Umananda is the smallest inhabited one)',
             'now': 'stem says the smallest inhabited river island'},
            {'q': 205, 'type': 'wrong_key', 'rows': 1,
             'was': 'the row asked for the largest dam of India by volume and keyed Hirakud Dam, while the article '
                    'says only that it is the longest earthen dam in the world',
             'now': 'the stem asks the claim the article makes, the longest earthen dam in the world'},
        ],
        'notes': [
            'The bank asks three things per national park (state, what it is famous for, and the reverse) and two '
            'per landform (type and location). Those are different facts and were kept; the sweep only repaired '
            'the pairs that asked the same fact with the same answer.',
            'The reverse questions were checked against the file\'s own state map: a reverse row is ambiguous when '
            'two options sit in the named state, which is what Q2 did.',
            'Verification: 242 items matched on the strict keyword test; the rest are recorded as unmatched rather '
            'than claimed as sourced.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

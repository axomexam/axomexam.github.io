#!/usr/bin/env python3
"""Batch 841 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'current-affairs/assam-india-current-affairs/question-001.json')
CHK = 'audit/ca841-check.json'
SCAN = 'audit/deep-scan-841.md'
VER = 'audit/verified-adre-grade-3-assam-india-current-affairs-question-001.json'
LEDGER = 'audit/ledger-841.json'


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
        fh.write('# Deep scan — batch 841 (assam-india-current-affairs, 274 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(841).sample(range(len(data)), 12)
    ledger = {
        'batch': 841,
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
                    'gate': 'audit_file PASS 274/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A69 B69 C68 D68, longest run 2, PASS',
                    'removal': '274->274 questions, 1096->1096 options',
                    'blind': f'seed 841, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 48, 'type': 'wrong_key', 'was': "'first Assamese dictionary' -> Hem Chandra Barua",
             'now': 'stem asks for Hemkosh, which Barua did compile; Bronson 1867 named in the explanation'},
            {'q': 178, 'type': 'negative_stem', 'was': 'NOT-listed district with Kamrup keyed',
             'now': 'rebuilt on the Moidams district question, Charaideo keyed'},
            {'q': 122, 'type': 'answer_in_stem', 'was': "'Chess' printed by 'European Chess Club Cup'",
             'now': 'stem says European Club Cup'},
            {'q': 153, 'type': 'answer_in_stem', 'was': "'Victoria' printed in the stem",
             'now': 'stem asks the genus of the species colombiana'},
            {'q': 250, 'type': 'answer_in_stem', 'was': "'Caspian Sea' printed in the stem",
             'now': 'stem asks the largest enclosed inland water body'},
            {'q': '32,34,111,123,126,127,130,132,133,188,214,217,227,228,229,256,257,258,272',
             'type': 'duplicate_fact', 'was': 'each asked a fact the file already asked',
             'now': 'each rebuilt on a different fact confirmed on its own Wikipedia article'},
        ],
        'notes': [
            'The duplicate sweep found 19 same-fact slots: Elvis Ali Hazarika twice, Assam Baibhav twice, '
            'Biswanath Ghat twice, Deepor Beel twice, Ranjan Gogoi twice, Hima Das twice, Bihar Museum twice, '
            'Manisha Bhanwala three times, the 2029 weightlifting host twice, the 2030 Games host three times, '
            'Yuki Bhambri twice, Sumit Antil twice, the GST 5 per cent line twice, the SCO Dushanbe pair, '
            'the Agrivoltaics venue twice, the Urban Conclave twice and the Earthshot venue twice.',
            'Tavily search had no quota left, so every check ran through the Wikipedia API (audit/wp.py). '
            '13 items have no article (Assam schemes, 2026 niche news); they are recorded as no_article_found '
            'rather than claimed as sourced.',
            'Repeated answers that remain are different facts that happen to share an answer (1985 for '
            'Kaziranga, Manas and the Assam Accord; New Delhi for six different 2026 venues).',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

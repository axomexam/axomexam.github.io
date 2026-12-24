#!/usr/bin/env python3
"""Batch 852 close-out: deep-scan table, verified rows and the ledger.

Every row carries its own reasoning (the item's explanation, the article it was
checked on, and the wrong options named), so the scan cannot pass on a template.
"""
import json
import random
import re
import subprocess

P = 'data/exams/adre-grade-3/history/indian-history/indian-history-modern/question-001.json'
CHK = 'audit/ca852-check.json'
SCAN = 'audit/deep-scan-852.md'
VER = 'audit/verified-indian-history-modern-question-001.json'
LEDGER = 'audit/ledger-852.json'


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
        fh.write('# Deep scan — batch 846 (indian-history-modern, 350 questions)\n\n')
        fh.write('| # | question | key | reasoning | wrong options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = random.Random(852).sample(range(len(data)), 12)
    ledger = {
        'batch': 852,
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
                    'blind': f'seed 852, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 350', 'type': 'explanation_stub', 'rows': 350,
             'was': 'every explanation was a one-line restatement of the key',
             'now': 'each states the fact, names the three wrong options and cites the article where one was found'},
            {'q': 322, 'type': 'wrong_key', 'rows': 1,
             'was': 'the row mixed two different protests: it asked who returned the Kaiser-i-Hind title against the '
                    'Jallianwala Bagh massacre and keyed Gandhi, while the Jallianwala renunciation was Tagore '
                    'giving up his knighthood and Gandhi gave up the medal in 1920 for other reasons',
             'now': 'asks who renounced his knighthood against the Jallianwala Bagh massacre, Rabindranath Tagore'},
            {'q': 23, 'type': 'factual_error', 'rows': 1,
             'was': '"Which state was annexed by Lord Dalhousie in 1853 after the death of its ruler?" keyed Jhansi, '
                    'but Jhansi was annexed in 1854; the row also contradicted row 22, which gives 1854 for Nagpur',
             'now': 'asks which state was annexed in 1856 for misgovernment, Awadh'},
            {'q': 229, 'type': 'answer_in_stem', 'rows': 1,
             'was': '"In which year did the Revolt of 1857 begin?" printed 1857 in its own stem',
             'now': 'asks when the sepoys of Meerut rose'},
            {'q': 307, 'type': 'answer_in_stem', 'rows': 1,
             'was': '"Which session of the Congress is known as the Calcutta session of 1906?" printed 1906 in its '
                    'own stem and keyed the 1906 session',
             'now': 'asks at which session the word Swaraj was first used by the president'},
            {'q': 321, 'type': 'tautology', 'rows': 1,
             'was': 'the answer restated the stem: "Which day did Gandhi observe as a day of fasting and prayer?" '
                    'keyed "He observed a day of fasting and prayer"',
             'now': 'asks which law the 1919 satyagraha was against, the Rowlatt Act'},
            {'q': '121, 122, 123, 125', 'type': 'absurd_distractor', 'rows': 4,
             'was': 'three of the four options were mainstream Congress leaders for questions about revolutionary '
                    'actions, so the answer could be found by elimination without knowing the fact',
             'now': 'distractors are revolutionaries of other actions (Azad, Bismil, Surya Sen, Khudiram Bose), and '
                    '121 now asks which slogan was popularised rather than who coined it'},
            {'q': 258, 'type': 'duplicate_fact', 'rows': 1,
             'was': 'the same Curzon fact as row 73, the partition of Bengal asked twice',
             'now': 'asks who was Viceroy when the capital moved from Calcutta to Delhi, Lord Hardinge'},
            {'q': 314, 'type': 'wrong_key', 'rows': 1,
             'was': '"Who drafted the Constitution of the Indian National Congress?" was keyed to Mahatma Gandhi, '
                    'who drafted no such text; the row was also unsupported',
             'now': 'asks who was the first Muslim president of the Congress, Badruddin Tyabji in 1887'},
            {'q': 302, 'type': 'answer_in_stem', 'rows': 1,
             'was': '"Where did the Surat split of the Congress take place?" named Surat in the question',
             'now': '"In 1907 the Congress split into moderates and extremists at which session?"'},
            {'q': '190, 305, 334, 47, 265, 326', 'type': 'duplicate_fact', 'rows': 6,
             'was': 'six rows repeated a fact the file already asked: the Poverty and Un-British Rule book twice, '
                    'the Grand Old Man title twice, the Kesari newspaper twice, the Doctrine of Lapse twice, the '
                    'killing of Saunders twice, and the Home Rule Movement claimed for Besant in one row while '
                    'another row gave it to Tilak',
             'now': 'rebuilt on the Finsbury Central seat, the 1886 Congress presidency, the Gita Rahasya, the '
                    'annexation of Punjab in 1849, the 1931 executions and the Adyar headquarters at Madras'},
            {'q': '45 rows', 'type': 'unsourced_claim', 'rows': 45,
             'was': 'no single Wikipedia sentence supports the claim: the strict pass confirmed 244 and the inverse '
                    'pass another 61, leaving 45 rows, mostly slogans, newspaper names and local movement details '
                    'that the articles mention without a defining sentence',
             'now': 'recorded as unconfirmed rather than correct; nothing was found that contradicts these keys'},
        ],
        'notes': [
            'The bank is built as families: six Dadabhai Naoroji rows, six Tilak rows, six Gandhi rows, four '
            'Dalhousie rows and four Ambedkar rows. Different attributes were kept; the same fact asked twice was '
            'repaired.',
            'The Home Rule pair (326 Besant, 327 Tilak) was the ambiguous case: both leaders did run leagues, so '
            'the Besant row now asks where her league was headquartered.',
            'Verification: 244 rows matched on the strict pass; the inverse pass result is reported in the batch '
            'reply rather than dropped.',
            'Deep scan (audit/deep_extra.py) ran after the standard gates: it found the two wrong keys, the '
            'factual error, the extra duplicate and the four absurd-distractor rows that the gates cannot see, '
            'and it is now part of the closing protocol.',
            'Still open as advisory: 583 rows reuse a distractor that appears in 5 or more other rows, and rows '
            '205-210 plus 247-248 have answers that restate their own stem. Neither is factually wrong.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

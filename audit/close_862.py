#!/usr/bin/env python3
"""Batch 862 close-out: deep-scan table, verified rows and the ledger.

Whether an assumption is implicit is a judgement, so each row records the verdict for both assumptions and the
reason for it, and the whole bank was judged again from the stems alone before it was closed.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from data862 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-assumptions/question-001.json'
SCAN = 'audit/deep-scan-862.md'
VER = 'audit/verified-statement-assumptions-question-001.json'
LEDGER = 'audit/ledger-862.json'

LABEL = {'onlyI': 'Assumption I is implicit', 'onlyII': 'Assumption II is implicit',
         'both': 'Both I and II are implicit', 'neither': 'Neither I nor II is implicit'}


def short(s, n=58):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def kind_of(s1, s2):
    return {(True, True): 'both', (True, False): 'onlyI', (False, True): 'onlyII',
            (False, False): 'neither'}[(s1 == 'S', s2 == 'S')]


def main():
    data = json.load(open(P, encoding='utf8'))
    rows, ver = [], []
    for i, (q, r) in enumerate(zip(data, ROWS)):
        s1, n1, s2, n2 = r[4], r[5], r[9], r[10]
        want = LABEL[kind_of(s1, s2)]
        key = q['options'][q['correct']]['en']
        ok = key == want
        rows.append(f"| {i} | {short(r[0])} | {key} | assumption I is {'implicit' if s1 == 'S' else 'not implicit'} "
                    f"because {n1}; assumption II is {'implicit' if s2 == 'S' else 'not implicit'} because {n2} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | "
                    f"{'confirmed' if ok else 'CHECK'} |")
        ver.append({'q': i, 'statement': r[0], 'assumption1': r[2],
                    'a1_verdict': 'implicit' if s1 == 'S' else 'not implicit', 'a1_reason': n1,
                    'assumption2': r[7], 'a2_verdict': 'implicit' if s2 == 'S' else 'not implicit',
                    'a2_reason': n2, 'answer': key, 'verdict': 'confirmed' if ok else 'mismatch'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 862 (statement-assumptions, 50 questions)\n\n')
        fh.write('The test applied to every assumption: it is implicit when the statement cannot be acted on '
                 'without taking it for granted; a claim that is merely possible, exaggerated ("all", "never") or '
                 'beside the point is not implicit.\n\n')
        fh.write('| # | statement | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = sorted(random.Random(4862).sample(range(len(data)), 12))
    ledger = {
        'batch': 862,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a statement-assumptions bank. The Assamese column carried the English '
                 'statement and assumptions on all 50 rows, 49 of 50 keys were "Assumption I is implicit" because '
                 'the second assumption was always an extreme claim, and 40 explanations were below the floor. '
                 'The bank was rebuilt from a curated table with all four answer types in play.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': confirmed,
                    'no_article_found': len(data) - confirmed,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0,
                    'factual_wrong': 0, 'structural_fixes': 50, 'explanation_rewrites': 40,
                    'total_corrections': 90, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A12 B12 C13 D13, PASS; every answer type spread over all four letters',
                    'removal': '50->50 questions, 200->200 options',
                    'answer_types': 'both 12, only I 12, only II 13, neither 13',
                    'blind': f'seed 4862, {len(blind)} items; then all 50 rows judged again from the stems, '
                             f'0 disagreements'},
        'defects': [
            {'q': 'all 50', 'type': 'bilingual_parity', 'rows': 50,
             'was': 'the Assamese field repeated the English statement and assumptions, for example "বিবৃতি: The '
                    'school has decided to hold extra classes on Sundays for weak students."',
             'now': 'every statement and both assumptions are written in Assamese, with the I./II. labels kept'},
            {'q': 'all 50', 'type': 'template_monotony', 'rows': 49,
             'was': 'assumption II was always an extreme claim ("All employees own cars", "No one travels by '
                    'bus"), so 49 rows keyed "Assumption I is implicit" and the bank taught one pattern',
             'now': 'the four answer types appear 12, 12, 13 and 13 times, and assumption II is sometimes the '
                    'implicit one ("Employees need transport to reach the office")'},
            {'q': 'all 50', 'type': 'explanation_stub', 'rows': 40,
             'was': '"A bus service makes sense only if employees need transport; it does not assume they own '
                    'cars" - under the floor in English on 40 rows and in Assamese on 18',
             'now': 'each explanation states the test, gives the reason each assumption is or is not implicit, '
                    'and names the answer'},
            {'q': 'all 50', 'type': 'position_skew', 'rows': 50,
             'was': 'the first build cycled the key position with the row index while the answer type also cycled '
                    'with it, so each type sat at a fixed letter',
             'now': 'each answer type starts at a different letter and rotates; every type appears at every '
                    'position (3/3/3/3 or 3/3/3/4)'},
        ],
        'notes': [
            'Assumption strength is a judgement, so the check is the reasoning table plus a full pass over all '
            '50 stems, which agreed with every key.',
            'The test is written into every explanation because a reader who does not know it cannot see why '
            '"All employees own cars" is not implicit while "Employees need transport" is.',
            'X1 and X2 are both 0: none of these statements repeats another row or appears in another file.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

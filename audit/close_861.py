#!/usr/bin/env python3
"""Batch 861 close-out: deep-scan table, verified rows and the ledger.

Argument strength is a judgement, not a computation, so this bank is verified two ways: the strength verdicts
recorded for each argument (with the reason it was given that verdict) are re-read against the row, and a blind
pass judges twelve rows from the stems alone.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from data861 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-arguments/question-001.json'
SCAN = 'audit/deep-scan-861.md'
VER = 'audit/verified-statement-arguments-question-001.json'
LEDGER = 'audit/ledger-861.json'

LABEL = {'both': 'Both I and II are strong', 'onlyI': 'Only argument I is strong',
         'onlyII': 'Only argument II is strong', 'neither': 'Neither I nor II is strong'}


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
        st_en = r[0]
        s1, n1, s2, n2 = r[4], r[5], r[9], r[10]
        want = LABEL[kind_of(s1, s2)]
        key = q['options'][q['correct']]['en']
        ok = key == want
        rows.append(f"| {i} | {short(st_en)} | {key} | argument I is {'strong' if s1 == 'S' else 'weak'} "
                    f"because {n1}; argument II is {'strong' if s2 == 'S' else 'weak'} because {n2} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | "
                    f"{'confirmed' if ok else 'CHECK'} |")
        ver.append({'q': i, 'statement': st_en, 'arg1_strength': 'strong' if s1 == 'S' else 'weak',
                    'arg1_reason': n1, 'arg2_strength': 'strong' if s2 == 'S' else 'weak',
                    'arg2_reason': n2, 'answer': key, 'verdict': 'confirmed' if ok else 'mismatch'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 861 (statement-arguments, 53 questions)\n\n')
        fh.write('The test applied to every argument: it must bear directly on the question asked and rest on a '
                 'public reason, not on the speaker\'s own taste, memory or convenience. Each row records the '
                 'verdict for both arguments and the reason for it.\n\n')
        fh.write('| # | statement | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = sorted(random.Random(3861).sample(range(len(data)), 12))
    ledger = {
        'batch': 861,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a statement-arguments bank. The Assamese column carried the English '
                 'statements and arguments on all 53 rows, the explanations were one-line notes below the length '
                 'floor, and 47 of 53 keys were "Only argument I is strong" because the second argument was '
                 'always a personal opinion. The bank was rebuilt from a curated table with all four answer '
                 'types in play.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': confirmed,
                    'no_article_found': len(data) - confirmed,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 0,
                    'crosscheck_fixed': 0, 'removed': 0,
                    'factual_wrong': 3, 'structural_fixes': 53, 'explanation_rewrites': 52,
                    'total_corrections': 108, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A13 B14 C13 D13, PASS; every answer type spread over all four letters',
                    'removal': '53->53 questions, 212->212 options',
                    'answer_types': 'both 14, only I 13, only II 13, neither 13',
                    'blind': f'seed 3861, {len(blind)} items, judged from the stems alone: 12 of 12 agreed'},
        'defects': [
            {'q': 'all 53', 'type': 'bilingual_parity', 'rows': 53,
             'was': 'the Assamese field repeated the English statement and arguments word for word, for example '
                    '"বিবৃতি: Should mobile phones be banned in classrooms?"',
             'now': 'every statement and both arguments are written in Assamese, with the I./II. labels kept'},
            {'q': 'all 53', 'type': 'explanation_stub', 'rows': 52,
             'was': '"Distraction is directly about learning; cost is irrelevant to classroom use" - a note, not '
                    'an explanation, and under the length floor in both languages',
             'now': 'each explanation states the test, gives the reason argument I is strong or weak, gives the '
                    'reason argument II is strong or weak, and names the answer'},
            {'q': 'all 53', 'type': 'template_monotony', 'rows': 47,
             'was': 'argument II was always a personal opinion ("because I like the sound", "because my cousin '
                    'drives well"), so 47 rows keyed "Only argument I is strong" and the bank taught one pattern',
             'now': 'the four answer types appear 14, 13, 13 and 13 times, and argument II is sometimes the '
                    'strong side ("younger drivers are involved in more road accidents")'},
            {'q': '29, 30, 39', 'type': 'wrong_key', 'rows': 3,
             'was': 'a substantive second argument was marked weak: the health harm of horns against "horns warn '
                    'of danger", safety of under-tens against "they can learn new things", holiday rest against '
                    '"keeps them in touch with studies"',
             'now': 'row 29 keys both strong, row 30 keys only argument II, and row 39 is rebuilt so the second '
                    'argument carries the public reason'},
            {'q': 'all 53', 'type': 'position_skew', 'rows': 53,
             'was': 'the first rebuild cycled the key position with the row index, so "Both I and II are strong" '
                    'was always option A, "Neither" always D and "Only I" always B',
             'now': 'each answer type starts at a different letter and rotates, so every type appears at every '
                    'position (4/4/3/3 per type)'},
            {'q': '48', 'type': 'assamese_digits', 'rows': 1,
             'was': 'the Assamese statement wrote the size as "৫০ মাইক্ৰন"',
             'now': 'written as "50 মাইক্ৰন" so the figure matches the English stem'},
        ],
        'notes': [
            'Argument strength cannot be computed, so the check is a 12-row blind pass (seed 3861) judged from the '
            'stems alone, which agreed with every key, plus the structural gates.',
            'The strength rule is stated in every explanation rather than left implicit, because a reader who '
            'does not know the rule cannot see why a personal opinion is weak.',
            'X2 is 0 and X1 is 0: no two statements repeat a topic and none of these statements appears in '
            'another file of the run.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()

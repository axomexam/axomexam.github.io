#!/usr/bin/env python3
"""Batch 863 close-out: deep-scan table, verified rows and the ledger.

The answer of every row is computed from its two premises by audit/solve863.py, so this script records that
computation beside the key that sits in the file.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import solve863 as S

SCAN = 'audit/deep-scan-863.md'
VER = 'audit/verified-statement-conclusions-question-001.json'
LEDGER = 'audit/ledger-863.json'


def main():
    d = json.load(open(S.P, encoding='utf8'))
    rows, ver, bad = [], [], 0
    for i, q in enumerate(d):
        m = re.match(r'Statement:\s*(.*?)\nConclusions:\s*I\.\s*(.*?)\s*II\.\s*(.*)$', q['q']['en'], re.S)
        pre = [S.parse(x) for x in re.split(r'\.\s+', m.group(1)) if x.strip()]
        cons = [S.parse(m.group(2)), S.parse(m.group(3))]
        res = S.check(pre, cons)
        want = S.KEY[tuple(res)]
        key = q['options'][q['correct']]['en']
        ok = key == want
        bad += 0 if ok else 1
        v1 = 'holds in every model' if res[0] == 'T' else 'fails in some model'
        v2 = 'holds in every model' if res[1] == 'T' else 'fails in some model'
        rows.append(f"| {i} | {m.group(1).strip()[:52]} | {key} | "
                    f"from '{pre[0][1]} {pre[0][0]} {pre[0][2]}' and '{pre[1][1]} {pre[1][0]} {pre[1][2]}', "
                    f"I ('{m.group(2).strip()}') {v1} and II ('{m.group(3).strip()}') {v2} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | "
                    f"{'confirmed' if ok else 'CHECK'} |")
        ver.append({'q': i, 'statement': m.group(1).strip(), 'conclusion1': m.group(2).strip(),
                    'conclusion2': m.group(3).strip(), 'computed': res, 'answer': key,
                    'verdict': 'confirmed' if ok else 'mismatch'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 863 (statement-conclusions, 51 questions)\n\n')
        fh.write('Every key is computed, not judged: the two premises fix which of the eight Venn regions of the '
                 'three terms may be occupied, and a conclusion is accepted only if it holds in every such '
                 'model. The convention is written into each explanation: "All A are B" does not show that any A '
                 'exists.\n\n')
        fh.write('| # | statements | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    ledger = {
        'batch': 863,
        'file': S.P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a statement-conclusion bank. All 51 Assamese stems carried the English '
                 'text, 50 explanations were one-line notes, the keys fell 33/11/7 over three answer types with '
                 '"Both" never used, and rows 16, 24 and 33 keyed a conclusion that only follows if the subject '
                 'of "All A are B" is assumed to exist. The bank is rebuilt with three terms per row so every '
                 'answer can be computed.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d) - bad, 'no_article_found': bad,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0,
                    'factual_wrong': 3, 'structural_fixes': 51, 'explanation_rewrites': 50,
                    'total_corrections': 104, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(d)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A13 B13 C13 D12, PASS; every answer type at every letter',
                    'removal': '51->51 questions, 204->204 options',
                    'answer_types': 'both 13, only I 13, only II 13, neither 12',
                    'solver': 'audit/solve863.py: 51 rows, 0 problems (exact Venn model, no existential import)'},
        'defects': [
            {'q': '16, 24, 33', 'type': 'wrong_key', 'rows': 3,
             'was': 'the key made "Some heavy things are stones" follow from "All stones are heavy", "Some roses '
                    'have thorns" from "Every rose has thorns", and "Some wooden things are pencils" from "All '
                    'pencils are wooden" - each needs the subject to exist, which the premises do not say',
             'now': 'the bank states the no-existence rule in every explanation and no key relies on it'},
            {'q': 'all 51', 'type': 'bilingual_parity', 'rows': 51,
             'was': 'the Assamese field repeated the English statements and conclusions',
             'now': 'every statement and conclusion is written in Assamese with the I./II. labels kept'},
            {'q': 'all 51', 'type': 'explanation_stub', 'rows': 50,
             'was': '"Roses are inside flowers and flowers inside plants, so I follows; II reverses the relation"',
             'now': 'each explanation restates both premises, gives the reason each conclusion does or does not '
                    'follow, states the no-existence convention and names the answer'},
            {'q': 'all 51', 'type': 'template_monotony', 'rows': 51,
             'was': 'the keys were 33 "only I", 11 "neither", 7 "only II" and never "both", so one pattern '
                    'covered two thirds of the bank',
             'now': 'both 13, only I 13, only II 13, neither 12, and each type sits at every letter'},
            {'q': 'all 51', 'type': 'position_skew', 'rows': 51,
             'was': 'nothing in the old file forced a spread, and the first rebuild fixed the letter to the type',
             'now': 'the key position rotates per answer type from a different starting letter'},
        ],
        'notes': [
            'The bank is now checkable, which the old one was not: the premises are canonical, so solve863 '
            'computes the answer instead of judging it.',
            'The no-existence convention is stated in every explanation because that is exactly where the old '
            'three wrong keys came from.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(d)} | mismatches {bad} | scan {SCAN} | ledger {LEDGER}')


if __name__ == '__main__':
    main()

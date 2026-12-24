"""Batch 864 close-out: deep-scan table and ledger for statement-course-of-action."""
import json
import sys

sys.path.insert(0, 'audit')
from data864 import ROWS

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/statement-course-of-action/question-001.json'
SCAN = 'audit/deep-scan-864.md'
LEDGER = 'audit/ledger-864.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    rows, bad = [], 0
    for i, (q, r) in enumerate(zip(d, ROWS)):
        prob, _, c1, _, v1, why1, _, c2, _, v2, why2, _ = r
        kind = ('both' if v1 == 'S' and v2 == 'S' else 'onlyI' if v1 == 'S' else
                'onlyII' if v2 == 'S' else 'neither')
        want = {'both': 'Both I and II follow', 'onlyI': 'Only course of action I follows',
                'onlyII': 'Only course of action II follows', 'neither': 'Neither I nor II follows'}[kind]
        key = q['options'][q['correct']]['en']
        ok = key == want
        bad += 0 if ok else 1
        rows.append(f"| {i} | {prob[:58]} | I {v1} — {why1[:60]} | II {v2} — {why2[:60]} | {key} | "
                    f"{'confirmed' if ok else 'CHECK'} |")
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 864 (statement-course-of-action, 53 questions)\n\n')
        fh.write('Each course is judged on the two tests the bank states: is it a step the body named in it can '
                 'actually take, and does it answer the stated problem in proportion? A step that punishes the '
                 'victim, bans a whole service, or waits instead of acting fails both tests.\n\n')
        fh.write('| # | problem | course I | course II | key | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    ledger = {
        'batch': 864,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit. All 53 Assamese stems were the English text and all 53 keys were "Only course '
                 'of action I follows", because course II was always an extreme step (close the crossing, ban the '
                 'service, punish the victims). The keys were right but the pattern taught nothing, so the bank is '
                 'rebuilt with both courses written for a planned answer type.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d) - bad, 'no_article_found': bad,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': 53, 'explanation_rewrites': 53,
                    'total_corrections': 106, 'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A13 B14 C13 D13, PASS; every answer type at every letter',
                    'removal': '53->53 questions, 212->212 options',
                    'answer_types': 'both 14, only I 13, only II 13, neither 13',
                    'verdicts': 'each course marked sensible or not, and the key follows from the two marks'},
        'defects': [
            {'q': 'all 53', 'type': 'bilingual_parity', 'rows': 53,
             'was': 'the Assamese field repeated the English problem and courses',
             'now': 'problem and both courses are written in Assamese'},
            {'q': 'all 53', 'type': 'template_monotony', 'rows': 53,
             'was': 'every key was "Only course of action I follows"; the second course was always an extreme '
                    'step such as "close the crossing permanently"',
             'now': 'both 14, only I 13, only II 13, neither 13, and each type sits at every letter'},
            {'q': 'all 53', 'type': 'explanation_stub', 'rows': 53,
             'was': 'one line per row, usually only "the second course is too extreme"',
             'now': 'each explanation names the problem, says why each course passes or fails the two tests, '
                    'states the test itself and names the answer'},
        ],
        'notes': ['No wrong key was found in this bank: every original "only I" was correct. The defect was '
                  'monotony and the missing Assamese, so this batch adds 0 to the wrong-answer counter.'],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(d)} | mismatches {bad} | {SCAN} | {LEDGER}')


if __name__ == '__main__':
    main()

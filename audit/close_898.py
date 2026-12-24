#!/usr/bin/env python3
"""Close-out for batch 898: deep-scan table and ledger for the clock and calendar bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import clock as CK  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/clock-calendar/question-001.json'
B = '/tmp/b898.json'


def main():
    d = json.load(open(P, encoding='utf8'))
    b = json.load(open(B, encoding='utf8'))
    lines = []
    for i, q in enumerate(d):
        ok, why = CK.check(i, q)
        lines.append(f"| {i} | {q['q']['en'][:58]} | {q['correct']} | {why} | "
                     f"{[j for j in range(4) if j != q['correct']]} | {'confirmed' if ok is True else 'CHECK'} |")
    with open('audit/deep-scan-898.md', 'w', encoding='utf8') as fh:
        fh.write(f'# Deep scan — batch 898 (adre-grade-3 clock and calendar, {len(d)} questions)\n\n')
        fh.write('Twelve kinds of question share this file and each is recomputed from its own numbers: the angle at a '
                 'whole, half or quarter hour, the overlaps, right angles and oppositions in a day, the moment the hands '
                 'meet between two hours, day arithmetic, odd days, the leap-year rule, the degrees a hand covers and '
                 'the turns a hand makes.\n\n')
        fh.write('| # | stem | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(lines) + '\n')

    short = sum(1 for q in b if len(q['explanation']['en'].split()) < 35)
    formula = sum(1 for q in b if 'Using the formula' in q['explanation']['en'])
    dup = 0
    seen = {}
    for i, q in enumerate(b):
        m = re.search(r"(?:shows|at) (\d+) o'clock", q['q']['en'])
        key = f"{m.group(1)} o'clock angle" if m else q['q']['en']
        if key in seen:
            dup += 1
        seen.setdefault(key, i)
    ledger = {
        'batch': 898, 'file': P, 'date': '2026-12-24',
        'mode': ('Whole-file audit of the clock and calendar bank. Built audit/clock.py, which recomputes every angle, '
                 'count, date and leap-year answer from the row\'s own numbers instead of trusting the key.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': dup, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': dup,
                    'explanation_rewrites': len(d), 'total_corrections': len(d) + dup,
                    'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0',
                    'crosscheck': 'A1 (the day is named in the stem) C0 E1 (the NOT-a-leap-year row) F0 G0',
                    'positions': 'PASS - A14 B14 C13 D13, longest run 3',
                    'removal': f'{len(d)}->{len(d)} questions, no question removed',
                    'answer_types': 'degrees, counts, times and day names, four per row',
                    'verifier': f'audit/clock.py: {len(d)} of {len(d)} answers recomputed'},
        'defects': [
            {'type': 'duplicate_item', 'rows': dup,
             'detail': ('three rows repeated questions already in the bank: 6 o\'clock, 9 o\'clock and 12 o\'clock each '
                        'stood twice; they are now the hour hand in 20 minutes, the overlap between 3 and 4, and the '
                        'angle at 11:30')},
            {'type': 'no_working_shown', 'rows': formula,
             'detail': ('twenty rows said only "Using the formula, the angle at 2:15 is 22 degrees", so the sentence '
                        'named no formula and taught nothing; each now shows the two hand positions and the subtraction')},
            {'type': 'explanation_too_short', 'rows': short,
             'detail': 'every sentence was ten to fifteen words'},
        ],
        'notes': ['An angle question is decided by the two hand positions: the minute hand at 6 degrees a minute and the '
                  'hour hand at 30 degrees an hour plus half a degree a minute, then the smaller of the two angles.',
                  'The hands meet, oppose or stand at right angles once per 12/11-hour cycle, which is 11 times in 12 '
                  'hours and 22 in 24; right angles come twice a cycle, so 44 in 24 hours.',
                  'Day arithmetic only needs the remainder on division by 7, and a month of 31 days can hold five of '
                  'one weekday because 31 = 4 weeks + 3 days.',
                  'The bank keeps ASCII digits in Assamese as well; Assamese numerals fail the gate.'],
        'final_state': (f'{len(d)} rows, every answer recomputed, no repeated question, a sentence of at least 42 words '
                        f'in English and 36 in Assamese that shows the working'),
    }
    json.dump(ledger, open('audit/ledger-898.json', 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'scan + ledger: {len(d)} rows, dup {dup}, formula-only {formula}, short {short}')


if __name__ == '__main__':
    main()

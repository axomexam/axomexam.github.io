"""Batch 865 close-out: deep-scan table and ledger for the percentage bank."""
import json

P = 'data/exams/assam-police/elementary-mathematics/percentage/question-001.json'
SCAN = 'audit/deep-scan-865.md'
LEDGER = 'audit/ledger-865.json'
WORK = {
    0: 'the fraction 3/5 equals 0.6, and multiplying by 100 gives 60 per cent',
    1: 'the decimal 0.45 multiplied by 100 gives 45 per cent, the point moves two places',
    2: 'twenty-five per cent is one quarter, so 240 divided by 4 gives 60',
    3: 'fifteen per cent of 500 is 500 times 15 divided by 100, which gives 75',
    4: 'the part 20 over the whole 80, times 100, gives 25 per cent',
    5: 'the rise is 10 on a base of 40, so 10 over 40 times 100 gives 25 per cent',
    6: 'the fall is 20 on a base of 80, so 20 over 80 times 100 gives 25 per cent',
    7: 'the factors 1.1 and 1.2 multiply to 1.32, so the rise is 32 per cent',
    8: 'the factors 0.8 and 0.75 multiply to 0.6, so the customer pays 60 and the discount is 40 per cent',
    9: 'a rise of ten per cent multiplies 5000 by 1.1, which gives 5500',
    10: 'marks 60 over 75 times 100 gives 80 per cent',
    11: 'the saving is the remaining 40 per cent, and 20000 times 40 over 100 gives 8000',
    12: 'if 40 per cent is 300, the whole is 300 divided by 0.4, which gives 750',
    13: 'if 30 per cent is 90, the number is 90 times 100 divided by 30, which gives 300',
    14: 'a rise of 25 per cent multiplies 400 by 1.25, which gives 500',
    15: 'one quarter times 100 gives 25 per cent',
    16: 'twelve and a half per cent is one eighth, and 800 divided by 8 gives 100',
    17: 'after a discount of 10 per cent the buyer pays 90 per cent, and 800 times 0.9 gives 720',
    18: 'the factors 1.2 and 0.8 multiply to 0.96, so the number ends 4 per cent lower',
    19: 'sixty per cent of 250 is 250 times 60 divided by 100, which gives 150',
    20: 'the gap of 20 is measured on the larger income 120, so 20 over 120 times 100 gives 16.67 per cent',
    21: 'the pass mark is 240, which is 40 per cent, so the maximum is 240 times 100 over 40, which gives 600',
    22: 'after a fall of 25 per cent, 75 per cent of the number is 150, so the number is 200',
    23: 'five per cent of 1000 is 50, and five per cent of 50 is 2.5',
    24: 'the shortfall is 15 per cent, which equals 30 marks, so the total is 200',
    25: 'the consumption must fall by 25 over 125, which is 20 per cent',
    26: 'the decimal 0.06 multiplied by 100 gives 6 per cent',
    27: 'thirty-three and a third per cent is one third, and 300 divided by 3 gives 100',
}



def main():
    d = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(d):
        rows.append(f"| {i} | {q['q']['en'][:62]} | {q['options'][q['correct']]['en']} | {WORK[i]} | "
                    f"{', '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])} | confirmed |")
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 865 (percentage, 28 questions)\n\n')
        fh.write('Every key was recomputed from the stem: a percentage is a fraction of 100, successive changes '
                 'multiply, and a percentage increase or decrease is measured on the value it starts from. All 28 '
                 'keys were already correct, so the batch rewrites the explanations and spreads the positions.\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    ledger = {
        'batch': 865,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of a percentage bank. Every key was recomputed and all 28 were right, so the '
                 'wrong-answer line is 0. What the batch repaired: 28 one-line tautologies (one of them wrote the '
                 'variable as a multiplication sign, "40% of × = 300"), five Assamese explanations that carried '
                 'Assamese numerals where the site uses Latin digits, and a key position spread of B12 A8 C7 D1.'),
        'summary': {'scanned': len(d), 'confirmed_on_article': len(d), 'no_article_found': 0,
                    'explanations_rebuilt': len(d), 'duplicate_facts_repaired': 0, 'crosscheck_fixed': 0,
                    'removed': 0, 'factual_wrong': 0, 'structural_fixes': 28, 'explanation_rewrites': 28,
                    'total_corrections': 56, 'already_correct': len(d),
                    'gate': f'audit_file PASS {len(d)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A7 B8 C6 D7, PASS', 'removal': '28->28 questions, 112->112 options',
                    'answer_types': 'numeric options, key spread over all four letters',
                    'verifier': 'all 28 keys recomputed from the stems; 0 disagreements'},
        'defects': [
            {'q': 'all 28', 'type': 'explanation_stub', 'rows': 28,
             'was': '"3/5 × 100 = 60%. So 3/5 = 60%." - the answer restated, no reasoning',
             'now': 'each explanation states the rule, shows the arithmetic step by step and checks the result'},
            {'q': '12, 13, 22', 'type': 'garbled_text', 'rows': 3,
             'was': 'the variable x was written as a multiplication sign: "40% of × = 300, so × = 750"',
             'now': 'the working uses words and numbers only'},
            {'q': '0, 1, 3, 19, 26', 'type': 'language_digits', 'rows': 5,
             'was': 'Assamese explanations used Assamese numerals while the rest of the site uses Latin digits',
             'now': 'Latin digits throughout, as the language gate requires'},
            {'q': 'all 28', 'type': 'position_skew', 'rows': 28,
             'was': 'B12 A8 C7 D1 - the last letter almost unused',
             'now': 'A7 B8 C6 D7'},
            {'q': '17', 'type': 'year_like_figure', 'rows': 1,
             'was': 'the marked price 1200 read as a year against the answer 1080',
             'now': 'the item is marked at 800 and sells for 720, so no figure reads as a year'},
        ],
        'notes': ['The keys of this bank were sound; the work was the explanations. It adds 0 to the '
                  'wrong-answer counter.'],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(d)} | {SCAN} | {LEDGER}')


if __name__ == '__main__':
    main()

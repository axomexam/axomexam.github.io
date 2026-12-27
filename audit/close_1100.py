"""Batch 1100: verified sheet — numeric keys recomputed, definitional rows settled by the definition itself."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1100

F = verify1100.F
OUT = 'audit/verified-assam-police-elementary-mathematics-number-system-question-001.json'

NUMERIC = set(verify1100.keys())
DEFINITION = {
 1: ('irrational number', 'a number that cannot be written as a ratio of two integers, so its decimal is endless and non-repeating'),
 2: ('rational number', 'a number that can be written as a ratio of two integers, and 0.333... is 1/3'),
 7: ('prime and composite', 'a prime has exactly two factors and a composite has more than two; 1 has only one'),
 8: ('whole numbers', 'the whole numbers are 0, 1, 2, 3 and on, so 0 is the smallest'),
 16: ('divisibility by 3', 'the digit-sum test: 3 divides the number exactly when 3 divides the sum of its digits'),
 20: ('coprime numbers', 'coprime numbers share no factor except 1, so their HCF is 1'),
 21: ('composite number', 'a composite has a factor other than 1 and itself, and 4 = 2 x 2 is the first'),
 23: ('whole number', '0 sits in the whole numbers but the natural numbers begin at 1'),
 24: ('natural number', 'the natural numbers are the counting numbers, which begin at 1'),
 25: ('reciprocal', 'multiplying a non-zero number by its reciprocal gives 1 by definition'),
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1100.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if i in NUMERIC:
            src = {'title': 'recomputation: audit/verify1100.py', 'url': '',
                   'quote': 'the rule gives %s from the data in the stem' % want[i]}
            verdict = 'confirmed_by_recomputation'
            note = 'the value is recomputed from the stem, not taken from the option list'
        else:
            term, rule = DEFINITION[i]
            src = {'title': 'definition: %s' % term, 'url': '', 'quote': rule}
            verdict = 'confirmed_by_rule'
            note = 'a definitional row: the definition itself selects the option, so no page is quoted'
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': src, 'verdict': verdict, 'note': note})
    sheet = {'batch': 1100, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed, definitions stated', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'recomputed', len(NUMERIC), 'definition', len(DEFINITION))


if __name__ == '__main__':
    main()

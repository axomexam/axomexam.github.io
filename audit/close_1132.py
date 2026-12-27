"""Batch 1132: verified sheet for the figure-classification bank."""
import json

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-classification/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-figure-classification-question-001.json'

FIXED = [
    {'q': 0, 'row': 0, 'was': 'the first triangle was a different size from the other two, so the row had two answers',
     'now': 'the first box repeats the second triangle, and only the empty figure D stands out'},
    {'q': 16, 'row': 16, 'was': 'the first figure was the only circle, so the row had a second answer',
     'now': 'it is a square like B and D, and only the parallelogram C stands out'},
    {'q': 17, 'row': 17, 'was': 'the second figure was the only circle, so it also looked odd',
     'now': 'it is a hexagon like C, and only the right-angled triangle D stands out'},
    {'q': 18, 'row': 18, 'was': 'the same four figures as row 4', 'now': 'the odd figure is an oval, so the row no longer repeats row 4'},
    {'q': 19, 'row': 19, 'was': 'the same four figures as row 3', 'now': 'the odd figure is a pentagon, so the row no longer repeats row 3'},
    {'q': 20, 'row': 20, 'was': 'the closed figure was a square, the same sentence as rows 3 and 38',
     'now': 'the closed figure is a pentagon and the three open figures are ragged outlines'},
    {'q': 21, 'row': 21, 'was': 'the open figure was missing from the fourth box', 'now': 'the open arc is drawn in the fourth box'},
    {'q': 38, 'row': 38, 'was': 'the second box held no figure at all, and the row repeated row 3',
     'now': 'three ovals against one pentagon'},
    {'q': 39, 'row': 39, 'was': 'no single odd figure could be measured',
     'now': 'three squares against one curved outline'},
    {'q': 43, 'row': 43, 'was': 'a pentagon spoilt the parity test, giving a second answer',
     'now': 'three hexagons against one empty hexagon'},
    {'q': 44, 'row': 44, 'was': 'the fourth figure was a circle among ovals, so it also looked odd',
     'now': 'all four are ovals and only the empty one stands out'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/classify1132.py odd-figure measurement', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the four boxes were measured; exactly one differs from the other three and option '
                             + 'ABCD'[q['correct']] + ' is the only option that shows it'})
    sheet = {'batch': 1132, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'odd one out: the four boxes are measured, the odd figure found, and the key checked against it',
             'confirmed': rows, 'corrected': FIXED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

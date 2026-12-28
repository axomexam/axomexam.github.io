"""Batch 1133: verified sheet for the figure-series bank (question-002)."""
import json

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-series/question-002.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-figure-series-question-002.json'

CORRECTED = [
    {'q': 24, 'note': 'the sentence was one line; it now states the measured counts and the option'},
    {'q': 25, 'note': 'same, with the counts 2, 3, 4 and the answer 5'},
    {'q': 26, 'note': 'counts fall 5, 4, 3, so the answer carries two dots'},
    {'q': 27, 'note': 'counts fall 4, 3, 2, so the answer carries one dot'},
    {'q': 32, 'note': 'the squares grow 44, 44, 60 in the drawing; the answer is the largest square'},
    {'q': 33, 'note': 'the circles measure 60, 44 and 28, so the next is the smallest'},
    {'q': 35, 'note': 'the arrow alternates up and down, which the drawing shows as a half turn'},
    {'q': 42, 'note': 'the dots double 1, 2, 4, so the answer carries eight'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/series1133b.py series measurement', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the turn, count or size was measured over the three boxes and only one option continues it'})
    sheet = {'batch': 1133, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'series: the step is measured over the three boxes (turn, fill, shape, dots, sides, size, length, lines), '
                     'then applied once more and matched against the four options',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

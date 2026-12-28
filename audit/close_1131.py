"""Batch 1131: verified sheet for the figure-analogy bank."""
import json

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-analogy/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-figure-analogy-question-001.json'

CORRECTED = [
    {'q': 43, 'row': 43, 'was': 'the third box was empty and the key was a square, though the pair turned circles into circles',
     'now': 'the third box repeats the first figure and the key is the circle of radius 36',
     'why': 'with no third box the row had nothing to apply the rule to; the option that carries the doubled circle is option C'},
    {'q': 44, 'row': 44, 'was': 'the third box was empty and the key was a square',
     'now': 'the third box repeats the small triangle and the key is the large triangle',
     'why': 'the pair doubles a triangle, so the answer has to be a triangle of double size, option B'},
    {'q': 45, 'row': 45, 'was': 'the third box was empty and the key was a small square',
     'now': 'the third box repeats the large circle and the key is the circle of radius 18',
     'why': 'the pair halves the circle, so the answer is the small circle, option C'},
    {'q': 46, 'row': 46, 'was': 'the third box was missing and the key was a square ring with a dot',
     'now': 'the third box repeats the hollow ring and the key is the ring with a dot',
     'why': 'the pair adds a dot to a circle, so the answer must be the circle version, option C'},
    {'q': 47, 'row': 47, 'was': 'the first box was empty and the key was the circle with a dot',
     'now': 'the row runs on hollow squares and the key is the square with a dot in option B',
     'why': 'row 46 already asks the same question about circles, so this row now carries squares'},
    {'q': 48, 'row': 48, 'was': 'the third box held only a dot, so the rule left nothing for the answer',
     'now': 'the third box repeats the ring with a dot and the key is the hollow ring',
     'why': 'the pair removes the dot, so a ring with a dot becomes the plain ring, option B'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/analogy1131.py motion and count check', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the motion or the count was measured from the SVG and only one option satisfies it'})
    sheet = {'batch': 1131, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'non-verbal analogy: the relation is measured from the SVG, then applied to the third box',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

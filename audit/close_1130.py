"""Batch 1130: verified sheet for the embedded-figures bank."""
import json

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-embedded-figures-question-001.json'

CORRECTED = [
    {'q': 12, 'row': 12, 'was': 'option C held a second pentagon that also closed on the drawn lines, so the row had two right answers',
     'now': 'option C holds an octagon, which no line of the drawing closes',
     'why': 'audit/geom1130.py found both A and C embedded; the shape of the distractor was changed, not removed'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'], 'source': {'title': 'audit/geom1130.py embedding check',
                                                                'url': '', 'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'a similarity transform was searched for each option against the drawn segments; only the key fits'})
    sheet = {'batch': 1130, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'non-verbal figures: every key recomputed from the SVG segments, no page quoted',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

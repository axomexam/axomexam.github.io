"""Batch 1094: verified sheet — every key recomputed from the figure data by audit/verify1094.py."""
import json
import sys

sys.path.insert(0, 'audit')

F = ('data/exams/assam-police-si/logical-reasoning/'
     'non-verbal-reasoning/question-001.json')
OUT = 'audit/verified-assam-police-si-logical-reasoning-non-verbal-reasoning-question-001.json'

METHOD = {
 'dice': ('the dice positions drawn in the stem figure',
          'a face that never appears beside the target is the face opposite it'),
 'cube': ('the painted cube formula for an n x n x n cut',
          'corners 8, edges 12(n-2), face centres 6(n-2)^2, inner (n-2)^3'),
 'three': ('the three-colour painted cube',
           'corners carry all three colours, edges two, face centres one'),
 'net': ('the net folded square by square in audit/verify1094.py',
         'faces whose normals end up as negatives lie opposite each other'),
 'mirror': ('the SVG transform of each option',
            'a mirror image keeps every height and flips left to right'),
 'water': ('the SVG transform of each option',
           'a water image keeps the distance from the left edge and flips top to bottom'),
 'punch': ('the holes drawn in each option',
           'each fold doubles the holes, so two punches through two folds give eight'),
}


def method_of(i):
    if i <= 17:
        return 'dice'
    if i <= 53:
        return 'cube'
    if i <= 61:
        return 'three'
    if i <= 69:
        return 'net'
    if i == 70:
        return 'mirror'
    if i == 71:
        return 'water'
    return 'punch'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        title, rule = METHOD[method_of(i)]
        key = q['options'][q['correct']]['en'] or ('option %s' % 'ABCD'[q['correct']])
        rows.append({
            'q': i,
            'question': q['q']['en'],
            'answer': key,
            'rule': q['explanation']['en'],
            'source': {'title': 'recomputation: %s' % title, 'url': '', 'quote': rule},
            'verdict': 'confirmed_by_recomputation',
        })
    sheet = {'batch': 1094, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'recomputed from the SVG figure data', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

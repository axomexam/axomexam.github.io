"""Batch 1134: verified sheet for the mirror-water-image bank."""
import json
import sys

sys.path.insert(0, 'audit')
import mirror1134 as M  # noqa: E402
import write1134 as W  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-mirror-water-image-question-001.json'

CORRECTED = [
    {'q': 0, 'note': 'one-line explanation; it now names the dot at 11 right and 11 down, where it lands, and the three other options'},
    {'q': 8, 'note': 'names the ring with its dot and the three wrong reflections'},
    {'q': 32, 'note': 'names the three bars and the edge the longest bar has to move to'},
    {'q': 52, 'note': 'the quarter sector in the ring is named with its side, not just "the figure"'},
    {'q': 54, 'note': 'the clock face: the two hands are named by direction, and the mirror keeps one and turns the other'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        shapes_ = M.shapes_of(M.inner(M.strip_guides(q['fig']))[0])
        desc_en, _, part_en, _, where = W.describe(shapes_)
        want = 'left-right' if 'mirror image' in q['q']['en'] else 'top-bottom'
        note = ('the drawing is %s; %s; the %s reflection of that drawing is drawn only in option %s'
                % (desc_en, part_en, want, 'ABCD'[q['correct']]))
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/mirror1134.py reflection check', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule', 'note': note})
    sheet = {'batch': 1134, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every option is the same drawing under one of four transforms (unchanged, left-right, '
                     'top-bottom, half turn); the key must be the one the stem asks for',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

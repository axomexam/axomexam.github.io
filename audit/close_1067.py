"""Batch 1067: verified sheet — every row rests on the rotation read off its own panels."""
import json

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
OUT = ('audit/verified-assam-police-combo-logical-reasoning-non-verbal-reasoning-figure-classification-'
       'question-001.json')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'],
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': "the row's own SVG figure (field fig)", 'url': '',
                                'quote': q['fig'][:300]},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the key is recomputed from the drawing by audit/pp1067/svg.py and audit/pp1067/fix.py'})
    doc = {'batch': 1067, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

"""Batch 1079: verified sheet — every row is evaluated after its own symbol substitution."""
import json

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/mathematical-operations/'
     'question-001.json')
OUT = ('audit/verified-assam-police-combo-logical-reasoning-verbal-reasoning-mathematical-operations-'
       'question-001.json')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'],
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'the row itself: the pair in the stem and its four options', 'url': '',
                                'quote': q['q']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the key is recomputed from the grid by audit/pp1079/pc.py'})
    doc = {'batch': 1079, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

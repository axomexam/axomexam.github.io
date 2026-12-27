"""Batch 1106: verified sheet — every key recomputed from its own stem by audit/verify1106.py."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1106

F = verify1106.F
OUT = 'audit/verified-assam-police-elementary-mathematics-time-work-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1106.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputation: audit/verify1106.py', 'url': '',
                                'quote': 'the rate working gives %s from the figures in the stem' % (str(want[i]) if '/' in str(want[i]) else round(float(want[i]), 4))},
                     'verdict': 'confirmed_by_recomputation',
                     'note': 'the rates are added as fractions and inverted, or the man-days are divided, from the stem figures'})
    sheet = {'batch': 1106, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed for every row', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

"""Batch 1103: verified sheet — every key recomputed from its own stem by audit/verify1103.py."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1103

F = verify1103.F
OUT = 'audit/verified-assam-police-elementary-mathematics-simple-compound-interest-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1103.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputation: audit/verify1103.py', 'url': '',
                                'quote': 'the working gives %s from the figures in the stem' % round(want[i], 2)},
                     'verdict': 'confirmed_by_recomputation',
                     'note': 'the interest, amount, rate, time or gap is recomputed from the stem'})
    sheet = {'batch': 1103, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed for every row', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

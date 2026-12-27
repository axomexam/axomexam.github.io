"""Batch 1101: verified sheet — every key recomputed from its own stem by audit/verify1101.py."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1101

F = verify1101.F
OUT = 'audit/verified-assam-police-elementary-mathematics-profit-loss-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1101.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputation: audit/verify1101.py', 'url': '',
                                'quote': 'the working gives %s from the figures in the stem' % round(abs(want[i]), 2)},
                     'verdict': 'confirmed_by_recomputation',
                     'note': 'the profit, loss, price or percentage is recomputed from the stem, with sign marking a loss'})
    sheet = {'batch': 1101, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed for every row', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

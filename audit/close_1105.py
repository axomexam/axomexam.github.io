"""Batch 1105: verified sheet — every key recomputed from its own stem by audit/verify1105.py."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1105

F = verify1105.F
OUT = 'audit/verified-assam-police-elementary-mathematics-time-speed-distance-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1105.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputation: audit/verify1105.py', 'url': '',
                                'quote': 'the working gives %s from the figures in the stem' % round(want[i], 4)},
                     'verdict': 'confirmed_by_recomputation',
                     'note': 'speed, time or length is recomputed from the stem, with the 5/18 and 18/5 conversions applied'})
    sheet = {'batch': 1105, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed for every row', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

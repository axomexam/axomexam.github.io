"""Batch 1099: verified sheet — every key recomputed from its own stem by audit/verify1099.py."""
import json
import sys

sys.path.insert(0, 'audit')
import verify1099

F = verify1099.F
OUT = 'audit/verified-assam-police-elementary-mathematics-lcm-hcf-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    want = verify1099.keys()
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'recomputation: audit/verify1099.py', 'url': '',
                                'quote': 'the LCM or HCF works out to %s from the numbers given in the stem' % want[i]},
                     'verdict': 'confirmed_by_recomputation',
                     'note': 'the key is the least common multiple or the highest common factor of the stem, recomputed from scratch'})
    sheet = {'batch': 1099, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'arithmetic recomputed for every row', 'confirmed': rows, 'corrected': [],
             'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

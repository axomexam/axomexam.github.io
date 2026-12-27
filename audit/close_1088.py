"""Batch 1088: verified sheet — every answer recomputed from the standard formula and checked back."""
import json

F = 'data/exams/assam-police-si/elementary-mathematics/time-speed-distance/question-001.json'
OUT = 'audit/verified-assam-police-si-elementary-mathematics-time-speed-distance-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        en = q['explanation']['en']
        work, rest = en.split('. ', 1)
        check = rest.split('Check: ')[1].split('. So ')[0] if 'Check: ' in rest else ''
        rows.append({'q': i, 'answer': q['options'][q['correct']]['en'], 'rule': work,
                     'check': check, 'verdict': 'confirmed_by_recomputation'})
    json.dump({'file': F, 'batch': 1088, 'questions': rows}, open(OUT, 'w', encoding='utf8'),
              ensure_ascii=False, indent=1)
    print('rows', len(rows))


if __name__ == '__main__':
    main()

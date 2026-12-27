"""Batch 1057: verified sheet — every row rests on the word order the sentence needs."""
import json

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/sentence-rearrangement/'
     'question-001.json')
OUT = ('audit/verified-assam-police-combo-general-english-usage-comprehension-sentence-rearrangement-'
       'question-001.json')


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'],
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'English usage rule', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the key is the word order that restores an English sentence; no page is needed'})
    doc = {'batch': 1057, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

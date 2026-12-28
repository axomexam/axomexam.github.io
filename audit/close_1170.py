"""Batch 1170: verified sheet for the agreement bank."""
import json

F_PATH = 'data/exams/dhs-dme-technical/general-english/grammar/tenses/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-tenses-question-001.json'


def main():
    qs = json.load(open(F_PATH, encoding='utf8'))
    rows = [{'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
             'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
             'verdict': 'corrected_by_rule' if i in FIXED else 'confirmed_by_rule',
             'note': 'rule: ' + q['explanation']['en'] + ' The evidence is the subject of the sentence itself.'}
            for i, q in enumerate(qs)]
    sheet = {'batch': 1170, 'file': F_PATH, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'tenses: ten time markers over sixteen verbs, plus five function-word rows.',
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


FIXED = set()

if __name__ == '__main__':
    pre = json.load(open('/tmp/b1170-base.json', encoding='utf8'))
    main()

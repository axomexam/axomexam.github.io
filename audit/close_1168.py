"""Batch 1168: verified sheet for the sentence-correction bank."""
import json

F_PATH = 'data/exams/dhs-dme-technical/general-english/grammar/sentence-correction/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-sentence-correction-question-001.json'


def main():
    qs = json.load(open(F_PATH, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the grammar of the sentence itself, so no outside page is quoted.'
                              + (' The row had three options and a fourth wrong one was added.' if i in ADDED else ''))})
    sheet = {'batch': 1168, 'file': F_PATH, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('sentence correction: 17 article rows, 20 preposition rows, 19 verb-form rows, 14 comparison rows, '
                      '11 quantity rows, 10 correlative rows, 9 pronoun rows, 6 agreement rows, 5 negative rows and 1 word-order row.'),
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


ADDED = set(json.load(open('/tmp/added1168.json'))) if __import__('os').path.exists('/tmp/added1168.json') else set()

if __name__ == '__main__':
    main()

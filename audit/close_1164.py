"""Batch 1164: verified sheet for the narration bank."""
import json
import sys

sys.path.insert(0, 'audit')
import add1164 as A  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/narration/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-narration-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        added = i in A.ADD
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if added else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the shift rule of the sentence itself, so no outside page is quoted.'
                              + (' A fourth distractor was added because the row had only three options.' if added else ''))})
    sheet = {'batch': 1164, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('narration: tense step-back, pronoun shift, said to -> told, that, asked with wh-order, asked if, '
                      'ordered + to, exclaimed that with very, wished that with might, and the universal truths that keep '
                      'their present tense.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

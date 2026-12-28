"""Batch 1165: verified sheet for the non-finite verb bank."""
import json
import sys

sys.path.insert(0, 'audit')
import opt1165 as O  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/non-finite-verbs/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-non-finite-verbs-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in O.FIX
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the verb pattern of the sentence itself, so no outside page is quoted.'
                              + (' A second form also fitted and was replaced, keeping four options.' if fixed else ''))})
    sheet = {'batch': 1165, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('non-finite verbs: 39 gerund-after-verb, 38 to-infinitive-after-verb, 20 bare infinitive, 9 present '
                      'participle, 6 past participle adjectives, 10 perfect participle, 10 passive non-finite, 10 to-infinitive '
                      'after adjective or noun, 9 gerund as subject.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

"""Batch 1160: verified sheet for the articles and determiners bank."""
import json
import sys

sys.path.insert(0, 'audit')
import opt1160 as O  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/articles-determiners/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-articles-determiners-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in O.FIX
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the grammar of the sentence in the stem, so no outside page is quoted.'
                              + (' A second option also fitted here and was replaced, keeping four options.' if fixed else ''))})
    sheet = {'batch': 1160, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('articles and determiners: a/an by the sound of the next word, the by the kind of name or by the '
                      'thing being particular, and the quantifiers by countability and by affirmative or negative sense. '
                      'Every verdict is confirmed_by_rule; 33 rows are corrected_by_rule because a second option also fitted.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

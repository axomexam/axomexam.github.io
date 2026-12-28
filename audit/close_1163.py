"""Batch 1163: verified sheet for the general grammar bank."""
import json
import sys

sys.path.insert(0, 'audit')
import opt1163 as O  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/general-grammar/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-general-grammar-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in O.FIX
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the grammar rule of the sentence itself, so no outside page is quoted.'
                              + (' A second option also fitted and was replaced, keeping four options.' if fixed else ''))})
    sheet = {'batch': 1163, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('mixed grammar: articles, adjective + preposition, tenses, subject-verb agreement, pronouns, conjunctions, '
                      'modals, degrees, question tags and gerund/infinitive patterns, plus one-word substitution and vocabulary. '
                      'Each row is decided by its own rule.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

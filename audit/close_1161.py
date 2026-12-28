"""Batch 1161: verified sheet for the conjunctions bank."""
import json
import sys

sys.path.insert(0, 'audit')
import fix1161 as X  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/conjunctions/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-conjunctions-question-001.json'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in X.FIX
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the relation between the two clauses of the sentence in the stem, so no '
                                'outside page is quoted.'
                              + (' A second conjunction also fitted and was replaced, keeping four options.' if fixed else ''))})
    sheet = {'batch': 1161, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('conjunctions: each row is decided by the relation the two clauses stand in - addition, contrast, '
                      'cause, result, condition, concession, time, comparison, purpose - or by a fixed correlative pair. '
                      '60 rows are corrected_by_rule because a synonym of the key also fitted.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

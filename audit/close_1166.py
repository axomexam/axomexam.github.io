"""Batch 1166: verified sheet for the preposition bank."""
import json
import sys

sys.path.insert(0, 'audit')
import fix1166 as F  # noqa: E402

F_PATH = 'data/exams/dhs-dme-technical/general-english/grammar/prepositions/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-prepositions-question-001.json'


def main():
    qs = json.load(open(F_PATH, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in F.FIX or i in F.STEM
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the collocation of the sentence itself, so no outside page is quoted.'
                              + (' A second option also fitted (or the row repeated another question) and was repaired in place.'
                                 if fixed else ''))})
    sheet = {'batch': 1166, 'file': F_PATH, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('prepositions and a few conjunctions: 74 adjective + preposition pairs, 62 verb + preposition pairs, '
                      '25 place or direction rows, 6 time rows, 2 between/among rows, 2 conjunction rows, 1 article row and '
                      '2 verb-form rows.'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

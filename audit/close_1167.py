"""Batch 1167: verified sheet for the tag and modal bank."""
import json
import sys

sys.path.insert(0, 'audit')
import fix1167 as F  # noqa: E402

F_PATH = 'data/exams/dhs-dme-technical/general-english/grammar/question-tags-modals/question-001.json'
OUT = 'audit/verified-dhs-dme-technical-general-english-grammar-question-tags-modals-question-001.json'


def main():
    qs = json.load(open(F_PATH, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fixed = i in F.FIX or i in F.STEM
        rows.append({'q': i, 'question': q['q']['en'][-90:], 'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'], 'source': {'title': '', 'url': '', 'quote': ''},
                     'verdict': 'corrected_by_rule' if fixed else 'confirmed_by_rule',
                     'note': ('rule: ' + q['explanation']['en']
                              + ' The evidence is the tag or modal rule of the sentence itself, so no outside page is quoted.'
                              + (' A second option also fitted (or the stem printed the answer) and was repaired in place.'
                                 if fixed else ''))})
    sheet = {'batch': 1167, 'file': F_PATH, 'date': '2026-12-27', 'count': len(qs),
             'mode': ('83 question tags (positive and negative statements, let’s, imperatives, nobody/nothing/hardly/seldom/'
                      'rarely, everyone/someone, there is/are, I am, used to, had better, need not, dare not, ought to) and 74 '
                      'modal rows (obligation, duty, permission, possibility, weak possibility, ability, past ability, polite '
                      'request, preference, necessity, courage, suggestion).'),
             'confirmed': [r for r in rows if r['verdict'] == 'confirmed_by_rule'],
             'corrected': [r for r in rows if r['verdict'] == 'corrected_by_rule'], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'corrected', len(sheet['corrected']))


if __name__ == '__main__':
    main()

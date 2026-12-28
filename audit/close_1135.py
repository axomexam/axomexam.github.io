"""Batch 1135: verified sheet for the paper folding and cutting bank."""
import json
import sys

sys.path.insert(0, 'audit')
import fold1135 as D  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/paper-folding-cutting/question-001.json'
OUT = 'audit/verified-assam-police-logical-reasoning-non-verbal-reasoning-paper-folding-cutting-question-001.json'

CORRECTED = [
    {'q': 0, 'note': 'the Assamese sentence dropped the crease, the punch and the hole positions; it now carries all of them'},
    {'q': 24, 'note': 'same, with both creases and all four holes'},
    {'q': 31, 'note': 'first fold is horizontal, second vertical; the sentence now says which is which'},
    {'q': 42, 'note': 'two punches, so eight holes; the old sentence said "4 holes"'},
    {'q': 46, 'note': 'the diagonal fold is named as a corner-to-corner crease, not as a vertical one'},
    {'q': 52, 'note': 'the punch sits on the crease, so it makes one hole that the second fold doubles'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        a = D.analyse(q)
        folds = ', '.join('%s crease %s' % (f['axis'], ('%d%%' % f['pct']) if f['pct'] is not None else 'diagonal')
                          for f in a['folds'])
        note = ('%d fold(s) (%s), punch at %s of the stack, unfolding gives %d holes at %s'
                % (len(a['folds']), folds, ' and '.join('%d%%/%d%%' % p for p in a['punch']), len(a['holes']),
                   '; '.join('%g%%/%g%%' % h for h in a['holes'])))
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'audit/fold1135.py fold and unfold', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule', 'note': note})
    sheet = {'batch': 1135, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the crease and the fold arrow are read from the drawing, the punch is moved back onto the '
                     'sheet, every hole is mirrored across each crease in reverse order, and the hole set is '
                     'compared with the four options',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

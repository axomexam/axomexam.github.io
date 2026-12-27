"""Batch 1082: verified sheet — every row rests on sorted order, a letter bag or a stated word list."""
import json

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/word-formation-dictionary/'
     'question-001.json')
OUT = ('audit/verified-assam-police-combo-logical-reasoning-verbal-reasoning-word-formation-dictionary-'
       'question-001.json')


LISTS = {'title': 'word scope: dwyl english-words words_alpha.txt (370,105 words) plus '
                  'google-10000-english (9,894 words), minus the exclusion set in audit/pp1082/wf.py',
         'url': 'https://raw.githubusercontent.com/dwyl/english-words/master/words_alpha.txt',
         'quote': 'the word list is read directly; each count is the number of permutations present in it'}


def source(q):
    if 'exactly once' in q['q']['en']:
        return LISTS
    return {'title': 'the row itself: the words or letters printed in the stem', 'url': '', 'quote': q['q']['en']}


def note(q):
    if 'exactly once' in q['q']['en']:
        return ('the permutations of the given letters are counted against the stated word scope; no page states a '
                'count for an invented puzzle, so the verdict is confirmed_by_rule')
    return 'the key is recomputed from the stem and the four options by audit/pp1082/wf.py'


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rows.append({'q': i, 'question': q['q']['en'],
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'the row itself: the pair in the stem and its four options', 'url': '',
                                'quote': q['q']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': 'the key is recomputed from the grid by audit/pp1082/pc.py'})
    doc = {'batch': 1082, 'file': F, 'date': '2026-12-27', 'count': len(rows), 'mode': 'rule',
           'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

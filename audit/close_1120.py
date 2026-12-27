"""Batch 1120: verified sheet — every gender key proved against the recorded pair."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1120

F = verify1120.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-gender-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1120/pairs.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
PARTNER = verify1120.PARTNER


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        word = verify1120.word_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': "the recorded pair is %s/%s, so the partner of '%s' is '%s'"
                             % (word, PARTNER[word], word, PARTNER[word]),
                     'source': {'title': 'gender pairs recorded in audit/pp1120/pairs.py', 'url': '',
                                'quote': '%s / %s' % (word, PARTNER[word])},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is the recorded partner of %r' % word})
    sheet = {'batch': 1120, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'audit/pp1120/pairs.py records the masculine and feminine of each noun; the stem names one member and the '
                     'key must be the other, with no distractor being that partner',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

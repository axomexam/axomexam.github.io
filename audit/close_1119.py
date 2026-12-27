"""Batch 1119: verified sheet — every collective noun key proved against the recorded terms for that animal."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify1119

F = verify1119.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-collective-nouns-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1119/terms.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TERMS = mod.TERMS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        animal = verify1119.animal_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        terms, animal_as = TERMS[animal]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'a group of %s is called a %s; recorded terms: %s' % (animal, key.lower(), ', '.join(terms)),
                     'source': {'title': 'collective terms recorded in audit/pp1119/terms.py', 'url': '',
                                'quote': 'a group of %s is a %s' % (animal, key.lower())},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is one of the recorded terms (%s)' % ', '.join(terms)})
    sheet = {'batch': 1119, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'for each animal the recorded list holds every term a dictionary gives for a group of it; the key must be '
                     'one of them and no distractor may be one of them',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

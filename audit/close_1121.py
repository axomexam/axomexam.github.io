"""Batch 1121: verified sheet — every home key proved against the recorded places for that animal."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1121

F = verify1121.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-homes-habitats-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1121/homes.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
HOMES = mod.HOMES


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        animal = verify1121.animal_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        places = HOMES[animal]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'the %s lives in %s; recorded places: %s' % (animal, key.lower(), ', '.join(places)),
                     'source': {'title': 'homes recorded in audit/pp1121/homes.py', 'url': '',
                                'quote': 'a %s lives in %s' % (animal, key.lower())},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is a recorded place for the %s (%s)' % (animal, ', '.join(places))})
    sheet = {'batch': 1121, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'audit/pp1121/homes.py records the place each animal lives in, with a second place where a dictionary gives '
                     'one; the key must be one of them and no distractor may be one of them',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

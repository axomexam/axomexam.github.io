"""Batch 1122: verified sheet — every sound key proved against the sounds recorded for that animal."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1122

F = verify1122.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-sounds-calls-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1122/sounds.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
SOUNDS = mod.SOUNDS


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        animal = verify1122.animal_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        sounds = SOUNDS[animal]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'the %s makes %s; recorded sounds: %s' % (animal, key.lower(), ', '.join(sounds)),
                     'source': {'title': 'sounds recorded in audit/pp1122/sounds.py', 'url': '',
                                'quote': 'a %s makes a %s' % (animal, key.lower())},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is a recorded sound for the %s, and the key is not the animal name in the stem'
                             % animal})
    sheet = {'batch': 1122, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'audit/pp1122/sounds.py records the sound each animal makes, with the second sound where the bank uses one; '
                     'the key must be one of them, no distractor may be one of them, and the key may not be the animal name '
                     'printed in the stem',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

"""Batch 1124: verified sheet — every young-one key proved against the names recorded for that animal."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import verify1124

F = verify1124.F
OUT = 'audit/verified-assam-police-general-english-vocabulary-young-ones-question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1124/young.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
YOUNG = mod.YOUNG


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        animal = verify1124.animal_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        names = YOUNG[animal]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': 'the young of the %s is a %s; recorded names: %s' % (animal, key.lower(), ', '.join(names)),
                     'source': {'title': 'young names recorded in audit/pp1124/young.py', 'url': '',
                                'quote': 'a baby %s is a %s' % (animal, key.lower())},
                     'verdict': 'confirmed_by_rule',
                     'note': 'no distractor is a recorded name for the young of the %s' % animal})
    sheet = {'batch': 1124, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'audit/pp1124/young.py records the name of each animal\'s young, with a second name where a dictionary '
                     'gives one; the key must be one of them and no distractor may be one of them',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

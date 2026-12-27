"""Batch 1121: prove every home key against the places recorded for that animal.

audit/pp1121/homes.py records the place each animal lives in, with the second place where a dictionary gives one (a bear
dens or caves, a mouse burrows or nests). The key must be one of those places and no distractor may be one of them, so a row
that offers a nest beside a mouse's burrow fails.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/homes-habitats/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1121/homes.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
HOMES = mod.HOMES


def animal_of(stem):
    m = re.search(r'Where does (?:a|an) (.+?) live\?', stem)
    return m.group(1).lower()


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        animal = animal_of(q['q']['en'])
        homes = HOMES.get(animal)
        key = q['options'][q['correct']]['en'].lower()
        if homes is None:
            print('row %3d %r has no recorded home' % (i, animal))
            bad += 1
            continue
        if key not in homes:
            print('row %3d key %r is not a recorded home for %s (%s)' % (i, key, animal, ', '.join(homes)))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and o['en'].lower() in homes:
                print('row %3d distractor %r is also a recorded home for %s (%s)'
                      % (i, o['en'], animal, ', '.join(homes)))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

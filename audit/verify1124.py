"""Batch 1124: prove every young-one key against the names recorded for that animal.

audit/pp1124/young.py records what each animal's young is called, with the second name where a dictionary gives one (a fox has
kits or cubs, a rat has pups or kittens). The key must be one of those names and no distractor may be one of them, so a row that
offers "cub" beside a fox's kit fails.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/young-ones/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1124/young.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
YOUNG = mod.YOUNG


def animal_of(stem):
    m = re.search(r'baby (.+?) called\?', stem)
    return m.group(1).lower()


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        animal = animal_of(q['q']['en'])
        names = YOUNG.get(animal)
        key = q['options'][q['correct']]['en'].lower()
        if names is None:
            print('row %3d %r has no recorded name' % (i, animal))
            bad += 1
            continue
        if key not in names:
            print('row %3d key %r is not a recorded name for the young of %s (%s)' % (i, key, animal, ', '.join(names)))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and o['en'].lower() in names:
                print('row %3d distractor %r is also a recorded name for the young of %s (%s)'
                      % (i, o['en'], animal, ', '.join(names)))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

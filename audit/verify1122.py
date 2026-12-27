"""Batch 1122: prove every sound key against the sounds recorded for that animal.

audit/pp1122/sounds.py records the sound each animal makes, with the second sound where the bank itself uses one (a dog barks,
growls and whines; a cat mews and purrs). The key must be one of those sounds and no distractor may be one of them, and the
answer must not be the animal's own name printed in the stem.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/sounds-calls/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1122/sounds.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
SOUNDS = mod.SOUNDS


def animal_of(stem):
    m = re.search(r'(?:made by|by) (?:a|an) (.+?) called\?', stem)
    if m:
        return m.group(1).lower()
    m = re.search(r'sound made by (?:a|an) (.+?) called\?', stem)
    return m.group(1).lower() if m else None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        animal = animal_of(q['q']['en'])
        sounds = SOUNDS.get(animal)
        key = q['options'][q['correct']]['en'].lower()
        if sounds is None:
            print('row %3d %r has no recorded sound' % (i, animal))
            bad += 1
            continue
        if key in animal.split():
            print('row %3d key %r is the animal name itself, printed in the stem' % (i, key))
            bad += 1
            continue
        if key not in sounds:
            print('row %3d key %r is not a recorded sound for %s (%s)' % (i, key, animal, ', '.join(sounds)))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and o['en'].lower() in sounds:
                print('row %3d distractor %r is also a recorded sound for %s (%s)'
                      % (i, o['en'], animal, ', '.join(sounds)))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

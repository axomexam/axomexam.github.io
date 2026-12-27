"""Batch 1119: prove every collective noun key against the terms recorded for that animal.

audit/pp1119/terms.py records, for each of the 122 animals, every term a dictionary gives for a group of it (usually one,
sometimes two or three). A row passes only when the key is one of those terms and no distractor is one of them either: a
distractor that is also a recorded term would give the question two right answers.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/collective-nouns/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1119/terms.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TERMS = mod.TERMS


def animal_of(stem):
    m = re.search(r'group of (\w+)', stem) or re.search(r'set of (\w+)', stem)
    return m.group(1).lower()


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        animal = animal_of(q['q']['en'])
        terms, _ = TERMS[animal]
        key = q['options'][q['correct']]['en'].lower()
        if key not in terms:
            print('row %3d key %r is not a recorded term for %s (%s)' % (i, key, animal, ', '.join(terms)))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            if o['en'].lower() in terms:
                print('row %3d distractor %r is also a recorded term for %s (%s)'
                      % (i, o['en'], animal, ', '.join(terms)))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

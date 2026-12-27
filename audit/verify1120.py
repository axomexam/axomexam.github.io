"""Batch 1120: prove every gender key against the pair recorded for that noun.

audit/pp1120/pairs.py records the masculine and feminine of each noun from the standard lists. The stem names one member
and asks for the other, so the answer must be the partner recorded for that member, and no distractor may be that partner.
A wrong key (row 78 offered "roe" for "hart") fails the first test, and a distractor that is the partner of the stem fails
the second.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/gender/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1120/pairs.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
PAIRS = mod.PAIRS

PARTNER = {}
for m, f in PAIRS:
    PARTNER.setdefault(m.lower(), f.lower())
    PARTNER.setdefault(f.lower(), m.lower())


def word_of(stem):
    m = re.search(r"'([^']+)'", stem)
    return m.group(1).lower()


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        word = word_of(q['q']['en'])
        want = PARTNER.get(word)
        key = q['options'][q['correct']]['en'].lower()
        if want is None:
            print('row %3d %r has no recorded pair' % (i, word))
            bad += 1
            continue
        if key != want:
            print('row %3d key %r is not the partner of %r (recorded partner: %r)' % (i, key, word, want))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            if o['en'].lower() == want:
                print('row %3d distractor %r is also the partner of %r' % (i, o['en'], word))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

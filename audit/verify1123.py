"""Batch 1123: prove every synonym and antonym key against the relations recorded for the head word.

audit/pp1123/rel.py records, for each of the 180 head words, its synonyms and its antonyms. A synonym row asks for a word on
the synonym side and an antonym row for one on the antonym side, so the key must be on the side the stem asks for, and no
distractor may be on that side either. A key that belongs to the other side fails, and a distractor that is also on the
asked side gives the row two right answers and fails too.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/vocabulary/synonyms-antonyms/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1123/rel.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
REL = mod.REL


def head_and_kind(stem):
    m = re.search(r"the correct (synonym|antonym) of '([^']+)'", stem)
    return m.group(2), m.group(1)


def side(head, kind):
    syn, ant = REL[head]
    return [w.lower() for w in (syn if kind == 'synonym' else ant)]


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        head, kind = head_and_kind(q['q']['en'])
        want = side(head, kind)
        key = q['options'][q['correct']]['en'].lower()
        if key not in want:
            print('row %3d key %r is not a recorded %s of %r (%s)' % (i, key, kind, head, ', '.join(want)))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and o['en'].lower() in want:
                print('row %3d distractor %r is also a recorded %s of %r (%s)'
                      % (i, o['en'], kind, head, ', '.join(want)))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

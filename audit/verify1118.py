"""Batch 1118: rebuild the sentence from each option's order and require the key to be the recorded sentence.

The stem numbers its words. An option is a sequence of those numbers, so each option can be turned back into a sentence.
The recorded sentence is the one the words make under the rule noted for that row (subject first, then the verb, then the
object; a question word first; please first; the negative imperative after do). The key must rebuild exactly that sentence,
and no other option may rebuild it.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/sentence-rearrangement/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1118/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def words_of(stem):
    return dict((int(n), w.strip(' .,?!')) for n, w in re.findall(r'\((\d+)\)\s*([^\s()]+)', stem))


def build(stem, order):
    w = words_of(stem)
    parts = [w[int(x)] for x in order.split('-')]
    return ' '.join(parts)


def norm(text):
    return re.sub(r'\s+', ' ', text.strip().rstrip('.').lower())


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = q['q']['en']
        target = FACTS[i][0]
        key = q['options'][q['correct']]['en']
        got = build(stem, key)
        if norm(got) != norm(target):
            print('row %2d key order %r builds %r but the recorded sentence is %r' % (i, key, got, target))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            other = build(stem, o['en'])
            if norm(other) == norm(target):
                print('row %2d option %r also builds the recorded sentence %r' % (i, o['en'], target))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

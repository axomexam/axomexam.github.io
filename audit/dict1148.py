"""Batch 1148: dictionary order and anagram counting."""
import itertools
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/word-formation-dictionary/question-001.json'

# common English words that these letter sets can spell; rare, foreign and proper words are left out on purpose
WORDS = set('''
ate eat tea
now own won
ear are era
pot top opt
live evil veil vile
time mite item emit
name mane mean amen
team tame mate meat
stop spot post pots tops opts
earth heart hater
net ten
saw was
dog god
tip pit
lamp palm
'''.split())


def first_diff(a, b):
    i = 0
    while i < min(len(a), len(b)) and a[i] == b[i]:
        i += 1
    return i, (a[i] if i < len(a) else ''), (b[i] if i < len(b) else '')


def solve(i, stem, opts, key):
    if stem.startswith('Arrange'):
        words = dict((int(m.group(1)), m.group(2).strip())
                     for m in re.finditer(r'(\d)\.\s*([A-Za-z]+)', stem))
        order = sorted(words, key=lambda n: words[n].lower())
        ans = ', '.join(str(n) for n in order)
        return (ans, 'arrange', dict(words=words, order=order, seq=[words[n] for n in order]))
    if stem.startswith('Which of the following words'):
        want = 'first' if 'comes first' in stem else 'last'
        pool = [o['en'] for o in opts]
        pick = min(pool, key=str.lower) if want == 'first' else max(pool, key=str.lower)
        return (pick, 'which', dict(want=want, pool=pool, pick=pick,
                                    seq=sorted(pool, key=str.lower)))
    m = re.search(r"word '([A-Z]+)'", stem)
    if m:
        letters = m.group(1).lower()
        found = sorted({''.join(p) for p in itertools.permutations(letters)} & WORDS)
        return (str(len(found)), 'anagram', dict(letters=letters.upper(), found=found))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'][:100], key, got[0], got[1], got[2]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b[0], 'key', b[2], 'got', b[3], '|', b[1])
        print('     ', b[5])
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())

#!/usr/bin/env python3
"""Check the homonyms and confusables keys by comparing meanings.

Each row asks for the word that means a stated thing and offers four look-alike words. The checker builds
the meaning of every option from the gloss the file itself gives that word in the row where it is the key,
then requires that exactly one option carries the asked meaning and that it is the key. Two options with
the same meaning in one row would be a second right answer, and this catches it.

Usage: confusable_check.py <data file>
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from fix1244 import EN_EXTRA  # meanings for the ten words that are only ever distractors


def main():
    path = sys.argv[1]
    rows = json.load(open(path, encoding='utf8'))
    meaning = {k: v.strip().lower() for k, v in EN_EXTRA.items()}
    for q in rows:
        m = re.match(r"(?:Which|Choose the) word(?: that)? means '(.+)'\?$", q['q']['en'])
        if m:
            meaning[q['options'][q['correct']]['en'].strip().lower()] = m.group(1).strip().lower()
    good, bad, unknown = 0, [], []
    for i, q in enumerate(rows):
        m = re.match(r"(?:Which|Choose the) word(?: that)? means '(.+)'\?$", q['q']['en'])
        if not m:
            continue
        asked = m.group(1).strip().lower()
        keys = [j for j, o in enumerate(q['options'])
                if meaning.get(o['en'].strip().lower()) == asked]
        if not all(o['en'].strip().lower() in meaning for o in q['options']):
            unknown.append(i)
        if keys == [q['correct']]:
            good += 1
        else:
            bad.append((i, q['correct'], keys, asked))
    print(f'{path}\n  definition rows {good + len(bad)}  exactly one option carries the asked meaning '
          f'and it is the key: {good}')
    for i, key, keys, asked in bad:
        print(f'  row {i}: key {key}, options carrying "{asked}": {keys}')
    if unknown:
        print(f'  options without a gloss of their own: {unknown}')
    return 0 if not bad and not unknown else 1


if __name__ == '__main__':
    sys.exit(main())

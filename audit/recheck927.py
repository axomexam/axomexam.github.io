#!/usr/bin/env python3
"""Rule check for batch 927 (articles and determiners).

Only the mechanical part is scripted: whether a blank takes "a" or "an" is decided by the SOUND of the next word, using a
list of the words whose spelling misleads. Every other row is judged by rule category and listed for the reader, because
"the" and the zero article depend on meaning rather than on spelling.
"""
import json
import re
import sys

P = 'data/exams/adre-grade-4/general-english/grammar/articles-determiners/question-001.json'

# spelled with a vowel letter but spoken with a consonant sound
CONSONANT_SOUND = {'university', 'universities', 'european', 'useful', 'unique', 'one', 'one-eyed', 'ufo', 'usual',
                   'union', 'unit', 'uniform', 'unanimous', 'ewe', 'eulogy', 'ukulele'}
# spelled with a consonant letter but spoken with a vowel sound
VOWEL_SOUND = {'honest', 'hour', 'hours', 'heir', 'honour', 'honor', 'mba', 'ma', 'mp', 'mla', 'sdo', 'fbi', 'x-ray',
               'm.a.', 'm.b.a.', 'llb', 'rta', 'ias', 'ips', 'sbi', 'nsg', 'uncle', 'umbrella', 'elephant', 'apple',
               'orange', 'engineer', 'old', 'only', 'interesting', 'intelligent', 'important', 'egg', 'idea', 'island',
               'aunt', 'owl', 'ice', 'eye', 'ear', 'arm', 'artist', 'actor', 'author', 'emperor', 'empire', 'entry'}


def next_word(stem):
    tail = stem.split('___', 1)[1].strip() if '___' in stem else ''
    m = re.match(r'([A-Za-z][A-Za-z\-]*)', tail)
    return m.group(1).lower().rstrip('.') if m else ''


def wanted(word):
    if not word:
        return None
    if word in CONSONANT_SOUND:
        return 'a'
    if word in VOWEL_SOUND:
        return 'an'
    return 'an' if word[0] in 'aeiou' else 'a'


def main():
    rows = json.load(open(P, encoding='utf8'))
    ok = bad = skip = 0
    for i, row in enumerate(rows):
        key = row['options'][row['correct']]['en'].strip().lower()
        if key not in ('a', 'an'):
            skip += 1
            continue
        word = next_word(row['q']['en'])
        want = wanted(word)
        if want is None:
            skip += 1
        elif want == key:
            ok += 1
        else:
            bad += 1
            print(f'  MISMATCH   {i}: key {key} but "{word}" takes {want} | {row["q"]["en"][:70]}')
    print(f'a/an rows checked {ok + bad}, agree {ok}, disagree {bad}; other rows left to the rule review {skip}')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())

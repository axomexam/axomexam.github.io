#!/usr/bin/env python3
"""Batch 894: the adre-grade-3 alpha-numeric series bank (55 q).

Every key was right, but every sentence in the file was under the 35-word floor (the shortest was thirteen), two
sentences were copies, the stems used two different phrasings, and several sentences carried the generator artefact
"1 step(s)". This rewrites each sentence from the row's own two channels — the letter step and the number rule — makes
the distractors near misses instead of earlier terms of the series, and puts the stems into one form.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import series as S  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/alpha-numeric-series/question-001.json'
LETTERS = 'ABCD'
EN_STEM = 'Find the next term: {body}, ?'
AS_STEM = 'পৰৱৰ্তী পদটো নিৰ্ণয় কৰা: {body}, ?'


def describe(order, step):
    if order == 2:
        return 'the squares of the counting numbers'
    if order == 3:
        return 'the cubes of the counting numbers'
    return f'the counting numbers, rising by {step} each time'


def as_numbers(order, step):
    if order == 2:
        return 'স্বাভাৱিক সংখ্যাৰ বৰ্গ'
    if order == 3:
        return 'স্বাভাৱিক সংখ্যাৰ ঘন'
    return f'স্বাভাৱিক সংখ্যা, প্ৰতিবাৰে {step} কৰে বাঢ়ি যোৱা'


def mutate(term, kind, delta):
    """A near miss: move one letter or one number of the term."""
    parts = [(m.group(1), m.group(2)) for m in S.TOKEN.finditer(term)]
    target = None
    for k, (letter, number) in enumerate(parts):
        if (letter and kind == 'letter') or (number and kind == 'number'):
            target = k
    out = ''
    for k, (letter, number) in enumerate(parts):
        if letter:
            out += chr(ord(letter) + delta) if k == target else letter
        else:
            out += str(int(number) + delta) if k == target else number
    return out


def main():
    d = json.load(open(P, encoding='utf8'))
    fixed_keys = 0
    for i, q in enumerate(d):
        terms = S.split_stem(q['q']['en'])
        body = ', '.join(terms)
        q['q'] = {'en': EN_STEM.format(body=body), 'as': AS_STEM.format(body=body)}
        letters, numbers, layout = S.channels(terms)
        next_letters = [chr(v) for v in S.extend([ord(c) for c in letters], layout.count('L'))[0]]
        next_numbers, norder, nstep = S.extend(numbers, layout.count('N'))
        _, lorder, lstep = S.extend([ord(c) for c in letters], 1)
        want, _ = S.predict(terms)
        opts = [o['en'] for o in q['options']]
        if opts[q['correct']] != want:
            fixed_keys += 1
        pool = [want, mutate(want, 'letter', 1), mutate(want, 'number', 1), mutate(want, 'number', -1),
                mutate(want, 'letter', -1), mutate(want, 'number', 2)]
        keep = []
        for t in pool:
            if t not in keep:
                keep.append(t)
        keep = keep[:4]
        q['options'] = [{'en': t, 'as': t} for t in keep]
        q['correct'] = keep.index(want)

        dir_en = 'forward' if lstep > 0 else 'back'
        dir_as = 'আগলৈ' if lstep > 0 else 'পিছলৈ'
        lrun = ', '.join(letters) + ', ' + ', '.join(next_letters)
        nrun = ', '.join(str(v) for v in numbers + next_numbers)
        name_en = describe(norder, nstep)
        name_as = as_numbers(norder, nstep)
        k = LETTERS[q['correct']]
        en = (f'The series is {body}. The letters move {abs(lstep)} step{"s" if abs(lstep) > 1 else ""} {dir_en} '
              f'each time, so the letter channel runs {lrun}. The numbers are {name_en}, so the number channel runs '
              f'{nrun}. Extending both channels one step further gives {want}, so option {k} is right.')
        as_ = (f'শ্ৰেণীটো {body}। আখৰবোৰ প্ৰতিবাৰে {abs(lstep)} টা ঘৰ {dir_as} যায়, গতিকে আখৰৰ শৃংখলা {lrun}। '
               f'সংখ্যাবোৰ {name_as}, গতিকে সংখ্যাৰ শৃংখলা {nrun}। দুয়োটা শৃংখল এখোজ আগবঢ়ালে {want} পোৱা যায়, '
               f'গতিকে বিকল্প {k} শুদ্ধ।')
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten, keys moved {fixed_keys}, under 35 words {short}; '
          f'distinct EN {len({q["explanation"]["en"] for q in d})}, AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()

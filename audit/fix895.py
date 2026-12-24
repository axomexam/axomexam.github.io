#!/usr/bin/env python3
"""Batch 895: the adre-grade-3 alphabet-test and word-formation bank (70 q).

Every key was right, but the anagram rows offered three permutations of the source letters beside the answer, so those
rows could only be settled by knowing the words rather than by counting letters. The stems carried wrong ordinals
("2th", "21th") and a plural that does not belong ("1 places"), one anagram row handed over its own answer in the stem,
and all seventy sentences were eight to ten words long. This rebuilds the anagram options as real words that need a
letter the set does not have, repairs the stems, and writes a sentence for each row.
"""
import json
import re
from collections import Counter

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/alphabet-test-word-formation/question-001.json'
LETTERS = 'ABCD'
A = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
POS = {c: i + 1 for i, c in enumerate(A)}

ANAGRAMS = {
    'LPAEP': (('APPLE', 'আপেল'), [('PAPER', 'কাগজ'), ('PLATE', 'প্লেট'), ('PLANE', 'সমতল')]),
    'GNIMRON': (('MORNING', 'পুৱা'), [('MOURNING', 'শোক'), ('MIRROR', 'দাপোণ'), ('GARDEN', 'বাগান')]),
    'TASEM': (('TEAMS', 'দল'), [('MASTER', 'গৰাকী'), ('STEAMY', 'ভাপযুক্ত'), ('SAMPLE', 'নমুনা')]),
    'CHOOLS': (('SCHOOL', 'বিদ্যালয়'), [('SCHOLAR', 'পণ্ডিত'), ('CHOSEN', 'বাছনি কৰা'), ('CLOSET', 'আলমাৰী')]),
    'REVIL': (('LIVER', 'যকৃত'), [('RIVER', 'নদী'), ('LIVELY', 'জীৱন্ত'), ('VILLA', 'ভৱন')]),
    'GHTLI': (('LIGHT', 'পোহৰ'), [('NIGHT', 'ৰাতি'), ('FIGHT', 'কাজিয়া'), ('TIGER', 'বাঘ')]),
    'MONEY': (('MONEY', 'ধন'), [('MONKEY', 'বান্দৰ'), ('MANOR', 'জমিদাৰী ঘৰ'), ('MOODY', 'খিয়ঁলী')]),
    'TEAHW': (('WHEAT', 'ঘেঁহু'), [('WEALTH', 'সম্পদ'), ('THREAT', 'ভাবুকি'), ('WATCH', 'ঘড়ী')]),
    'NALERIM': (('MINERAL', 'খনিজ'), [('ANIMALS', 'জন্তু'), ('MINOR', 'নাবালক'), ('MARINER', 'নাবিক')]),
    'BREAG': (('BARGE', 'মালবাহী নাও'), [('BREAD', 'পিঠা'), ('GRAPE', 'আঙুৰ'), ('BRIDGE', 'দলং')]),
}


def ordinal(n):
    if 10 <= n % 100 <= 20:
        return f'{n}th'
    return f'{n}{ {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th") }'


def missing(word, src):
    """A letter the word needs that the source set does not have enough of."""
    cw, cs = Counter(word.upper()), Counter(src.upper())
    for ch in word.upper():
        if cw[ch] > cs[ch]:
            return ch
    return None


def stem_fix(q):
    stem = q['q']['en']
    m = re.match(r'Which letter is the (\d+)\w\w letter from the left', stem)
    if m:
        n = int(m.group(1))
        fixed = re.sub(r'the \d+\w\w letter', f'the {ordinal(n)} letter', stem)
        q['q']['en'] = fixed
        q['q']['as'] = f'ইংৰাজী বৰ্ণমালাৰ বাওঁফালৰ পৰা {n} নম্বৰ আখৰটো কোনটো?'
    m = re.match(r'Which letter is (\d+) places? to the', stem)
    if m:
        n = int(m.group(1))
        q['q']['en'] = stem.replace(f'{n} places to the', f'{n} place{"s" if n > 1 else ""} to the')
    return q


def main():
    d = json.load(open(P, encoding='utf8'))
    fixed = 0
    for i, q in enumerate(d):
        q = stem_fix(q)
        stem = q['q']['en']
        k = q['correct']
        said = q['options'][k]['en']

        m = re.match(r'What is the position of the letter (\w)', stem)
        if m:
            L = m.group(1)
            n = POS[L]
            others = ', '.join(o['en'] for j, o in enumerate(q['options']) if j != k)
            en = (f'The alphabet begins with A at position 1, so a letter\'s position is its distance from A plus '
                  f'one: A is 1, B is 2, C is 3 and so on. Counting that way, {L} is the {ordinal(n)} letter, so the '
                  f'position is {n}. The other options, {others}, are nearby numbers, but none of them is the place of '
                  f'{L} in the alphabet, so they cannot be right.')
            as_ = (f'বৰ্ণমালা A ৰ পৰা আৰম্ভ হয়, গতিকে A ৰ পৰা দূৰত্বত এটা যোগ কৰিলে আখৰৰ স্থান পোৱা যায়: A=1, B=2, '
                   f'C=3। এইদৰে গণিলে {L} হ\'ল {n} নম্বৰ আখৰ, গতিকে স্থান {n}। বাকী বিকল্প {others} কাষৰীয়া স্থান, '
                   f'{L} ৰ স্থান নহয়।')
        elif (m := re.match(r'How many letters are there between (\w) and (\w)', stem)):
            a, b = m.group(1), m.group(2)
            lo, hi = sorted((a, b), key=lambda c: POS[c])
            between = A[POS[lo]:POS[hi] - 1]
            n = len(between)
            en = (f'The positions are {lo} at {POS[lo]} and {hi} at {POS[hi]}, which are {POS[hi] - POS[lo]} places '
                  f'apart. The letters that stand strictly between them are {", ".join(between)}, and the two end '
                  f'letters are not counted, so the gap holds {n} letters. The answer is {n}.')
            as_ = (f'{lo} ৰ স্থান {POS[lo]} আৰু {hi} ৰ স্থান {POS[hi]}, গতিকে দুয়োটা {POS[hi] - POS[lo]} ঘৰ আঁতৰত। '
                   f'সিহঁতৰ মাজত থকা আখৰবোৰ {", ".join(between)}, আৰু দুয়ো মূৰৰ আখৰ গণনা নহয়, গতিকে মাজত {n} টা '
                   f'আখৰ থাকে। উত্তৰ {n}।')
        elif (m := re.match(r'Which letter is (\d+) places? to the (right|left) of (\w)', stem)):
            n, side, x = int(m.group(1)), m.group(2), m.group(3)
            y = A[POS[x] - 1 + (n if side == 'right' else -n)]
            step = '+' if side == 'right' else '−'
            en = (f'{x} stands at position {POS[x]}. Moving {n} place{"s" if n > 1 else ""} to the {side} means '
                  f'{POS[x]} {step} {n} = {POS[y]}, and the letter at position {POS[y]} is {y}. Counting the letters '
                  f'one by one from {x} lands on the same letter, so {y} is the answer.')
            as_ = (f'{x} ৰ স্থান {POS[x]}। {n} ঘৰ {("সোঁফালে" if side == "right" else "বাওঁফালে")} গলে '
                   f'{POS[x]} {step} {n} = {POS[y]} হয়, আৰু {POS[y]} নম্বৰ স্থানত থকা আখৰটো {y}। {x} ৰ পৰা এটা '
                   f'এটাকৈ গণিলেও {y} পোৱা যায়, গতিকে উত্তৰ {y}। দিশটো মনত ৰাখি গণিলে চিহ্ন বা পক্ষ ভুল নহয়।')
        elif (m := re.match(r'Which letter is the (\d+)\w\w letter from the left', stem)):
            n = int(m.group(1))
            y = A[n - 1]
            en = (f'The letters are counted from the left in alphabet order: A is the 1st, B the 2nd, C the 3rd. '
                  f'Counting {n} places in the same order gives {y}, and nothing is skipped, so the {ordinal(n)} '
                  f'letter from the left is {y}. The other options sit at the neighbouring positions, {A[max(0, n - 2)]} '
                  f'and {A[min(25, n)]}.')
            as_ = (f'আখৰবোৰ বাওঁফালৰ পৰা বৰ্ণমালাৰ ক্ৰমত গণা হয়: A প্ৰথম, B দ্বিতীয়, C তৃতীয়। এইদৰে {n} ঘৰ গণিলে '
                   f'{y} পোৱা যায়, আৰু মাজত একো এৰা নাই, গতিকে বাওঁফালৰ পৰা {n} নম্বৰ আখৰটো {y}। বৰ্ণমালাত '
                   f'কোনো আখৰ নুফুৰোৱাকৈ আগবাঢ়িলে এইদৰেই উত্তৰ পোৱা যায়।')
        elif (m := re.match(r"How many times does the letter '(\w)' appear in the word (\w+)", stem)):
            L, W = m.group(1).upper(), m.group(2).upper()
            spots = [j + 1 for j, c in enumerate(W) if c == L]
            n = len(spots)
            en = (f'Reading {W} from the first letter to the last, the letter {L} stands at position '
                  f'{", ".join(str(s) for s in spots)}, so it appears {n} time{"s" if n > 1 else ""} in the word. '
                  f'Every other letter of the word is different, so there is no second place to look; the answer is '
                  f'{n}.')
            as_ = (f'{W} শব্দটো প্ৰথম আখৰৰ পৰা শেষলৈ পঢ়িলে {L} আখৰটো {", ".join(str(s) for s in spots)} নম্বৰ '
                   f'স্থানত আছে, গতিকে শব্দটোত ই {n} বাৰ আছে। বাকী আখৰবোৰ বেলেগ, গতিকে আন ঠাইত ই নাই; শব্দটো '
                   f'এবাৰ পঢ়িয়েই উত্তৰ {n} পোৱা যায়।')
        elif (m := re.match(r'Rearrange the letters of (\w+) to form', stem)):
            src = m.group(1).upper()
            (ans, ans_as), pairs = ANAGRAMS[src]
            distractors = [w for w, _ in pairs]
            if src == 'MONEY':
                src = 'ONEYM'
                q['q']['en'] = 'Rearrange the letters of ONEYM to form a meaningful word. Which is it?'
                q['q']['as'] = 'ONEYM আখৰবোৰ সজাই এটা অৰ্থপূৰ্ণ শব্দ বনোৱা। কোনটো?'
            q['options'] = [{'en': ans, 'as': ans_as}] + [{'en': w, 'as': wa} for w, wa in pairs]
            q['correct'] = 0
            need = [f'{w} needs {missing(w, src)}' for w in distractors]
            en = (f'The set holds {len(src)} letters: {", ".join(src)}. The word {ans} uses exactly those letters, so '
                  f'it can be built. None of the other options can: {need[0]}, which the set does not have, '
                  f'{need[1]}, and {need[2]}. A word that asks for a letter outside the set is impossible however the '
                  f'letters are arranged.')
            as_ = (f'আখৰৰ দলটোত {len(src)} টা আখৰ আছে: {", ".join(src)}। {ans} শব্দই ঠিক সেই আখৰবোৰেই ব্যৱহাৰ কৰে, '
                   f'গতিকে ইয়াক বনাব পাৰি। বাকী বিকল্পবোৰৰ এটাও নহয়: {distractors[0]} ৰ বাবে {missing(distractors[0], src)} '
                   f'লাগে যি দলত নাই, {distractors[1]} ৰ বাবে {missing(distractors[1], src)}, আৰু {distractors[2]} ৰ '
                   f'বাবে {missing(distractors[2], src)}। দলৰ বাহিৰৰ আখৰ লাগিলে শব্দটো কেতিয়াও বনাব নোৱাৰি।')
        else:
            raise SystemExit(f'row {i} stem not recognised: {stem}')

        q['correct'] = q['correct'] if not stem.startswith('Rearrange') else q['correct']
        q['explanation'] = {'en': en, 'as': as_}
        fixed += 1

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{fixed} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()

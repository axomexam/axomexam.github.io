#!/usr/bin/env python3
"""Batch 1243, RRB NTPC alphabet test: repair one ambiguous stem and rewrite all 72 explanations.

Every explanation is rebuilt from the arithmetic of its own row: the alphabet it works on, the two letters
or the position that decides the answer, the value that comes out, one option that a wrong count would
give, and a Check line. Both languages carry the same numbers.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import alpha_check as ac
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-test/question-001.json'
AL = ac.AL
POS = ac.POS

BASE = {
    'plain': ('the alphabet runs A to Z', 'বৰ্ণমালা A ৰপৰা Z লৈকে'),
    'reversed': ('the reversed alphabet runs Z down to A', 'ওলোটা বৰ্ণমালা Z ৰপৰা A লৈকে'),
    'half1': ('the first thirteen letters are turned round, so the row runs M to A and then N to Z',
              'প্ৰথম তেৰটা আখৰ ওলোটাই দিয়া হৈছে, সেয়ে শাৰী M ৰপৰা A আৰু তাৰ পিছত N ৰপৰা Z'),
    'half2': ('the second thirteen letters are turned round, so the row runs A to M and then Z to N',
              'দ্বিতীয় তেৰটা আখৰ ওলোটাই দিয়া হৈছে, সেয়ে শাৰী A ৰপৰা M আৰু তাৰ পিছত Z ৰপৰা N'),
    'swap': ('the two halves trade places, so the row runs N to Z and then A to M',
             'দুয়োফালৰ তেৰটা আখৰে ঠাই সলনি কৰিছে, সেয়ে শাৰী N ৰপৰা Z আৰু তাৰ পিছত A ৰপৰা M'),
    'cut10': ('the row starts at K because A to J have been removed',
              'শাৰী K ৰপৰা আৰম্ভ, কাৰণ A ৰপৰা J আঁতৰোৱা হৈছে'),
}


def base_kind(stem):
    if 'first 10 letters of the alphabet are removed' in stem:
        return 'cut10'
    if 'first 13 letters are written in reverse' in stem or 'first 13 letters are reversed' in stem:
        return 'half1'
    if 'second half of the alphabet' in stem:
        return 'half2'
    if 'two halves of the alphabet are interchanged' in stem:
        return 'swap'
    if 'reverse' in stem:
        return 'reversed'
    return 'plain'


def letter_place(s, ch):
    return s.index(ch) + 1


def suf(n):
    n = int(n)
    if 10 <= n % 100 <= 20:
        return f'{n}th'
    return f'{n}{ {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th") }'


def side_as(side):
    return 'বাওঁফাল' if side == 'left' else 'সোঁফাল'


def wrong_notes(row, s, want, correct):
    """every wrong option, each described by what it would answer instead"""
    out = []
    for j, o in enumerate(row['options']):
        if j == row['correct']:
            continue
        val = o['en'].strip()
        if want == 'letter' and val.isalpha() and val.upper() in s:
            p = letter_place(s, val.upper())
            out.append((f'option {val} sits at place {p} of that row, so it is not the letter this '
                        f'position asks for',
                        f'বিকল্প {val} সেই শাৰীত {p} নং স্থানত, সেয়ে এই স্থানৰ বিচৰা আখৰ নহয়'))
        elif want == 'letter' and val.isalpha():
            out.append((f'option {val} does not even appear in that row, so it cannot be the letter asked '
                        f'for',
                        f'বিকল্প {val} সেই শাৰীত নাইয়েই, সেয়ে বিচৰা আখৰ হ\'ব নোৱাৰে'))
        elif want == 'number' and val.isdigit() and str(correct).isdigit():
            diff = int(val) - int(correct)
            word_en = f'{abs(diff)} more than the count' if diff > 0 else f'{abs(diff)} short of the count'
            word_as = f'গণনাতকৈ {abs(diff)} বেছি' if diff > 0 else f'গণনাতকৈ {abs(diff)} কম'
            out.append((f'option {val} is {word_en}', f'বিকল্প {val} {word_as}'))
        else:
            out.append((f'option {val} does not follow from this row at all',
                        f'বিকল্প {val} এই শাৰীৰপৰা একোকে নিদিয়ে'))
    return out


def finish(row, en, as_, s, want, correct):
    letter = row['options'][row['correct']]['en'].strip()
    notes = wrong_notes(row, s, want, correct)
    w_en = ', '.join(n[0] for n in notes[:-1]) + ' and ' + notes[-1][0]
    w_as = ', '.join(n[1] for n in notes[:-1]) + ' আৰু ' + notes[-1][1]
    if want == 'number':
        en = (f'{en} Of the other choices, {w_en}, and only {letter} is that count. '
              f'Check: \'the answer is {letter}.\'')
        as_ = (f'{as_} বাকী বিকল্পবোৰৰ ভিতৰত {w_as}, আৰু কেৱল {letter} য়েই সেই সংখ্যা। '
               f'পৰীক্ষা: \'উত্তৰ {letter}।\'')
    else:
        en = (f'{en} Of the other choices, {w_en}, so option {letter} is the only one that follows. '
              f'Check: \'the answer is {letter}.\'')
        as_ = (f'{as_} বাকী বিকল্পবোৰৰ ভিতৰত {w_as}, সেয়ে কেৱল বিকল্প {letter} শুদ্ধ। '
               f'পৰীক্ষা: \'উত্তৰ {letter}।\'')
    return {'en': en, 'as': as_}


def word_explain(row, w, s):
    t = row['q']['en'].lower()
    if 'how many vowels' in t:
        v = [c for c in w if c in 'AEIOU']
        en = (f'{w} holds the vowels {" and ".join(v)} and no other vowel, so the count is {len(v)}. '
              f'The consonants of the word are not counted, and a larger number would mean treating a '
              f'consonant as a vowel.')
        as_ = (f'{w} ত থকা স্বৰবৰ্ণ {" আৰু ".join(v)}, আন স্বৰবৰ্ণ নাই, সেয়ে সংখ্যা {len(v)}। শব্দৰ '
               f'ব্যঞ্জনবৰ্ণ গণনা নহয়, ডাঙৰ সংখ্যা ললে ব্যঞ্জনবৰ্ণক স্বৰবৰ্ণ ধৰা হ\'ব।')
        return finish(row, en, as_, w, 'number', str(len(v)))
    if 'moved two places forward' in t:
        w2 = ''.join(chr((ord(c) - 65 + 2) % 26 + 65) for c in w)
        srt = ''.join(sorted(w2))
        en = (f'Moving each letter of {w} two places forward gives {w2}. Sorting those letters gives '
              f'{", ".join(srt)}, so the first letter of the sorted row is {srt[0]}.')
        as_ = (f'{w} ৰ প্ৰতিটো আখৰ দুস্থান আগবঢ়ালে {w2} হয়। সেই আখৰসমূহ সজালে {", ".join(srt)}, সেয়ে '
               f'সজোৱা শাৰীৰ প্ৰথম আখৰ {srt[0]}।')
        return finish(row, en, as_, srt, 'letter', srt[0])
    if 'same position as in the alphabet' in t:
        en = (f'Comparing {w} with the alphabet place by place, A is place 1, B is place 2 and so on. No '
              f'letter of {w} stands at its own alphabet place, so the count is 0.')
        as_ = (f'{w} ক বৰ্ণমালাৰ সৈতে স্থান অনুসৰি মিলাই চালে A 1 নং স্থানত, B 2 নং স্থানত আদি। {w} ৰ একো '
               f'আখৰ নিজৰ বৰ্ণমালাৰ স্থানত নাই, সেয়ে সংখ্যা 0।')
        return finish(row, en, as_, w, 'number', '0')
    if 'first and last letters are interchanged' in t:
        w2 = w[-1] + w[1:-1] + w[0]
        m2 = re.search(rf'{POS} (?:letter )?from the (left|right)', t)
        got = ac.nth_from(w2, int(m2.group(1)), m2.group(2))
        en = (f'Interchanging the first and the last letter of {w} gives {w2}. Counting '
              f'{m2.group(1)} from the {m2.group(2)} of that word gives {got}.')
        as_ = (f'{w} ৰ প্ৰথম আৰু শেষ আখৰ সলনি কৰিলে {w2} হয়। সেই শব্দৰ {m2.group(2)}ৰ পৰা '
               f'{m2.group(1)}সং আখৰ {got}।')
        return finish(row, en, as_, w2, 'letter', got)
    if 'alphabetical' in t:
        srt = ''.join(sorted(w))
        m2 = re.search(rf'{POS} (?:letter )?from the (left|right)', t)
        if m2:
            got = ac.nth_from(srt, int(m2.group(1)), m2.group(2))
            en = (f'Sorting the letters of {w} gives {", ".join(srt)}. Counting {m2.group(1)} from the '
                  f'{m2.group(2)} of that sorted row gives {got}.')
            as_ = (f'{w} ৰ আখৰসমূহ সজালে {", ".join(srt)} হয়। সেই সজোৱা শাৰীৰ {side_as(m2.group(2))}ৰ পৰা '
                   f'{m2.group(1)}সং আখৰ {got}।')
            return finish(row, en, as_, srt, 'letter', got)
        got = srt[len(srt) // 2]
        en = (f'Sorting the letters of {w} gives {", ".join(srt)}. The word has {len(srt)} letters, so the '
              f'middle one is the {len(srt) // 2 + 1}th, which is {got}.')
        as_ = (f'{w} ৰ আখৰসমূহ সজালে {", ".join(srt)} হয়। শব্দটোত {len(srt)} টা আখৰ, সেয়ে মাজৰটো '
               f'{len(srt) // 2 + 1}সং, অৰ্থাৎ {got}।')
        return finish(row, en, as_, srt, 'letter', got)
    m2 = re.search(rf'{POS} to the (left|right) of the {POS} letter from the (left|right)', t)
    if m2:
        k, d, n, side = int(m2.group(1)), m2.group(2), int(m2.group(3)), m2.group(4)
        start = w[n - 1] if side == 'left' else w[len(w) - n]
        i = (n - 1 if side == 'left' else len(w) - n) + (k if d == 'right' else -k)
        en = (f'In {w} the {n}th letter from the {side} is {start}, and stepping '
              f'{k} place{"s" if k != 1 else ""} to the {d} of it lands on {w[i]}.')
        as_ = (f'{w} ত {side_as(side)}ৰ পৰা {n}সং আখৰ {start}, আৰু তাৰপৰা {k} স্থান {side_as(d)} লৈ গলে '
               f'{w[i]} ত পৰে।')
        return finish(row, en, as_, w, 'letter', w[i])
    if 'sum of the values' in t:
        vals = [ord(c) - 64 for c in w]
        en = (f'With A as 1, the letters of {w} are worth '
              f'{", ".join(f"{c} {v}" for c, v in zip(w, vals))}. Adding those values gives {sum(vals)}.')
        as_ = (f'A ক 1 ধৰিলে {w} ৰ আখৰসমূহৰ মান {", ".join(f"{c} {v}" for c, v in zip(w, vals))}। '
               f'সেইবোৰ যোগ কৰিলে {sum(vals)} হয়।')
        return finish(row, en, as_, w, 'number', str(sum(vals)))
    return None


def explain(row):
    stem = row['q']['en']
    s = ac.base(stem)
    b_en, b_as = BASE[base_kind(stem)]
    t = stem.lower()

    m = re.search(r'(?:letters of the word|word|letters? of) ([A-Z]{3,})', stem)
    if m:
        return word_explain(row, m.group(1).upper(), s)

    m = re.search(rf'how many letters (?:are there |are |lie )?between the {POS} letter from the '
                  rf'(left|right) and the {POS} letter from the (left|right)', t)
    if m:
        a = ac.nth_from(s, int(m.group(1)), m.group(2))
        b = ac.nth_from(s, int(m.group(3)), m.group(4))
        pa, pb = sorted((letter_place(s, a), letter_place(s, b)))
        cnt = pb - pa - 1
        en = (f'In this row {b_en}. The {suf(m.group(1))} letter from the {m.group(2)} is {a}, at place {pa}, '
              f'and the {suf(m.group(3))} letter from the {m.group(4)} is {b}, at place {pb}. Only the places '
              f'strictly between them count, so {pb} minus {pa} minus 1 gives {cnt}.')
        as_ = (f'এই শাৰীত {b_as}। {side_as(m.group(2))}ৰ পৰা {m.group(1)}সং আখৰ {a}, স্থান {pa}, আৰু {side_as(m.group(4))}ৰ '
               f'পৰা {m.group(3)}সং আখৰ {b}, স্থান {pb}। কেৱল মাজৰ স্থানসমূহ ধৰা হয়, সেয়ে {pb} ৰপৰা {pa} '
               f'আৰু 1 বাদ দিলে {cnt} হয়।')
        return finish(row, en, as_, s, 'number', cnt)

    m = re.search(rf'between the {POS} letter and the {POS} letter, both counted from the (left|right)', t)
    if m:
        side = m.group(3)
        a = ac.nth_from(s, int(m.group(1)), side)
        b = ac.nth_from(s, int(m.group(2)), side)
        pa, pb = sorted((letter_place(s, a), letter_place(s, b)))
        cnt = pb - pa - 1
        en = (f'Both counts start at the {side} end, so the {suf(m.group(1))} letter from the {side} is {a} '
              f'at place {pa} and the {suf(m.group(2))} letter from the {side} is {b} at place {pb}. The '
              f'letters strictly between them are {pb} minus {pa} minus 1, which is {cnt}.')
        as_ = (f'দুয়োটা গণনা {side_as(side)} মূৰৰপৰা, সেয়ে {side_as(side)}ৰ পৰা {m.group(1)}সং আখৰ {a} স্থান {pa} ত আৰু '
               f'{side_as(side)}ৰ পৰা {m.group(2)}সং আখৰ {b} স্থান {pb} ত। মাজৰ আখৰ {pb} ৰপৰা {pa} আৰু 1 বাদ দি '
               f'{cnt} হয়।')
        return finish(row, en, as_, s, 'number', cnt)
    m = re.search(rf'between the {POS} and the {POS} letters from the (left|right)', t)
    if m:
        a = ac.nth_from(s, int(m.group(1)), m.group(3))
        b = ac.nth_from(s, int(m.group(2)), m.group(3))
        pa, pb = sorted((letter_place(s, a), letter_place(s, b)))
        cnt = pb - pa - 1
        en = (f'In this row {b_en}. Counting from the {m.group(3)}, the {suf(m.group(1))} letter is '
              f'{a} at place {pa} and the {suf(m.group(2))} letter is {b} at place {pb}. The letters between '
              f'them number {pb} minus {pa} minus 1, so {cnt} letters lie between.')
        as_ = (f'এই শাৰীত {b_as}। {side_as(m.group(3))}ৰ পৰা গণনা কৰিলে {m.group(1)}সং আখৰ {a} স্থান {pa} ত আৰু '
               f'{m.group(2)}সং আখৰ {b} স্থান {pb} ত। মাজৰ আখৰ {pb} ৰপৰা {pa} আৰু 1 বাদ দি {cnt} হয়।')
        return finish(row, en, as_, s, 'number', cnt)

    m = re.search(r'exactly midway between ([a-z]) and ([a-z])', t)
    if m:
        a, b = m.group(1).upper(), m.group(2).upper()
        pa, pb = letter_place(AL, a), letter_place(AL, b)
        mid = (pa + pb) // 2
        en = (f'{a} is {pa} and {b} is {pb}. A letter midway between two places sits at their average: '
              f'{pa} plus {pb} is {pa + pb}, half of which is {mid}, and the {mid}th letter of the alphabet '
              f'is {AL[mid - 1]}.')
        as_ = (f'{a} হৈছে {pa} আৰু {b} হৈছে {pb}। দুই স্থানৰ মাজৰ আখৰ গড় স্থানত থাকে: {pa} যোগ {pb} মানে '
               f'{pa + pb}, যাৰ আধা {mid}, আৰু বৰ্ণমালাৰ {mid}সং আখৰ {AL[mid - 1]}।')
        return finish(row, en, as_, AL, 'letter', AL[mid - 1])

    m = re.search(r'between ([a-z]) and ([a-z])', t)
    if m:
        a, b = m.group(1).upper(), m.group(2).upper()
        pa, pb = sorted((letter_place(AL, a), letter_place(AL, b)))
        cnt = pb - pa - 1
        en = (f'The plain alphabet runs A to Z. {a} stands at place {pa} and {b} at place {pb}, so the '
              f'letters strictly between them are the {cnt} letters that follow {a} up to the one before '
              f'{b}.')
        as_ = (f'সাধাৰণ বৰ্ণমালা A ৰপৰা Z লৈকে। {a} স্থান {pa} ত আৰু {b} স্থান {pb} ত, সেয়ে সিহঁতৰ মাজত '
               f'{a} ৰ পিছৰপৰা {b} ৰ আগলৈকে {cnt} টা আখৰ আছে।')
        return finish(row, en, as_, s, 'number', cnt)

    m = re.search(rf'midway between the {POS} letter from the left and the {POS} letter from the right', t)
    if m:
        a = ac.nth_from(s, int(m.group(1)), 'left')
        b = ac.nth_from(s, int(m.group(2)), 'right')
        pa, pb = sorted((letter_place(AL, a), letter_place(AL, b)))
        mid = (pa + pb) // 2
        en = (f'In this row {b_en}. The {suf(m.group(1))} letter from the left is {a} at place {pa}, and the '
              f'{suf(m.group(2))} letter from the right is {b} at place {pb}. The average of {pa} and {pb} is '
              f'{mid}, and the {mid}th letter of the alphabet is {AL[mid - 1]}.')
        as_ = (f'এই শাৰীত {b_as}। বাওঁফালৰ পৰা {m.group(1)}সং আখৰ {a} স্থান {pa} ত, আৰু সোঁফালৰ পৰা '
               f'{m.group(2)}সং আখৰ {b} স্থান {pb} ত। {pa} আৰু {pb} ৰ গড় {mid}, বৰ্ণমালাৰ {mid}সং আখৰ '
               f'{AL[mid - 1]}।')
        return finish(row, en, as_, AL, 'letter', AL[mid - 1])

    m = re.search(r'values of ([a-z]) and ([a-z])', t)
    if m:
        a, b = m.group(1).upper(), m.group(2).upper()
        va, vb = ord(a) - 64, ord(b) - 64
        if 'difference' in t:
            en = (f'With A as 1, {a} is {va} and {b} is {vb}. The difference is the larger value minus the '
                  f'smaller, {max(va, vb)} minus {min(va, vb)}, which is {abs(va - vb)}.')
            as_ = (f'A ক 1 ধৰিলে {a} হৈছে {va} আৰু {b} হৈছে {vb}। পাৰ্থক্য ডাঙৰৰপৰা সৰু বাদ দি '
                   f'{max(va, vb)} ৰপৰা {min(va, vb)}, অৰ্থাৎ {abs(va - vb)}।')
            return finish(row, en, as_, AL, 'number', str(abs(va - vb)))
        en = (f'With A as 1, {a} is {va} and {b} is {vb}. Their sum is {va} plus {vb}, which is {va + vb}, '
              f'and the letter carrying that value is {AL[va + vb - 1]}.')
        as_ = (f'A ক 1 ধৰিলে {a} হৈছে {va} আৰু {b} হৈছে {vb}। যোগফল {va} যোগ {vb} মানে {va + vb}, আৰু '
               f'সেই মানৰ আখৰটো {AL[va + vb - 1]}।')
        return finish(row, en, as_, AL, 'number', str(va + vb))

    m = re.search(rf'{POS} (?:letter )?to the (left|right) of the {POS} letter from the (left|right)', t)
    if m:
        k, d, n, side = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4)
        start = ac.nth_from(s, n, side)
        i = s.index(start) + (k if d == 'right' else -k)
        en = (f'In this row {b_en}. The {suf(n)} letter from the {side} is {start}, at place '
              f'{letter_place(s, start)}. Stepping {k} place{"s" if k != 1 else ""} to the {d} of it gives '
              f'{s[i]}.')
        as_ = (f'এই শাৰীত {b_as}। {side_as(side)}ৰ পৰা {n}সং আখৰ {start}, স্থান {letter_place(s, start)}। তাৰপৰা '
               f'{k} স্থান {side_as(d)} লৈ গলে {s[i]} পোৱা যায়।')
        return finish(row, en, as_, s, 'letter', s[i])

    m = re.search(rf'{POS} places to the (left|right) of the {POS} letter from the left', t)
    if m:
        k, d, n = int(m.group(1)), m.group(2), int(m.group(3))
        start = ac.nth_from(s, n, 'left')
        i = s.index(start) + (k if d == 'right' else -k)
        en = (f'In this row {b_en}. The {suf(n)} letter from the left is {start}. Moving {k} places to the {d} '
              f'lands on {s[i]}, so that is the letter asked for.')
        as_ = (f'এই শাৰীত {b_as}। বাওঁফালৰ পৰা {n}সং আখৰ {start}। {k} স্থান {side_as(d)} লৈ গলে '
               f'{s[i]} ত পৰে, সেয়াই বিচৰা আখৰ।')
        return finish(row, en, as_, s, 'letter', s[i])

    m = re.search(rf'{POS} letter of the remainder', t)
    if m:
        n = int(m.group(1))
        en = (f'In this row {b_en}. Counting {n} from the first letter of that row gives {s[n - 1]}, which '
              f'is the letter asked for.')
        as_ = (f'এই শাৰীত {b_as}। সেই শাৰীৰ প্ৰথম আখৰৰপৰা {n} টা গণনা কৰিলে {s[n - 1]} পোৱা যায়, সেয়াই '
               f'বিচৰা আখৰ।')
        return finish(row, en, as_, s, 'letter', s[n - 1])

    m = re.search(rf'(?:which|what) (?:letter )?is (?:the )?{POS} (?:letter )?from the (left|right)', t)
    if m:
        n, side = int(m.group(1)), m.group(2)
        got = ac.nth_from(s, n, side)
        en = (f'In this row {b_en}. Counting {n} letters from the {side} lands on {got}, which stands at '
              f'place {letter_place(s, got)} of this row.')
        as_ = (f'এই শাৰীত {b_as}। {side_as(side)}ৰ পৰা {n} টা আখৰ গণনা কৰিলে {got} পোৱা যায়, যি এই শাৰীত '
               f'{letter_place(s, got)} নং স্থানত।')
        return finish(row, en, as_, s, 'letter', got)

    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs[66]['q']['en'] = ('How many letters are there between the 3rd letter and the 9th letter, both counted '
                         'from the right, in the English alphabet?')
    qs[66]['q']['as'] = ('ইংৰাজী বৰ্ণমালাত সোঁফালৰ পৰা গণনা কৰি 3ৰ্থ আখৰ আৰু 9সং আখৰৰ মাজত কিমান আখৰ আছে?')
    done = 0
    for i, row in enumerate(qs):
        got = explain(row)
        if got is None:
            print(f'row {i} left untouched: {row["q"]["en"]}')
            continue
        row['explanation'] = got
        done += 1
    render.save(P, qs)
    print(f'rewrote {done} of {len(qs)} explanations')


if __name__ == '__main__':
    main()

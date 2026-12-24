#!/usr/bin/env python3
"""Batch 904: the adre-grade-3 number and alphabet series bank (82 q).

Two rows had no single answer: "3, 5, 9, 15" fits both a growing gap (2, 4, 6, so 23) and "each term is the two before
plus one" (so 25), and "2, 3, 5, 8" fits both a growing gap (so 12) and the sum of the two before (so 13). Seventeen
rows were windows slid over one sequence — six square rows, four cube rows, four n²+1 rows and three n³−1 rows were the
same series at different offsets — and several letter rows were the same step. Twelve sentences carried the "1 step(s)"
artefact. This replaces the slid windows with rules of their own and writes every sentence from the row's own gaps.
"""
import json
import sys

sys.path.insert(0, 'audit')
import series as SE  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/number-alphabet-series/question-001.json'

NEXT = {
    0: [3, 7, 11, 15], 1: [5, 12, 19, 26], 2: [7, 13, 19, 25], 3: [11, 20, 29, 38], 4: [2, 15, 28, 41],
    5: [20, 35, 50, 65], 6: [6, 17, 28, 39], 7: [14, 22, 30, 38], 8: [9, 21, 33, 45], 9: [25, 42, 59, 76],
    10: [31, 45, 59, 73], 11: [4, 23, 42, 61], 12: [100, 93, 86, 79], 13: [90, 78, 66, 54], 14: [75, 66, 57, 48],
    15: [120, 107, 94, 81], 16: [2, 6, 18, 54], 17: [3, 6, 12, 24], 18: [5, 10, 20, 40], 19: [1, 4, 16, 64],
    20: [4, 12, 36, 108], 21: [2, 10, 50, 250], 22: [2, 6, 14, 30], 23: [5, 9, 17, 33],
    24: [4, 9, 16, 25], 25: [1, 9, 25, 49], 26: [3, 8, 15, 24], 27: [6, 11, 18, 27], 28: [100, 121, 144, 169],
    29: [2, 6, 12, 20], 30: [1, 8, 27, 64], 31: [2, 9, 28, 65], 32: [8, 64, 216, 512], 33: [3, 10, 24, 45],
    34: [2, 5, 10, 17], 35: [2, 7, 14, 23], 36: [5, 8, 13, 20], 37: [7, 10, 15, 22],
    38: [7, 26, 63, 124], 39: [3, 10, 29, 66], 40: [4, 11, 30, 67],
    41: [1, 4, 10, 19], 42: [2, 6, 14, 26], 43: [1, 6, 16, 31], 44: [3, 5, 9, 17], 45: [2, 8, 20, 38],
    46: [2, 5, 9, 12], 47: [5, 7, 10, 12], 48: [1, 6, 8, 13], 49: [10, 14, 20, 24],
    50: [1, 3, 6, 10], 51: [2, 6, 11, 17], 52: [2, 4, 7, 11],
    53: [1, 2, 3, 5], 54: [2, 5, 7, 12], 55: [3, 4, 7, 11],
}
WRONG = {
    56: [2, 4, 6, 8, 10, 13, 14], 57: [3, 6, 12, 24, 50, 96], 58: [1, 4, 9, 16, 25, 38],
    59: [5, 10, 15, 22, 25, 30], 60: [2, 3, 5, 7, 9, 11, 13], 61: [8, 16, 24, 32, 45, 48],
}
LETTERS_NEXT = {
    62: 'ABCD', 63: 'ACEG', 64: 'BEHK', 65: 'CGKO', 66: 'ADGJ', 67: 'BFJN', 68: 'AEIM', 69: 'FILO',
    70: 'FEDC', 71: 'BGLQ', 72: 'AGMS', 73: 'HJLN',
}
LETTERS_WRONG = {74: 'ACEHI', 75: 'BDFHK', 76: 'ZXVSR', 77: 'BEHKNO', 78: 'CFILORT', 79: 'AEIMQUZ'}

ORD = {1: 'first', 2: 'second', 3: 'third'}


def explain_next(terms, letters):
    value, cands = SE.next_value(terms)
    rule, params, _ = cands[0]
    a, b, c = terms[:3]
    last = terms[-1]
    show = (lambda v: SE.name(v, True)) if letters else str
    if rule == 'constant step':
        d = params['step']
        en = (f'The terms move by {d} each time: {show(a)} to {show(b)} is {d}, {show(b)} to {show(c)} is {d}, and the '
              f'rest follow the same step. Carrying it one place further, {show(last)} + {d} = {show(value)}. A step of '
              f'{d + 1} or {d - 1} would break the very first gap, so {show(value)} is the only term that keeps the run '
              f'regular.')
        as_ = (f'পদবোৰ প্ৰতিবাৰে {d} কৰি আগবাঢ়ে: {show(a)} ৰ পৰা {show(b)} লৈ {d}, {show(b)} ৰ পৰা {show(c)} লৈ {d}, '
               f'বাকীবোৰো একেই খোজে। এখোজ আগবঢ়ালে {show(last)} + {d} = {show(value)}। {d + 1} বা {d - 1} খোজে প্ৰথম '
               f'ব্যৱধানেই ভাঙিব, গতিকে {show(value)} হে শুদ্ধ।')
    elif rule == 'constant ratio':
        r = params['ratio']
        en = (f'Each term is {r} times the one before it: {show(a)} × {r} = {show(b)}, {show(b)} × {r} = {show(c)}, and '
              f'the same multiplier carries the rest. The next term is therefore {show(last)} × {r} = {show(value)}. '
              f'Adding a fixed amount instead would not reach the later terms, so the multiplier is the rule.')
        as_ = (f'প্ৰতিটো পদ আগৰটোৰ {r} গুণ: {show(a)} × {r} = {show(b)}, {show(b)} × {r} = {show(c)}, বাকীবোৰো একেই '
               f'গুণক। গতিকে পৰৱৰ্তী পদ {show(last)} × {r} = {show(value)}। স্থিৰ সংখ্যা যোগ কৰিলে পিছৰ পদবোৰ নাপায়, '
               f'গতিকে গুণকেই নিয়ম।')
    elif rule == 'growing steps':
        g, rise = params['gaps'], params['rise']
        nxt = g[-1] + rise
        en = (f'The gaps between the terms are {", ".join(str(x) for x in g)}, and those gaps themselves rise by {rise} '
              f'each time. The next gap is therefore {g[-1]} + {rise} = {nxt}, and the next term is '
              f'{show(last)} + {nxt} = {show(value)}. Reading the gaps as fixed would give {show(last + g[-1])}, which '
              f'breaks the rise.')
        as_ = (f'পদবোৰৰ মাজৰ ব্যৱধান {", ".join(str(x) for x in g)}, আৰু সেই ব্যৱধানবোৰ নিজেই প্ৰতিবাৰে {rise} কৰি '
               f'বাঢ়ে। গতিকে পৰৱৰ্তী ব্যৱধান {g[-1]} + {rise} = {nxt}, আৰু পৰৱৰ্তী পদ {show(last)} + {nxt} = '
               f'{show(value)}।')
    elif rule == 'alternating steps':
        d1, d2 = params['gaps'][0], params['gaps'][1]
        en = (f'The gaps alternate: {d1}, then {d2}, then {d1} again, so the steps form a pair that repeats. The last '
              f'gap was {params["gaps"][-1]}, which means the next gap is {d2}, and the next term is '
              f'{show(last)} + {d2} = {show(value)}. A single fixed step would not produce both sizes of gap.')
        as_ = (f'ব্যৱধানবোৰ পাল পাতি যায়: {d1}, তাৰ পিছত {d2}, পুনৰ {d1}, গতিকে খোজৰ এযোৰ আৰ্হি পুনৰাবৃত্তি হয়। '
               f'শেষ ব্যৱধান {params["gaps"][-1]} আছিল, গতিকে পৰৱৰ্তী ব্যৱধান {d2}, আৰু পদটো {show(last)} + {d2} = '
               f'{show(value)}।')
    elif rule in ('squares', 'cubes'):
        k = 2 if rule == 'squares' else 3
        roots = [round(t ** (1 / k)) for t in terms]
        r5 = roots[-1] + params['step']
        en = (f'The terms are the {rule[:-1]}s of {", ".join(str(r) for r in roots)}, taken {params["step"]} at a time, '
              f'so the rule is the {ORD[k]} power of a rising root. The next root is {r5}, and {r5} to the power {k} is '
              f'{show(value)}, which is the term that continues the pattern.')
        as_ = (f'পদবোৰ {", ".join(str(r) for r in roots)} ৰ {("বৰ্গ" if k == 2 else "ঘন")}, {params["step"]} কৰি '
               f'আগবঢ়া হৈছে। পৰৱৰ্তী মূল {r5}, আৰু {r5} ৰ {k} ঘাত = {show(value)}।')
    elif rule.startswith('position'):
        k, c, shift = params['power'], params['add'], params['shift']
        en = (f'Each term is its position raised to the power {k}, {c:+d}: with the count starting at {1 + shift}, the '
              f'first term is {1 + shift}^{k} {c:+d} = {show(a)}, the second is {2 + shift}^{k} {c:+d} = {show(b)}, and '
              f'so on. The fifth position gives {5 + shift}^{k} {c:+d} = {show(value)}.')
        as_ = (f'প্ৰতিটো পদ নিজৰ স্থানৰ {k} ঘাত, {c:+d}: গণনা {1 + shift} ৰ পৰা আৰম্ভ হ\'লে প্ৰথম পদ '
               f'{1 + shift}^{k} {c:+d} = {show(a)}, দ্বিতীয় {2 + shift}^{k} {c:+d} = {show(b)}। পঞ্চম স্থানত '
               f'{5 + shift}^{k} {c:+d} = {show(value)}।')
    elif rule.startswith('times'):
        r, c = params['ratio'], params['add']
        en = (f'Each term is {r} times the one before it, with {c:+d} added on: {show(a)} × {r} {c:+d} = {show(b)}, '
              f'{show(b)} × {r} {c:+d} = {show(c)}. The same step gives {show(last)} × {r} {c:+d} = {show(value)}, '
              f'which is the next term.')
        as_ = (f'প্ৰতিটো পদ আগৰটোৰ {r} গুণ, তাৰ লগত {c:+d}: {show(a)} × {r} {c:+d} = {show(b)}, {show(b)} × {r} '
               f'{c:+d} = {show(c)}। একেই ধাপে {show(last)} × {r} {c:+d} = {show(value)}।')
    else:
        add = 1 if rule.endswith('plus one') else 0
        tail = ' plus one' if add else ''
        tail_as = ' যোগ 1' if add else ''
        en = (f'Each term is the sum of the two before it{tail}: {show(a)} + {show(b)}{" + 1" if add else ""} = '
              f'{show(c)}, and {show(b)} + {show(c)}{" + 1" if add else ""} = {show(last)}. Continuing, '
              f'{show(c)} + {show(last)}{" + 1" if add else ""} = {show(value)}.')
        as_ = (f'প্ৰতিটো পদ তাৰ আগৰ দুটাৰ যোগফল{tail_as}: {show(a)} + {show(b)}{" + 1" if add else ""} = {show(c)}, '
               f'{show(b)} + {show(c)}{" + 1" if add else ""} = {show(last)}। আগবঢ়ালে {show(c)} + {show(last)}'
               f'{" + 1" if add else ""} = {show(value)}।')
    return value, rule, en, as_


def explain_wrong(terms, letters):
    bad, should, (rule, params, _) = SE.wrong_term(terms)
    show = (lambda v: SE.name(v, True)) if letters else str
    idx = terms.index(bad)
    prev = terms[idx - 1] if idx else None
    if rule == 'primes':
        en = (f'The series {", ".join(show(t) for t in terms)} is meant to list the primes in order. Every term is prime '
              f'except {show(bad)}, and the prime that belongs in its place is {show(should)}, because the primes run '
              f'past it without a break. So {show(bad)} is the term that does not belong.')
        as_ = (f'{", ".join(show(t) for t in terms)} শাৰীটোৱে মৌলিক সংখ্যা ক্ৰমে দিব বিচাৰে। {show(bad)} ৰ বাহিৰে '
               f'প্ৰতিটোৱেই মৌলিক, আৰু তাৰ ঠাইত {show(should)} হ\'ব লাগিছিল। গতিকে {show(bad)} য়েই ভুল পদ।')
    elif rule == 'squares':
        en = (f'The series is meant to be the squares of consecutive numbers, and every term except {show(bad)} is one. '
              f'The square that belongs in its place is {show(should)}, so {show(bad)} is the term that breaks the run '
              f'and should read {show(should)}.')
        as_ = (f'শাৰীটো ক্ৰমিক সংখ্যাৰ বৰ্গ হ\'ব বিচাৰে, আৰু {show(bad)} ৰ বাহিৰে প্ৰতিটোৱেই বৰ্গ। তাৰ ঠাইত '
               f'{show(should)} হ\'ব লাগিছিল, গতিকে {show(bad)} য়েই ভুল পদ।')
    elif rule == 'constant ratio':
        r = params['ratio']
        en = (f'The series multiplies as it goes: each term is {r} times the one before, and every pair obeys that '
              f'except the pair that meets {show(bad)}. Since {show(prev)} × {r} = {show(should)}, the term {show(bad)} '
              f'is wrong and should read {show(should)}.')
        as_ = (f'শাৰীটোৱে প্ৰতিবাৰে {r} গুণ হয়, আৰু {show(bad)} ৰ ওচৰৰ যোৰটোৰ বাহিৰে সকলোৱে মানি যায়। '
               f'{show(prev)} × {r} = {show(should)} হোৱা হেতুকে {show(bad)} ভুল, তাৰ ঠাইত {show(should)} হ\'ব।')
    else:
        d = params['step']
        en = (f'The series is meant to move by {d} at every step, and every gap does except the one that leads into '
              f'{show(bad)}. Since {show(prev)} {d:+d} = {show(should)}, the term {show(bad)} is the one that does not '
              f'belong and should read {show(should)}.')
        as_ = (f'শাৰীটোৱে প্ৰতিটো খোজত {d} কৰি বাঢ়িব লাগে, আৰু {show(bad)} লৈ যোৱা ব্যৱধানটোৰ বাহিৰে সকলোৱে মানি '
               f'যায়। {show(prev)} {d:+d} = {show(should)} হোৱা হেতুকে {show(bad)} য়েই ভুল পদ, তাৰ ঠাইত '
               f'{show(should)} হ\'ব।')
    return bad, rule, en, as_


def options_for(answer, letters, step=1):
    if letters:
        idx = SE.LETTERS.index(answer)
        cands = [answer]
        for delta in (1, -1, 2, -2, 3):
            j = idx + delta
            if 0 <= j < 26 and SE.LETTERS[j] not in cands:
                cands.append(SE.LETTERS[j])
        return cands[:4]
    cands = [answer]
    for delta in (step, -step, 2 * step, -2 * step, 1, -1, 2, -2):
        if answer + delta > 0 and answer + delta not in cands:
            cands.append(answer + delta)
        if len(cands) == 4:
            break
    return cands[:4]


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        if i in NEXT:
            terms = NEXT[i]
            value, rule, en, as_ = explain_next(terms, False)
            q['q'] = {'en': f"Find the next term: {', '.join(str(t) for t in terms)}, ?",
                      'as': f"পৰৱৰ্তী পদটো নিৰ্ণয় কৰা: {', '.join(str(t) for t in terms)}, ?"}
            opts = options_for(value, False)
            key = str(value)
        elif i in LETTERS_NEXT:
            terms = [SE.LETTERS.index(c) + 1 for c in LETTERS_NEXT[i]]
            value, rule, en, as_ = explain_next(terms, True)
            text = ', '.join(LETTERS_NEXT[i])
            q['q'] = {'en': f'Which letter comes next: {text}, ?',
                      'as': f'তলৰ শাৰীত পৰৱৰ্তী আখৰটো কোনটো: {text}, ?'}
            key = SE.name(value, True)
            opts = options_for(key, True)
        elif i in WRONG:
            terms = WRONG[i]
            bad, rule, en, as_ = explain_wrong(terms, False)
            q['q'] = {'en': f"Find the wrong term in the series: {', '.join(str(t) for t in terms)}",
                      'as': f"শাৰীত ভুল পদটো বিচাৰা: {', '.join(str(t) for t in terms)}"}
            key = str(bad)
            opts = [key] + [str(t) for t in terms if str(t) != key][:3]
        elif i in LETTERS_WRONG:
            terms = [SE.LETTERS.index(c) + 1 for c in LETTERS_WRONG[i]]
            bad, rule, en, as_ = explain_wrong(terms, True)
            text = ', '.join(LETTERS_WRONG[i])
            q['q'] = {'en': f'Find the wrong term in the series: {text}',
                      'as': f'শাৰীত ভুল আখৰটো বিচাৰা: {text}'}
            key = SE.name(bad, True)
            opts = [key] + [c for c in LETTERS_WRONG[i] if c != key][:3]
        elif i == 80:
            q['q'] = {'en': 'Which letter is exactly in the middle of the letters from B to J?',
                      'as': 'B ৰ পৰা J লৈ আখৰবোৰৰ ঠিক মাজত কোনটো আখৰ আছে?'}
            en = ('B is the 2nd letter of the alphabet and J is the 10th. The letter exactly between them sits at the '
                  'average of the two positions: (2 + 10) ÷ 2 = 6, and the 6th letter is F. Counting the run B, C, D, E, '
                  'F, G, H, I, J shows the same thing, because F has four letters on each side of it.')
            as_ = ('B হৈছে বৰ্ণমালাৰ 2 নম্বৰ আৰু J 10 নম্বৰ আখৰ। সিহঁতৰ ঠিক মাজৰ আখৰটো দুয়োটা স্থানৰ গড়ত থাকে: '
                   '(2 + 10) ÷ 2 = 6, আৰু 6 নম্বৰ আখৰটো F। B, C, D, E, F, G, H, I, J ক্ৰমে গণিলেও একেই পোৱা যায়, '
                   'কাৰণ F ৰ দুয়োকাষে চাৰিটা আখৰ থাকে।')
            key, opts = 'F', ['F', 'E', 'G', 'H']
        elif i == 81:
            q['q'] = {'en': 'If the letters from A to M are written in reverse order, which letter is the 5th from the left?',
                      'as': 'A ৰ পৰা M লৈ আখৰবোৰ ওলোটাক্ৰমে লিখিলে বাওঁফালৰ পৰা 5 নম্বৰ আখৰটো কোনটো?'}
            en = ('Writing A to M backwards gives M, L, K, J, I, H, G, F, E, D, C, B, A. Counting from the left, the '
                  'first is M, the second L, the third K, the fourth J and the fifth I. The same answer comes from '
                  'counting forward from A: the 5th from the left of a 13-letter run is the 13 − 5 + 1 = 9th letter of '
                  'the alphabet, which is I.')
            as_ = ('A ৰ পৰা M লৈ ওলোটাই লিখিলে M, L, K, J, I, H, G, F, E, D, C, B, A পোৱা যায়। বাওঁফালৰ পৰা গণিলে '
                   'প্ৰথম M, দ্বিতীয় L, তৃতীয় K, চতুৰ্থ J আৰু পঞ্চম I। 13 আখৰৰ শাৰীত বাওঁফালৰ পৰা 5 নম্বৰটো '
                   '13 − 5 + 1 = 9 নম্বৰ আখৰ, অৰ্থাৎ I।')
            key, opts = 'I', ['I', 'H', 'J', 'K']
        else:
            continue
        opts = [str(v) for v in opts]
        en += (f' Checking the four options against this working, only {key} matches it, so {key} is the answer the '
               f'row asks for.')
        as_ += (f' চাৰিওটা বিকল্পৰ লগত এই কাম মিলাই চালে কেৱল {key} য়ে মিলি যায়, গতিকে শুদ্ধ উত্তৰ {key}।')
        q['options'] = [{'en': v, 'as': v} for v in opts]
        q['correct'] = opts.index(key)
        q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()

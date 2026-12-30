#!/usr/bin/env python3
"""Build alphabet-series explanations from the rule each row's own terms obey."""
import json
import re

AZ = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
L = 'ABCD'
qs = json.load(open('data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/alphabet-series/question-001.json', encoding='utf8'))
OUT = {}


def idx(c):
    return AZ.index(c) + 1


def ordn(n):
    suf = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f'{n}{suf}'


def fmt(k):
    return f'+{k}' if k <= 13 else f'-{26 - k}'


def jump(k):
    return f'+{k}' if k <= 13 else f'-{26 - k}'


def words(n, en=True):
    return str(n)


for i, q in enumerate(qs):
    en = q['q']['en']
    key = q['options'][q['correct']]['en'].strip()
    wrongs = [(j, o['en'].strip()) for j, o in enumerate(q['options']) if j != q['correct']]

    m = re.fullmatch(r'Which letter is midway between ([A-Z]) and ([A-Z]) in the alphabet\?', en)
    if m:
        a, b = m.group(1), m.group(2)
        ia, ib = idx(a), idx(b)
        mid = (ia + ib) // 2
        en_out = (f'{a} is the {ordn(ia)} letter and {b} the {ordn(ib)}, so the letter exactly in the middle is at position '
                  f'({ia} + {ib}) / 2 = {mid}, and the {mid}th letter is {key}. The other choices are off the middle: '
                  + '; '.join(f'option {L[j]} — {w} is the {ordn(idx(w))} letter' for j, w in wrongs)
                  + f'. Check: {a}({ia}) and {b}({ib}) are equally far from {key}({mid}), so option '
                    f'{L[q["correct"]]} is the one to mark.')
        as_out = (f'{a} হৈছে {ia}তম আৰু {b} হৈছে {ib}তম আখৰ, গতিকে ঠিক মাজৰ আখৰটো '
                  f'({ia} + {ib}) / 2 = {mid} নম্বৰ স্থানত, আৰু {mid}তম আখৰটো {key}। বাকী বাছনিবোৰ মাজৰ পৰা আঁতৰত: '
                  + '; '.join(f'বিকল্প {L[j]} — {w} হৈছে {idx(w)}তম আখৰ' for j, w in wrongs)
                  + f'। পৰীক্ষা: {a}({ia}) আৰু {b}({ib}) দুয়োটা {key}({mid}) ৰ পৰা সমান দূৰত, গতিকে '
                    f'{L[q["correct"]]} বাছনি কৰিব।')
        OUT[str(i)] = (en_out, as_out)
        continue

    terms = [t.strip() for t in re.fullmatch(r'Complete the series: (.+), \?', en).group(1).split(',')]
    letters = [idx(t[0]) for t in terms]
    nums = [int(t[1:]) for t in terms] if len(terms[0]) > 1 else None
    d = [(b - a) % 26 for a, b in zip(letters, letters[1:])]
    dd = [(b - a) % 26 for a, b in zip(d, d[1:])]

    if len(set(d)) == 1:
        step = d[0]
        kind = 'const'
        rule_en = (f'each term is {step} place{"s" if step != 1 else ""} after the one before it '
                   f'(a jump of {jump(step)})')
        rule_as = f'প্ৰতিটো আখৰ আগৰটোৰ পৰা {step} স্থান পিছত (জাঁপ {jump(step)})'
        nxt = (letters[-1] + step - 1) % 26 + 1
        step_next = step
    elif len(set(dd)) == 1:
        kind = 'grow'
        g = dd[0]
        step = d[-1]
        rule_en = (f'the jumps grow by {g} each time — {", ".join(fmt(x) for x in d)} — so the next jump is '
                   f'{d[-1] + g}')
        rule_as = (f'জাঁপবোৰ প্ৰতিবাৰ {g} কৈ বাঢ়ে — {", ".join(fmt(x) for x in d)} — গতিকে পৰৱৰ্তী জাঁপ '
                   f'{d[-1] + g}')
        step_next = (d[-1] + g) % 26
        nxt = (letters[-1] + step_next - 1) % 26 + 1
    else:
        kind = 'alt'
        step_next = d[len(d) % 2]
        rule_en = (f'the jumps alternate — {", ".join(fmt(x) for x in d)} — so the next jump is {step_next}')
        rule_as = f'জাঁপবোৰ পালি-পালি সলনি হয় — {", ".join(fmt(x) for x in d)} — গতিকে পৰৱৰ্তী জাঁপ {step_next}'
        nxt = (letters[-1] + step_next - 1) % 26 + 1

    if nums:
        nd = [b - a for a, b in zip(nums, nums[1:])]
        nstep = nd[0]
        nnext = nums[-1] + nstep
        rule_en += f'; the numbers move by {nstep} as well ({", ".join(str(x) for x in nums)})'
        rule_as += f'; সংখ্যাবোৰো {nstep} কৈ বাঢ়ে ({", ".join(str(x) for x in nums)})'
        tail_en = f'{terms[-1]} + {jump(step_next)} on the letter and + {nstep} on the number gives {key}'
        tail_as = f'{terms[-1]} ত জাঁপ {jump(step_next)} আৰু সংখ্যা + {nstep} দিলে {key} পোৱা যায়'

    why = []
    for j, w in wrongs:
        lw = idx(w[0])
        need = (lw - letters[-1]) % 26
        if nums:
            nw = int(w[1:])
            if lw == nxt:
                why.append(f'option {L[j]} — {w} keeps the right letter but the numbers would jump to {nw} '
                           f'instead of {nnext}')
            elif need == 0:
                why.append(f'option {L[j]} — {w} keeps the same letter {w[0]}, so the letter would not move at all')
            else:
                why.append(f'option {L[j]} — {w} would need a letter jump of {jump(need)} and a number of {nw}')
        else:
            why.append(f'option {L[j]} — {w} is the {ordn(lw)}, which would need a jump of {jump(need)}')
    why_as = []
    for j, w in wrongs:
        lw = idx(w[0])
        need = (lw - letters[-1]) % 26
        if nums:
            nw = int(w[1:])
            if lw == nxt:
                why_as.append(f'বিকল্প {L[j]} — {w} ৰ আখৰ শুদ্ধ কিন্তু সংখ্যা {nnext} ৰ সলনি {nw} হ\'ব লাগিল')
            elif need == 0:
                why_as.append(f'বিকল্প {L[j]} — {w} ত একেই আখৰ {w[0]} থাকে, অৰ্থাৎ আখৰ আগবাঢ়িয়েই নাযায়')
            else:
                why_as.append(f'বিকল্প {L[j]} — {w} ল\'বলৈ আখৰৰ জাঁপ {jump(need)} আৰু সংখ্যা {nw} লাগিলহেঁতেন')
        else:
            why_as.append(f'বিকল্প {L[j]} — {w} হৈছে {lw}তম, যাৰ বাবে জাঁপ {jump(need)} লাগিলহেঁতেন')

    pos_en = ', '.join(f'{t}({letters[k]})' for k, t in enumerate(terms))
    raw = letters[-1] + step_next
    land_en = (f'{letters[-1]} + {step_next} = {raw}, which runs past Z and wraps round to {nxt}, and that is {key}'
               if raw > 26 else f'{letters[-1]} + {step_next} = {nxt}, which is {key}')
    land_as = (f'{letters[-1]} + {step_next} = {raw}, Z ৰ পিছত ঘূৰি {nxt}, অৰ্থাৎ {key}'
               if raw > 26 else f'{letters[-1]} + {step_next} = {nxt}, অৰ্থাৎ {key}')
    if nums:
        land_en = (f'{letters[-1]} + {step_next} = {nxt}, the {ordn(nxt)} letter {AZ[nxt - 1]}, and the number '
                   f'{nums[-1]} + {nstep} = {nnext}, so the term is {key}')
        land_as = (f'{letters[-1]} + {step_next} = {nxt}, অৰ্থাৎ {nxt} নম্বৰ আখৰ {AZ[nxt - 1]}, আৰু সংখ্যা '
                   f'{nums[-1]} + {nstep} = {nnext}, গতিকে পদটো {key}')
    en_out = (f'Reading the terms as positions, {rule_en}. The last term {terms[-1]} is at {letters[-1]}, and '
              f'{land_en}. The other choices need a different step: '
              + '; '.join(why) + f'. Check: {pos_en}, {key}({nxt}) is the only choice that keeps the same rule, so '
              f'option {L[q["correct"]]} is the one to mark.')
    as_out = (f'আখৰবোৰ স্থান হিচাপে ল\'লে, {rule_as}। শেষৰ {terms[-1]} {letters[-1]} নম্বৰত, আৰু '
              f'{land_as}। বাকী বাছনিবোৰৰ বাবে আন জাঁপ লাগে: '
              + '; '.join(why_as) + f'। পৰীক্ষা: {pos_en}, নিয়ম ৰখা একমাত্ৰ বাছনি {key}({nxt}), গতিকে '
              f'{L[q["correct"]]} বাছনি কৰিব।')
    OUT[str(i)] = (en_out, as_out)

json.dump(OUT, open('audit/expl-as2-1362.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 1, 3, 20):
    print(i, '|', OUT[str(i)][0])
    print('   AS:', OUT[str(i)][1])

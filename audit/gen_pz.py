#!/usr/bin/env python3
"""Build puzzle explanations from the one arrangement the clues allow."""
import itertools
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_pz as V

qs = V.qs
PEOPLE = V.PEOPLE
L = 'ABCD'
OUT = {}


def solve(en):
    clues = re.findall(r'[A-F] lives [^.]*\.', en)
    fns = [V.parse_clue(c) for c in clues]
    for perm in itertools.permutations(range(1, 7)):
        a = dict(zip(PEOPLE, perm))
        if all(f(a) for f in fns):
            return a, clues
    raise SystemExit('unsolved')


for i, q in enumerate(qs):
    en = q['q']['en']
    quest = re.search(r'(Who|How many)[^?]*\?', en).group(0)
    a, clues = solve(en)
    at = {v: k for k, v in a.items()}
    order = [at[f] for f in range(1, 7)]
    key = q['options'][q['correct']]['en'].strip()
    wrongs = [(j, o['en'].strip()) for j, o in enumerate(q['options']) if j != q['correct']]

    m = re.fullmatch(r'Who lives on floor (\d)\?', quest)
    if m:
        n = int(m.group(1))
        spec_en = (f'{key} is on floor {n}, with {at[n + 1] if n < 6 else "no one"} just above and '
                   f'{at[n - 1] if n > 1 else "no one"} just below.')
        spec_as = (f'{key} {n} নম্বৰ মহলাত আছে, ওপৰত {at[n + 1] if n < 6 else "কোনো নাই"} আৰু তলত '
                   f'{at[n - 1] if n > 1 else "কোনো নাই"}।')
        wrong_en = [(j, f'"{w}" sits on floor {a[w] if w in a else "?"}') for j, w in wrongs]
        wrong_as = [(j, f'"{w}" {a[w] if w in a else "?"} নম্বৰ মহলাত আছে') for j, w in wrongs]
        fin_en = f'the only arrangement puts {key} on floor {n}'
        fin_as = f'একমাত্ৰ বিন্যাসত {key} {n} নম্বৰ মহলাত'
    else:
        m = re.fullmatch(r'Who lives immediately above ([A-F])\?', quest)
        if m:
            y = m.group(1)
            spec_en = (f'{y} is on floor {a[y]}, so the person directly above sits on floor {a[y] + 1}, and that is '
                       f'{key}.')
            spec_as = (f'{y} {a[y]} নম্বৰ মহলাত, গতিকে তাৰ ঠিক ওপৰৰ মহলা {a[y] + 1}, আৰু তাত {key} থাকে।')
            wrong_en = [(j, f'"{w}" is on floor {a[w] if w in a else "?"}') for j, w in wrongs]
            wrong_as = [(j, f'"{w}" {a[w] if w in a else "?"} নম্বৰ মহলাত') for j, w in wrongs]
            fin_en = f'{y} is on {a[y]} and {key} is the one on {a[y] + 1}'
            fin_as = f'{y} {a[y]} ত, {key} {a[y] + 1} ত'
        else:
            m = re.fullmatch(r'How many floors are there between ([A-F]) and ([A-F])\?', quest)
            x, y = m.group(1), m.group(2)
            gap = abs(a[x] - a[y]) - 1
            spec_en = (f'{x} is on floor {a[x]} and {y} on floor {a[y]}, so the floors in between number '
                       f'{abs(a[x] - a[y]) - 1}.')
            spec_as = (f'{x} {a[x]} নম্বৰ মহলাত আৰু {y} {a[y]} নম্বৰ মহলাত, গতিকে মাজত মহলা '
                       f'{abs(a[x] - a[y]) - 1} টা।')
            wrong_en = [(j, f'"{w}" would put {w} floor{"s" if w != "1" else ""} between them, but there '
                            f'{"" if gap == 1 else "are"} {gap}') for j, w in wrongs]
            wrong_as = [(j, f'"{w}" হ\'লে মাজত {w} টা মহলা লাগিলহেঁতেন, কিন্তু আছে {gap} টা') for j, w in wrongs]
            fin_en = f'floors {a[x]} and {a[y]} leave {gap} floors between them'
            fin_as = f'{a[x]} আৰু {a[y]} মহলাৰ মাজত {gap} টা মহলা'

    chain_en = ', '.join(f'{p} on {f}' for f, p in enumerate(order, 1))
    chain_as = ', '.join(f'{f} ত {p}' for f, p in enumerate(order, 1))
    en_out = (f'The clues fit only one line of floors, bottom to top: {chain_en}. {spec_en} '
              f'The other choices are out of place: {"; ".join(f"option {L[j]} — {t}" for j, t in wrong_en)}'
              f'. Check: {fin_en}, so option {L[q["correct"]]} is the one to mark.')
    as_out = (f'সূত্ৰবোৰ কেৱল এটা ক্ৰমত মিলে, তলৰ পৰা ওপৰলৈ: {chain_as}। {spec_as} '
              f'বাকী বাছনিবোৰ ঠাইত নাই: {"; ".join(f"বিকল্প {L[j]} — {t}" for j, t in wrong_as)}'
              f'। পৰীক্ষা: {fin_as}, গতিকে {L[q["correct"]]} বাছনি কৰিব।')
    OUT[str(i)] = (en_out, as_out)

json.dump(OUT, open('audit/expl-pz-1360.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 1, 4):
    print(i, '|', OUT[str(i)][0])
    print('   AS:', OUT[str(i)][1])

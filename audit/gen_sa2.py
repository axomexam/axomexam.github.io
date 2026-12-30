#!/usr/bin/env python3
"""Build seating explanations from the single row of seats the clues allow."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_sa2 as V

PEOPLE = V.PEOPLE
L = 'ABCD'
qs = json.load(open('/tmp/b1361.repaired.json', encoding='utf8'))
OUT = {}


def solve(en):
    sols = V.solve(en, 2)
    if not sols:
        raise SystemExit('no arrangement for: ' + en)
    return sols


for i, q in enumerate(qs):
    en = q['q']['en']
    quest = re.search(r'(Who|How many)[^?]*\?', en).group(0)
    ask, label = V.parse_question(quest)
    sols = solve(en)
    a = sols[0]
    at = {v: k for k, v in a.items()}
    line = [at[f] for f in range(1, 6)]
    key = q['options'][q['correct']]['en'].strip()
    wrongs = [(j, o['en'].strip()) for j, o in enumerate(q['options']) if j != q['correct']]

    m = re.fullmatch(r'Who sits (second|third|fourth) from the left\?', quest)
    if m:
        k = {'second': 2, 'third': 3, 'fourth': 4}[m.group(1)]
        spec_en = (f'{key} holds seat {k} from the left, with {at[k - 1] if k > 1 else "nothing"} on its left and '
                   f'{at[k + 1] if k < 5 else "nothing"} on its right.')
        spec_as = (f'{key} বাওঁফালৰ পৰা {k} নম্বৰ আসনত আছে, বাওঁহাতে '
                   f'{at[k - 1] if k > 1 else "কোনো নাই"} আৰু সোঁহাতে {at[k + 1] if k < 5 else "কোনো নাই"}।')
        wrong_en = [(j, f'"{w}" sits at seat {a[w] if w in a else "?"}') for j, w in wrongs]
        wrong_as = [(j, f'"{w}" {a[w] if w in a else "?"} নম্বৰ আসনত') for j, w in wrongs]
        fin_en = f'seat {k} from the left is {key}'
        fin_as = f'বাওঁফালৰ পৰা {k} নম্বৰ আসনত {key}'
    else:
        m = re.fullmatch(r'Who sits (immediately )?to the (left|right) of ([A-E])\?', quest)
        if m:
            side, y = m.group(2), m.group(3)
            d = -1 if side == 'left' else 1
            spec_en = (f'{y} sits at seat {a[y]}, so the seat immediately to its {side} is seat {a[y] + d}, and '
                       f'{key} takes it.')
            spec_as = (f'{y} {a[y]} নম্বৰ আসনত বহে, গতিকে তাৰ লগত লগত {("বাওঁ" if side == "left" else "সোঁ")}ফালৰ '
                       f'আসন {a[y] + d}, তাত {key} বহে।')
            wrong_en = [(j, f'"{w}" sits at seat {a[w] if w in a else "?"}') for j, w in wrongs]
            wrong_as = [(j, f'"{w}" {a[w] if w in a else "?"} নম্বৰ আসনত') for j, w in wrongs]
            fin_en = f'{y} is at {a[y]} and {key} is next to it at {a[y] + d}'
            fin_as = f'{y} {a[y]} ত, {key} তাৰ কাষতে {a[y] + d} ত'
        else:
            m = re.fullmatch(r'How many persons sit between ([A-E]) and ([A-E])\?', quest)
            x, y = m.group(1), m.group(2)
            gap = abs(a[x] - a[y]) - 1
            spec_en = (f'{x} sits at seat {a[x]} and {y} at seat {a[y]}, so the seats between them number '
                       f'{abs(a[x] - a[y]) - 1}.')
            spec_as = (f'{x} {a[x]} নম্বৰ আসনত আৰু {y} {a[y]} নম্বৰ আসনত, গতিকে মাজত আসন '
                       f'{abs(a[x] - a[y]) - 1} টা।')
            wrong_en = [(j, f'"{w}" would put {w} seat{"s" if w != "1" else ""} between them, but there '
                            f'{"" if gap == 1 else "are"} {gap}') for j, w in wrongs]
            wrong_as = [(j, f'"{w}" হ\'লে মাজত {w} টা আসন লাগিলহেঁতেন, কিন্তু আছে {gap} টা') for j, w in wrongs]
            fin_en = f'seats {a[x]} and {a[y]} leave {gap} seats between them'
            fin_as = f'{a[x]} আৰু {a[y]} আসনৰ মাজত {gap} টা আসন'

    def without(clue):
        rest = [c for c in re.findall(r'[A-E] sits [^.]*\.', en) if c != clue]
        return len(V.solve(' '.join(rest) + ' ' + quest, 2))

    en_clues = re.findall(r'[A-E] sits [^.]*\.', en)
    parts = [x.strip() for x in q['q']['as'].split('।') if x.strip()]
    as_clues = parts[1:1 + len(en_clues)]
    anchor_en = anchor_as = None
    for idx, c in enumerate(en_clues):
        if without(c) > len(sols):
            anchor_en = c
            if idx < len(as_clues):
                anchor_as = as_clues[idx] + '।'
            break

    if len(sols) == 1:
        head_en = f'The clues fit one row of seats, left to right: {" ".join(line)}.'
        head_as = f'সূত্ৰবোৰ কেৱল এটা শাৰীত মিলে, বাওঁৰ পৰা সোঁলৈ: {" ".join(line)}।'
    else:
        head_en = (f'The clues leave {len(sols)} possible rows; take {" ".join(line)} left to right, and every one of '
                   f'them seats the people the same way for this question.')
        head_as = (f'সূত্ৰবোৰে {len(sols)} টা শাৰী মানি লয়; {" ".join(line)} ধৰি লওঁ, আৰু এই প্ৰশ্নৰ বাবে আটাইবোৰতে '
                   f'একে লোক একে আসনতে পৰে।')
    anchor_sent_en = (f' The clue "{anchor_en}" is needed: without it the seats are no longer fixed.'
                      if anchor_en else '')
    anchor_sent_as = (f' "{anchor_as}" সূত্ৰটো প্ৰয়োজনীয়: ইয়াক বাদ দিলে আসনবোৰ নিৰ্দিষ্ট নাথাকে।'
                      if anchor_as else '')
    en_out = (f'{head_en} {spec_en}{anchor_sent_en} '
              f'The other choices are out of place: {"; ".join(f"option {L[j]} — {t}" for j, t in wrong_en)}. '
              f'Check: {fin_en}, so option {L[q["correct"]]} is the one to mark.')
    as_out = (f'{head_as} {spec_as}{anchor_sent_as} '
              f'বাকী বাছনিবোৰ ঠাইত নাই: {"; ".join(f"বিকল্প {L[j]} — {t}" for j, t in wrong_as)}। '
              f'পৰীক্ষা: {fin_as}, গতিকে {L[q["correct"]]} বাছনি কৰিব।')
    OUT[str(i)] = (en_out, as_out)

json.dump(OUT, open('audit/expl-sa2-1361.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 6, 15):
    print(i, '|', OUT[str(i)][0])
    print('   AS:', OUT[str(i)][1])

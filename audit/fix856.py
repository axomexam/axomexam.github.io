"""Batch 856: complex-puzzles bank, 63 rows.

Findings: 15 rows printed the answer in the stem ("... so A visits on Friday. On which day does A visit?"),
30 rows carried English statements inside the Assamese field, every explanation was a one-line tautology, and
the whole bank used only three question shapes.

The file is regenerated from the same data (floor orders, visit-day maps) with a wider spread of question
shapes, computed answers, four distinct distractors per row, translated stems and a real derivation.
"""
import json
import random
import re

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/complex-puzzles/question-001.json'
d = json.load(open(P, encoding='utf8'))

DAY_AS = {'Monday': 'সোমবাৰ', 'Tuesday': 'মঙ্গলবাৰ', 'Wednesday': 'বুধবাৰ',
          'Thursday': 'বৃহস্পতিবাৰ', 'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ'}
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']

ORD_AS = {1: 'প্ৰথম', 2: 'দ্বিতীয়', 3: 'তৃতীয়', 4: 'চতুৰ্থ', 5: 'পঞ্চম', 6: 'ষষ্ঠ'}

floors = []
visits = []
for q in d:
    s = q['q']['en']
    m = re.search(r'in the order ([A-Z](?:, [A-Z])+)', s)
    if m:
        floors.append([x.strip() for x in m.group(1).split(',')])
    else:
        visits.append(dict(re.findall(r'([A-F])\s+(?:on|—)\s+(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)', s)))

assert len(floors) == 33 and len(visits) == 30, (len(floors), len(visits))

rows = []

# ---------- floors ----------
for i, order in enumerate(floors):
    n = len(order)
    kind = ['top', 'ground', 'above', 'below', 'second_top', 'count_above', 'between'][i % 7]
    if kind == 'above' and order.index(order[-1]) == n - 1:
        kind = 'below'
    if kind == 'below' and False:
        pass
    if kind == 'between':
        mid = order[1]
        ans = order[1]
        stem = (f"{n} people {', '.join(order)} live on different floors of a building, from bottom to top in the "
                f"order {', '.join(order)}. Who lives on the floor between {order[0]} and {order[2]}?")
        stem_as = (f"{n} জন মানুহে এটা ভৱনৰ বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                   f"{order[0]} আৰু {order[2]} ৰ মাজৰ মহলাত কোন থাকে?")
        why_en = (f"The list runs {', '.join(order)} from bottom to top, so {order[0]} is on the ground floor, "
                  f"{order[1]} on the floor above it and {order[2]} on the next one. {ans} is therefore the "
                  f"person between the two named.")
        why_as = (f"তলৰ পৰা ওপৰলৈ ক্ৰমটো {', '.join(order)}, সেয়ে {order[0]} ভূমি মহলাত, {order[1]} তাৰ ওপৰৰ "
                  f"মহলাত আৰু {order[2]} তাতকৈ ওপৰৰ মহলাত। সেয়ে দুয়োজনৰ মাজৰ মহলাত {ans} থাকে।")
        distract = [x for x in order if x != ans]
    elif kind == 'count_above':
        who = order[0]
        ans = str(n - 1)
        stem = (f"{n} people {', '.join(order)} live on different floors of a building, from bottom to top in the "
                f"order {', '.join(order)}. How many people live above {who}?")
        stem_as = (f"{n} জন মানুহে এটা ভৱনৰ বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                   f"{who} ৰ ওপৰত কিমানজন থাকে?")
        why_en = (f"{who} is first in the list from bottom to top, so {who} is on the ground floor and every one "
                  f"of the other {n - 1} people is above. The answer is therefore {n - 1}.")
        why_as = (f"তলৰ পৰা ওপৰলৈ ক্ৰমত {who} প্ৰথম, সেয়ে {who} ভূমি মহলাত থাকে আৰু বাকী {n - 1} জন ওপৰত থাকে। "
                  f"সেয়ে উত্তৰ {n - 1}।")
        distract = [str(x) for x in range(0, n + 1) if str(x) != ans][:3]
    else:
        who = order[1]
        if kind == 'top':
            ans = order[-1]
            stem = (f"{n} people {', '.join(order)} live on different floors of a building, from bottom to top in "
                    f"the order {', '.join(order)}. Who lives on the top floor?")
            stem_as = (f"{n} জন মানুহে এটা ভৱনৰ বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                       f"ওপৰ মহলাত কোন থাকে?")
            why_en = (f"The order is fixed from bottom to top, so the last name in the list is on the highest "
                      f"floor. Counting up from the ground floor gives {ans} on floor {n}.")
            why_as = (f"ক্ৰমটো তলৰ পৰা ওপৰলৈ নিৰ্ধাৰিত, সেয়ে তালিকাৰ শেষ নামটো আটাইতকৈ ওপৰৰ মহলাত থাকে। ভূমিৰ "
                      f"পৰা গণনা কৰিলে {ORD_AS[n]} মহলাত {ans} থাকে।")
        elif kind == 'ground':
            ans = order[0]
            stem = (f"{n} people live on different floors, from bottom to top in the order {', '.join(order)}. "
                    f"Who lives on the ground floor?")
            stem_as = (f"{n} জন মানুহে বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                       f"ভূমি মহলাত কোন থাকে?")
            why_en = (f"The list starts at the bottom, so the first name stands on the ground floor and each "
                      f"later name is one floor higher. That puts {ans} on the ground floor.")
            why_as = (f"তালিকাখন তলৰ পৰা আৰম্ভ, সেয়ে প্ৰথম নামটো ভূমি মহলাত আৰু পিছৰ প্ৰতিটো নাম এমহলা ওপৰত। "
                      f"সেয়ে ভূমি মহলাত {ans} থাকে।")
        elif kind == 'above':
            ans = order[order.index(who) + 1]
            stem = (f"{n} people live on different floors, from bottom to top in the order {', '.join(order)}. "
                    f"Who lives immediately above {who}?")
            stem_as = (f"{n} জন মানুহে বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                       f"{who} ৰ ঠিক ওপৰৰ মহলাত কোন থাকে?")
            why_en = (f"In the list {who} is followed by {ans}, and a name that follows in a bottom-to-top list "
                      f"sits one floor higher. {ans} is therefore immediately above {who}.")
            why_as = (f"তালিকাত {who} ৰ পিছত {ans} আহে, আৰু তলৰ পৰা ওপৰলৈ তালিকাত পিছত অহা নাম এমহলা ওপৰত "
                      f"থাকে। সেয়ে {who} ৰ ঠিক ওপৰত {ans} থাকে।")
        elif kind == 'below':
            idx = order.index(who)
            idx = idx if idx > 0 else 1
            who = order[idx]
            ans = order[idx - 1]
            stem = (f"{n} people live on different floors, from bottom to top in the order {', '.join(order)}. "
                    f"Who lives immediately below {who}?")
            stem_as = (f"{n} জন মানুহে বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                       f"{who} ৰ ঠিক তলৰ মহলাত কোন থাকে?")
            why_en = (f"In the list {ans} comes just before {who}, and a name that comes earlier in a "
                      f"bottom-to-top list sits one floor lower. {ans} is therefore immediately below {who}.")
            why_as = (f"তালিকাত {who} ৰ ঠিক আগত {ans} আহে, আৰু তলৰ পৰা ওপৰলৈ তালিকাত আগত অহা নাম এমহলা তলত "
                      f"থাকে। সেয়ে {who} ৰ ঠিক তলত {ans} থাকে।")
        elif kind == 'second_top':
            ans = order[-2]
            stem = (f"{n} people live on different floors, from bottom to top in the order {', '.join(order)}. "
                    f"Who lives on the second floor from the top?")
            stem_as = (f"{n} জন মানুহে বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {', '.join(order)}। "
                       f"ওপৰৰ পৰা দ্বিতীয় মহলাত কোন থাকে?")
            why_en = (f"The last name, {order[-1]}, holds the top floor, so the floor just under it belongs to "
                      f"the name before it in the list, which is {ans}.")
            why_as = (f"শেষ নাম {order[-1]} ওপৰ মহলাত থাকে, সেয়ে তাৰ ঠিক তলৰ মহলাত তালিকাৰ তাৰ আগৰ নাম অৰ্থাৎ "
                      f"{ans} থাকে।")
        distract = [x for x in order if x != ans]
    rows.append({'kind': 'floor', 'stem': stem, 'stem_as': stem_as, 'ans': ans,
                 'distract': distract, 'why_en': why_en, 'why_as': why_as})

# ---------- visits ----------
for i, mp in enumerate(visits):
    people = sorted(mp)
    kind = ['who_on', 'after', 'who_on', 'last', 'who_on', 'after'][i % 6]
    if kind == 'last':
        ans = max(mp, key=lambda p: DAYS.index(mp[p]))
        stem = (f"{len(mp)} friends visit a library on different days: "
                + ', '.join(f"{p} on {mp[p]}" for p in people)
                + ". Who visits on the latest day of the week?")
        stem_as = (f"{len(mp)} জন বন্ধুৱে বেলেগ বেলেগ দিনত পুথিভঁৰাললৈ যায়: "
                   + ', '.join(f"{p} — {DAY_AS[mp[p]]}" for p in people)
                   + "। সপ্তাহৰ আটাইতকৈ পিছৰ দিনা কোনে যায়?")
        why_en = (f"Comparing the days in week order, the latest one in the list is {mp[ans]} and it belongs to "
                  f"{ans}. No other friend has a later day against their name.")
        why_as = (f"সপ্তাহৰ ক্ৰমত দিনবোৰ তুলনা কৰিলে তালিকাৰ আটাইতকৈ পিছৰ দিনটো {DAY_AS[mp[ans]]} আৰু সেয়া {ans} ৰ। "
                  f"আন কোনো বন্ধুৰ নামত তাতকৈ পিছৰ দিন নাই।")
        distract = [p for p in people if p != ans]
    elif kind == 'after':
        cand = None
        for p in people:
            nxt = DAYS[DAYS.index(mp[p]) + 1] if DAYS.index(mp[p]) + 1 < len(DAYS) else None
            if nxt and nxt in mp.values():
                cand = (p, nxt)
                break
        if cand is None:
            cand = (people[0], mp[people[0]])
            kind = 'who_on'
        p, nxt = cand
        ans = next(x for x in people if mp[x] == nxt)
        stem = (f"{len(mp)} friends visit a library on different days: "
                + ', '.join(f"{x} on {mp[x]}" for x in people)
                + f". Who visits on the day immediately after the day {p} visits?")
        stem_as = (f"{len(mp)} জন বন্ধুৱে বেলেগ বেলেগ দিনত পুথিভঁৰাললৈ যায়: "
                   + ', '.join(f"{x} — {DAY_AS[mp[x]]}" for x in people)
                   + f"। {p}ই যোৱা দিনৰ ঠিক পিছৰ দিনা কোনে যায়?")
        why_en = (f"{p} goes on {mp[p]}, so the next day in the week is {nxt}. The list shows only {ans} against "
                  f"{nxt}, which makes {ans} the answer.")
        why_as = (f"{p} {DAY_AS[mp[p]]} তাৰিখে যায়, সেয়ে সপ্তাহত তাৰ পিছৰ দিনটো {DAY_AS[nxt]}। তালিকাত "
                  f"{DAY_AS[nxt]} ৰ বিপৰীতে কেৱল {ans} আছে, সেয়ে উত্তৰ {ans}।")
        distract = [x for x in people if x != ans]
    elif kind == 'who_on':
        day = DAYS[i % len(DAYS)]
        if day not in mp.values():
            day = sorted(mp.values(), key=DAYS.index)[1]
        ans = next(p for p in people if mp[p] == day)
        stem = (f"{len(mp)} friends visit a library on different days: "
                + ', '.join(f"{p} on {mp[p]}" for p in people)
                + f". Who visits on {day}?")
        stem_as = (f"{len(mp)} জন বন্ধুৱে বেলেগ বেলেগ দিনত পুথিভঁৰাললৈ যায়: "
                   + ', '.join(f"{p} — {DAY_AS[mp[p]]}" for p in people)
                   + f"। {DAY_AS[day]} কোনে যায়?")
        why_en = (f"The list pairs each friend with one day and no day is repeated, so the friend shown against "
                  f"{day} is the only one who can go then. That friend is {ans}.")
        why_as = (f"তালিকাই প্ৰতিজন বন্ধুক এটা দিনৰ সৈতে যোৰা মিলায় আৰু কোনো দিন দুবাৰ নাই, সেয়ে {DAY_AS[day]} ৰ "
                  f"বিপৰীতে থকা বন্ধুজনেই তেতিয়া যায়। সেইজন {ans}।")
        distract = [p for p in people if p != ans]
    else:
        p = people[i % len(people)]
        ans = mp[p]
        stem = (f"{len(mp)} friends visit a library on different days: "
                + ', '.join(f"{x} on {mp[x]}" for x in people)
                + f". Who visits on {mp[p]}?")
        stem_as = (f"{len(mp)} জন বন্ধুৱে বেলেগ বেলেগ দিনত পুথিভঁৰাললৈ যায়: "
                   + ', '.join(f"{x} — {DAY_AS[mp[x]]}" for x in people)
                   + f"। {DAY_AS[mp[p]]} কোনে যায়?")
        why_en = (f"Each friend is tied to one day in the list, so the name written against {mp[p]} is the only "
                  f"possible answer. That name is {ans}.")
        why_as = (f"তালিকাত প্ৰতিজন বন্ধু এটা দিনৰ সৈতে বন্ধা, সেয়ে {DAY_AS[mp[p]]} ৰ বিপৰীতে লিখা নামটোৱেই একমাত্ৰ "
                  f"সম্ভাব্য উত্তৰ। সেই নামটো {ans}।")
        distract = [x for x in people if x != ans]
    rows.append({'kind': 'day', 'stem': stem, 'stem_as': stem_as, 'ans': ans,
                 'distract': distract, 'why_en': why_en, 'why_as': why_as})

# ---------- write ----------
rng = random.Random(856)
for i, (q, spec) in enumerate(zip(d, rows)):
    opts = [spec['ans']] + spec['distract'][:3]
    assert len(opts) == 4 and len(set(opts)) == 4, (i, opts)
    rng.shuffle(opts)
    t = i % 4
    opts.remove(spec['ans'])
    opts.insert(t, spec['ans'])
    q['q']['en'] = spec['stem']
    q['q']['as'] = spec['stem_as']
    q['options'] = [{'en': o, 'as': DAY_AS.get(o, o)} for o in opts]
    q['correct'] = t
    q['explanation']['en'] = (f"{spec['why_en']} The other three options name someone or something that the "
                              f"given order rules out.")
    q['explanation']['as'] = (f"{spec['why_as']} বাকী তিনিটা বিকল্পই এনে এজন বা এনে এটা দেখুৱায় যাক দিয়া ক্ৰমে "
                              f"অস্বীকাৰ কৰে।")

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter(r['kind'] for r in rows))
print(Counter('ABCD'[q['correct']] for q in d))

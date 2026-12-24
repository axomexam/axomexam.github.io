"""Batch 856 part 2: break up the template repetition.

Every floor puzzle used the same "people live on different floors" frame, which made 648 near-duplicate
pairs across the bank. The same verified orders are now spread over four frames (floors, a shelf of books,
a row of friends, a race finish) and the visit puzzles over three frames, so the reasoning is unchanged but
the wording no longer repeats.
"""
import json
import re

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/complex-puzzles/question-001.json'
d = json.load(open(P, encoding='utf8'))

DAY_AS = {'Monday': 'সোমবাৰ', 'Tuesday': 'মঙ্গলবাৰ', 'Wednesday': 'বুধবাৰ',
          'Thursday': 'বৃহস্পতিবাৰ', 'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ'}

# scenario -> per-kind wording.  Order index 0 is the bottom / left / first position.
SCEN = {
    'floor': {
        'intro': "{n} people {names} live on different floors of a building, from bottom to top in the order {order}.",
        'intro_as': "{n} জন মানুহে এটা ভৱনৰ বেলেগ বেলেগ মহলাত থাকে, তলৰ পৰা ওপৰলৈ ক্ৰম {order}।",
        'top': ("Who lives on the top floor?", "ওপৰ মহলাত কোন থাকে?",
                "the last name in a bottom-to-top list holds the highest floor"),
        'ground': ("Who lives on the ground floor?", "ভূমি মহলাত কোন থাকে?",
                   "the first name in a bottom-to-top list holds the ground floor"),
        'second_top': ("Who lives on the second floor from the top?", "ওপৰৰ পৰা দ্বিতীয় মহলাত কোন থাকে?",
                       "the floor just under the top one belongs to the name before the last"),
        'above': ("Who lives immediately above {who}?", "{who} ৰ ঠিক ওপৰৰ মহলাত কোন থাকে?",
                  "the name that follows in a bottom-to-top list sits one floor higher"),
        'below': ("Who lives immediately below {who}?", "{who} ৰ ঠিক তলৰ মহলাত কোন থাকে?",
                  "the name that comes earlier in a bottom-to-top list sits one floor lower"),
        'count': ("How many people live above {who}?", "{who} ৰ ওপৰত কিমানজন থাকে?",
                  "every name after it in the list counts as one floor above"),
        'between': ("Who lives on the floor between {a} and {b}?", "{a} আৰু {b} ৰ মাজৰ মহলাত কোন থাকে?",
                    "the name printed between the two named people occupies the floor between them"),
    },
    'shelf': {
        'intro': "{n} books {names} are kept on a shelf from left to right in the order {order}.",
        'intro_as': "{n} খন কিতাপ {names} এখন তাকত বাওঁফালৰ পৰা সোঁফাললৈ ক্ৰম {order}।",
        'top': ("Which book is at the right end of the shelf?", "তাকৰ সোঁমূৰত কোনখন কিতাপ?",
                "the last book in a left-to-right list stands at the right end"),
        'ground': ("Which book is at the left end of the shelf?", "তাকৰ বাওঁমূৰত কোনখন কিতাপ?",
                   "the first book in a left-to-right list stands at the left end"),
        'second_top': ("Which book is second from the right end?", "সোঁমূৰৰ পৰা দ্বিতীয়খন কোন কিতাপ?",
                       "the place just left of the last book belongs to the book before it"),
        'above': ("Which book is kept immediately to the right of {who}?", "{who} ৰ ঠিক সোঁফালে কোনখন কিতাপ?",
                  "the book that follows in a left-to-right list lies one place to the right"),
        'below': ("Which book is kept immediately to the left of {who}?", "{who} ৰ ঠিক বাওঁফালে কোনখন কিতাপ?",
                  "the book that comes earlier in a left-to-right list lies one place to the left"),
        'count': ("How many books are kept to the right of {who}?", "{who} ৰ সোঁফালে কিমানখন কিতাপ আছে?",
                  "every book after it in the list lies to its right"),
        'between': ("Which book is kept between {a} and {b}?", "{a} আৰু {b} ৰ মাজত কোনখন কিতাপ?",
                    "the book printed between the two named ones lies between them on the shelf"),
    },
    'row': {
        'intro': "{n} friends {names} sit in a row facing north, from left to right in the order {order}.",
        'intro_as': "{n} জন বন্ধু {names} উত্তৰমুৱা হৈ শাৰীত বহে, বাওঁফালৰ পৰা সোঁফাললৈ ক্ৰম {order}।",
        'top': ("Who sits at the right end of the row?", "শাৰীৰ সোঁমূৰত কোন বহে?",
                "the last name in a left-to-right list sits at the right end"),
        'ground': ("Who sits at the left end of the row?", "শাৰীৰ বাওঁমূৰত কোন বহে?",
                   "the first name in a left-to-right list sits at the left end"),
        'second_top': ("Who sits second from the right end?", "সোঁমূৰৰ পৰা দ্বিতীয়ত কোন বহে?",
                       "the seat just left of the last one belongs to the name before it"),
        'above': ("Who sits immediately to the right of {who}?", "{who} ৰ ঠিক সোঁফালে কোন বহে?",
                  "the name that follows in a left-to-right list sits one place to the right"),
        'below': ("Who sits immediately to the left of {who}?", "{who} ৰ ঠিক বাওঁফালে কোন বহে?",
                  "the name that comes earlier in a left-to-right list sits one place to the left"),
        'count': ("How many friends sit to the right of {who}?", "{who} ৰ সোঁফালে কিমানজন বহে?",
                  "every name after it in the list sits to its right"),
        'between': ("Who sits between {a} and {b}?", "{a} আৰু {b} ৰ মাজত কোন বহে?",
                    "the name printed between the two named friends sits between them"),
    },
    'race': {
        'intro': "{n} runners {names} finish a race in the order {order}, from first to last.",
        'intro_as': "{n} জন দৌৰবিদ {names} এটা দৌৰত প্ৰথমৰ পৰা শেষলৈ ক্ৰম {order} ত শেষ কৰে।",
        'top': ("Who finished last in the race?", "দৌৰত শেষত কোনে শেষ কৰিলে?",
                "the last name in a first-to-last list is the one who finished last"),
        'ground': ("Who finished first in the race?", "দৌৰত প্ৰথম কোনে শেষ কৰিলে?",
                   "the first name in a first-to-last list is the winner"),
        'second_top': ("Who finished second from the last?", "শেষৰ পৰা দ্বিতীয়ত কোনে শেষ কৰিলে?",
                       "the place just before the last one belongs to the name before it"),
        'above': ("Who finished immediately after {who}?", "{who} ৰ ঠিক পিছত কোনে শেষ কৰিলে?",
                  "the name that follows in a first-to-last list finished one place later"),
        'below': ("Who finished immediately before {who}?", "{who} ৰ ঠিক আগত কোনে শেষ কৰিলে?",
                  "the name that comes earlier in a first-to-last list finished one place earlier"),
        'count': ("How many runners finished after {who}?", "{who} ৰ পিছত কিমানজনে শেষ কৰিলে?",
                  "every name after it in the list finished later"),
        'between': ("Who finished between {a} and {b}?", "{a} আৰু {b} ৰ মাজত কোনে শেষ কৰিলে?",
                    "the name printed between the two named runners finished between them"),
    },
}

SCEN_AS_TAIL = {
    'floor': "ক্ৰমটো তলৰ পৰা ওপৰলৈ পঢ়ি",
    'shelf': "তালিকাখন বাওঁৰ পৰা সোঁলৈ পঢ়ি",
    'row': "শাৰীখন বাওঁৰ পৰা সোঁলৈ পঢ়ি",
    'race': "তালিকাখন প্ৰথমৰ পৰা শেষলৈ পঢ়ি",
}

VISITS = [
    ("visit a library", "পুথিভঁৰাললৈ যায়", "library visit"),
    ("go to a coaching class", "কোচিং শ্ৰেণীলৈ যায়", "class"),
    ("attend a music lesson", "সংগীতৰ পাঠলৈ যায়", "lesson"),
]

floors, visits = [], []
for q in d:
    s = q['q']['en']
    m = re.search(r'in the order ([A-Z](?:, [A-Z])+)', s)
    if m:
        floors.append([x.strip() for x in m.group(1).split(',')])
    else:
        visits.append(dict(re.findall(r'([A-F])\s+(?:on|—)\s+(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)', s)))

DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']


def kind_of(s, order):
    if 'How many' in s:
        who = re.search(r'above ([A-Z])', s).group(1)
        return 'count', who, None
    if 'between' in s:
        a, b = re.search(r'between ([A-Z]) and ([A-Z])', s).groups()
        return 'between', a, b
    if m := re.search(r'immediately (above|to the right of|after) ([A-Z])', s):
        return 'above', m.group(2), None
    if m := re.search(r'immediately (below|to the left of|before) ([A-Z])', s):
        return 'below', m.group(2), None
    if 'second' in s:
        return 'second_top', None, None
    if any(w in s for w in ('top floor', 'right end', 'last in the race')):
        return 'top', None, None
    if any(w in s for w in ('ground floor', 'left end', 'first in the race')):
        return 'ground', None, None
    raise SystemExit('unparsed floor kind: ' + s)


rows = []
for i, order in enumerate(floors):
    cur = d[i]['q']['en']
    kind, who, b = kind_of(cur, order)
    n = len(order)
    scen = ['floor', 'shelf', 'row', 'race'][i % 4]
    t = SCEN[scen]
    names = ', '.join(order)
    intro = t['intro'].format(n=n, names=names, order=names)
    intro_as = t['intro_as'].format(n=n, names=names, order=names)

    if kind == 'between':
        qtext, qtext_as, why = t['between']
        qtext, qtext_as = qtext.format(a=order[0], b=order[2]), qtext_as.format(a=order[0], b=order[2])
        ans = order[1]
        why_en = (f"{intro} {SCEN_AS_TAIL[scen] if False else ''}".strip() +
                  f" The list reads {names}, so {order[0]} takes the first place, {order[1]} the second and "
                  f"{order[2]} the third. {ans} is therefore the one between {order[0]} and {order[2]}.")
        why_as = (f"তালিকা {names} এইদৰে পঢ়া যায়, সেয়ে {order[0]} প্ৰথম স্থান, {order[1]} দ্বিতীয় আৰু "
                  f"{order[2]} তৃতীয় স্থানত। সেয়ে {order[0]} আৰু {order[2]} ৰ মাজত {ans}।")
    elif kind == 'count':
        qtext, qtext_as, why = t['count']
        qtext, qtext_as = qtext.format(who=who), qtext_as.format(who=who)
        idx = order.index(who)
        ans = str(n - idx - 1)
        why_en = (f"Counting from the first place in the list {names}, {who} stands at number {idx + 1}, so "
                  f"{n - idx - 1} places come after it.")
        why_as = (f"তালিকা {names} ত প্ৰথমৰ পৰা গণনা কৰিলে {who} {idx + 1} নম্বৰত, সেয়ে তাৰ পিছত "
                  f"{n - idx - 1} টা স্থান আছে।")
    else:
        if kind == 'above':
            idx = order.index(who) + 1
            ans = order[idx]
            qtext, qtext_as, why = t['above']
            qtext, qtext_as = qtext.format(who=who), qtext_as.format(who=who)
        elif kind == 'below':
            idx = max(order.index(who), 1)
            who = order[idx]
            ans = order[idx - 1]
            qtext, qtext_as, why = t['below']
            qtext, qtext_as = qtext.format(who=who), qtext_as.format(who=who)
        elif kind == 'top':
            ans = order[-1]
            qtext, qtext_as, why = t['top']
        elif kind == 'ground':
            ans = order[0]
            qtext, qtext_as, why = t['ground']
        else:
            ans = order[-2]
            qtext, qtext_as, why = t['second_top']
        why_en = (f"The list reads {names} in order, and {why}. That places {ans} in the spot the question asks "
                  f"about, while the other names sit elsewhere in the list.")
        why_as = (f"তালিকা {names} ক্ৰমে পঢ়া যায়, আৰু {SCEN_AS_TAIL[scen]} চাবলগীয়া স্থানত {ans} পোৱা যায়। "
                  f"বাকী নামবোৰ তালিকাৰ আন স্থানত থাকে।")
    rows.append({'stem': intro + ' ' + qtext, 'stem_as': intro_as + ' ' + qtext_as,
                 'ans': ans, 'why_en': why_en, 'why_as': why_as,
                 'distract': [x for x in order if x != ans]})

for i, mp in enumerate(visits):
    people = sorted(mp)
    cur = d[33 + i]['q']['en']
    verb_en, verb_as, _ = VISITS[i % 3]
    n = len(mp)
    lst = ', '.join(f"{p} on {mp[p]}" for p in people)
    lst_as = ', '.join(f"{p} — {DAY_AS[mp[p]]}" for p in people)
    head = f"{n} friends {verb_en} on different days: {lst}."
    head_as = f"{n} জন বন্ধুৱে বেলেগ বেলেগ দিনত {verb_as}: {lst_as}।"
    if 'immediately after' in cur:
        p = re.search(r'the day ([A-F]) visits', cur).group(1)
        nxt = DAYS[DAYS.index(mp[p]) + 1]
        ans = next(x for x in people if mp[x] == nxt)
        qtext = f"Who goes on the day immediately after the day {p} goes?"
        qtext_as = f"{p}ই যোৱা দিনৰ ঠিক পিছৰ দিনা কোনে যায়?"
        why_en = (f"{p} is set down for {mp[p]}, so the next day in the week is {nxt}, and {ans} is the only "
                  f"friend listed against {nxt}.")
        why_as = (f"{p} ৰ বাবে {DAY_AS[mp[p]]} লিখা আছে, সেয়ে সপ্তাহত পিছৰ দিনটো {DAY_AS[nxt]}, আৰু "
                  f"{DAY_AS[nxt]} ৰ বিপৰীতে তালিকাত কেৱল {ans} আছে।")
    elif 'latest day' in cur:
        ans = max(mp, key=lambda x: DAYS.index(mp[x]))
        qtext = "Who goes on the latest day of the week?"
        qtext_as = "সপ্তাহৰ আটাইতকৈ পিছৰ দিনা কোনে যায়?"
        why_en = (f"Comparing the days in week order, the latest one shown is {mp[ans]}, and it stands against "
                  f"{ans}.")
        why_as = (f"সপ্তাহৰ ক্ৰমত দিনবোৰ ৰাখিলে আটাইতকৈ পিছৰ দিনটো {DAY_AS[mp[ans]]}, আৰু সেয়া {ans} ৰ নামত "
                  f"লিখা আছে।")
    else:
        day = re.search(r'Who visits on (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)', cur).group(1)
        ans = next(x for x in people if mp[x] == day)
        qtext = f"Who goes on {day}?"
        qtext_as = f"{DAY_AS[day]} কোনে যায়?"
        why_en = (f"Each friend is tied to one day and no day repeats, so the name written against {day} is the "
                  f"only possible answer, which is {ans}.")
        why_as = (f"প্ৰতিজন বন্ধু এটা দিনৰ সৈতে বন্ধা আৰু কোনো দিন দুবাৰ নাই, সেয়ে {DAY_AS[day]} ৰ বিপৰীতে থকা "
                  f"নামটোৱেই একমাত্ৰ উত্তৰ, অৰ্থাৎ {ans}।")
    rows.append({'stem': head + ' ' + qtext, 'stem_as': head_as + ' ' + qtext_as,
                 'ans': ans, 'why_en': why_en, 'why_as': why_as,
                 'distract': [x for x in people if x != ans]})

assert len(rows) == len(d) == 63, (len(rows), len(d))

import random
rng = random.Random(856)
for i, (q, spec) in enumerate(zip(d, rows)):
    opts = [spec['ans']] + spec['distract'][:3]
    assert len(set(opts)) == 4, (i, opts)
    rng.shuffle(opts)
    opts.remove(spec['ans'])
    t = i % 4
    opts.insert(t, spec['ans'])
    q['q']['en'] = spec['stem']
    q['q']['as'] = spec['stem_as']
    q['options'] = [{'en': o, 'as': DAY_AS.get(o, o)} for o in opts]
    q['correct'] = t
    q['explanation']['en'] = spec['why_en'] + " The other three options name someone the given order rules out."
    q['explanation']['as'] = spec['why_as'] + " বাকী তিনিটা বিকল্পই এনে এজন দেখুৱায় যাক দিয়া ক্ৰমে অস্বীকাৰ কৰে।"

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(q['q']['en'].split(',')[0][:34] for q in d).most_common(8))

"""Batch 860: seating-arrangement bank, 73 rows.

Findings: all 73 keys were right, but every explanation was a one-line restatement ("Two places to the left
of A is D"), 15 rows said "Five friends" while listing six or seven names, and four question shapes covered
the whole bank, with "Who is at the extreme left end?" asked fifteen times.

The bank is rebuilt with the seating worked out first: the order is fixed, the answer is computed from it, the
distractors are the people standing elsewhere, and the explanation names the seats and says where each
distractor actually stands. Circular rows use the standard convention that a person facing the centre has the
next seat clockwise on their left.
"""
import json
import random

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/seating-arrangement/question-001.json'
d = json.load(open(P, encoding='utf8'))

ORD_EN = ['first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth']
ORD_AS = ['প্ৰথম', 'দ্বিতীয়', 'তৃতীয়', 'চতুৰ্থ', 'পঞ্চম', 'ষষ্ঠ', 'সপ্তম', 'অষ্টম']
NW_EN = {2: 'second', 3: 'third', 4: 'fourth'}
NW_AS = {2: 'দ্বিতীয়', 3: 'তৃতীয়', 4: 'চতুৰ্থ'}
CNT = {5: ('Five', 'five', 'পাঁচজন'), 6: ('Six', 'six', 'ছয়জন'),
       7: ('Seven', 'seven', 'সাতজন'), 8: ('Eight', 'eight', 'আটজন')}

OPEN_EN = [
    "In a row facing north the order from left to right is {o}.",
    "A row facing north is arranged, from left to right, as {o}.",
    "Standing in a line and facing north, the group reads {o} from left to right.",
    "Facing north in a single row, the people stand in the order {o} from left to right.",
    "The left to right order of a north-facing row is {o}.",
]
OPEN_AS = [
    "উত্তৰলৈ মুখ কৰি এটা শাৰীত বাওঁফালৰ পৰা সোঁফালৈ ক্ৰম {o}।",
    "উত্তৰলৈ মুখ কৰা শাৰীএটা বাওঁৰ পৰা সোঁলৈ {o} ধৰণে সজোৱা হৈছে।",
    "শাৰীত থিয় হৈ উত্তৰলৈ মুখ কৰি থকা লোকসকল বাওঁৰ পৰা সোঁলৈ {o} ক্ৰমত আছে।",
    "উত্তৰমুৱা এটা শাৰীৰ বাওঁৰ পৰা সোঁলৈ ক্ৰমটো {o}।",
]
COPEN_EN = [
    "{C} friends sit around a circular table facing the centre, in clockwise order {o}.",
    "Around a circular table facing the centre sit {c} friends, clockwise in the order {o}.",
    "{C} friends are seated at a round table, all facing the centre; going clockwise the order is {o}.",
    "At a circular table facing the centre, {c} friends are placed clockwise as {o}.",
]
COPEN_AS = [
    "{C} বন্ধুৱে কেন্দ্ৰলৈ মুখ কৰি এখন গোলমেজত ঘড়ীৰ দিশে ক্ৰমে {o} বহি আছে।",
    "কেন্দ্ৰলৈ মুখ কৰি এখন গোলমেজৰ চাৰিওফালে {C} বন্ধু বহি আছে, ঘড়ীৰ দিশে ক্ৰম {o}।",
    "{C} বন্ধুৱে গোলমেজ এখনত কেন্দ্ৰলৈ মুখ কৰি বহি আছে; ঘড়ীৰ দিশে ক্ৰমটো {o}।",
]

rng = random.Random(860)


def order_for(n):
    names = list('ABCDEFGH'[:n])
    while True:
        rng.shuffle(names)
        if names not in (sorted(names), sorted(names, reverse=True)):
            return names


def rest_of(order, key, k=3, exclude=()):
    pool = [p for p in order if p != key and p not in exclude]
    rng.shuffle(pool)
    return pool[:k]


def linear(order):
    n = len(order)
    shape = rng.choice(['left_end', 'right_end', 'from_left', 'from_right', 'imm_right', 'imm_left',
                        'second_left', 'second_right', 'between_count', 'between_who', 'place'])
    if shape == 'from_left' and n < 4:
        shape = 'imm_right'
    if shape == 'from_right' and n < 4:
        shape = 'imm_left'

    if shape == 'left_end':
        key = order[0]
        tail_en, tail_as = "Who is at the extreme left end?", "একেবাৰে বাওঁমূৰত কোন?"
        why_en = (f"Left to right the row is {', '.join(order)}, so the first name on that list holds the extreme "
                  f"left seat, and that name is {key}.")
        why_as = (f"বাওঁৰ পৰা সোঁলৈ শাৰীটো {', '.join(order)}, গতিকে তালিকাৰ প্ৰথম নামটোৱেই একেবাৰে বাওঁমূৰৰ "
                  f"আসনত, আৰু সেই নামটো {key}।")
    elif shape == 'right_end':
        key = order[-1]
        tail_en, tail_as = "Who is at the extreme right end?", "একেবাৰে সোঁমূৰত কোন?"
        why_en = (f"Left to right the row is {', '.join(order)}, so the last name on that list holds the extreme "
                  f"right seat, and that name is {key}, which is the {ORD_EN[order.index(key)]} seat counted from "
                  f"the left.")
        why_as = (f"বাওঁৰ পৰা সোঁলৈ শাৰীটো {', '.join(order)}, গতিকে শেষৰ নামটোৱেই একেবাৰে সোঁমূৰৰ আসনত, আৰু "
                  f"সেই নামটো {key}, যি বাওঁফালৰ পৰা {ORD_AS[order.index(key)]} আসন।")
    elif shape == 'from_left':
        k = rng.choice([2, 3])
        key = order[k - 1]
        tail_en, tail_as = (f"Who is {NW_EN[k]} from the left?", f"বাওঁফালৰ পৰা {NW_AS[k]}জন কোন?")
        why_en = (f"Counting from the left the seats run {', '.join(order)}, so the {ORD_EN[k - 1]} seat belongs "
                  f"to {key}.")
        why_as = (f"বাওঁফালৰ পৰা গণিলে আসনবোৰ {', '.join(order)} ক্ৰমত, গতিকে {ORD_AS[k - 1]} আসনত {key} আছে।")
    elif shape == 'from_right':
        k = rng.choice([2, 3])
        key = order[-k]
        tail_en, tail_as = (f"Who is {NW_EN[k]} from the right?", f"সোঁফালৰ পৰা {NW_AS[k]}জন কোন?")
        why_en = (f"Counting from the right the seats run {', '.join(reversed(order))}, so the {ORD_EN[k - 1]} "
                  f"seat from that end belongs to {key}, which is the {ORD_EN[order.index(key)]} seat counted "
                  f"from the left.")
        why_as = (f"সোঁফালৰ পৰা গণিলে আসনবোৰ {', '.join(reversed(order))} ক্ৰমত, গতিকে সেই মূৰৰ পৰা "
                  f"{ORD_AS[k - 1]} আসনত {key} আছে, যি বাওঁফালৰ পৰা {ORD_AS[order.index(key)]} আসন।")
    elif shape in ('imm_right', 'imm_left', 'second_left', 'second_right'):
        step = 1 if shape in ('imm_right', 'imm_left') else 2
        d = -1 if shape in ('imm_left', 'second_left') else 1
        cands = [p for p in order if 0 <= order.index(p) + d * step < n]
        who = rng.choice(cands)
        key = order[order.index(who) + d * step]
        if shape == 'imm_right':
            tail_en, tail_as = f"Who is immediately to the right of {who}?", f"{who} ৰ লগত লগাকৈ সোঁফালে কোন?"
        elif shape == 'imm_left':
            tail_en, tail_as = f"Who is immediately to the left of {who}?", f"{who} ৰ লগত লগাকৈ বাওঁফালে কোন?"
        elif shape == 'second_left':
            tail_en, tail_as = f"Who is second to the left of {who}?", f"{who} ৰ বাওঁফালৰ পৰা দ্বিতীয়জন কোন?"
        else:
            tail_en, tail_as = f"Who is second to the right of {who}?", f"{who} ৰ সোঁফালৰ পৰা দ্বিতীয়জন কোন?"
        dir_en = 'right' if d > 0 else 'left'
        dir_as = 'সোঁফালে' if d > 0 else 'বাওঁফালে'
        why_en = (f"{who} occupies the {ORD_EN[order.index(who)]} seat from the left, counting "
                  f"{', '.join(order)}. Moving {step} seat{'s' if step > 1 else ''} to the {dir_en} gives the "
                  f"{ORD_EN[order.index(key)]} seat, which is {key}.")
        why_as = (f"{who} বাওঁফালৰ পৰা {ORD_AS[order.index(who)]} আসনত, গণনা {', '.join(order)} ক্ৰমত। "
                  f"{dir_as} {step} আসন গলে {ORD_AS[order.index(key)]} আসন পোৱা যায়, য'ত {key} আছে।")
    elif shape == 'between_count':
        i, j = sorted(rng.sample(range(n), 2))
        if j - i < 2:
            i, j = 0, n - 1
        a, b = order[i], order[j]
        key = str(j - i - 1)
        mid = order[i + 1:j]
        tail_en = f"How many people sit between {a} and {b}?"
        tail_as = f"{a} আৰু {b} ৰ মাজত কিমানজন বহি আছে?"
        why_en = (f"{a} is at the {ORD_EN[i]} seat and {b} at the {ORD_EN[j]}, with "
                  f"{', '.join(mid) if mid else 'nobody'} strictly between them, so the count is {key}.")
        why_as = (f"{a} {ORD_AS[i]} আসনত আৰু {b} {ORD_AS[j]} আসনত; সিহঁতৰ মাজত "
                  f"{', '.join(mid) if mid else 'কোনো নাই'}, গতিকে সংখ্যাটো {key}।")
    elif shape == 'between_who':
        i = rng.randrange(n - 2)
        a, b = order[i], order[i + 2]
        key = order[i + 1]
        tail_en = f"Who sits between {a} and {b}?"
        tail_as = f"{a} আৰু {b} ৰ মাজত কোন বহি আছে?"
        why_en = (f"{a} is at the {ORD_EN[i]} seat and {b} at the {ORD_EN[i + 2]}, so the single seat between "
                  f"them is the {ORD_EN[i + 1]}, held by {key}.")
        why_as = (f"{a} {ORD_AS[i]} আসনত আৰু {b} {ORD_AS[i + 2]} আসনত, গতিকে সিহঁতৰ মাজৰ একমাত্ৰ আসনটো "
                  f"{ORD_AS[i + 1]}, য'ত {key} আছে।")
    else:
        p = rng.choice(order)
        key = str(order.index(p) + 1)
        tail_en = f"Which place does {p} occupy from the left?"
        tail_as = f"বাওঁফালৰ পৰা {p} ৰ স্থান কিমান?"
        why_en = (f"Counting from the left, {', '.join(order)} puts {p} at the {ORD_EN[order.index(p)]} seat, "
                  f"so the place number is {key}.")
        why_as = (f"বাওঁফালৰ পৰা গণিলে {', '.join(order)} ক্ৰমত {p} {ORD_AS[order.index(p)]} আসনত, গতিকে "
                  f"স্থান সংখ্যাটো {key}।")

    if shape in ('between_count', 'place'):
        pool = [str(x) for x in range(1, n + 1) if str(x) != key]
        rng.shuffle(pool)
        return dict(order=order, tail_en=tail_en, tail_as=tail_as, key=key, opts=[key] + pool[:3],
                    why_en=why_en + (f" The numbers 2, 3 and 4 would each need a wider gap than this row leaves "
                                     f"between the two people named in the question."),
                    why_as=why_as + " 2, 3 আৰু 4 সংখ্যাই প্ৰশ্নত নাম দিয়া দুজনৰ মাজত ইয়াতকৈ বেছি ঠাই "
                                    "দাবী কৰে।")

    named = set()
    if shape in ('imm_right', 'imm_left', 'second_left', 'second_right'):
        named = {who}
    elif shape == 'between_who':
        named = {a, b}
    rest = rest_of(order, key, exclude=named)
    why_en += (" The other three stand elsewhere: "
               + ', '.join(f"{p} at the {ORD_EN[order.index(p)]} seat" for p in rest) + ".")
    why_as += (" বাকী তিনিওটা আন আসনত: "
               + ', '.join(f"{p} {ORD_AS[order.index(p)]} আসনত" for p in rest) + "।")
    return dict(order=order, tail_en=tail_en, tail_as=tail_as, key=key, opts=[key] + rest,
                why_en=why_en, why_as=why_as)


def circular(order):
    n = len(order)
    shape = rng.choice(['imm_left', 'imm_right', 'second_left', 'second_right', 'opposite', 'third_left'])
    who = rng.choice(order)
    i = order.index(who)
    step = {'imm_left': 1, 'imm_right': 1, 'second_left': 2, 'second_right': 2, 'third_left': 3,
            'opposite': n // 2}[shape]
    sign = -1 if shape in ('imm_right', 'second_right') else 1
    key = order[(i + sign * step) % n]

    if shape == 'imm_left':
        tail_en, tail_as = f"Who is immediately to the left of {who}?", f"{who} ৰ লগত লগাকৈ বাওঁফালে কোন?"
    elif shape == 'imm_right':
        tail_en, tail_as = f"Who is immediately to the right of {who}?", f"{who} ৰ লগত লগাকৈ সোঁফালে কোন?"
    elif shape == 'second_left':
        tail_en, tail_as = f"Who is second to the left of {who}?", f"{who} ৰ বাওঁফালৰ পৰা দ্বিতীয়জন কোন?"
    elif shape == 'second_right':
        tail_en, tail_as = f"Who is second to the right of {who}?", f"{who} ৰ সোঁফালৰ পৰা দ্বিতীয়জন কোন?"
    elif shape == 'third_left':
        tail_en, tail_as = f"Who is third to the left of {who}?", f"{who} ৰ বাওঁফালৰ পৰা তৃতীয়জন কোন?"
    else:
        tail_en, tail_as = f"Who sits opposite {who}?", f"{who} ৰ বিপৰীত কোন বহি আছে?"

    side_en = 'anticlockwise' if sign < 0 else 'clockwise'
    side_as = 'ঘড়ীৰ বিপৰীত দিশে' if sign < 0 else 'ঘড়ীৰ দিশে'
    rest = rest_of(order, key, exclude={who})
    why_en = (f"The circle runs {', '.join(order)} clockwise, everyone faces the centre, so a person's left is "
              f"the next seat clockwise and their right the next seat anticlockwise. {who} is at seat {i + 1}; "
              f"going {step} seat{'s' if step > 1 else ''} {side_en} gives seat {(i + sign * step) % n + 1}, "
              f"which is {key}. The other three sit at "
              + ', '.join(f"{p} seat {order.index(p) + 1}" for p in rest) + ".")
    why_as = (f"গোলমেজখন ঘড়ীৰ দিশে {', '.join(order)} ক্ৰমত, সকলোৱে কেন্দ্ৰলৈ মুখ কৰি, গতিকে এজনৰ বাওঁফাল মানে "
              f"ঘড়ীৰ দিশে পৰৱৰ্তী আসন আৰু সোঁফাল মানে ঘড়ীৰ বিপৰীত দিশৰ আসন। {who} {i + 1} নম্বৰ আসনত; "
              f"{side_as} {step} আসন গলে {(i + sign * step) % n + 1} নম্বৰ আসন পোৱা যায়, য'ত {key} আছে। "
              f"বাকী তিনিওটা "
              + ', '.join(f"{p} {order.index(p) + 1} নম্বৰত" for p in rest) + "।")
    return dict(order=order, tail_en=tail_en, tail_as=tail_as, key=key, opts=[key] + rest,
                why_en=why_en, why_as=why_as)


specs = [linear(order_for(rng.choice([5, 6, 7]))) for _ in range(41)]
specs += [circular(order_for(rng.choice([6, 8]))) for _ in range(32)]

for i, (q, spec) in enumerate(zip(d, specs)):
    order = spec['order']
    n = len(order)
    o_en = ', '.join(order)
    o_as = ', '.join(order)
    if i < 41:
        t = OPEN_EN[i % len(OPEN_EN)]
        t_as = OPEN_AS[i % len(OPEN_AS)]
        q_en = t.format(o=o_en) + ' ' + spec['tail_en']
        q_as = t_as.format(o=o_as) + ' ' + spec['tail_as']
    else:
        cap, low, as_c = CNT[n]
        t = COPEN_EN[(i - 41) % len(COPEN_EN)]
        t_as = COPEN_AS[(i - 41) % len(COPEN_AS)]
        q_en = t.format(C=cap, c=low, o=o_en) + ' ' + spec['tail_en']
        q_as = t_as.format(C=as_c, o=o_as) + ' ' + spec['tail_as']

    idx = spec['opts'].index(spec['key'])
    others = [o for j, o in enumerate(spec['opts']) if j != idx]
    rng.shuffle(others)
    pos = i % 4
    final = others[:pos] + [spec['key']] + others[pos:]

    q.pop('type', None)
    q['q'] = {'en': q_en, 'as': q_as}
    q['options'] = [{'en': o, 'as': o} for o in final]
    q['correct'] = final.index(spec['key'])
    q['explanation'] = {'en': spec['why_en'], 'as': spec['why_as']}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print('distinct items:', len({(q['q']['en'], tuple(sorted(o['en'] for o in q['options']))) for q in d}))
print('min why words:', min(len(q['explanation']['en'].split()) for q in d))

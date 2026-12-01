#!/usr/bin/env python3
"""Puzzles: 20 linear-order types x 6 hard bilingual questions."""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_reasoning_bank import add, as_num, write_bank

PEOPLE = ["A", "B", "C", "D", "E"]
PERMS = [
    ["A", "B", "C", "D", "E"],
    ["B", "D", "A", "E", "C"],
    ["C", "A", "E", "B", "D"],
    ["D", "E", "B", "C", "A"],
    ["E", "C", "D", "A", "B"],
    ["A", "D", "C", "E", "B"],
]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
MONTHS = ["January", "February", "March", "April", "May"]
AS_DAYS = ["সোমবাৰ", "মঙ্গলবাৰ", "বুধবাৰ", "বৃহস্পতিবাৰ", "শুক্ৰবাৰ"]
AS_MONTHS = ["জানুৱাৰী", "ফেব্ৰুৱাৰী", "মাৰ্চ", "এপ্ৰিল", "মে'"]
SRC = "https://en.wikipedia.org/wiki/Order_theory"
ALL_ORDERS = [list(p) for p in itertools.permutations(PEOPLE, 5)]
_order_counter = 0


def next_orders():
    global _order_counter
    out = ALL_ORDERS[_order_counter:_order_counter + 6]
    _order_counter += 6
    return out


def clues(order, en, as_, sep=" "):
    out_en, out_as = [], []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            a, b = order[i], order[j]
            out_en.append(en(a, b))
            out_as.append(as_(a, b))
    return sep.join(out_en), sep.join(out_as)


def others(ans):
    return [p for p in PEOPLE if p != ans]


def add_order(kind, attr_en, attr_as, ask_en, ask_as, answer, order, exp_attr_en, exp_attr_as, source=SRC):
    c_en, c_as = clues(order, attr_en, attr_as)
    add(rows,
        f"Five friends A, B, C, D and E are compared by {ask_en[0]}. {c_en} {ask_en[1]}",
        f"পাঁচজন বন্ধু A, B, C, D আৰু E ক {ask_as[0]}। {c_as} {ask_as[1]}",
        answer, others(answer)[:3],
        f"{exp_attr_en}: {', '.join(order)}. Therefore {answer}.",
        f"{exp_attr_as}: {', '.join(order)}। সেয়ে {answer}।",
        kind, [order], source)


rows = []

# 1-2 height
for kind, idx, qen, qas, label_en, label_as in [
    ("puz_height_tallest", -1, "Who is the tallest?", "আটাইতকৈ ওখ কোন?", "from shortest to tallest", "চাপৰৰ পৰা ওখলৈ"),
    ("puz_height_shortest", 0, "Who is the shortest?", "আটাইতকৈ চাপৰ কোন?", "from shortest to tallest", "চাপৰৰ পৰা ওখলৈ"),
]:
    for order in next_orders():
        add_order(kind,
                  lambda a, b: f"{a} is shorter than {b}.",
                  lambda a, b: f"{a}, {b} তকৈ চাপৰ।",
                  ("height", qen), ("উচ্চতা", qas),
                  order[idx], order, label_en, label_as)

# 3-4 weight
for kind, idx, qen, qas, label_en, label_as in [
    ("puz_weight_heaviest", -1, "Who is the heaviest?", "আটাইতকৈ গধুৰ কোন?", "from lightest to heaviest", "পাতলৰ পৰা গধুৰলৈ"),
    ("puz_weight_lightest", 0, "Who is the lightest?", "আটাইতকৈ পাতল কোন?", "from lightest to heaviest", "পাতলৰ পৰা গধুৰলৈ"),
]:
    for order in next_orders():
        add_order(kind,
                  lambda a, b: f"{a} is lighter than {b}.",
                  lambda a, b: f"{a}, {b} তকৈ পাতল।",
                  ("weight", qen), ("ওজন", qas),
                  order[idx], order, label_en, label_as)

# 5-6 age
for kind, idx, qen, qas, label_en, label_as in [
    ("puz_age_oldest", -1, "Who is the oldest?", "আটাইতকৈ ডাঙৰ কোন?", "from youngest to oldest", "সৰুৰ পৰা ডাঙৰলৈ"),
    ("puz_age_youngest", 0, "Who is the youngest?", "আটাইতকৈ সৰু কোন?", "from youngest to oldest", "সৰুৰ পৰা ডাঙৰলৈ"),
]:
    for order in next_orders():
        add_order(kind,
                  lambda a, b: f"{a} is younger than {b}.",
                  lambda a, b: f"{a}, {b} তকৈ সৰু।",
                  ("age", qen), ("বয়স", qas),
                  order[idx], order, label_en, label_as)

# 7-10 floor
for kind, fn, qen, qas, label_en, label_as in [
    ("puz_floor_top", lambda o: o[-1], "Who lives on the top floor?", "আটাইতকৈ ওপৰৰ মহলাত কোন থাকে?", "from floor 1 to floor 5", "১ ৰ পৰা ৫ নম্বৰ মহলালৈ"),
    ("puz_floor_bottom", lambda o: o[0], "Who lives on the bottom floor?", "সৰ্বনিম্ন মহলাত কোন থাকে?", "from floor 1 to floor 5", "১ ৰ পৰা ৫ নম্বৰ মহলালৈ"),
    ("puz_floor_position", lambda o: o[2], "Who lives on floor 3?", "৩ নম্বৰ মহলাত কোন থাকে?", "from floor 1 to floor 5", "১ ৰ পৰা ৫ নম্বৰ মহলালৈ"),
]:
    for order in next_orders():
        add_order(kind,
                  lambda a, b: f"{a} lives on a lower floor than {b}.",
                  lambda a, b: f"{a}, {b} তকৈ তলৰ মহলাত থাকে।",
                  ("floor", qen), ("মহলা", qas),
                  fn(order), order, label_en, label_as)

for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a} lives on a lower floor than {b}.",
                       lambda a, b: f"{a}, {b} তকৈ তলৰ মহলাত থাকে।")
    x, y = order[0], order[2]
    ans = abs(order.index(x) - order.index(y)) - 1
    add(rows,
        f"Five friends A, B, C, D and E live on floors 1 to 5. {c_en} How many floors are between {x} and {y}?",
        f"পাঁচজন বন্ধু A, B, C, D আৰু E ১ ৰ পৰা ৫ নম্বৰ মহলাত থাকে। {c_as} {x} আৰু {y} ৰ মাজত কিমান মহলা আছে?",
        ans, [v for v in (0, 1, 2, 3) if v != ans][:3],
        f"Floors 1 to 5: {', '.join(order)}. Between {x} and {y} there are {ans} floor(s).",
        f"১ ৰ পৰা ৫ মহলা: {', '.join(order)}। {x} আৰু {y} ৰ মাজত {as_num(ans)} মহলা আছে।",
        "puz_floor_between", [order], SRC)

# 11-14 rank
for kind, fn, qen, qas, label_en, label_as in [
    ("puz_rank_top", lambda o: o[-1], "Who scored the highest?", "সৰ্বাধিক নম্বৰ কোনে পায়?", "from lowest to highest score", "কম নম্বৰৰ পৰা বেছি নম্বৰলৈ"),
    ("puz_rank_bottom", lambda o: o[0], "Who scored the lowest?", "সৰ্বনিম্ন নম্বৰ কোনে পায়?", "from lowest to highest score", "কম নম্বৰৰ পৰা বেছি নম্বৰলৈ"),
    ("puz_rank_position", lambda o: o[2], "Who is third from the top?", "ওপৰৰ পৰা তৃতীয় স্থানত কোন?", "from lowest to highest score", "কম নম্বৰৰ পৰা বেছি নম্বৰলৈ"),
]:
    for order in next_orders():
        add_order(kind,
                  lambda a, b: f"{a} scored less than {b}.",
                  lambda a, b: f"{a} ৰ নম্বৰ {b} ৰ নম্বৰতকৈ কম।",
                  ("marks", qen), ("নম্বৰ", qas),
                  fn(order), order, label_en, label_as)

for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a} scored less than {b}.",
                       lambda a, b: f"{a} ৰ নম্বৰ {b} ৰ নম্বৰতকৈ কম।")
    x, y = order[0], order[3]
    ans = abs(order.index(x) - order.index(y)) - 1
    add(rows,
        f"Five students A, B, C, D and E scored different marks. {c_en} How many students scored between {x} and {y}?",
        f"পাঁচজন ছাত্ৰ A, B, C, D আৰু E এ বেলেগ বেলেগ নম্বৰ পাইছে। {c_as} {x} আৰু {y} ৰ মাজত কিমানজন ছাত্ৰ আছে?",
        ans, [v for v in (0, 1, 2, 3) if v != ans][:3],
        f"Order from lowest to highest: {', '.join(order)}. Between {x} and {y} there are {ans} student(s).",
        f"কমৰ পৰা বেছিলৈ ক্ৰম: {', '.join(order)}। {x} আৰু {y} ৰ মাজত {as_num(ans)} জন ছাত্ৰ আছে।",
        "puz_rank_between", [order], SRC)

# 15 day order
for order, idx, qen, qas in [
    (PERMS[0], 0, "Whose birthday is earliest?", "আটাইতকৈ আগত কাৰ জন্মদিন?"),
    (PERMS[1], -1, "Whose birthday is latest?", "আটাইতকৈ পিছত কাৰ জন্মদিন?"),
    (PERMS[2], 2, "Who has the third birthday?", "তৃতীয় জন্মদিন কাৰ?"),
    (PERMS[3], 1, "Who has the second birthday?", "দ্বিতীয় জন্মদিন কাৰ?"),
    (PERMS[4], 3, "Who has the fourth birthday?", "চতুৰ্থ জন্মদিন কাৰ?"),
    (PERMS[5], 4, "Who has the last birthday?", "শেষ জন্মদিন কাৰ?"),
]:
    c_en, c_as = clues(order, lambda a, b: f"{a}'s birthday is before {b}'s.",
                       lambda a, b: f"{a} ৰ জন্মদিন {b} ৰ জন্মদিনতকৈ আগত।")
    ans = order[idx]
    add(rows,
        f"Five friends A, B, C, D and E have birthdays on five consecutive days. {c_en} {qen}",
        f"পাঁচজন বন্ধু A, B, C, D আৰু E ৰ জন্মদিন পাঁচটা ক্ৰমিক দিনত। {c_as} {qas}",
        ans, others(ans)[:3],
        f"Birthday order: {', '.join(order)}. Therefore {ans}.",
        f"জন্মদিনৰ ক্ৰম: {', '.join(order)}। সেয়ে {ans}।",
        "puz_day_order", [order], "https://en.wikipedia.org/wiki/Order_theory")

# 16 month order
for order, idx, qen, qas in [
    (PERMS[0], 0, "Whose birthday is in the earliest month?", "আটাইতকৈ আগৰ মাহত কাৰ জন্মদিন?"),
    (PERMS[1], -1, "Whose birthday is in the latest month?", "আটাইতকৈ পিছৰ মাহত কাৰ জন্মদিন?"),
    (PERMS[2], 2, "Who was born in the third month?", "তৃতীয় মাহত কাৰ জন্ম?"),
    (PERMS[3], 1, "Who was born in the second month?", "দ্বিতীয় মাহত কাৰ জন্ম?"),
    (PERMS[4], 3, "Who was born in the fourth month?", "চতুৰ্থ মাহত কাৰ জন্ম?"),
    (PERMS[5], 4, "Who was born in the last month?", "শেষ মাহত কাৰ জন্ম?"),
]:
    c_en, c_as = clues(order, lambda a, b: f"{a}'s birthday is before {b}'s.",
                       lambda a, b: f"{a} ৰ জন্ম {b} ৰ জন্মতকৈ আগত।")
    ans = order[idx]
    add(rows,
        f"Five friends A, B, C, D and E were born in five consecutive months. {c_en} {qen}",
        f"পাঁচজন বন্ধু A, B, C, D আৰু E পাঁচটা ক্ৰমিক মাহত জন্মগ্ৰহণ কৰিছে। {c_as} {qas}",
        ans, others(ans)[:3],
        f"Birth order: {', '.join(order)}. Therefore {ans}.",
        f"জন্মৰ ক্ৰম: {', '.join(order)}। সেয়ে {ans}।",
        "puz_month_order", [order], "https://en.wikipedia.org/wiki/Order_theory")

# 17 race
for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a} finished before {b}.",
                       lambda a, b: f"{a}, {b} ৰ আগত দৌৰ শেষ কৰে।")
    add(rows,
        f"Five runners A, B, C, D and E finished a race in a certain order. {c_en} Who finished first?",
        f"পাঁচজন দৌৰবিদ A, B, C, D আৰু E এ এটা ক্ৰমত দৌৰ শেষ কৰে। {c_as} প্ৰথম কোনে শেষ কৰে?",
        order[0], others(order[0])[:3],
        f"Finish order: {', '.join(order)}. Therefore {order[0]} finished first.",
        f"শেষ কৰাৰ ক্ৰম: {', '.join(order)}। সেয়ে {order[0]} প্ৰথমে শেষ কৰে।",
        "puz_race_finish", [order], SRC)

# 18 queue
for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a} is ahead of {b} in the queue.",
                       lambda a, b: f"{a}, {b} ৰ আগত শাৰীত আছে।")
    add(rows,
        f"Five people A, B, C, D and E stand in a queue. {c_en} Who is first in the queue?",
        f"পাঁচজন লোক A, B, C, D আৰু E এটা শাৰীত থিয় হৈ আছে। {c_as} শাৰীত প্ৰথম কোন?",
        order[0], others(order[0])[:3],
        f"Queue from front to back: {', '.join(order)}. Therefore {order[0]} is first.",
        f"শাৰী আগৰ পৰা পিছলৈ: {', '.join(order)}। সেয়ে {order[0]} প্ৰথম।",
        "puz_queue_front", [order], SRC)

# 19-20 shelf
for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a}'s book is above {b}'s book.",
                       lambda a, b: f"{a} ৰ কিতাপ {b} ৰ কিতাপতকৈ ওপৰত।")
    add(rows,
        f"Five books A, B, C, D and E are kept on five shelves one above another. {c_en} Which book is on the top shelf?",
        f"পাঁচখন কিতাপ A, B, C, D আৰু E এটাৰ ওপৰত আনটো এনে পাঁচটা তাকত ৰখা হৈছে। {c_as} আটাইতকৈ ওপৰৰ তাকত কোনখন কিতাপ?",
        order[-1], others(order[-1])[:3],
        f"Shelves from bottom to top: {', '.join(order)}. Therefore {order[-1]} is on top.",
        f"তলৰ পৰা ওপৰলৈ তাক: {', '.join(order)}। সেয়ে {order[-1]} ওপৰত।",
        "puz_shelf_top", [order], SRC)

for order in next_orders():
    c_en, c_as = clues(order, lambda a, b: f"{a}'s book is above {b}'s book.",
                       lambda a, b: f"{a} ৰ কিতাপ {b} ৰ কিতাপতকৈ ওপৰত।")
    add(rows,
        f"Five books A, B, C, D and E are kept on five shelves numbered 1 (bottom) to 5 (top). {c_en} Which book is on shelf 4?",
        f"পাঁচখন কিতাপ A, B, C, D আৰু E ১ (তল) ৰ পৰা ৫ (ওপৰ) নম্বৰ তাকত ৰখা হৈছে। {c_as} ৪ নম্বৰ তাকত কোনখন কিতাপ?",
        order[3], others(order[3])[:3],
        f"Shelves 1 to 5: {', '.join(order)}. Shelf 4 has {order[3]}.",
        f"১ ৰ পৰা ৫ তাক: {', '.join(order)}। ৪ নম্বৰ তাকত {order[3]}।",
        "puz_shelf_position", [order], SRC)

write_bank("puzzles", rows)

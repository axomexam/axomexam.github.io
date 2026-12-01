#!/usr/bin/env python3
"""Seating arrangement: 20 types x 6 hard bilingual questions."""

import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_reasoning_bank import add, as_num, write_bank

ROW_PERMS = [
    ["A", "B", "C", "D", "E"],
    ["B", "D", "A", "E", "C"],
    ["C", "A", "E", "B", "D"],
    ["D", "E", "B", "C", "A"],
    ["E", "C", "D", "A", "B"],
    ["A", "D", "C", "E", "B"],
]
CIRCLE_PERMS = [
    ["A", "B", "C", "D", "E", "F"],
    ["A", "C", "E", "B", "D", "F"],
    ["B", "D", "F", "A", "C", "E"],
    ["C", "F", "B", "E", "A", "D"],
    ["D", "A", "E", "C", "F", "B"],
    ["E", "B", "A", "F", "D", "C"],
]
PEOPLE = ["A", "B", "C", "D", "E", "F"]
SRC_ROW = "https://en.wikipedia.org/wiki/Order_theory"
SRC_CIRCLE = "https://en.wikipedia.org/wiki/Cyclic_order"
ALL_ROWS = [list(p) for p in itertools.permutations(PEOPLE[:5], 5)]
ALL_CIRCLES = [["A"] + list(p) for p in itertools.permutations(PEOPLE[1:], 5)]
_row_counter = 0
_circle_counter = 0


def next_rows():
    global _row_counter
    out = ALL_ROWS[_row_counter:_row_counter + 6]
    _row_counter += 6
    return out


def next_circles():
    global _circle_counter
    out = ALL_CIRCLES[_circle_counter:_circle_counter + 6]
    _circle_counter += 6
    return out


def others(ans, pool=PEOPLE):
    return [p for p in pool if p != ans][:3]


def row_clues(order):
    en, as_ = [], []
    for i in range(len(order)):
        for j in range(i + 1, len(order)):
            a, b = order[i], order[j]
            en.append(f"{a} sits somewhere to the left of {b}.")
            as_.append(f"{a}, {b} ৰ বাওঁফালে ক'ৰবাত বহে।")
    return " ".join(en), " ".join(as_)


def add_row(kind, q_en, q_as, answer, order, exp_en, exp_as):
    c_en, c_as = row_clues(order)
    add(rows,
        f"Five people A, B, C, D and E sit in a row facing north. {c_en} {q_en}",
        f"পাঁচজন লোক A, B, C, D আৰু E উত্তৰমুখী হৈ এটা শাৰীত বহে। {c_as} {q_as}",
        answer, others(answer, order),
        f"Positions from left: {', '.join(order)}. {exp_en}",
        f"বাওঁফালৰ পৰা স্থান: {', '.join(order)}। {exp_as}",
        kind, [order], SRC_ROW)


rows = []

# 1-10 row facing north
for order in next_rows():
    add_row("seat_row_position", "Who sits third from the left end?", "বাওঁফালৰ পৰা তৃতীয়ত কোন বহে?",
            order[2], order, f"Third from the left is {order[2]}.", f"বাওঁফালৰ পৰা তৃতীয় {order[2]}।")

for order in next_rows():
    x = order[2]
    add_row("seat_row_left", f"Who sits immediately to the left of {x}?", f"{x} ৰ লগত লগত বাওঁফালে কোন বহে?",
            order[1], order, f"{order[1]} is immediately left of {x}.", f"{x} ৰ লগত লগত বাওঁফালে {order[1]} বহে।")

for order in next_rows():
    x = order[2]
    add_row("seat_row_right", f"Who sits immediately to the right of {x}?", f"{x} ৰ লগত লগত সোঁফালে কোন বহে?",
            order[3], order, f"{order[3]} is immediately right of {x}.", f"{x} ৰ লগত লগত সোঁফালে {order[3]} বহে।")

for order in next_rows():
    x, y = order[0], order[3]
    ans = abs(order.index(x) - order.index(y)) - 1
    add_row("seat_row_between", f"How many people sit between {x} and {y}?", f"{x} আৰু {y} ৰ মাজত কিমানজন বহে?",
            ans, order, f"There are {ans} people between {x} and {y}.", f"{x} আৰু {y} ৰ মাজত {as_num(ans)} জন বহে।")

for order in next_rows():
    add_row("seat_row_left_end", "Who sits at the extreme left end?", "আটাইতকৈ বাওঁ মূৰত কোন বহে?",
            order[0], order, f"{order[0]} is at the extreme left.", f"আটাইতকৈ বাওঁ মূৰত {order[0]}।")

for order in next_rows():
    add_row("seat_row_right_end", "Who sits at the extreme right end?", "আটাইতকৈ সোঁ মূৰত কোন বহে?",
            order[-1], order, f"{order[-1]} is at the extreme right.", f"আটাইতকৈ সোঁ মূৰত {order[-1]}।")

for order in next_rows():
    x = order[3]
    add_row("seat_row_second_left", f"Who sits second to the left of {x}?", f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে কোন বহে?",
            order[1], order, f"Two places left of {x} is {order[1]}.", f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে {order[1]}।")

for order in next_rows():
    x = order[1]
    add_row("seat_row_second_right", f"Who sits second to the right of {x}?", f"{x} ৰ পৰা দ্বিতীয় সোঁফালে কোন বহে?",
            order[3], order, f"Two places right of {x} is {order[3]}.", f"{x} ৰ পৰা দ্বিতীয় সোঁফালে {order[3]}।")

for order in next_rows():
    x, y = order[1], order[3]
    add_row("seat_row_middle", f"Who sits exactly between {x} and {y}?", f"{x} আৰু {y} ৰ ঠিক মাজত কোন বহে?",
            order[2], order, f"{order[2]} is exactly between {x} and {y}.", f"{x} আৰু {y} ৰ ঠিক মাজত {order[2]}।")

for order in next_rows():
    add_row("seat_row_from_right", "Who sits second from the right end?", "সোঁফালৰ পৰা দ্বিতীয়ত কোন বহে?",
            order[-2], order, f"Second from the right is {order[-2]}.", f"সোঁফালৰ পৰা দ্বিতীয় {order[-2]}।")


def circle_clues(order, facing):
    step = 1 if facing == "center" else -1
    en, as_ = [], []
    for i, cur in enumerate(order):
        left = order[(i + step) % len(order)]
        en.append(f"{left} sits immediately to the left of {cur}.")
        as_.append(f"{left}, {cur} ৰ লগত লগত বাওঁফালে বহে।")
    return " ".join(en), " ".join(as_)


def add_circle(kind, facing, q_en, q_as, answer, order, exp_en, exp_as):
    c_en, c_as = circle_clues(order, facing)
    facing_en = "the centre" if facing == "center" else "outside"
    facing_as = "কেন্দ্ৰলৈ" if facing == "center" else "বাহিৰলৈ"
    add(rows,
        f"Six people A, B, C, D, E and F sit around a circular table facing {facing_en}. {c_en} {q_en}",
        f"ছয়জন লোক A, B, C, D, E আৰু F এটা বৃত্তাকাৰ মেজৰ চাৰিওফালে {facing_as} মুখ কৰি বহে। {c_as} {q_as}",
        answer, others(answer, order),
        f"Clockwise order: {', '.join(order)}. {exp_en}",
        f"ঘড়ীৰ দিশত ক্ৰম: {', '.join(order)}। {exp_as}",
        kind, [order], SRC_CIRCLE)


# 11-15 circular facing centre
for order in next_circles():
    x = order[0]
    add_circle("seat_circle_center_left", "center", f"Who sits immediately to the left of {x}?",
               f"{x} ৰ লগত লগত বাওঁফালে কোন বহে?", order[1], order,
               f"{order[1]} is immediately left of {x}.", f"{x} ৰ লগত লগত বাওঁফালে {order[1]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_center_right", "center", f"Who sits immediately to the right of {x}?",
               f"{x} ৰ লগত লগত সোঁফালে কোন বহে?", order[-1], order,
               f"{order[-1]} is immediately right of {x}.", f"{x} ৰ লগত লগত সোঁফালে {order[-1]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_center_opposite", "center", f"Who sits opposite {x}?",
               f"{x} ৰ বিপৰীতে কোন বহে?", order[3], order,
               f"{order[3]} is opposite {x}.", f"{x} ৰ বিপৰীতে {order[3]} বহে।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_center_second_left", "center", f"Who sits second to the left of {x}?",
               f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে কোন বহে?", order[2], order,
               f"{order[2]} is second to the left of {x}.", f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে {order[2]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_center_second_right", "center", f"Who sits second to the right of {x}?",
               f"{x} ৰ পৰা দ্বিতীয় সোঁফালে কোন বহে?", order[-2], order,
               f"{order[-2]} is second to the right of {x}.", f"{x} ৰ পৰা দ্বিতীয় সোঁফালে {order[-2]}।")

# 16-20 circular facing outside
for order in next_circles():
    x = order[0]
    add_circle("seat_circle_out_left", "outside", f"Who sits immediately to the left of {x}?",
               f"{x} ৰ লগত লগত বাওঁফালে কোন বহে?", order[-1], order,
               f"{order[-1]} is immediately left of {x}.", f"{x} ৰ লগত লগত বাওঁফালে {order[-1]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_out_right", "outside", f"Who sits immediately to the right of {x}?",
               f"{x} ৰ লগত লগত সোঁফালে কোন বহে?", order[1], order,
               f"{order[1]} is immediately right of {x}.", f"{x} ৰ লগত লগত সোঁফালে {order[1]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_out_opposite", "outside", f"Who sits opposite {x}?",
               f"{x} ৰ বিপৰীতে কোন বহে?", order[3], order,
               f"{order[3]} is opposite {x}.", f"{x} ৰ বিপৰীতে {order[3]} বহে।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_out_second_left", "outside", f"Who sits second to the left of {x}?",
               f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে কোন বহে?", order[-2], order,
               f"{order[-2]} is second to the left of {x}.", f"{x} ৰ পৰা দ্বিতীয় বাওঁফালে {order[-2]}।")

for order in next_circles():
    x = order[0]
    add_circle("seat_circle_out_second_right", "outside", f"Who sits second to the right of {x}?",
               f"{x} ৰ পৰা দ্বিতীয় সোঁফালে কোন বহে?", order[2], order,
               f"{order[2]} is second to the right of {x}.", f"{x} ৰ পৰা দ্বিতীয় সোঁফালে {order[2]}।")

write_bank("seating-arrangement", rows)

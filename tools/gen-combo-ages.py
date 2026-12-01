#!/usr/bin/env python3
"""Problems on Ages bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, years=True):
    if years:
        add(rows, en, as_, f"{num_str(v)} years", dists(v, suffix=" years"), exp_en, exp_as, verify)
    else:
        add(rows, en, as_, num_str(v), dists(v), exp_en, exp_as, verify)


def rput(en, as_, ans, alts, verify, exp_en, exp_as):
    out = []
    for x in alts:
        if x != ans and x not in out:
            out.append(x)
    assert len(out) >= 3, (ans, alts)
    add(rows, en, as_, ans, out[:3], exp_en, exp_as, verify)


def ratio(a, b):
    g = gcd(a, b)
    return f"{a//g}:{b//g}"


# 1. Father k times son, after t years m times (sample family)
for k, m, t in [(5, 2, 36), (6, 2, 40), (7, 3, 24), (8, 3, 30), (6, 3, 24), (4, 2, 18)]:
    v = Fraction(t * (m - 1), k - m)
    put(f"A father is {k} times as old as his son. After {t} years he will be {m} times as old as his son. Find the son's present age.",
        f"এজন পিতৃ নিজৰ পুত্ৰতকৈ {k} গুণ বয়সীয়াল। {t} বছৰৰ পিছত তেওঁ পুত্ৰতকৈ {m} গুণ বয়সীয়াল হ'ব। পুত্ৰৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_father_twice", [k, m, t]),
        f"Let the son be x. Then {k}x + {t} = {m}(x + {t}), so x = {num_str(v)} years.",
        f"পুত্ৰৰ বয়স x ধৰা হওক। তেন্তে {k}x + {t} = {m}(x + {t}), সেয়ে x = {num_str(v)} বছৰ।")

# 2. Ratio and sum
for a, b, S in [(3, 4, 70), (4, 5, 90), (5, 7, 96), (7, 9, 128), (8, 11, 152), (9, 13, 176)]:
    v = Fraction(S * a, a + b)
    put(f"The present ages of A and B are in the ratio {a} : {b} and their sum is {S} years. Find A's age.",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b} অনুপাতত আৰু যোগফল {S} বছৰ। A ৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_ratio_sum", [a, b, S]),
        f"Total parts = {a+b}; A = ({a}/{a+b}) x {S} = {num_str(v)} years.",
        f"মুঠ অংশ = {a+b}; A = ({a}/{a+b}) x {S} = {num_str(v)} বছৰ।")

# 3. Ratio now, ratio after t years
for a, b, c, d, t in [(5, 7, 7, 9, 12), (7, 9, 9, 11, 18), (8, 11, 10, 13, 12), (5, 6, 6, 7, 12), (4, 5, 7, 8, 18), (6, 7, 9, 10, 24)]:
    k = Fraction(t * (c - d), a * d - b * c)
    v = b * k
    put(f"A and B are currently aged in the ratio {a} : {b}. In {t} years their ages will be in the ratio {c} : {d}. What is B's age now?",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b} অনুপাতত। {t} বছৰৰ পিছত তেওঁলোকৰ বয়স {c} : {d} অনুপাতত হ'ব। B ৰ বৰ্তমান বয়স কিমান?",
        v, ("age_ratio_after", [a, b, c, d, t]),
        f"Let ages be {a}k and {b}k. Then ({a}k+{t})/({b}k+{t}) = {c}/{d}, giving k = {num_str(k)}; B = {num_str(v)} years.",
        f"বয়স {a}k আৰু {b}k ধৰা হওক। তেন্তে ({a}k+{t})/({b}k+{t}) = {c}/{d}, k = {num_str(k)}; B = {num_str(v)} বছৰ।")

# 4. Ratio now, ratio t years ago
for a, b, c, d, t in [(5, 7, 2, 3, 14), (7, 9, 3, 4, 10), (6, 8, 5, 7, 12), (10, 13, 5, 7, 15), (6, 7, 4, 5, 12), (8, 11, 5, 7, 4)]:
    k = Fraction(t * (d - c), a * d - b * c)
    v = b * k
    put(f"The present ages of A and B are in the ratio {a} : {b}. {t} years ago the ratio was {c} : {d}. Find B's present age.",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b}। {t} বছৰ আগতে অনুপাত {c} : {d} আছিল। B ৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_ratio_before", [a, b, c, d, t]),
        f"Let ages be {a}k and {b}k. Then ({a}k-{t})/({b}k-{t}) = {c}/{d}, giving k = {num_str(k)}; B = {num_str(v)} years.",
        f"বয়স {a}k আৰু {b}k ধৰা হওক। তেন্তে ({a}k-{t})/({b}k-{t}) = {c}/{d}, k = {num_str(k)}; B = {num_str(v)} বছৰ।")

# 5. Difference and ratio
for a, b, D in [(3, 5, 20), (4, 7, 24), (5, 9, 32), (7, 11, 36), (8, 13, 30), (9, 16, 28)]:
    v = Fraction(D * b, b - a)
    put(f"Two persons' ages are in the ratio {a} : {b} and their difference is {D} years. Find the older person's age.",
        f"দুজন ব্যক্তিৰ বয়স {a} : {b} অনুপাতত আৰু পাৰ্থক্য {D} বছৰ। ডাঙৰজনৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_diff_ratio", [a, b, D]),
        f"Difference of parts = {b-a}; older = ({b}/{b-a}) x {D} = {num_str(v)} years.",
        f"অংশৰ পাৰ্থক্য = {b-a}; ডাঙৰ = ({b}/{b-a}) x {D} = {num_str(v)} বছৰ।")

# 6. Sum and difference
for S, D in [(62, 12), (70, 14), (80, 20), (90, 26), (100, 30), (120, 40)]:
    v = Fraction(S + D, 2)
    put(f"A and B have a combined age of {S} years, and B is {D} years younger than A. How old is A?",
        f"A আৰু B ৰ বয়সৰ যোগফল {S} বছৰ আৰু পাৰ্থক্য {D} বছৰ। ডাঙৰজনৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_sum_diff", [S, D]),
        f"Older = ({S} + {D}) / 2 = {num_str(v)} years.",
        f"ডাঙৰ = ({S} + {D}) / 2 = {num_str(v)} বছৰ।")

# 7. Three ages ratio
for a, b, c, S in [(2, 3, 5, 100), (3, 4, 5, 120), (4, 5, 7, 160), (5, 7, 9, 210), (6, 7, 11, 240), (7, 9, 13, 290)]:
    v = Fraction(S * b, a + b + c)
    put(f"The ages of A, B and C are in the ratio {a} : {b} : {c} and their sum is {S} years. Find B's age.",
        f"A, B আৰু C ৰ বয়স {a} : {b} : {c} অনুপাতত আৰু যোগফল {S} বছৰ। B ৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_three_ratio", [a, b, c, S]),
        f"Total parts = {a+b+c}; B = ({b}/{a+b+c}) x {S} = {num_str(v)} years.",
        f"মুঠ অংশ = {a+b+c}; B = ({b}/{a+b+c}) x {S} = {num_str(v)} বছৰ।")

# 8. Average and ratio
for A, a, b in [(32, 3, 5), (33, 4, 7), (36, 5, 7), (40, 7, 9), (42, 8, 13), (50, 9, 16)]:
    v = Fraction(2 * A * a, a + b)
    put(f"The average age of A and B is {A} years and their ages are in the ratio {a} : {b}. Find A's age.",
        f"A আৰু B ৰ গড় বয়স {A} বছৰ আৰু বয়স {a} : {b} অনুপাতত। A ৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_average", [A, a, b]),
        f"Sum = 2 x {A} = {2*A}; A = ({a}/{a+b}) x {2*A} = {num_str(v)} years.",
        f"যোগফল = 2 x {A} = {2*A}; A = ({a}/{a+b}) x {2*A} = {num_str(v)} বছৰ।")

# 9. Father k times, sum
for k, S in [(4, 60), (3, 80), (5, 72), (6, 70), (7, 80), (2, 90)]:
    v = Fraction(S, k + 1)
    put(f"A father is {k} times as old as his son. The sum of their ages is {S} years. Find the son's age.",
        f"এজন পিতৃ পুত্ৰতকৈ {k} গুণ বয়সীয়াল। তেওঁলোকৰ বয়সৰ যোগফল {S} বছৰ। পুত্ৰৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_father_sum", [k, S]),
        f"Son = {S} / ({k}+1) = {num_str(v)} years.",
        f"পুত্ৰ = {S} / ({k}+1) = {num_str(v)} বছৰ।")

# 10. Mother k times, sum after t years
for k, S, t in [(4, 60, 10), (3, 80, 10), (5, 80, 10), (6, 90, 10), (2, 70, 5), (7, 100, 10)]:
    v = Fraction(S - 2 * t, k + 1)
    put(f"A mother is {k} times as old as her daughter. After {t} years the sum of their ages will be {S} years. Find the daughter's present age.",
        f"এজনী মাক জীয়েকতকৈ {k} গুণ বয়সীয়াল। {t} বছৰৰ পিছত তেওঁলোকৰ বয়সৰ যোগফল {S} বছৰ হ'ব। জীয়েকৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_mother_daughter", [k, S, t]),
        f"Daughter = ({S} - 2x{t}) / ({k}+1) = {num_str(v)} years.",
        f"জীয়েক = ({S} - 2x{t}) / ({k}+1) = {num_str(v)} বছৰ।")

# 11. Ratio now, ratio after t, find sum
for a, b, c, d, t in [(4, 5, 5, 6, 10), (5, 8, 6, 9, 5), (6, 9, 8, 11, 20), (7, 10, 9, 12, 12), (8, 13, 10, 15, 10), (9, 14, 11, 16, 8)]:
    k = Fraction(t * (c - d), a * d - b * c)
    v = (a + b) * k
    put(f"The present ages of A and B are in the ratio {a} : {b}. After {t} years the ratio will be {c} : {d}. Find the sum of their present ages.",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b}। {t} বছৰৰ পিছত অনুপাত {c} : {d} হ'ব। তেওঁলোকৰ বৰ্তমান বয়সৰ যোগফল নিৰ্ণয় কৰা।",
        v, ("age_ratio_change", [a, b, c, d, t]),
        f"k = {num_str(k)}; sum = ({a}+{b}) x {num_str(k)} = {num_str(v)} years.",
        f"k = {num_str(k)}; যোগফল = ({a}+{b}) x {num_str(k)} = {num_str(v)} বছৰ।")

# 12. Father k times now, m times t years ago
for k, m, t in [(2, 3, 20), (3, 5, 10), (4, 6, 10), (2, 4, 12), (3, 6, 15), (3, 4, 9)]:
    v = Fraction(t * (m - 1), m - k)
    put(f"A father is {k} times as old as his son now. {t} years ago he was {m} times as old as his son. Find the son's present age.",
        f"এজন পিতৃ বৰ্তমান পুত্ৰতকৈ {k} গুণ বয়সীয়াল। {t} বছৰ আগতে তেওঁ পুত্ৰতকৈ {m} গুণ বয়সীয়াল আছিল। পুত্ৰৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_years_ago", [k, m, t]),
        f"Let the son be x. Then {k}x - {t} = {m}(x - {t}), so x = {num_str(v)} years.",
        f"পুত্ৰ x ধৰা হওক। তেন্তে {k}x - {t} = {m}(x - {t}), সেয়ে x = {num_str(v)} বছৰ।")

# 13. Sum after t years
for S, t in [(60, 5), (70, 10), (80, 15), (90, 20), (100, 25), (120, 30)]:
    v = S + 2 * t
    put(f"The sum of the present ages of A and B is {S} years. What will be the sum of their ages after {t} years?",
        f"A আৰু B ৰ বৰ্তমান বয়সৰ যোগফল {S} বছৰ। {t} বছৰৰ পিছত তেওঁলোকৰ বয়সৰ যোগফল কিমান হ'ব?",
        v, ("age_future_sum", [S, t]),
        f"Each grows by {t} years, so sum = {S} + 2x{t} = {num_str(v)} years.",
        f"প্ৰত্যেকে {t} বছৰ ডাঙৰ হয়, সেয়ে যোগফল = {S} + 2x{t} = {num_str(v)} বছৰ।")

# 14. Ratio now, sum after t years
for a, b, S, t in [(3, 5, 84, 10), (5, 7, 102, 15), (7, 9, 136, 20), (8, 11, 154, 20), (9, 13, 182, 25), (11, 15, 216, 30)]:
    v = Fraction((S - 2 * t) * a, a + b)
    put(f"The present ages of A and B are in the ratio {a} : {b}. After {t} years the sum of their ages will be {S} years. Find A's present age.",
        f"A আৰু B ৰ বৰ্তমান বয়স {a} : {b}। {t} বছৰৰ পিছত তেওঁলোকৰ বয়সৰ যোগফল {S} বছৰ হ'ব। A ৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_ratio_after_sum", [a, b, S, t]),
        f"Present sum = {S} - 2x{t} = {S-2*t}; A = ({a}/{a+b}) x {S-2*t} = {num_str(v)} years.",
        f"বৰ্তমান যোগফল = {S} - 2x{t} = {S-2*t}; A = ({a}/{a+b}) x {S-2*t} = {num_str(v)} বছৰ।")

# 15. Father after t years has age A
for k, A, t in [(4, 90, 10), (3, 120, 15), (5, 150, 10), (6, 186, 18), (2, 80, 10), (7, 196, 14)]:
    v = Fraction(A - t, k)
    put(f"A father is {k} times as old as his son. After {t} years the father's age will be {A} years. Find the son's present age.",
        f"এজন পিতৃ পুত্ৰতকৈ {k} গুণ বয়সীয়াল। {t} বছৰৰ পিছত পিতৃৰ বয়স {A} বছৰ হ'ব। পুত্ৰৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_father_after", [k, A, t]),
        f"Son = ({A} - {t}) / {k} = {num_str(v)} years.",
        f"পুত্ৰ = ({A} - {t}) / {k} = {num_str(v)} বছৰ।")

# 16. Older by k, after t m times
for k, m, t in [(18, 2, 6), (24, 3, 6), (30, 4, 5), (42, 3, 6), (20, 2, 10), (48, 3, 12)]:
    v = Fraction(k - t * (m - 1), m - 1)
    put(f"A is {k} years older than B. After {t} years A will be {m} times as old as B. Find B's present age.",
        f"A, B তকৈ {k} বছৰ ডাঙৰ। {t} বছৰৰ পিছত A, B তকৈ {m} গুণ বয়সীয়াল হ'ব। B ৰ বৰ্তমান বয়স নিৰ্ণয় কৰা।",
        v, ("age_reverse", [k, m, t]),
        f"Let B be x. Then x + {k} + {t} = {m}(x + {t}), so x = {num_str(v)} years.",
        f"B ক x ধৰা হওক। তেন্তে x + {k} + {t} = {m}(x + {t}), সেয়ে x = {num_str(v)} বছৰ।")

# 17. Teacher k times student, difference D
for k, D in [(4, 45), (3, 60), (5, 60), (6, 75), (2, 30), (7, 90)]:
    v = Fraction(D, k - 1)
    put(f"A teacher is {k} times as old as a student. Their ages differ by {D} years. Find the student's age.",
        f"এজন শিক্ষক এজন ছাত্ৰতকৈ {k} গুণ বয়সীয়াল। তেওঁলোকৰ বয়সৰ পাৰ্থক্য {D} বছৰ। ছাত্ৰৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_teacher_student", [k, D]),
        f"Student = {D} / ({k}-1) = {num_str(v)} years.",
        f"ছাত্ৰ = {D} / ({k}-1) = {num_str(v)} বছৰ।")

# 18. Age is p percent of another
for p, S in [(30, 65), (45, 87), (55, 93), (65, 99), (70, 102), (85, 111)]:
    v = Fraction(S * p, 100 + p)
    put(f"A's age is {p}% of B's age. The sum of their ages is {S} years. Find A's age.",
        f"A ৰ বয়স B ৰ {p}%। তেওঁলোকৰ বয়সৰ যোগফল {S} বছৰ। A ৰ বয়স নিৰ্ণয় কৰা।",
        v, ("age_percent", [p, S]),
        f"A = {S} x {p} / (100 + {p}) = {num_str(v)} years.",
        f"A = {S} x {p} / (100 + {p}) = {num_str(v)} বছৰ।")

# 19. Years since father was m times son
for k, m, son in [(2, 3, 18), (3, 4, 24), (4, 5, 24), (3, 5, 24), (4, 6, 30), (2, 4, 18)]:
    v = Fraction(son * (m - k), m - 1)
    put(f"A father is {k} times as old as his son, whose present age is {son} years. How many years ago was the father {m} times as old as the son?",
        f"এজন পিতৃ পুত্ৰতকৈ {k} গুণ বয়সীয়াল, পুত্ৰৰ বৰ্তমান বয়স {son} বছৰ। কিমান বছৰ আগতে পিতৃ পুত্ৰতকৈ {m} গুণ বয়সীয়াল আছিল?",
        v, ("age_years_since", [k, m, son]),
        f"Years ago = {son} x ({m}-{k}) / ({m}-1) = {num_str(v)} years.",
        f"বছৰ আগতে = {son} x ({m}-{k}) / ({m}-1) = {num_str(v)} বছৰ।")

# 20. Sum, ratio, find difference
for S, a, b in [(60, 2, 3), (70, 3, 4), (90, 4, 5), (96, 5, 7), (128, 7, 9), (152, 8, 11)]:
    v = Fraction(S * (b - a), a + b)
    put(f"The sum of the ages of A and B is {S} years and their ages are in the ratio {a} : {b}. Find the difference of their ages.",
        f"A আৰু B ৰ বয়সৰ যোগফল {S} বছৰ আৰু বয়স {a} : {b} অনুপাতত। তেওঁলোকৰ বয়সৰ পাৰ্থক্য নিৰ্ণয় কৰা।",
        v, ("age_sum_ratio_diff", [S, a, b]),
        f"Difference = ({b}-{a})/({a}+{b}) x {S} = {num_str(v)} years.",
        f"পাৰ্থক্য = ({b}-{a})/({a}+{b}) x {S} = {num_str(v)} বছৰ।")

write_bank("problems-on-ages", rows)

import json as _json
_p = "data/exams/assam-police-combo/elementary-mathematics/problems-on-ages/question-001.json"
_d = _json.load(open(_p, encoding="utf-8"))
for _q in _d:
    for _o in _q["options"]:
        _o["as"] = _o["as"].replace(" years", " বছৰ")
_json.dump(_d, open(_p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)

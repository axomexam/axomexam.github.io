#!/usr/bin/env python3
"""Percentage bank: 20 question families, six each, 119 generated + sample."""

from fractions import Fraction
from combo_bank import add, write_bank, num_str, pct_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, pct=False, money=False):
    if money:
        correct = f"Rs {num_str(v)}"
        ds = dists(v, prefix="Rs ")
    elif pct:
        correct = pct_str(v)
        ds = dists(v, suffix="%", pct=True)
    else:
        correct = num_str(v)
        ds = dists(v)
    add(rows, en, as_, correct, ds, exp_en, exp_as, verify)


# 1. Percent of a number
for p, n in [(17, 1360), (23, 2450), (28, 3720), (37, 4860), (42, 6250), (56, 7480)]:
    v = Fraction(p * n, 100)
    put(f"What is {p}% of {n}?", f"{n} ৰ {p}% কিমান?", v, ("pct_of", [p, n]),
        f"{p}% of {n} = ({p} x {n}) / 100 = {num_str(v)}.",
        f"{n} ৰ {p}% = ({p} x {n}) / 100 = {num_str(v)}।")

# 2. What percent one number is of another
for m, n in [(187, 680), (288, 960), (323, 1140), (468, 1560), (527, 1700), (684, 1900)]:
    v = Fraction(m * 100, n)
    put(f"What percent of {n} is {m}?", f"{m} {n} ৰ কিমান শতাংশ?", v, ("pct_what", [m, n]),
        f"Required percent = ({m} / {n}) x 100 = {pct_str(v)}.",
        f"প্ৰয়োজনীয় শতাংশ = ({m} / {n}) x 100 = {pct_str(v)}।", pct=True)

# 3. Find the whole from a percent
for m, p in [(294, 21), (414, 23), (555, 37), (672, 28), (945, 35), (1288, 46)]:
    v = Fraction(m * 100, p)
    put(f"If {p}% of a number is {m}, what is the number?", f"যদি এটা সংখ্যাৰ {p}% = {m}, তেন্তে সংখ্যাটো কিমান?",
        v, ("pct_base", [m, p]),
        f"Number = {m} x 100 / {p} = {num_str(v)}.",
        f"সংখ্যাটো = {m} x 100 / {p} = {num_str(v)}।")

# 4. Increase by a percent
for n, p in [(1480, 17), (2450, 23), (3720, 28), (4860, 37), (6250, 42), (7480, 56)]:
    v = Fraction(n * (100 + p), 100)
    put(f"Increase {n} by {p}%. What is the new value?", f"{n} ক {p}% বঢ়ালে নতুন মান কিমান হয়?",
        v, ("pct_inc", [n, p]),
        f"New value = {n} x (100 + {p}) / 100 = {num_str(v)}.",
        f"নতুন মান = {n} x (100 + {p}) / 100 = {num_str(v)}।")

# 5. Decrease by a percent
for n, p in [(1480, 17), (2450, 23), (3720, 28), (4860, 37), (6250, 42), (7480, 56)]:
    v = Fraction(n * (100 - p), 100)
    put(f"Decrease {n} by {p}%. What is the new value?", f"{n} ক {p}% কমালে নতুন মান কিমান হয়?",
        v, ("pct_dec", [n, p]),
        f"New value = {n} x (100 - {p}) / 100 = {num_str(v)}.",
        f"নতুন মান = {n} x (100 - {p}) / 100 = {num_str(v)}।")

# 6. Percentage increase from old to new
for old, new in [(1840, 2323), (2450, 3014), (3720, 4762), (4860, 6658), (6250, 8875), (7480, 11669)]:
    v = Fraction((new - old) * 100, old)
    put(f"A value rises from {old} to {new}. Find the percentage increase.", f"এটা মান {old} ৰ পৰা {new} লৈ বৃদ্ধি হয়। শতাংশ বৃদ্ধি নিৰ্ণয় কৰা।",
        v, ("pct_change", [old, new]),
        f"Increase = {new} - {old} = {new-old}; percent = ({new-old} / {old}) x 100 = {pct_str(v)}.",
        f"বৃদ্ধি = {new} - {old} = {new-old}; শতাংশ = ({new-old} / {old}) x 100 = {pct_str(v)}।", pct=True)

# 7. Two successive increases
for p, q in [(17, 23), (23, 17), (28, 19), (19, 28), (37, 14), (14, 37)]:
    v = Fraction((100 + p) * (100 + q) - 10000, 100)
    put(f"A number is increased by {p}% and then by {q}%. Find the net percentage increase.", f"এটা সংখ্যা প্ৰথমে {p}% আৰু তাৰ পিছত {q}% বৃদ্ধি কৰা হয়। মুঠ শতাংশ বৃদ্ধি নিৰ্ণয় কৰা।",
        v, ("pct_successive", [p, q]),
        f"Net factor = (100 + {p})(100 + {q}) / 10000, so net increase = {pct_str(v)}.",
        f"মুঠ গুণক = (100 + {p})(100 + {q}) / 10000, সেয়ে মুঠ বৃদ্ধি = {pct_str(v)}।", pct=True)

# 8. Original before an increase
for v0, p in [(1638, 17), (2214, 23), (1920, 28), (3288, 37), (3834, 42), (4368, 56)]:
    v = Fraction(v0 * 100, 100 + p)
    put(f"After a {p}% increase, a number becomes {v0}. Find the original number.", f"{p}% বৃদ্ধিৰ পিছত এটা সংখ্যা {v0} হয়। মূল সংখ্যা নিৰ্ণয় কৰা।",
        v, ("pct_rev_inc", [v0, p]),
        f"Original = {v0} x 100 / (100 + {p}) = {num_str(v)}.",
        f"মূল সংখ্যা = {v0} x 100 / (100 + {p}) = {num_str(v)}।")

# 9. Original before a decrease
for v0, p in [(1162, 17), (1386, 23), (1080, 28), (1512, 37), (1566, 42), (1232, 56)]:
    v = Fraction(v0 * 100, 100 - p)
    put(f"After a {p}% decrease, a number becomes {v0}. Find the original number.", f"{p}% হ্ৰাসৰ পিছত এটা সংখ্যা {v0} হয়। মূল সংখ্যা নিৰ্ণয় কৰা।",
        v, ("pct_rev_dec", [v0, p]),
        f"Original = {v0} x 100 / (100 - {p}) = {num_str(v)}.",
        f"মূল সংখ্যা = {v0} x 100 / (100 - {p}) = {num_str(v)}।")

# 10. Chained percentages
for p, q in [(35, 48), (48, 35), (28, 65), (65, 28), (42, 55), (55, 42)]:
    v = Fraction(p * q, 100)
    put(f"A is {p}% of B and B is {q}% of C. What percent of C is A?", f"A হৈছে B ৰ {p}% আৰু B হৈছে C ৰ {q}%। A, C ৰ কিমান শতাংশ?",
        v, ("pct_chain", [p, q]),
        f"A/C = ({p}/100) x ({q}/100), so A is {pct_str(v)} of C.",
        f"A/C = ({p}/100) x ({q}/100), সেয়ে A, C ৰ {pct_str(v)}।", pct=True)

# 11. More than / less than
for p in [28, 47, 63, 84, 125, 180]:
    v = Fraction(p * 100, 100 + p)
    put(f"A is {p}% more than B. By what percent is B less than A?", f"A, B তকৈ {p}% বেছি। B, A তকৈ কিমান শতাংশ কম?",
        v, ("pct_more_less", [p]),
        f"If B = 100, A = {100+p}; B is less by {p}, so percent = ({p} / {100+p}) x 100 = {pct_str(v)}.",
        f"যদি B = 100, A = {100+p}; B কম {p}, সেয়ে শতাংশ = ({p} / {100+p}) x 100 = {pct_str(v)}।", pct=True)

# 12. Population growth
for n, p, q in [(12500, 14, 18), (18500, 17, 23), (24000, 28, 19), (32000, 19, 28), (45000, 37, 14), (56000, 14, 37)]:
    v = Fraction(n * (100 + p) * (100 + q), 10000)
    put(f"A town has {n} people. The population grows by {p}% in the first year and {q}% in the second. Find the population after two years.",
        f"এখন নগৰৰ জনসংখ্যা {n}। প্ৰথম বছৰ {p}% আৰু দ্বিতীয় বছৰ {q}% বৃদ্ধি হয়। দুবছৰৰ পিছত জনসংখ্যা নিৰ্ণয় কৰা।",
        v, ("pct_pop", [n, p, q]),
        f"Population = {n} x (100 + {p})/100 x (100 + {q})/100 = {num_str(v)}.",
        f"জনসংখ্যা = {n} x (100 + {p})/100 x (100 + {q})/100 = {num_str(v)}।")

# 13. Failed by marks
for p, q, m in [(32, 47, 45), (37, 52, 60), (28, 43, 75), (42, 57, 90), (23, 38, 105), (47, 62, 120)]:
    v = Fraction(m * 100, q - p)
    put(f"A student scored {p}% and failed by {m} marks. If the pass mark is {q}%, find the maximum marks.",
        f"এজন ছাত্ৰই {p}% পাই {m} নম্বৰৰ ব্যৱধানত অনুত্তীৰ্ণ হয়। উত্তীৰ্ণ নম্বৰ {q}% হ'লে মুঠ নম্বৰ নিৰ্ণয় কৰা।",
        v, ("pct_fail", [p, q, m]),
        f"The gap is {q} - {p} = {q-p}% = {m} marks, so maximum = {m} x 100 / {q-p} = {num_str(v)}.",
        f"ব্যৱধান {q} - {p} = {q-p}% = {m} নম্বৰ, সেয়ে মুঠ = {m} x 100 / {q-p} = {num_str(v)}।")

# 14. Votes difference
for p, q, d in [(57, 43, 1820), (62, 38, 2880), (54, 46, 960), (67, 33, 5100), (59, 41, 1980), (56, 44, 1080)]:
    v = Fraction(d * 100, p - q)
    put(f"Two candidates got {p}% and {q}% of the valid votes. The winner got {d} more votes. Find the total valid votes.",
        f"দুজন প্ৰাৰ্থীয়ে বৈধ ভোটৰ {p}% আৰু {q}% পায়। বিজয়ীয়ে {d} টা বেছি ভোট পায়। মুঠ বৈধ ভোট নিৰ্ণয় কৰা।",
        v, ("pct_votes", [p, q, d]),
        f"Difference = {p} - {q} = {p-q}% = {d}, so total = {d} x 100 / {p-q} = {num_str(v)}.",
        f"পাৰ্থক্য = {p} - {q} = {p-q}% = {d}, সেয়ে মুঠ = {d} x 100 / {p-q} = {num_str(v)}।")

# 15. Price up, consumption down
for p, q in [(28, 35), (17, 23), (35, 42), (42, 35), (23, 26), (56, 64)]:
    v = Fraction(10000 - (100 + p) * (100 - q), 100)
    put(f"The price of a commodity rises by {p}% and consumption falls by {q}%. Find the percentage decrease in expenditure.",
        f"এটা সামগ্ৰীৰ দাম {p}% বাঢ়ে আৰু ব্যৱহাৰ {q}% কমে। ব্যয়ৰ শতাংশ হ্ৰাস নিৰ্ণয় কৰা।",
        v, ("pct_commodity", [p, q]),
        f"Expenditure factor = (100 + {p})(100 - {q})/10000, so decrease = {pct_str(v)}.",
        f"ব্যয়ৰ গুণক = (100 + {p})(100 - {q})/10000, সেয়ে হ্ৰাস = {pct_str(v)}।", pct=True)

# 16. Fraction to percent
for n, d in [(13, 17), (19, 24), (23, 40), (29, 50), (37, 80), (43, 125)]:
    v = Fraction(n * 100, d)
    put(f"Express {n}/{d} as a percentage.", f"{n}/{d} ক শতাংশত প্ৰকাশ কৰা।", v, ("pct_frac", [n, d]),
        f"{n}/{d} = ({n} / {d}) x 100 = {pct_str(v)}.",
        f"{n}/{d} = ({n} / {d}) x 100 = {pct_str(v)}।", pct=True)

# 17. Decimal to percent
for x in ["0.1875", "0.0625", "0.1125", "0.425", "0.0375", "0.6875"]:
    v = Fraction(x) * 100
    put(f"Express {x} as a percentage.", f"{x} ক শতাংশত প্ৰকাশ কৰা।", v, ("pct_decimal", [x]),
        f"{x} x 100 = {pct_str(v)}.",
        f"{x} x 100 = {pct_str(v)}।", pct=True)

# 18. Weighted average of two percentages
for p, q, na, nb in [(18, 27, 45, 75), (23, 32, 80, 120), (37, 43, 60, 90), (17, 29, 125, 75), (42, 58, 90, 60), (28, 36, 150, 100)]:
    v = Fraction(p * na + q * nb, na + nb)
    put(f"Two alloys contain {p}% and {q}% copper. If {na} kg of the first is mixed with {nb} kg of the second, find the percentage of copper in the mixture.",
        f"দুটা সংকৰত {p}% আৰু {q}% তাম আছে। প্ৰথমৰ {na} কিলোগ্ৰাম আৰু দ্বিতীয়ৰ {nb} কিলোগ্ৰাম মিহলালে মিশ্ৰণত তামৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pct_mix", [p, q, na, nb]),
        f"Copper = {p}% of {na} + {q}% of {nb} = {num_str(Fraction(p*na,100))} + {num_str(Fraction(q*nb,100))}; total mass = {na+nb}; percent = {pct_str(v)}.",
        f"তাম = {na} ৰ {p}% + {nb} ৰ {q}% = {num_str(Fraction(p*na,100))} + {num_str(Fraction(q*nb,100))}; মুঠ ভৰ = {na+nb}; শতাংশ = {pct_str(v)}।", pct=True)

# 19. Two successive decreases
for p, q in [(17, 23), (23, 17), (28, 19), (19, 28), (37, 14), (42, 16)]:
    v = Fraction(10000 - (100 - p) * (100 - q), 100)
    put(f"A number is decreased by {p}% and then by {q}%. Find the net percentage decrease.",
        f"এটা সংখ্যা প্ৰথমে {p}% আৰু তাৰ পিছত {q}% হ্ৰাস কৰা হয়। মুঠ শতাংশ হ্ৰাস নিৰ্ণয় কৰা।",
        v, ("pct_successive_dec", [p, q]),
        f"Net factor = (100 - {p})(100 - {q})/10000, so net decrease = {pct_str(v)}.",
        f"মুঠ গুণক = (100 - {p})(100 - {q})/10000, সেয়ে মুঠ হ্ৰাস = {pct_str(v)}।", pct=True)

# 20. Percentage error
for measured, true in [(1848, 1680), (2304, 1920), (3024, 2520), (3456, 2880), (4500, 3600), (2376, 1980)]:
    v = Fraction((measured - true) * 100, true)
    put(f"A student measures a length as {measured} cm instead of the true {true} cm. Find the percentage error.",
        f"এজন ছাত্ৰই প্ৰকৃত {true} চেমিৰ সলনি {measured} চেমি জোখে। শতাংশ ত্ৰুটি নিৰ্ণয় কৰা।",
        v, ("pct_error", [measured, true]),
        f"Error = {measured} - {true} = {measured-true}; percent error = ({measured-true} / {true}) x 100 = {pct_str(v)}.",
        f"ত্ৰুটি = {measured} - {true} = {measured-true}; শতাংশ ত্ৰুটি = ({measured-true} / {true}) x 100 = {pct_str(v)}।", pct=True)

write_bank("percentage", rows)

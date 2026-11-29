#!/usr/bin/env python3
"""Partnership bank: 20 families, six each, 119 generated + sample."""

from fractions import Fraction
from math import gcd
from combo_bank import add, write_bank, num_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, money=False, pct=False):
    if money:
        add(rows, en, as_, f"Rs {num_str(v)}", dists(v, prefix="Rs "), exp_en, exp_as, verify)
    elif pct:
        add(rows, en, as_, f"{num_str(v)}%", dists(v, suffix="%", pct=True), exp_en, exp_as, verify)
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


# 1. Equal time, capital ratio, B's share (sample family)
for C1, C2, T1, T2, P in [(10000, 15000, 12, 12, 5000), (5000, 4000, 12, 12, 9000),
                          (6000, 9000, 12, 12, 15000), (8000, 12000, 12, 12, 10000),
                          (12000, 8000, 12, 12, 17000), (15000, 10000, 12, 12, 21000)]:
    v = Fraction(P * C2 * T2, C1 * T1 + C2 * T2)
    put(f"A invests Rs {C1:,} and B invests Rs {C2:,} in a business. If the profit is Rs {P:,}, what is B's share?",
        f"এটা ব্যৱসায়ত A য়ে {C1} টকা আৰু B য়ে {C2} টকা বিনিয়োগ কৰে। লাভ {P} টকা হ'লে B ৰ অংশ কিমান?",
        v, ("part_share", [C1, C2, T1, T2, P]),
        f"Capital ratio = {C1} : {C2} = {ratio(C1,C2)}; B's share = ({C2} / {C1+C2}) x {P} = Rs {num_str(v)}.",
        f"মূলধনৰ অনুপাত = {C1} : {C2} = {ratio(C1,C2)}; B ৰ অংশ = ({C2} / {C1+C2}) x {P} = {num_str(v)} টকা।", money=True)

# 2. Profit ratio from capital and time
for C1, C2, T1, T2 in [(5000, 4000, 12, 6), (6000, 9000, 8, 12), (8000, 12000, 6, 12),
                       (10000, 15000, 12, 6), (12000, 8000, 9, 12), (15000, 10000, 6, 12)]:
    ans = ratio(C1 * T1, C2 * T2)
    rput(f"A invests Rs {C1} for {T1} months and B invests Rs {C2} for {T2} months. Find the ratio of their profit shares.",
         f"A য়ে {T1} মাহৰ বাবে {C1} টকা আৰু B য়ে {T2} মাহৰ বাবে {C2} টকা বিনিয়োগ কৰে। লাভৰ অংশৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(C1, C2), ratio(T1, T2), ratio(C2*T2, C1*T1), ratio(C1*T2, C2*T1)], ("part_ratio", [C1, C2, T1, T2]),
         f"Profit ratio = {C1} x {T1} : {C2} x {T2} = {C1*T1} : {C2*T2} = {ans}.",
         f"লাভৰ অনুপাত = {C1} x {T1} : {C2} x {T2} = {C1*T1} : {C2*T2} = {ans}।")

# 3. Total profit from one share
for S, a, b in [(3000, 2, 3), (4000, 4, 5), (6000, 3, 5), (7000, 7, 9), (9000, 5, 7), (15000, 5, 7)]:
    v = Fraction(S * (a + b), a)
    put(f"A and B share profit in the ratio {a} : {b}. If A gets Rs {S}, find the total profit.",
        f"A আৰু B য়ে {a} : {b} অনুপাতত লাভ ভাগ কৰে। A য়ে {S} টকা পায়। মুঠ লাভ নিৰ্ণয় কৰা।",
        v, ("part_total", [S, a, b]),
        f"A's {a} parts = Rs {S}; total = {a+b} parts = Rs {num_str(v)}.",
        f"A ৰ {a} অংশ = {S} টকা; মুঠ = {a+b} ভাগ = {num_str(v)} টকা।", money=True)

# 4. Capital ratio from profit ratio and time
for a, b, T1, T2 in [(2, 3, 12, 8), (3, 4, 9, 6), (5, 7, 6, 12), (4, 5, 6, 10), (7, 9, 12, 6), (8, 11, 9, 12)]:
    ans = ratio(a * T2, b * T1)
    rput(f"Two partners share profit in the ratio {a} : {b}. Their investments were for {T1} months and {T2} months. Find the ratio of their capitals.",
         f"দুজন অংশীদাৰে {a} : {b} অনুপাতত লাভ ভাগ কৰে। বিনিয়োগ {T1} মাহ আৰু {T2} মাহৰ আছিল। মূলধনৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(a*T1, b*T2), ratio(b*T2, a*T1), ratio(a*T2, b*T1+1)], ("part_capital", [a, b, T1, T2]),
         f"Capital ratio = {a*T2} : {b*T1} = {ans}.",
         f"মূলধনৰ অনুপাত = {a*T2} : {b*T1} = {ans}।")

# 5. Time ratio from profit ratio and capital
for a, b, C1, C2 in [(2, 3, 5000, 4000), (3, 4, 6000, 9000), (5, 7, 8000, 12000),
                     (4, 5, 10000, 15000), (7, 9, 12000, 8000), (8, 11, 15000, 10000)]:
    ans = ratio(a * C2, b * C1)
    rput(f"Two partners invest Rs {C1} and Rs {C2} and share profit in the ratio {a} : {b}. Find the ratio of their investment periods.",
         f"দুজন অংশীদাৰে {C1} টকা আৰু {C2} টকা বিনিয়োগ কৰি {a} : {b} অনুপাতত লাভ ভাগ কৰে। বিনিয়োগ সময়ৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(a*C1, b*C2), ratio(b*C1, a*C2), ratio(a*C2, b*C1+1)], ("part_time", [a, b, C1, C2]),
         f"Time ratio = {a*C2} : {b*C1} = {ans}.",
         f"সময়ৰ অনুপাত = {a*C2} : {b*C1} = {ans}।")

# 6. B joins after some months
for C1, C2, m, P in [(12000, 8000, 4, 13000), (15000, 10000, 3, 16000), (20000, 12000, 6, 11000),
                     (18000, 9000, 5, 25000), (24000, 16000, 4, 28000), (30000, 18000, 2, 25000)]:
    v = Fraction(P * C2 * (12 - m), C1 * 12 + C2 * (12 - m))
    put(f"A starts a business with Rs {C1}. After {m} months B joins with Rs {C2}. At the end of the year the profit is Rs {P}. Find B's share.",
        f"A য়ে {C1} টকাৰে ব্যৱসায় আৰম্ভ কৰে। {m} মাহৰ পিছত B য়ে {C2} টকাৰে যোগ দিয়ে। বছৰৰ শেষত লাভ {P} টকা। B ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("part_join", [C1, C2, m, P]),
        f"A's capital-months = {C1*12}; B's = {C2*(12-m)}; B's share = Rs {num_str(v)}.",
        f"A ৰ মূলধন-মাহ = {C1*12}; B ৰ = {C2*(12-m)}; B ৰ অংশ = {num_str(v)} টকা।", money=True)

# 7. A withdraws after some months
for C1, C2, m, P in [(12000, 8000, 6, 14000), (15000, 10000, 8, 12000), (18000, 12000, 4, 14000),
                     (20000, 15000, 9, 22000), (24000, 16000, 3, 26000), (30000, 20000, 6, 24000)]:
    v = Fraction(P * C1 * m, C1 * m + C2 * 12)
    put(f"A and B start with Rs {C1} and Rs {C2}. After {m} months A withdraws. At the end of the year the profit is Rs {P}. Find A's share.",
        f"A আৰু B য়ে {C1} টকা আৰু {C2} টকাৰে আৰম্ভ কৰে। {m} মাহৰ পিছত A য়ে উলিয়াই লয়। বছৰৰ শেষত লাভ {P} টকা। A ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("part_withdraw", [C1, C2, m, P]),
        f"A's capital-months = {C1*m}; B's = {C2*12}; A's share = Rs {num_str(v)}.",
        f"A ৰ মূলধন-মাহ = {C1*m}; B ৰ = {C2*12}; A ৰ অংশ = {num_str(v)} টকা।", money=True)

# 8. Working partner salary
for S, P in [(5000, 25000), (6000, 30000), (8000, 40000), (10000, 50000), (12000, 60000), (15000, 75000)]:
    v = Fraction(S) + Fraction(P - S, 2)
    put(f"A working partner receives a salary of Rs {S} and an equal share of the remaining profit. If the total profit is Rs {P}, find his total income.",
        f"এজন কৰ্মী অংশীদাৰে {S} টকা মজুৰি আৰু বাকী লাভৰ সমান অংশ পায়। মুঠ লাভ {P} টকা হ'লে তেওঁৰ মুঠ আয় নিৰ্ণয় কৰা।",
        v, ("part_salary", [S, P]),
        f"Remaining = {P} - {S} = {P-S}; total = {S} + {num_str(Fraction(P-S,2))} = Rs {num_str(v)}.",
        f"বাকী = {P} - {S} = {P-S}; মুঠ = {S} + {num_str(Fraction(P-S,2))} = {num_str(v)} টকা।", money=True)

# 9. Loss sharing
for L, a, b in [(9000, 2, 3), (12000, 5, 7), (18000, 4, 5), (24000, 7, 9), (30000, 11, 13), (36000, 5, 7)]:
    v = Fraction(L * a, a + b)
    put(f"A and B invest in the ratio {a} : {b}. If the business suffers a loss of Rs {L}, find A's share of the loss.",
        f"A আৰু B য়ে {a} : {b} অনুপাতত বিনিয়োগ কৰে। ব্যৱসায়ত {L} টকা লোকচান হ'লে A ৰ লোকচানৰ অংশ নিৰ্ণয় কৰা।",
        v, ("part_loss", [L, a, b]),
        f"A's loss = ({a} / {a+b}) x {L} = Rs {num_str(v)}.",
        f"A ৰ লোকচান = ({a} / {a+b}) x {L} = {num_str(v)} টকা।", money=True)

# 10. Three partners
for C1, C2, C3, T1, T2, T3, P in [(10000, 20000, 30000, 12, 12, 12, 12000), (12000, 18000, 24000, 12, 12, 12, 18000),
                                    (15000, 10000, 20000, 8, 12, 6, 15000), (20000, 15000, 25000, 6, 12, 9, 35000),
                                    (24000, 18000, 30000, 12, 8, 6, 34000), (30000, 20000, 40000, 4, 6, 12, 18000)]:
    total = C1 * T1 + C2 * T2 + C3 * T3
    v = Fraction(P * C2 * T2, total)
    put(f"A, B and C invest Rs {C1} for {T1} months, Rs {C2} for {T2} months and Rs {C3} for {T3} months. If the profit is Rs {P}, find B's share.",
        f"A, B আৰু C য়ে {T1} মাহৰ বাবে {C1} টকা, {T2} মাহৰ বাবে {C2} টকা আৰু {T3} মাহৰ বাবে {C3} টকা বিনিয়োগ কৰে। লাভ {P} টকা হ'লে B ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("part_three", [C1, C2, C3, T1, T2, T3, P]),
        f"Capital-months = {C1*T1} : {C2*T2} : {C3*T3}; B's share = Rs {num_str(v)}.",
        f"মূলধন-মাহ = {C1*T1} : {C2*T2} : {C3*T3}; B ৰ অংশ = {num_str(v)} টকা।", money=True)

# 11. Share as a percentage
for C1, C2 in [(5000, 15000), (8000, 12000), (12000, 18000), (15000, 35000), (24000, 36000), (18000, 42000)]:
    v = Fraction(C1 * 100, C1 + C2)
    put(f"A and B invest Rs {C1} and Rs {C2} for the same period. What percentage of the total profit does A get?",
        f"A আৰু B য়ে একে সময়ৰ বাবে {C1} টকা আৰু {C2} টকা বিনিয়োগ কৰে। মুঠ লাভৰ কিমান শতাংশ A য়ে পায়?",
        v, ("part_percent", [C1, C2]),
        f"A's share = {C1} / ({C1}+{C2}) x 100 = {num_str(v)}%.",
        f"A ৰ অংশ = {C1} / ({C1}+{C2}) x 100 = {num_str(v)}%।", pct=True)

# 12. Missing capital
for C1, T1, T2, S, P in [(10000, 12, 6, 5000, 15000), (12000, 8, 12, 6000, 18000), (15000, 6, 9, 7500, 22500),
                          (20000, 12, 8, 12000, 30000), (18000, 9, 12, 9000, 27000), (24000, 6, 12, 8000, 32000)]:
    v = Fraction(C1 * T1 * (P - S), S * T2)
    put(f"A invests Rs {C1} for {T1} months and gets Rs {S} out of a total profit of Rs {P}. If B's money was invested for {T2} months, find B's capital.",
        f"A য়ে {T1} মাহৰ বাবে {C1} টকা বিনিয়োগ কৰি মুঠ লাভ {P} টকাৰ পৰা {S} টকা পায়। B ৰ ধন {T2} মাহৰ বাবে বিনিয়োগ হ'লে B ৰ মূলধন নিৰ্ণয় কৰা।",
        v, ("part_missing_capital", [C1, T1, T2, S, P]),
        f"C2 = {C1} x {T1} x ({P}-{S}) / ({S} x {T2}) = Rs {num_str(v)}.",
        f"C2 = {C1} x {T1} x ({P}-{S}) / ({S} x {T2}) = {num_str(v)} টকা।", money=True)

# 13. Missing time
for C1, T1, C2, S, P in [(10000, 12, 8000, 20000, 20000), (12000, 12, 9000, 24000, 24000), (15000, 12, 10000, 30000, 30000),
                          (18000, 6, 12000, 36000, 36000), (20000, 12, 15000, 40000, 40000), (24000, 6, 18000, 48000, 48000)]:
    v = Fraction(C1 * T1 * (P - S), S * C2)
    put(f"A invests Rs {C1} for {T1} months and gets Rs {S} out of a total profit of Rs {P}. B invests Rs {C2}; find the period of B's investment.",
        f"A য়ে {T1} মাহৰ বাবে {C1} টকা বিনিয়োগ কৰি মুঠ লাভ {P} টকাৰ পৰা {S} টকা পায়। B য়ে {C2} টকা বিনিয়োগ কৰে; B ৰ সময় নিৰ্ণয় কৰা।",
        v, ("part_missing_time", [C1, T1, C2, S, P]),
        f"T2 = {C1} x {T1} x ({P}-{S}) / ({S} x {C2}) = {num_str(v)} months.",
        f"T2 = {C1} x {T1} x ({P}-{S}) / ({S} x {C2}) = {num_str(v)} মাহ।")

# 14. Profit ratio from capital and time ratios
for a, b, c, d in [(2, 3, 4, 5), (3, 4, 5, 7), (4, 5, 7, 9), (5, 6, 8, 11), (6, 7, 9, 10), (7, 8, 10, 13)]:
    ans = ratio(a * c, b * d)
    rput(f"The capitals of A and B are in the ratio {a} : {b} and their investment periods are in the ratio {c} : {d}. Find the ratio of their profits.",
         f"A আৰু B ৰ মূলধন {a} : {b} আৰু বিনিয়োগ সময় {c} : {d} অনুপাতত আছে। লাভৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(a, b), ratio(a*d, b*c), ratio(b*d, a*c)], ("part_profit_ratio", [a, b, c, d]),
         f"Profit ratio = {a*c} : {b*d} = {ans}.",
         f"লাভৰ অনুপাত = {a*c} : {b*d} = {ans}।")

# 15. Average capital when capital changes
for C1, T1, C2 in [(12000, 6, 8000), (15000, 4, 9000), (18000, 8, 12000), (20000, 3, 15000), (24000, 6, 18000), (30000, 4, 24000)]:
    v = Fraction(C1 * T1 + C2 * (12 - T1), 12)
    put(f"A invests Rs {C1} for the first {T1} months and Rs {C2} for the remaining months. Find his average capital for the year.",
        f"A য়ে প্ৰথম {T1} মাহৰ বাবে {C1} টকা আৰু বাকী মাহবোৰৰ বাবে {C2} টকা বিনিয়োগ কৰে। বছৰৰ গড় মূলধন নিৰ্ণয় কৰা।",
        v, ("part_average_capital", [C1, T1, C2]),
        f"Average = ({C1} x {T1} + {C2} x {12-T1}) / 12 = Rs {num_str(v)}.",
        f"গড় = ({C1} x {T1} + {C2} x {12-T1}) / 12 = {num_str(v)} টকা।", money=True)

# 16. Interest on capital, then equal split
for C1, C2, r, P in [(10000, 20000, 10, 15000), (12000, 18000, 10, 18000), (15000, 25000, 8, 20000),
                      (20000, 30000, 12, 30000), (24000, 36000, 10, 36000), (30000, 45000, 8, 42000)]:
    interest = Fraction(C1 * r, 100)
    total_interest = Fraction((C1 + C2) * r, 100)
    v = interest + (Fraction(P) - total_interest) / 2
    put(f"A and B invest Rs {C1} and Rs {C2}. Interest at {r}% per annum is paid on capital first and the remaining profit is shared equally. If the total profit is Rs {P}, find A's total income.",
        f"A আৰু B য়ে {C1} টকা আৰু {C2} টকা বিনিয়োগ কৰে। প্ৰথমে মূলধনত বছৰি {r}% সুত দিয়া হয় আৰু বাকী লাভ সমানে ভাগ কৰা হয়। মুঠ লাভ {P} টকা হ'লে A ৰ মুঠ আয় নিৰ্ণয় কৰা।",
        v, ("part_interest", [C1, C2, r, P]),
        f"Interest = {num_str(interest)}; remaining = {num_str(Fraction(P)-total_interest)}; A gets {num_str(interest)} + half = Rs {num_str(v)}.",
        f"সুত = {num_str(interest)}; বাকী = {num_str(Fraction(P)-total_interest)}; A ৰ অংশ = {num_str(interest)} + আধা = {num_str(v)} টকা।", money=True)

# 17. Capital increases after some months
for C1, C2, C3, m in [(10000, 15000, 20000, 6), (12000, 18000, 24000, 4), (15000, 20000, 30000, 6),
                       (20000, 25000, 40000, 3), (24000, 30000, 48000, 8), (30000, 36000, 60000, 4)]:
    ans = ratio(C1 * m + C2 * (12 - m), C3 * 12)
    rput(f"A starts with Rs {C1}, increases it to Rs {C2} after {m} months, and B invests Rs {C3} for the whole year. Find the ratio of their profits.",
         f"A য়ে {C1} টকাৰে আৰম্ভ কৰি {m} মাহৰ পিছত {C2} টকা কৰে, আৰু B য়ে গোটেই বছৰ {C3} টকা বিনিয়োগ কৰে। লাভৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(C1 * 12, C3 * 12), ratio(C2 * 12, C3 * 12), ratio(C1 * m, C3 * 12), ratio(C2 * (12 - m), C3 * 12)], ("part_new_capital", [C1, C2, C3, m]),
         f"A's capital-months = {C1*m + C2*(12-m)}; B's = {C3*12}; ratio = {ans}.",
         f"A ৰ মূলধন-মাহ = {C1*m + C2*(12-m)}; B ৰ = {C3*12}; অনুপাত = {ans}।")

# 18. Total capital from one partner's capital
for C1, a, b, c in [(10000, 2, 3, 5), (12000, 3, 4, 5), (15000, 4, 5, 6), (18000, 5, 7, 8), (21000, 6, 7, 9), (24000, 5, 7, 8)]:
    v = Fraction(C1 * (a + b + c), a)
    put(f"A, B and C share profits in the ratio {a} : {b} : {c}. If A's capital is Rs {C1}, find the total capital.",
        f"A, B আৰু C য়ে {a} : {b} : {c} অনুপাতত লাভ ভাগ কৰে। A ৰ মূলধন {C1} টকা হ'লে মুঠ মূলধন নিৰ্ণয় কৰা।",
        v, ("part_total_capital", [C1, a, b, c]),
        f"A's {a} parts = Rs {C1}; total = {a+b+c} parts = Rs {num_str(v)}.",
        f"A ৰ {a} অংশ = {C1} টকা; মুঠ = {a+b+c} ভাগ = {num_str(v)} টকা।", money=True)

# 19. Equal profit shares, missing time
for C1, C2, T1 in [(12000, 8000, 12), (15000, 10000, 8), (18000, 12000, 6), (20000, 15000, 9), (24000, 16000, 6), (30000, 20000, 8)]:
    v = Fraction(C1 * T1, C2)
    put(f"A and B have equal profit shares. A invests Rs {C1} for {T1} months and B invests Rs {C2}. Find B's investment period.",
        f"A আৰু B ৰ লাভৰ অংশ সমান। A য়ে {T1} মাহৰ বাবে {C1} টকা আৰু B য়ে {C2} টকা বিনিয়োগ কৰে। B ৰ সময় নিৰ্ণয় কৰা।",
        v, ("part_equal_share", [C1, C2, T1]),
        f"{C1} x {T1} = {C2} x T2, so T2 = {num_str(v)} months.",
        f"{C1} x {T1} = {C2} x T2, সেয়ে T2 = {num_str(v)} মাহ।")

# 20. Capital changes, find A's share
for C1, C2, C3, P in [(10000, 15000, 20000, 26000), (12000, 18000, 24000, 36000), (15000, 20000, 30000, 38000),
                       (20000, 25000, 40000, 51000), (24000, 30000, 48000, 37000), (30000, 36000, 60000, 47000)]:
    A = C1 * 6 + C2 * 6
    B = C3 * 12
    v = Fraction(P * A, A + B)
    put(f"A invests Rs {C1} for the first 6 months and Rs {C2} for the next 6 months. B invests Rs {C3} for the whole year. If the profit is Rs {P}, find A's share.",
        f"A য়ে প্ৰথম ৬ মাহৰ বাবে {C1} টকা আৰু পৰৱৰ্তী ৬ মাহৰ বাবে {C2} টকা বিনিয়োগ কৰে। B য়ে গোটেই বছৰ {C3} টকা বিনিয়োগ কৰে। লাভ {P} টকা হ'লে A ৰ অংশ নিৰ্ণয় কৰা।",
        v, ("part_capital_change", [C1, C2, C3, P]),
        f"A's capital-months = {A}; B's = {B}; A's share = Rs {num_str(v)}.",
        f"A ৰ মূলধন-মাহ = {A}; B ৰ = {B}; A ৰ অংশ = {num_str(v)} টকা।", money=True)

write_bank("partnership", rows)

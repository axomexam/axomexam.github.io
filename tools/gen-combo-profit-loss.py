#!/usr/bin/env python3
"""Profit & Loss bank: 20 question families, six each, 119 generated + sample."""

from fractions import Fraction
from combo_bank import add, write_bank, num_str, pct_str, dists

rows = []


def put(en, as_, v, verify, exp_en, exp_as, pct=False, money=False):
    if money:
        add(rows, en, as_, f"Rs {num_str(v)}", dists(v, prefix="Rs "), exp_en, exp_as, verify)
    elif pct:
        add(rows, en, as_, pct_str(v), dists(v, suffix="%", pct=True), exp_en, exp_as, verify)
    else:
        add(rows, en, as_, num_str(v), dists(v), exp_en, exp_as, verify)


# 1. Profit percent
for cp, sp in [(1240, 1513), (1850, 2257), (2460, 3075), (1720, 2107), (2850, 3705), (3950, 4977)]:
    v = Fraction((sp - cp) * 100, cp)
    put(f"A shopkeeper buys an article for Rs {cp} and sells it for Rs {sp}. Find the profit percentage.",
        f"এজন দোকানীয়ে {cp} টকাত বস্তু কিনি {sp} টকাত বিক্ৰী কৰে। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_profit_pct", [cp, sp]),
        f"Profit = {sp} - {cp} = {sp-cp}; profit % = ({sp-cp} / {cp}) x 100 = {pct_str(v)}.",
        f"লাভ = {sp} - {cp} = {sp-cp}; লাভ % = ({sp-cp} / {cp}) x 100 = {pct_str(v)}।", pct=True)

# 2. Loss percent
for cp, sp in [(1240, 987), (1850, 1489), (2460, 1907), (1720, 1359), (2850, 2138), (3950, 2923)]:
    v = Fraction((cp - sp) * 100, cp)
    put(f"A shopkeeper buys an article for Rs {cp} and sells it for Rs {sp}. Find the loss percentage.",
        f"এজন দোকানীয়ে {cp} টকাত বস্তু কিনি {sp} টকাত বিক্ৰী কৰে। লোকচানৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_loss_pct", [cp, sp]),
        f"Loss = {cp} - {sp} = {cp-sp}; loss % = ({cp-sp} / {cp}) x 100 = {pct_str(v)}.",
        f"লোকচান = {cp} - {sp} = {cp-sp}; লোকচান % = ({cp-sp} / {cp}) x 100 = {pct_str(v)}।", pct=True)

# 3. Selling price from cost and profit
for cp, p in [(1240, 17), (1850, 23), (2460, 28), (1720, 37), (2850, 42), (3950, 56)]:
    v = Fraction(cp * (100 + p), 100)
    put(f"An article costs Rs {cp}. At what price should it be sold to gain {p}%?",
        f"এটা বস্তুৰ ক্ৰয় মূল্য {cp} টকা। {p}% লাভ কৰিবলৈ কিমান টকাত বিক্ৰী কৰিব?",
        v, ("pl_sp_profit", [cp, p]),
        f"Selling price = {cp} x (100 + {p}) / 100 = Rs {num_str(v)}.",
        f"বিক্ৰী মূল্য = {cp} x (100 + {p}) / 100 = {num_str(v)} টকা।", money=True)

# 4. Selling price from cost and loss
for cp, p in [(1240, 17), (1850, 23), (2460, 28), (1720, 12.5), (2850, 42), (3950, 56)]:
    v = Fraction(cp) * (100 - Fraction(str(p))) / 100
    put(f"An article costs Rs {cp}. At what price should it be sold to lose {p}%?",
        f"এটা বস্তুৰ ক্ৰয় মূল্য {cp} টকা। {p}% লোকচান কৰিবলৈ কিমান টকাত বিক্ৰী কৰিব?",
        v, ("pl_sp_loss", [cp, p]),
        f"Selling price = {cp} x (100 - {p}) / 100 = Rs {num_str(v)}.",
        f"বিক্ৰী মূল্য = {cp} x (100 - {p}) / 100 = {num_str(v)} টকা।", money=True)

# 5. Cost price from selling price and profit
for sp, p in [(1513, 17), (2257, 23), (3075, 28), (2107, 37), (3705, 42), (4977, 56)]:
    v = Fraction(sp * 100, 100 + p)
    put(f"An article is sold for Rs {sp} at a profit of {p}%. Find its cost price.",
        f"এটা বস্তু {p}% লাভত {sp} টকাত বিক্ৰী কৰা হয়। ইয়াৰ ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("pl_cp_profit", [sp, p]),
        f"Cost price = {sp} x 100 / (100 + {p}) = Rs {num_str(v)}.",
        f"ক্ৰয় মূল্য = {sp} x 100 / (100 + {p}) = {num_str(v)} টকা।", money=True)

# 6. Cost price from selling price and loss
for sp, p in [(987, 17), (1489, 23), (1907, 28), (1359, 12.5), (2138, 42), (2923, 56)]:
    v = Fraction(sp * 100) / (100 - Fraction(str(p)))
    put(f"An article is sold for Rs {sp} at a loss of {p}%. Find its cost price.",
        f"এটা বস্তু {p}% লোকচানত {sp} টকাত বিক্ৰী কৰা হয়। ইয়াৰ ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("pl_cp_loss", [sp, p]),
        f"Cost price = {sp} x 100 / (100 - {p}) = Rs {num_str(v)}.",
        f"ক্ৰয় মূল্য = {sp} x 100 / (100 - {p}) = {num_str(v)} টকা।", money=True)

# 7. Profit amount
for cp, sp in [(1240, 1513), (1850, 2257), (2460, 3075), (1720, 2107), (2850, 3705), (3950, 4977)]:
    v = sp - cp
    put(f"An article bought for Rs {cp} is sold for Rs {sp}. Find the profit amount.",
        f"{cp} টকাত কিনা বস্তু {sp} টকাত বিক্ৰী কৰা হয়। লাভৰ পৰিমাণ নিৰ্ণয় কৰা।",
        v, ("pl_profit_amt", [cp, sp]),
        f"Profit = {sp} - {cp} = Rs {num_str(v)}.",
        f"লাভ = {sp} - {cp} = {num_str(v)} টকা।", money=True)

# 8. Loss amount
for cp, sp in [(1240, 987), (1850, 1489), (2460, 1907), (1720, 1359), (2850, 2138), (3950, 2923)]:
    v = cp - sp
    put(f"An article bought for Rs {cp} is sold for Rs {sp}. Find the loss amount.",
        f"{cp} টকাত কিনা বস্তু {sp} টকাত বিক্ৰী কৰা হয়। লোকচানৰ পৰিমাণ নিৰ্ণয় কৰা।",
        v, ("pl_loss_amt", [cp, sp]),
        f"Loss = {cp} - {sp} = Rs {num_str(v)}.",
        f"লোকচান = {cp} - {sp} = {num_str(v)} টকা।", money=True)

# 9. Two articles, equal profit and loss percent
for p in [17, 23, 28, 37, 42, 56]:
    v = Fraction(p * p, 100)
    put(f"Two articles are sold at Rs 1000 each, one at {p}% profit and the other at {p}% loss. Find the net loss percentage.",
        f"দুটা বস্তু প্ৰতিটো 1000 টকাত বিক্ৰী কৰা হয়, এটা {p}% লাভত আৰু আনটো {p}% লোকচানত। মুঠ লোকচানৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_two_items", [p]),
        f"Net loss % = p²/100 = {p}²/100 = {pct_str(v)}.",
        f"মুঠ লোকচান % = p²/100 = {p}²/100 = {pct_str(v)}।", pct=True)

# 10. False weight
for true_w, false_w in [(1000, 850), (1000, 875), (1200, 960), (1500, 1125), (900, 720), (800, 625)]:
    v = Fraction((true_w - false_w) * 100, false_w)
    put(f"A shopkeeper uses a {false_w} g weight instead of 1 kg. Find his profit percentage.",
        f"এজন দোকানীয়ে 1 কিলোগ্ৰামৰ সলনি {false_w} গ্ৰাম ওজন ব্যৱহাৰ কৰে। তেওঁৰ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_false_weight", [true_w, false_w]),
        f"Profit % = ({true_w} - {false_w}) / {false_w} x 100 = {pct_str(v)}.",
        f"লাভ % = ({true_w} - {false_w}) / {false_w} x 100 = {pct_str(v)}।", pct=True)

# 11. Markup then discount
for p, q in [(42, 17), (56, 23), (37, 23), (63, 37), (28, 17), (75, 42)]:
    v = Fraction((100 + p) * (100 - q) - 10000, 100)
    put(f"A trader marks his goods {p}% above cost and allows a discount of {q}%. Find his profit percentage.",
        f"এজন ব্যৱসায়ীয়ে বস্তুৰ মূল্য ক্ৰয় মূল্যতকৈ {p}% বেছি লিখি {q}% ৰেহাই দিয়ে। তেওঁৰ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_markup_discount", [p, q]),
        f"Profit % = (100 + {p})(100 - {q})/100 - 100 = {pct_str(v)}.",
        f"লাভ % = (100 + {p})(100 - {q})/100 - 100 = {pct_str(v)}।", pct=True)

# 12. CP:SP ratio
for a, b in [(13, 17), (17, 23), (23, 28), (28, 37), (37, 42), (42, 56)]:
    v = Fraction((b - a) * 100, a)
    put(f"The cost price and selling price of an article are in the ratio {a}:{b}. Find the profit percentage.",
        f"এটা বস্তুৰ ক্ৰয় মূল্য আৰু বিক্ৰী মূল্যৰ অনুপাত {a}:{b}। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_ratio", [a, b]),
        f"Profit % = ({b} - {a}) / {a} x 100 = {pct_str(v)}.",
        f"লাভ % = ({b} - {a}) / {a} x 100 = {pct_str(v)}।", pct=True)

# 13. Two articles, same CP, one profit one loss
for p, q in [(28, 17), (37, 23), (42, 28), (56, 37), (63, 42), (75, 56)]:
    v = Fraction(p - q, 2)
    put(f"Two articles have the same cost price. One is sold at {p}% profit and the other at {q}% loss. Find the overall profit percentage.",
        f"দুটা বস্তুৰ ক্ৰয় মূল্য সমান। এটা {p}% লাভত আৰু আনটো {q}% লোকচানত বিক্ৰী কৰা হয়। মুঠ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_equal_cp", [p, q]),
        f"Overall % = ({p} - {q}) / 2 = {pct_str(v)}.",
        f"মুঠ % = ({p} - {q}) / 2 = {pct_str(v)}।", pct=True)

# 14. Sold below cost
for cp, p, actual in [(1240, 17, 1100), (1850, 23, 1600), (2460, 28, 2100), (1720, 15, 1500), (2850, 42, 2400), (3950, 56, 3300)]:
    v = Fraction((cp - actual) * 100, cp)
    put(f"To gain {p}%, an article costing Rs {cp} should be sold for Rs {num_str(Fraction(cp*(100+p),100))}. If it is sold for Rs {actual}, find the loss percentage.",
        f"{p}% লাভ কৰিবলৈ {cp} টকাৰ বস্তু {num_str(Fraction(cp*(100+p),100))} টকাত বিক্ৰী কৰিব লাগে। যদি {actual} টকাত বিক্ৰী কৰা হয়, লোকচানৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_sell_to_gain", [cp, actual]),
        f"Loss = {cp} - {actual} = {cp-actual}; loss % = ({cp-actual} / {cp}) x 100 = {pct_str(v)}.",
        f"লোকচান = {cp} - {actual} = {cp-actual}; লোকচান % = ({cp-actual} / {cp}) x 100 = {pct_str(v)}।", pct=True)

# 15. Sold at a fraction of CP
for n, d in [(7, 10), (11, 15), (13, 20), (17, 25), (19, 30), (23, 40)]:
    v = Fraction((d - n) * 100, d)
    put(f"An article is sold at {n}/{d} of its cost price. Find the loss percentage.",
        f"এটা বস্তু ক্ৰয় মূল্যৰ {n}/{d} অংশত বিক্ৰী কৰা হয়। লোকচানৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_fraction", [n, d]),
        f"Loss % = (1 - {n}/{d}) x 100 = {pct_str(v)}.",
        f"লোকচান % = (1 - {n}/{d}) x 100 = {pct_str(v)}।", pct=True)

# 16. Sold at a multiple of CP
for k in ["1.75", "2.25", "2.75", "3.25", "3.75", "4.5"]:
    v = (Fraction(k) - 1) * 100
    put(f"An article is sold at {k} times its cost price. Find the profit percentage.",
        f"এটা বস্তু ক্ৰয় মূল্যৰ {k} গুণত বিক্ৰী কৰা হয়। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_double", [k]),
        f"Profit % = ({k} - 1) x 100 = {pct_str(v)}.",
        f"লাভ % = ({k} - 1) x 100 = {pct_str(v)}।", pct=True)

# 17. Two-stage profit
for p, q, final in [(17, 23, 2255), (23, 17, 2255), (28, 19, 3192), (19, 28, 3192), (37, 14, 4431), (14, 37, 4431)]:
    v = Fraction(final * 10000, (100 + p) * (100 + q))
    put(f"A sells an article to B at {p}% profit, and B sells it to C at {q}% profit. If C pays Rs {final}, find A's cost price.",
        f"A এ B ক {p}% লাভত বস্তু বিক্ৰী কৰে, B এ C ক {q}% লাভত বিক্ৰী কৰে। C এ {final} টকা দিলে A ৰ ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("pl_chain", [p, q, final]),
        f"A's cost = {final} x 10000 / ((100 + {p})(100 + {q})) = Rs {num_str(v)}.",
        f"A ৰ ক্ৰয় = {final} x 10000 / ((100 + {p})(100 + {q})) = {num_str(v)} টকা।", money=True)

# 18. CP of x = SP of y
for x, y in [(17, 12), (23, 16), (28, 20), (37, 25), (42, 30), (56, 40)]:
    v = Fraction((x - y) * 100, y)
    put(f"The cost price of {x} articles equals the selling price of {y} articles. Find the profit percentage.",
        f"{x} টা বস্তুৰ ক্ৰয় মূল্য {y} টা বস্তুৰ বিক্ৰী মূল্যৰ সমান। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_articles", [x, y]),
        f"Profit % = ({x} - {y}) / {y} x 100 = {pct_str(v)}.",
        f"লাভ % = ({x} - {y}) / {y} x 100 = {pct_str(v)}।", pct=True)

# 19. Mixed quantities at different profits
for q1, p1, q2, p2 in [(3, 17, 4, 23), (5, 23, 3, 17), (4, 28, 5, 37), (7, 37, 2, 28), (3, 42, 2, 56), (5, 56, 4, 42)]:
    v = Fraction(q1 * p1 + q2 * p2, q1 + q2)
    put(f"{q1} kg of goods bought at {p1}% profit is mixed with {q2} kg bought at {p2}% profit. Find the overall profit percentage.",
        f"{p1}% লাভত কিনা {q1} কিলোগ্ৰাম সামগ্ৰী {p2}% লাভত কিনা {q2} কিলোগ্ৰামৰ সৈতে মিহলালে মুঠ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_mix", [q1, p1, q2, p2]),
        f"Overall % = ({q1} x {p1} + {q2} x {p2}) / ({q1} + {q2}) = {pct_str(v)}.",
        f"মুঠ % = ({q1} x {p1} + {q2} x {p2}) / ({q1} + {q2}) = {pct_str(v)}।", pct=True)

# 20. Overhead included
for cp, overhead, sp in [(5200, 650, 6600), (7800, 975, 10300), (9600, 1200, 12900), (11200, 1400, 15100), (6400, 800, 8500), (8800, 1100, 11600)]:
    total = cp + overhead
    v = Fraction((sp - total) * 100, total)
    put(f"A trader buys goods for Rs {cp}, spends Rs {overhead} on transport, and sells them for Rs {sp}. Find the profit percentage.",
        f"এজন ব্যৱসায়ীয়ে {cp} টকাত সামগ্ৰী কিনি পৰিবহনত {overhead} টকা খৰচ কৰি {sp} টকাত বিক্ৰী কৰে। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("pl_overall", [cp, overhead, sp]),
        f"Total cost = {cp} + {overhead} = {total}; profit = {sp} - {total} = {sp-total}; profit % = {pct_str(v)}.",
        f"মুঠ খৰচ = {cp} + {overhead} = {total}; লাভ = {sp} - {total} = {sp-total}; লাভ % = {pct_str(v)}।", pct=True)

write_bank("profit-loss", rows)

#!/usr/bin/env python3
"""Discount bank: 20 question families, six each, 119 generated + sample."""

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


# 1. Selling price after discount
for mp, p in [(1200, 20), (1500, 15), (2000, 30), (2400, 25), (3200, 12.5), (1000, 40)]:
    v = Fraction(mp) * (100 - Fraction(str(p))) / 100
    put(f"The marked price of an article is Rs {mp} and the discount is {p}%. Find the selling price.",
        f"এটা বস্তুৰ লিখা মূল্য {mp} টকা আৰু ৰেহাই {p}%। বিক্ৰী মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_sp", [mp, p]),
        f"Selling price = {mp} x (100 - {p}) / 100 = Rs {num_str(v)}.",
        f"বিক্ৰী মূল্য = {mp} x (100 - {p}) / 100 = {num_str(v)} টকা।", money=True)

# 2. Discount percent
for mp, sp in [(1200, 960), (1500, 1275), (2000, 1400), (2500, 1875), (3200, 2800), (1000, 600)]:
    v = Fraction((mp - sp) * 100, mp)
    put(f"The marked price of an article is Rs {mp} and it is sold for Rs {sp}. Find the discount percentage.",
        f"এটা বস্তুৰ লিখা মূল্য {mp} টকা আৰু {sp} টকাত বিক্ৰী কৰা হয়। ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_pct", [mp, sp]),
        f"Discount = {mp} - {sp} = {mp-sp}; discount % = ({mp-sp} / {mp}) x 100 = {pct_str(v)}.",
        f"ৰেহাই = {mp} - {sp} = {mp-sp}; ৰেহাই % = ({mp-sp} / {mp}) x 100 = {pct_str(v)}।", pct=True)

# 3. Marked price from selling price
for sp, p in [(960, 20), (1275, 15), (1400, 30), (1800, 25), (2800, 12.5), (600, 40)]:
    v = Fraction(sp * 100) / (100 - Fraction(str(p)))
    put(f"After a discount of {p}%, an article is sold for Rs {sp}. Find its marked price.",
        f"{p}% ৰেহাইৰ পিছত এটা বস্তু {sp} টকাত বিক্ৰী কৰা হয়। ইয়াৰ লিখা মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_mp", [sp, p]),
        f"Marked price = {sp} x 100 / (100 - {p}) = Rs {num_str(v)}.",
        f"লিখা মূল্য = {sp} x 100 / (100 - {p}) = {num_str(v)} টকা।", money=True)

# 4. Discount amount
for mp, p in [(1200, 20), (1500, 15), (2000, 30), (2400, 25), (3200, 12.5), (1000, 40)]:
    v = Fraction(mp) * Fraction(str(p)) / 100
    put(f"The marked price of an article is Rs {mp}. A discount of {p}% is allowed. Find the discount amount.",
        f"এটা বস্তুৰ লিখা মূল্য {mp} টকা। {p}% ৰেহাই দিয়া হয়। ৰেহাইৰ পৰিমাণ নিৰ্ণয় কৰা।",
        v, ("disc_amt", [mp, p]),
        f"Discount = {mp} x {p} / 100 = Rs {num_str(v)}.",
        f"ৰেহাই = {mp} x {p} / 100 = {num_str(v)} টকা।", money=True)

# 5. Two successive discounts
for p, q in [(20, 15), (25, 15), (10, 20), (30, 25), (15, 25), (40, 10)]:
    v = Fraction(10000 - (100 - p) * (100 - q), 100)
    put(f"Two successive discounts of {p}% and {q}% are allowed. Find the net discount percentage.",
        f"{p}% আৰু {q}% ৰ দুটা ক্ৰমিক ৰেহাই দিয়া হয়। মুঠ ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_succ", [p, q]),
        f"Net discount = 100 - (100 - {p})(100 - {q})/100 = {pct_str(v)}.",
        f"মুঠ ৰেহাই = 100 - (100 - {p})(100 - {q})/100 = {pct_str(v)}।", pct=True)

# 6. Selling price after two discounts
for mp, p, q in [(1000, 20, 10), (2000, 25, 20), (1500, 10, 20), (2400, 30, 20), (800, 15, 25), (3200, 40, 10)]:
    v = Fraction(mp * (100 - p) * (100 - q), 10000)
    put(f"The marked price is Rs {mp}. Two successive discounts of {p}% and {q}% are given. Find the final selling price.",
        f"লিখা মূল্য {mp} টকা। {p}% আৰু {q}% ৰ দুটা ক্ৰমিক ৰেহাই দিয়া হয়। চূড়ান্ত বিক্ৰী মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_succ_sp", [mp, p, q]),
        f"Selling price = {mp} x (100 - {p})/100 x (100 - {q})/100 = Rs {num_str(v)}.",
        f"বিক্ৰী মূল্য = {mp} x (100 - {p})/100 x (100 - {q})/100 = {num_str(v)} টকা।", money=True)

# 7. Markup then discount
for cp, p, q in [(500, 45, 25), (800, 55, 20), (1200, 65, 25), (640, 30, 10), (750, 35, 10), (900, 75, 40)]:
    v = Fraction((100 + p) * (100 - q) - 10000, 100)
    put(f"A trader marks his goods {p}% above cost and gives a discount of {q}%. Find his profit percentage.",
        f"এজন ব্যৱসায়ীয়ে বস্তুৰ মূল্য ক্ৰয় মূল্যতকৈ {p}% বেছি লিখি {q}% ৰেহাই দিয়ে। তেওঁৰ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_markup", [p, q]),
        f"Profit % = (100 + {p})(100 - {q})/100 - 100 = {pct_str(v)}.",
        f"লাভ % = (100 + {p})(100 - {q})/100 - 100 = {pct_str(v)}।", pct=True)

# 8. Cost price from MP, discount and profit
for mp, p, q in [(1200, 20, 20), (1800, 25, 20), (2400, 20, 20), (3000, 25, 25), (1600, 25, 25), (2800, 30, 40)]:
    v = Fraction(mp * (100 - p), 100 + q)
    put(f"The marked price of an article is Rs {mp}. After a discount of {p}%, it is sold at a profit of {q}%. Find the cost price.",
        f"এটা বস্তুৰ লিখা মূল্য {mp} টকা। {p}% ৰেহাইৰ পিছত {q}% লাভত বিক্ৰী কৰা হয়। ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_cp", [mp, p, q]),
        f"Cost price = {mp} x (100 - {p}) / (100 + {q}) = Rs {num_str(v)}.",
        f"ক্ৰয় মূল্য = {mp} x (100 - {p}) / (100 + {q}) = {num_str(v)} টকা।", money=True)

# 9. Marked price from CP, profit and discount
for cp, p, q in [(500, 20, 20), (800, 25, 20), (1200, 20, 25), (640, 25, 20), (750, 20, 25), (1000, 20, 20)]:
    v = Fraction(cp * (100 + p) * 100, 100 - q)
    put(f"An article costing Rs {cp} is marked so that after a discount of {q}% the trader still gains {p}%. Find the marked price.",
        f"{cp} টকাৰ বস্তু এনেকৈ লিখা হয় যে {q}% ৰেহাইৰ পিছতো {p}% লাভ হয়। লিখা মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_mp_profit", [cp, p, q]),
        f"Marked price = {cp} x (100 + {p}) x 100 / (100 - {q}) = Rs {num_str(v)}.",
        f"লিখা মূল্য = {cp} x (100 + {p}) x 100 / (100 - {q}) = {num_str(v)} টকা।", money=True)

# 10. Three successive discounts
for p, q, r in [(10, 20, 25), (20, 10, 25), (25, 20, 10), (30, 10, 20), (20, 20, 20), (40, 10, 10)]:
    v = Fraction(1000000 - (100 - p) * (100 - q) * (100 - r), 10000)
    put(f"Three successive discounts of {p}%, {q}% and {r}% are allowed. Find the net discount percentage.",
        f"{p}%, {q}% আৰু {r}% ৰ তিনিটা ক্ৰমিক ৰেহাই দিয়া হয়। মুঠ ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_three", [p, q, r]),
        f"Net discount = 100 - (100 - {p})(100 - {q})(100 - {r})/10000 = {pct_str(v)}.",
        f"মুঠ ৰেহাই = 100 - (100 - {p})(100 - {q})(100 - {r})/10000 = {pct_str(v)}।", pct=True)

# 11. Single vs successive
for p, q, r in [(30, 20, 10), (40, 25, 20), (25, 15, 20), (35, 20, 15), (50, 30, 20), (20, 10, 15)]:
    v = Fraction(10000 - (100 - q) * (100 - r), 100)
    put(f"A shop offers either a single discount of {p}% or two successive discounts of {q}% and {r}%. Find the net discount in the successive scheme.",
        f"এখন দোকানে {p}% এটা ৰেহাই বা {q}% আৰু {r}% ৰ দুটা ক্ৰমিক ৰেহাইৰ ভিতৰত এটা দিয়ে। ক্ৰমিক আঁচনিত মুঠ ৰেহাই নিৰ্ণয় কৰা।",
        v, ("disc_succ", [q, r]),
        f"Successive net = 100 - (100 - {q})(100 - {r})/100 = {pct_str(v)}.",
        f"ক্ৰমিক মুঠ = 100 - (100 - {q})(100 - {r})/100 = {pct_str(v)}।", pct=True)

# 12. Buy x get y free
for x, y in [(4, 1), (3, 1), (9, 1), (8, 2), (7, 3), (15, 5)]:
    v = Fraction(y * 100, x + y)
    put(f"A shopkeeper offers {y} articles free with every {x} articles bought. Find the discount percentage.",
        f"এজন দোকানীয়ে {x} টা বস্তু কিনিলে {y} টা বিনামূলীয়া দিয়ে। ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_free", [x, y]),
        f"Discount % = {y} / ({x} + {y}) x 100 = {pct_str(v)}.",
        f"ৰেহাই % = {y} / ({x} + {y}) x 100 = {pct_str(v)}।", pct=True)

# 13. Discount then tax
for mp, p, q in [(1000, 20, 10), (2000, 25, 20), (1500, 10, 20), (2400, 30, 10), (800, 15, 25), (3200, 40, 20)]:
    v = Fraction(mp * (100 - p) * (100 + q), 10000)
    put(f"The marked price is Rs {mp}. A discount of {p}% is given, then {q}% tax is added. Find the final price.",
        f"লিখা মূল্য {mp} টকা। {p}% ৰেহাইৰ পিছত {q}% কৰ যোগ হয়। চূড়ান্ত মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_tax", [mp, p, q]),
        f"Final price = {mp} x (100 - {p})/100 x (100 + {q})/100 = Rs {num_str(v)}.",
        f"চূড়ান্ত মূল্য = {mp} x (100 - {p})/100 x (100 + {q})/100 = {num_str(v)} টকা।", money=True)

# 14. CP from MP, discount and profit (second set)
for mp, p, q in [(1000, 20, 25), (1500, 20, 25), (2400, 25, 20), (3000, 20, 25), (800, 25, 20), (1200, 10, 20)]:
    v = Fraction(mp * (100 - p), 100 + q)
    put(f"After a discount of {p}% on the marked price of Rs {mp}, a shopkeeper gains {q}%. Find the cost price.",
        f"{mp} টকা লিখা মূল্যত {p}% ৰেহাই দি এজন দোকানীয়ে {q}% লাভ কৰে। ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_cp", [mp, p, q]),
        f"Cost price = {mp} x (100 - {p}) / (100 + {q}) = Rs {num_str(v)}.",
        f"ক্ৰয় মূল্য = {mp} x (100 - {p}) / (100 + {q}) = {num_str(v)} টকা।", money=True)

# 15. CP from MP, discount and loss
for mp, p, q in [(1200, 25, 20), (1600, 25, 20), (2400, 30, 20), (3000, 25, 20), (2000, 30, 20), (4000, 30, 20)]:
    v = Fraction(mp * (100 - p), 100 - q)
    put(f"After a discount of {p}% on the marked price of Rs {mp}, a shopkeeper loses {q}%. Find the cost price.",
        f"{mp} টকা লিখা মূল্যত {p}% ৰেহাই দি এজন দোকানীয়ে {q}% লোকচান কৰে। ক্ৰয় মূল্য নিৰ্ণয় কৰা।",
        v, ("disc_cp_loss", [mp, p, q]),
        f"Cost price = {mp} x (100 - {p}) / (100 - {q}) = Rs {num_str(v)}.",
        f"ক্ৰয় মূল্য = {mp} x (100 - {p}) / (100 - {q}) = {num_str(v)} টকা।", money=True)

# 16. SP as a fraction of MP
for n, d in [(4, 5), (5, 8), (3, 4), (7, 10), (9, 10), (11, 20)]:
    v = Fraction((d - n) * 100, d)
    put(f"An article is sold at {n}/{d} of its marked price. Find the discount percentage.",
        f"এটা বস্তু লিখা মূল্যৰ {n}/{d} অংশত বিক্ৰী কৰা হয়। ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_fraction", [n, d]),
        f"Discount % = (1 - {n}/{d}) x 100 = {pct_str(v)}.",
        f"ৰেহাই % = (1 - {n}/{d}) x 100 = {pct_str(v)}।", pct=True)

# 17. Marked price rise then discount
for p, q in [(20, 20), (10, 20), (25, 30), (50, 60), (30, 40), (40, 50)]:
    v = Fraction(10000 - (100 + p) * (100 - q), 100)
    put(f"The marked price is increased by {p}% and then a discount of {q}% is allowed. Find the net percentage decrease in the selling price.",
        f"লিখা মূল্য {p}% বৃদ্ধি কৰি তাৰ পিছত {q}% ৰেহাই দিয়া হয়। বিক্ৰী মূল্যৰ মুঠ শতাংশ হ্ৰাস নিৰ্ণয় কৰা।",
        v, ("disc_rise_fall", [p, q]),
        f"Net factor = (100 + {p})(100 - {q})/10000, so decrease = {pct_str(v)}.",
        f"মুঠ গুণক = (100 + {p})(100 - {q})/10000, সেয়ে হ্ৰাস = {pct_str(v)}।", pct=True)

# 18. Two articles, same MP, different discounts
for p, q in [(10, 20), (15, 25), (20, 30), (5, 15), (25, 35), (12, 18)]:
    v = Fraction(p + q, 2)
    put(f"Two articles have the same marked price. One is sold at a discount of {p}% and the other at {q}%. Find the average discount percentage.",
        f"দুটা বস্তুৰ লিখা মূল্য সমান। এটা {p}% আৰু আনটো {q}% ৰেহাইত বিক্ৰী কৰা হয়। গড় ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_two_articles", [p, q]),
        f"Average discount = ({p} + {q}) / 2 = {pct_str(v)}.",
        f"গড় ৰেহাই = ({p} + {q}) / 2 = {pct_str(v)}।", pct=True)

# 19. Markup needed for discount and profit
for p, q in [(20, 20), (25, 20), (20, 25), (40, 20), (50, 20), (60, 25)]:
    v = Fraction((100 + q) * 100, 100 - p) - 100
    put(f"After allowing a discount of {p}%, a trader still gains {q}%. Find the percentage by which the marked price is above the cost price.",
        f"{p}% ৰেহাই দিয়েও এজন ব্যৱসায়ীয়ে {q}% লাভ কৰে। লিখা মূল্য ক্ৰয় মূল্যতকৈ কিমান শতাংশ বেছি?",
        v, ("disc_break_even", [p, q]),
        f"Markup % = (100 + {q})/(100 - {p}) x 100 - 100 = {pct_str(v)}.",
        f"বৰ্ধিত % = (100 + {q})/(100 - {p}) x 100 - 100 = {pct_str(v)}।", pct=True)

# 20. Discount percent from amount
for mp, amt in [(1200, 300), (1500, 300), (2000, 500), (2400, 600), (3200, 800), (1000, 150)]:
    v = Fraction(amt * 100, mp)
    put(f"The marked price of an article is Rs {mp} and the discount amount is Rs {amt}. Find the discount percentage.",
        f"এটা বস্তুৰ লিখা মূল্য {mp} টকা আৰু ৰেহাইৰ পৰিমাণ {amt} টকা। ৰেহাইৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("disc_actual", [mp, amt]),
        f"Discount % = {amt} / {mp} x 100 = {pct_str(v)}.",
        f"ৰেহাই % = {amt} / {mp} x 100 = {pct_str(v)}।", pct=True)

write_bank("discount", rows)

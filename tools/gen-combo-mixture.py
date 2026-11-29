#!/usr/bin/env python3
"""Mixture & Alligation bank: 20 families, six each, 119 generated + sample."""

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


# 1. Alligation ratio (sample family)
for p, q, m in [(40, 60, 45), (20, 30, 24), (10, 40, 25), (15, 35, 20), (40, 60, 48), (30, 50, 38)]:
    ans = ratio(q - m, m - p)
    rput(f"In what ratio must rice at Rs {p} per kg be mixed with rice at Rs {q} per kg so that the mixture costs Rs {m} per kg?",
         f"{p} টকা কিলো চাউলৰ লগত {q} টকা কিলো চাউল কিমান অনুপাতত মিহলাব লাগিব যাতে মিশ্ৰণৰ দাম {m} টকা কিলো হয়?",
         ans, [ratio(q - m, m - p + 1), ratio(m - p, q - m), ratio(q - p, m - p), ratio(q - m, q - p)],
         ("mix_alligation", [p, q, m]),
         f"Alligation gives ({q} - {m}) : ({m} - {p}) = {q-m} : {m-p} = {ans}.",
         f"সংযোগ পদ্ধতিত ({q} - {m}) : ({m} - {p}) = {q-m} : {m-p} = {ans}।")

# 2. Two concentrations mixed
for p, q, a, b in [(20, 30, 2, 3), (10, 40, 3, 2), (25, 50, 4, 1), (15, 35, 5, 3), (40, 60, 2, 3), (5, 25, 7, 3)]:
    v = Fraction(p * a + q * b, a + b)
    put(f"{a} litres of a {p}% solution is mixed with {b} litres of a {q}% solution. Find the concentration of the mixture.",
        f"{a} লিটাৰ {p}% দ্ৰৱৰ লগত {b} লিটাৰ {q}% দ্ৰৱ মিহলালে মিশ্ৰণৰ ঘনত্ব নিৰ্ণয় কৰা।",
        v, ("mix_two", [p, q, a, b]),
        f"Concentration = ({p} x {a} + {q} x {b}) / ({a} + {b}) = {num_str(v)}%.",
        f"ঘনত্ব = ({p} x {a} + {q} x {b}) / ({a} + {b}) = {num_str(v)}%।", pct=True)

# 3. Cost of a mixture
for a, b, p, q in [(2, 3, 40, 60), (3, 2, 30, 50), (4, 1, 25, 50), (5, 3, 20, 36), (2, 3, 80, 120), (7, 3, 15, 25)]:
    v = Fraction(p * a + q * b, a + b)
    put(f"{a} kg of rice at Rs {p} per kg is mixed with {b} kg at Rs {q} per kg. Find the cost of the mixture per kg.",
        f"{a} কিলো {p} টকা কিলো চাউলৰ লগত {b} কিলো {q} টকা কিলো চাউল মিহলালে মিশ্ৰণৰ প্ৰতি কিলো দাম নিৰ্ণয় কৰা।",
        v, ("mix_price", [a, b, p, q]),
        f"Cost per kg = ({p} x {a} + {q} x {b}) / ({a} + {b}) = Rs {num_str(v)}.",
        f"প্ৰতি কিলো দাম = ({p} x {a} + {q} x {b}) / ({a} + {b}) = {num_str(v)} টকা।", money=True)

# 4. Add water to dilute
for V, p, q in [(40, 20, 10), (50, 25, 10), (60, 30, 15), (80, 40, 20), (100, 50, 25), (120, 60, 30)]:
    v = Fraction(V * (p - q), q)
    put(f"{V} litres of a {p}% solution is diluted with water to {q}%. How much water is added?",
        f"{V} লিটাৰ {p}% দ্ৰৱত পানী মিহলাই {q}% কৰিব লাগে। কিমান পানী মিহলাব লাগিব?",
        v, ("mix_add_water", [V, p, q]),
        f"Water added = {V} x ({p} - {q}) / {q} = {num_str(v)} litres.",
        f"পানী = {V} x ({p} - {q}) / {q} = {num_str(v)} লিটাৰ।")

# 5. Evaporate water to concentrate
for V, p, q in [(40, 20, 25), (60, 30, 40), (80, 20, 40), (100, 25, 50), (120, 30, 60), (200, 40, 50)]:
    v = Fraction(V * (q - p), q)
    put(f"{V} litres of a {p}% salt solution is evaporated to {q}%. How much water is lost?",
        f"{V} লিটাৰ {p}% লুণৰ দ্ৰৱ বাষ্পীভৱন কৰি {q}% কৰা হয়। কিমান পানী নষ্ট হয়?",
        v, ("mix_evaporate", [V, p, q]),
        f"Water lost = {V} x ({q} - {p}) / {q} = {num_str(v)} litres.",
        f"পানী = {V} x ({q} - {p}) / {q} = {num_str(v)} লিটাৰ।")

# 6. Remove and replace once
for V, x in [(40, 4), (50, 5), (60, 6), (80, 8), (100, 10), (120, 12)]:
    v = V - x
    put(f"A vessel contains {V} litres of pure milk. {x} litres are removed and replaced with water. How much milk remains?",
        f"এটা পাত্ৰত {V} লিটাৰ খাটী গাখীৰ আছে। {x} লিটাৰ উলিয়াই পানী ভৰোৱা হয়। কিমান গাখীৰ থাকিব?",
        v, ("mix_replace", [V, x]),
        f"Milk left = {V} - {x} = {v} litres.",
        f"গাখীৰ = {V} - {x} = {v} লিটাৰ।")

# 7. Remove and replace twice
for V, x in [(40, 4), (50, 5), (60, 6), (80, 8), (100, 10), (120, 12)]:
    v = Fraction(V) * (Fraction(V - x, V) ** 2)
    put(f"A vessel contains {V} litres of pure milk. {x} litres are removed and replaced with water, and the process is repeated once more. How much milk remains?",
        f"এটা পাত্ৰত {V} লিটাৰ খাতী গাখীৰ আছে। {x} লিটাৰ উলিয়াই পানী ভৰোৱা হয়, আৰু এই কাম আৰু এবাৰ পুনৰাবৃত্তি কৰা হয়। কিমান গাখীৰ থাকিব?",
        v, ("mix_repeated", [V, x, 2]),
        f"Milk left = {V} x (({V} - {x}) / {V})² = {num_str(v)} litres.",
        f"গাখীৰ = {V} x (({V} - {x}) / {V})² = {num_str(v)} লিটাৰ।")

# 8. Three varieties
for q1, q2, q3, p1, p2, p3 in [(2, 3, 5, 10, 20, 30), (1, 2, 3, 10, 20, 40), (3, 2, 1, 20, 30, 50),
                                (2, 2, 1, 15, 25, 45), (1, 3, 4, 12, 18, 30), (4, 3, 2, 25, 30, 40)]:
    v = Fraction(q1 * p1 + q2 * p2 + q3 * p3, q1 + q2 + q3)
    put(f"{q1} kg at Rs {p1}, {q2} kg at Rs {p2} and {q3} kg at Rs {p3} per kg are mixed. Find the cost per kg.",
        f"{q1} কিলো {p1} টকা, {q2} কিলো {p2} টকা আৰু {q3} কিলো {p3} টকা কিলো মিহলালে প্ৰতি কিলো দাম নিৰ্ণয় কৰা।",
        v, ("mix_three", [q1, q2, q3, p1, p2, p3]),
        f"Cost per kg = ({q1}x{p1} + {q2}x{p2} + {q3}x{p3}) / {q1+q2+q3} = Rs {num_str(v)}.",
        f"প্ৰতি কিলো = ({q1}x{p1} + {q2}x{p2} + {q3}x{p3}) / {q1+q2+q3} = {num_str(v)} টকা।", money=True)

# 9. Two vessels, equal quantities
for a, b, c, d in [(3, 1, 2, 3), (4, 1, 1, 1), (2, 1, 3, 2), (5, 3, 1, 1), (7, 3, 1, 4), (2, 3, 4, 5)]:
    milk = a * (c + d) + c * (a + b)
    water = b * (c + d) + d * (a + b)
    ans = ratio(milk, water)
    rput(f"Two vessels contain milk and water in the ratios {a} : {b} and {c} : {d}. Equal quantities are mixed. Find the ratio of milk to water in the mixture.",
         f"দুটা পাত্ৰত গাখীৰ আৰু পানী {a} : {b} আৰু {c} : {d} অনুপাতত আছে। সমান পৰিমাণ মিহলালে মিশ্ৰণত গাখীৰ আৰু পানীৰ অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(water, milk), ratio(milk + 1, water), ratio(milk, water + 1), ratio(a + c, b + d)],
         ("mix_two_vessels", [a, b, c, d]),
         f"Milk : water = {milk} : {water} = {ans}.",
         f"গাখীৰ : পানী = {milk} : {water} = {ans}।")

# 10. Equal quantities
for p, q in [(20, 50), (25, 45), (10, 30), (15, 35), (5, 25), (40, 60)]:
    v = Fraction(p + q, 2)
    put(f"Equal quantities of {p}% and {q}% solutions are mixed. Find the concentration of the mixture.",
        f"{p}% আৰু {q}% দ্ৰৱৰ সমান পৰিমাণ মিহলালে মিশ্ৰণৰ ঘনত্ব নিৰ্ণয় কৰা।",
        v, ("mix_equal", [p, q]),
        f"Concentration = ({p} + {q}) / 2 = {num_str(v)}%.",
        f"ঘনত্ব = ({p} + {q}) / 2 = {num_str(v)}%।", pct=True)

# 11. Mix and sell at a price
for p, q, a, b, s in [(20, 30, 2, 3, 32.5), (10, 20, 1, 1, 18), (15, 25, 1, 1, 26),
                      (40, 60, 1, 1, 60), (25, 35, 3, 1, 33), (50, 70, 2, 3, 80.6)]:
    cost = Fraction(p * a + q * b, a + b)
    v = Fraction((Fraction(str(s)) - cost) * 100, cost)
    put(f"A trader mixes {a} kg at Rs {p} per kg with {b} kg at Rs {q} per kg and sells the mixture at Rs {s} per kg. Find the profit percentage.",
        f"এজন ব্যৱসায়ীয়ে {a} কিলো {p} টকা কিলোৰ লগত {b} কিলো {q} টকা কিলো মিহলাই {s} টকা কিলোত বিক্ৰী কৰে। লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("mix_profit", [p, q, a, b, s]),
        f"Cost = {num_str(cost)}; profit % = ({s} - {num_str(cost)}) / {num_str(cost)} x 100 = {num_str(v)}%.",
        f"খৰচ = {num_str(cost)}; লাভ % = ({s} - {num_str(cost)}) / {num_str(cost)} x 100 = {num_str(v)}%।", pct=True)

# 12. Adulteration profit
for a, b in [(4, 1), (5, 1), (10, 1), (20, 1), (8, 2), (4, 3)]:
    v = Fraction(b * 100, a)
    put(f"A shopkeeper mixes water with milk in the ratio {a} : {b} and sells the mixture at the cost price of milk. Find his profit percentage.",
        f"এজন দোকানীয়ে গাখীৰৰ লগত পানী {a} : {b} অনুপাতত মিহলাই গাখীৰৰ ক্ৰয় মূল্যত বিক্ৰী কৰে। তেওঁৰ লাভৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("mix_cheat", [a, b]),
        f"Profit % = ({b} / {a}) x 100 = {num_str(v)}%.",
        f"লাভ % = ({b} / {a}) x 100 = {num_str(v)}%।", pct=True)

# 13. Add pure milk
for V, p, q in [(60, 40, 50), (80, 25, 50), (120, 25, 40), (50, 20, 50), (60, 30, 60), (80, 40, 60)]:
    v = Fraction(V * (q - p), 100 - q)
    put(f"{V} litres of a mixture contains {p}% milk. How much pure milk must be added to make it {q}% milk?",
        f"{V} লিটাৰ মিশ্ৰণত {p}% গাখীৰ আছে। {q}% গাখীৰ কৰিবলৈ কিমান খাটী গাখীৰ মিহলাব লাগিব?",
        v, ("mix_add_pure", [V, p, q]),
        f"Pure milk to add = {V} x ({q} - {p}) / (100 - {q}) = {num_str(v)} litres.",
        f"খাটী গাখীৰ = {V} x ({q} - {p}) / (100 - {q}) = {num_str(v)} লিটাৰ।")

# 14. Milk and water, add water to target
for milk, water, target in [(40, 20, 50), (50, 30, 50), (60, 20, 40), (80, 20, 50), (100, 50, 50), (120, 30, 40)]:
    v = Fraction(milk * 100, target) - (milk + water)
    put(f"A vessel has {milk} litres of milk and {water} litres of water. How much water must be added to make the milk {target}% of the mixture?",
        f"এটা পাত্ৰত {milk} লিটাৰ গাখীৰ আৰু {water} লিটাৰ পানী আছে। মিশ্ৰণত গাখীৰ {target}% কৰিবলৈ কিমান পানী মিহলাব লাগিব?",
        v, ("mix_concentration", [milk, water, target]),
        f"Target total = {milk} x 100 / {target} = {num_str(Fraction(milk*100,target))}; water to add = {num_str(v)} litres.",
        f"লক্ষ্য মুঠ = {milk} x 100 / {target} = {num_str(Fraction(milk*100,target))}; পানী = {num_str(v)} লিটাৰ।")

# 15. Alligation total quantity
for p, q, m, N in [(20, 30, 24, 100), (10, 40, 25, 90), (15, 35, 20, 120), (40, 60, 48, 75), (5, 25, 15, 80), (30, 50, 38, 125)]:
    v = Fraction(N * (q - m), q - p)
    put(f"How many kg of a commodity at Rs {p} per kg must be mixed with a commodity at Rs {q} per kg to obtain {N} kg of a mixture worth Rs {m} per kg?",
        f"{N} কিলো {m} টকা কিলো মিশ্ৰণ পাবলৈ {p} টকা কিলো সামগ্ৰী কিমান কিলো {q} টকা কিলো সামগ্ৰীৰ লগত মিহলাব লাগিব?",
        v, ("mix_alligation_amount", [p, q, m, N]),
        f"Ratio = ({q}-{m}) : ({m}-{p}) = {q-m} : {m-p}; cheaper quantity = {N} x {q-m} / {q-p} = {num_str(v)} kg.",
        f"অনুপাত = ({q}-{m}) : ({m}-{p}) = {q-m} : {m-p}; সস্তা = {N} x {q-m} / {q-p} = {num_str(v)} কিলো।")

# 16. Milk-water ratio after adding water
for V, a, b, x in [(40, 3, 1, 10), (60, 2, 1, 10), (80, 4, 1, 20), (50, 3, 2, 5), (100, 7, 3, 20), (120, 5, 3, 30)]:
    milk = Fraction(V * a, a + b)
    water = Fraction(V * b, a + b) + x
    ans = ratio(int(milk), int(water))
    rput(f"{V} litres of a mixture contains milk and water in the ratio {a} : {b}. If {x} litres of water is added, find the new ratio of milk to water.",
         f"{V} লিটাৰ মিশ্ৰণত গাখীৰ আৰু পানী {a} : {b} অনুপাতত আছে। {x} লিটাৰ পানী মিহলালে গাখীৰ আৰু পানীৰ নতুন অনুপাত নিৰ্ণয় কৰা।",
         ans, [ratio(int(milk) + 1, int(water)), ratio(int(water), int(milk)), ratio(int(milk), int(water) + 1), ratio(a, b)],
         ("mix_milk_water_ratio", [V, a, b, x]),
         f"Milk = {num_str(milk)} L, water = {num_str(water)} L; ratio = {ans}.",
         f"গাখীৰ = {num_str(milk)} লিটাৰ, পানী = {num_str(water)} লিটাৰ; অনুপাত = {ans}।")

# 17. Dry fruit
for W, p, q in [(100, 80, 20), (150, 80, 25), (240, 75, 25), (300, 90, 40), (400, 85, 40), (500, 95, 50)]:
    v = Fraction(W * (100 - p), 100 - q)
    put(f"Fresh fruit contains {p}% water and dry fruit contains {q}% water. How much dry fruit is obtained from {W} kg of fresh fruit?",
        f"সতেজ ফলত {p}% পানী আৰু শুকান ফলত {q}% পানী থাকে। {W} কিলো সতেজ ফলৰ পৰা কিমান শুকান ফল পোৱা যাব?",
        v, ("mix_dry_fruit", [W, p, q]),
        f"Dry matter = {W} x (100 - {p})/100 = {num_str(Fraction(W*(100-p),100))} kg; dry fruit = that / ((100-{q})/100) = {num_str(v)} kg.",
        f"শুকান পদাৰ্থ = {W} x (100 - {p})/100 = {num_str(Fraction(W*(100-p),100))} কিলো; শুকান ফল = {num_str(v)} কিলো।")

# 18. Add salt
for V, p, x in [(100, 20, 25), (200, 10, 40), (300, 25, 75), (400, 25, 100), (500, 40, 100), (600, 40, 120)]:
    v = Fraction(Fraction(V * p, 100) + x, V + x) * 100
    put(f"{V} litres of a {p}% salt solution has {x} kg of salt added. Find the new percentage of salt.",
        f"{V} লিটাৰ {p}% লুণৰ দ্ৰৱত {x} কিলো লুণ মিহলালে নতুন লুণৰ শতাংশ নিৰ্ণয় কৰা।",
        v, ("mix_salt_add", [V, p, x]),
        f"New % = ({num_str(Fraction(V*p,100))} + {x}) / ({V} + {x}) x 100 = {num_str(v)}%.",
        f"নতুন % = ({num_str(Fraction(V*p,100))} + {x}) / ({V} + {x}) x 100 = {num_str(v)}%।", pct=True)

# 19. Selling price for a target profit
for p, q, a, b, g in [(20, 30, 2, 3, 20), (10, 20, 1, 1, 25), (15, 25, 3, 2, 30),
                      (40, 60, 1, 1, 20), (25, 35, 3, 1, 20), (50, 70, 2, 3, 30)]:
    cost = Fraction(p * a + q * b, a + b)
    v = cost * (100 + g) / 100
    put(f"A trader mixes {a} kg at Rs {p} per kg with {b} kg at Rs {q} per kg. At what price per kg should the mixture be sold to gain {g}%?",
        f"এজন ব্যৱসায়ীয়ে {a} কিলো {p} টকা কিলোৰ লগত {b} কিলো {q} টকা কিলো মিহলায়। {g}% লাভ কৰিবলৈ মিশ্ৰণ কিমান টকা কিলোত বিক্ৰী কৰিব?",
        v, ("mix_price_profit", [p, q, a, b, g]),
        f"Cost = {num_str(cost)}; selling price = {num_str(cost)} x (100 + {g})/100 = Rs {num_str(v)}.",
        f"খৰচ = {num_str(cost)}; বিক্ৰী মূল্য = {num_str(cost)} x (100 + {g})/100 = {num_str(v)} টকা।", money=True)

# 20. Alligation with profit
for p, q, m, g in [(40, 70, 72, 20), (20, 50, 45, 20), (10, 40, 33, 10), (30, 60, 57, 20), (50, 80, 78, 20), (60, 90, 84, 20)]:
    cost = Fraction(m * 100, 100 + g)
    # exact ratio (q - cost) : (cost - p)
    left = Fraction(q) - cost
    right = cost - Fraction(p)
    gleft = left.numerator * right.denominator
    gright = right.numerator * left.denominator
    ans = ratio(gleft, gright)
    rput(f"In what ratio must goods at Rs {p} per kg be mixed with goods at Rs {q} per kg so that by selling the mixture at Rs {m} per kg there is a profit of {g}%?",
         f"{p} টকা কিলো সামগ্ৰীৰ লগত {q} টকা কিলো সামগ্ৰী কিমান অনুপাতত মিহলাব লাগিব যাতে {m} টকা কিলোত বিক্ৰী কৰি {g}% লাভ হয়?",
         ans, [ratio(gleft + 1, gright), ratio(gright, gleft), ratio(q - p, gright), ratio(gleft, q - p)],
         ("mix_alligation_profit", [p, q, m, g]),
         f"Cost price of mixture = {m} x 100 / (100 + {g}) = Rs {num_str(cost)}; ratio = ({q} - {num_str(cost)}) : ({num_str(cost)} - {p}) = {ans}.",
         f"মিশ্ৰণৰ ক্ৰয় মূল্য = {m} x 100 / (100 + {g}) = {num_str(cost)} টকা; অনুপাত = ({q} - {num_str(cost)}) : ({num_str(cost)} - {p}) = {ans}।")

write_bank("mixture-alligation", rows)

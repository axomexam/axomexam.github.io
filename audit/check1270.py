#!/usr/bin/env python3
"""Batch 1270, RRB NTPC mixture and alligation: recompute every key from the row's own numbers.

Ratio rows are compared as a fraction (a : b becomes a/b), so 3 : 2 and 2 : 3 can never be confused. The families are
the alligation cross, water in milk (water costs nothing), adding one ingredient to reach a new ratio, the repeated
draw-and-replace P(1 − k/P)^n, adulteration gain, two solutions of a stated strength, two vessels mixed in a stated
ratio, removing and replacing part of a mixture, dilution to a weaker strength, and the mixture cost and profit rows.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/mixture-alligation/question-001.json'


def money(text):
    return Fraction(int(re.sub(r'[^0-9]', '', text)))


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text)


def classify(stem):
    s = stem

    # ---- the alligation cross on two prices --------------------------------
    m = re.search(r'(?:\w+) at ₹(\d+(?:\.\d+)?)/kg be mixed with (?:\w+) at ₹(\d+(?:\.\d+)?)/kg to get a mixture '
                  r'(?:at|worth) ₹(\d+(?:\.\d+)?)/kg', s)
    if m:
        c1, c2, mean = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return (c2 - mean) / (mean - c1), 'alligation'
    m = re.search(r'two varieties of sugar costing ₹(\d+)/kg and ₹(\d+)/kg be mixed to get a mixture worth ₹(\d+)/kg', s)
    if m:
        c1, c2, mean = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return (c2 - mean) / (mean - c1), 'alligation'
    m = re.search(r'two varieties of (\w+) costing ₹(\d+(?:\.\d+)?)/kg and ₹(\d+(?:\.\d+)?)/kg be mixed to get a mixture '
                  r'worth ₹(\d+(?:\.\d+)?)/kg', s)
    if m:
        c1, c2, mean = num(m.group(2)), num(m.group(3)), num(m.group(4))
        return (c2 - mean) / (mean - c1), 'alligation'
    m = re.search(r'water be mixed with milk costing ₹(\d+) per litre to get a mixture worth ₹(\d+) per litre', s)
    if m:
        cost, mean = num(m.group(1)), num(m.group(2))
        return (cost - mean) / mean, 'water_ratio'

    # ---- two solutions of a stated strength --------------------------------
    m = re.search(r'Two solutions of (\w+) contain (\d+)% and (\d+)% \w+\. In what ratio must they be mixed to get a '
                  r'solution containing (\d+)%', s)
    if m:
        a, b, mean = num(m.group(2)), num(m.group(3)), num(m.group(4))
        return (b - mean) / (mean - a), 'alligation_pct'
    m = re.search(r'Two solutions contain (\d+)% and (\d+)% (\w+)\. In what ratio must they be mixed to get a solution '
                  r'containing (\d+)%', s)
    if m:
        a, b, mean = num(m.group(1)), num(m.group(2)), num(m.group(4))
        return (b - mean) / (mean - a), 'alligation_pct'

    # ---- two vessels mixed in a stated ratio -------------------------------
    m = re.search(r'vessel A contains milk and water in the ratio (\d+) : (\d+) and a vessel B contains them in the '
                  r'ratio (\d+) : (\d+)\. In what ratio must the mixtures from A and B be mixed to get a mixture in which '
                  r'milk and water are in the ratio (\d+) : (\d+)', s)
    if m:
        fa = Fraction(int(m.group(1)), int(m.group(1)) + int(m.group(2)))
        fb = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        mean = Fraction(int(m.group(5)), int(m.group(5)) + int(m.group(6)))
        return (fb - mean) / (mean - fa), 'vessels'
    m = re.search(r'Two mixtures have milk and water in the ratios (\d+) : (\d+) and (\d+) : (\d+)\. In what ratio must '
                  r'they be mixed to get a mixture in which milk and water are in the ratio (\d+) : (\d+)', s)
    if m:
        fa = Fraction(int(m.group(1)), int(m.group(1)) + int(m.group(2)))
        fb = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        mean = Fraction(int(m.group(5)), int(m.group(5)) + int(m.group(6)))
        return (fb - mean) / (mean - fa), 'vessels'

    # ---- equal quantities of two mixtures ----------------------------------
    m = re.search(r'Two vessels contain (\w+) and (\w+) in the ratios (\d+) : (\d+) and (\d+) : (\d+)\. If equal '
                  r'quantities', s)
    if m:
        f1 = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        f2 = Fraction(int(m.group(5)), int(m.group(5)) + int(m.group(6)))
        return (f1 + f2) / (2 - f1 - f2), 'equal_mix'
    m = re.search(r'Two mixtures of milk and water are in the ratios (\d+) : (\d+) and (\d+) : (\d+)\. If equal '
                  r'quantities', s)
    if m:
        f1 = Fraction(int(m.group(1)), int(m.group(1)) + int(m.group(2)))
        f2 = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        return (f1 + f2) / (2 - f1 - f2), 'equal_mix'

    # ---- two vessels mixed in a stated ratio (unequal) ---------------------
    m = re.search(r'Two vessels contain milk and water in the ratios (\d+) : (\d+) and (\d+) : (\d+)\. If they are '
                  r'mixed in the ratio (\d+) : (\d+)', s)
    if m:
        f1 = Fraction(int(m.group(1)), int(m.group(1)) + int(m.group(2)))
        f2 = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        w1, w2 = num(m.group(5)), num(m.group(6))
        milk = f1 * w1 + f2 * w2
        water = (1 - f1) * w1 + (1 - f2) * w2
        return milk / water, 'vessels_weighted'
    m = re.search(r'Two alloys of copper and zinc are in the ratios (\d+) : (\d+) and (\d+) : (\d+)\. If equal weights',
                  s)
    if m:
        f1 = Fraction(int(m.group(1)), int(m.group(1)) + int(m.group(2)))
        f2 = Fraction(int(m.group(3)), int(m.group(3)) + int(m.group(4)))
        return (f1 + f2) / (2 - f1 - f2), 'equal_mix'

    # ---- repeated draw and replace ----------------------------------------
    m = re.search(r'vessel contains (\d+) litres of milk\. (\d+) litres are drawn out and replaced with water, and this '
                  r'is done (twice|(\w+) times)\. The milk left', s)
    if m:
        total, draw, times = num(m.group(1)), num(m.group(2)), m.group(3)
        word = {'twice': 2, 'three': 3, 'four': 4}.get(m.group(4) or '', None)
        k = 2 if times.startswith('twice') else (word or int(re.sub(r'[^0-9]', '', m.group(4) or '0')))
        return total * (1 - draw / total) ** k, 'replace_twice'
    m = re.search(r'jar contains (\d+) litres of pure milk\. (\d+) litres are drawn out and replaced with water, and then '
                  r'(\d+) litres of the mixture is drawn out and replaced with water', s)
    if m:
        total, draw = num(m.group(1)), num(m.group(2))
        left = total * (1 - draw / total)
        return left * (1 - draw / total), 'replace_twice'
    m = re.search(r'milkman has (\d+) litres of milk\. He sells (\d+) litres and then adds (\d+) litres of water\. He '
                  r'repeats this once more', s)
    if m:
        total, draw = num(m.group(1)), num(m.group(2))
        return total * (1 - draw / total) ** 2, 'replace_twice'

    # ---- removing and replacing part of a mixture -------------------------
    m = re.search(r'mixture of (\d+) litres contains milk and water in the ratio (\d+) : (\d+)\. If (\d+) litres of the '
                  r'mixture is removed and replaced with water, the ratio of milk to water', s)
    if m:
        total, a, b, out = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4))
        milk = total * a / (a + b)
        water = total * b / (a + b)
        keep = (total - out) / total
        milk, water = milk * keep, water * keep + out
        return milk / water, 'remove_replace'
    m = re.search(r'container has (\d+) litres of a mixture of milk and water in the ratio (\d+) : (\d+)\. If (\d+) '
                  r'litres of the mixture is removed and (\d+) litres of milk is added, the new ratio', s)
    if m:
        total, a, b, out, add = (num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)), num(m.group(5)))
        milk = total * a / (a + b)
        water = total * b / (a + b)
        keep = (total - out) / total
        return (milk * keep + add) / (water * keep), 'remove_replace'
    m = re.search(r'man has a mixture of (\d+) litres containing milk and water in the ratio (\d+) : (\d+)\. He sells '
                  r'(\d+) litres of the mixture and adds (\d+) litres of water', s)
    if m:
        total, a, b, out, add = (num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4)), num(m.group(5)))
        milk = total * a / (a + b)
        water = total * b / (a + b)
        keep = (total - out) / total
        return milk * keep / (water * keep + add), 'remove_replace'
    m = re.search(r'vessel contains (\d+) litres of a mixture of milk and water in the ratio (\d+) : (\d+)\. How much '
                  r'water must be added to make the ratio (\d+) : (\d+)', s)
    if m:
        total, a, b, c, d = [num(x) for x in m.groups()]
        milk = total * a / (a + b)
        water = total * b / (a + b)
        return milk * d / c - water, 'add_water'
    m = re.search(r'jar contains a mixture of two liquids A and B in the ratio (\d+) : (\d+)\. When (\d+) litres of the '
                  r'mixture is replaced with liquid B, the ratio becomes (\d+) : (\d+)\. The volume of the mixture', s)
    if m:
        a, b, out, c, d = [num(x) for x in m.groups()]
        # d·a(V − out) = c·b(V − out) + c·out(a + b)  ->  V = out + c·out(a + b)/(d·a − c·b)
        return out + c * out * (a + b) / (d * a - c * b), 'volume'

    # ---- adding one ingredient to a mixture -------------------------------
    m = re.search(r'mixture of (\d+) (?:litres|kg)(?: of an alloy)? contains (?:metals )?(\w+) and (\w+) in the ratio '
                  r'(\d+) : (\d+)\. '
                  r'How much (?:water|milk|of (\w+)) must be added to make the ratio (\d+) : (\d+)', s)
    if m:
        total, a, b, c, d = num(m.group(1)), num(m.group(4)), num(m.group(5)), num(m.group(7)), num(m.group(8))
        part1 = total * a / (a + b)
        part2 = total * b / (a + b)
        added = m.group(6) or ('water' if 'water' in s else 'milk')
        # which side grows is read from the ratio change
        if c * part2 > d * part1:
            return (c * part2 - d * part1) / d, 'add_part'
        return (d * part1 - c * part2) / c, 'add_part'
    m = re.search(r'mixture of (\d+) litres contains milk and water in the ratio (\d+) : (\d+)\. How much (water|milk) '
                  r'must be added to make the ratio (\d+) : (\d+)', s)
    if m:
        total, a, b, c, d = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(5)), num(m.group(6))
        part1 = total * a / (a + b)
        part2 = total * b / (a + b)
        if m.group(4) == 'water':
            return part1 * d / c - part2, 'add_water'
        return part2 * c / d - part1, 'add_milk'
    m = re.search(r'mixture of (\d+) litres contains milk and water in the ratio (\d+) : (\d+)\. How much water must be '
                  r'added to make the ratio (\d+) : (\d+)', s)
    if m:
        total, a, b, c, d = [num(x) for x in m.groups()]
        part1 = total * a / (a + b)
        part2 = total * b / (a + b)
        return part1 * d / c - part2, 'add_water'
    m = re.search(r'mixture of (\d+) kg contains (\w+) and (\w+) in the ratio (\d+) : (\d+)\. How much (?:of )?(\w+) '
                  r'must be added to make the ratio (\d+) : (\d+)', s)
    if m:
        total, a, b, c, d = num(m.group(1)), num(m.group(4)), num(m.group(5)), num(m.group(7)), num(m.group(8))
        part1 = total * a / (a + b)
        part2 = total * b / (a + b)
        if m.group(6).lower() == m.group(3).lower():
            return part1 * d / c - part2, 'add_part'
        return part2 * c / d - part1, 'add_part'

    # ---- water and milk become equal --------------------------------------
    m = re.search(r'vessel contains (\d+) litres of milk and (\d+) litres of water\. How much of the mixture must be '
                  r'removed and replaced with water so that the milk and water become equal', s)
    if m:
        milk, water = num(m.group(1)), num(m.group(2))
        total = milk + water
        # milk(1 − x/total) = water(1 − x/total) + x  ->  x = total(milk − water) / (2 × milk)
        return total * (milk - water) / (2 * milk), 'equalize'
    m = re.search(r'container has (\d+) litres of milk and (\d+) litres of water\. How much of the mixture must be '
                  r'replaced with water so that the milk and water become equal', s)
    if m:
        milk, water = num(m.group(1)), num(m.group(2))
        total = milk + water
        return total * (milk - water) / (2 * milk), 'equalize'

    # ---- cask of milk, water added, then drawn ----------------------------
    m = re.search(r'cask contains (\d+) litres of pure milk and (\d+) litres of pure water is added to it\. Then (\d+) '
                  r'litres of the mixture is drawn out and replaced with water', s)
    if m:
        milk, water, out = num(m.group(1)), num(m.group(2)), num(m.group(3))
        total = milk + water
        keep = (total - out) / total
        return (milk * keep) / (water * keep + out), 'cask'

    # ---- adulteration ------------------------------------------------------
    m = re.search(r'mixes water in milk and sells the mixture at the cost price of milk, thereby gaining (\d+(?: \d+/\d+)?)%',
                  s)
    if m:
        gain = num(m.group(1))
        return gain / 100, 'adulteration'
    m = re.search(r'buys milk at ₹(\d+) per litre, mixes water in it, and sells the mixture at ₹(\d+) per litre, '
                  r'gaining (\d+)%', s)
    if m:
        gain = num(m.group(3))
        return gain / 100, 'adulteration'
    m = re.search(r'mixes water with milk and sells the mixture at ₹(\d+(?:\.\d+)?) per litre, which is the cost price of '
                  r'milk, thereby gaining (\d+)%', s)
    if m:
        gain = num(m.group(2))
        return gain / 100, 'adulteration'

    # ---- dilution and strengthening ---------------------------------------
    m = re.search(r'(\d+) litres of a (\d+)% (\w+) solution is mixed with water to make it a (\d+)% solution', s)
    if m:
        vol, p1, p2 = num(m.group(1)), num(m.group(2)), num(m.group(4))
        return vol * (p1 / p2 - 1), 'dilute'
    m = re.search(r'(\d+) litres of a mixture contains (\d+)% water\. How much (milk|water) must be added to make the '
                  r'water (\d+)% of the mixture', s)
    if m:
        vol, pct, which, target = num(m.group(1)), num(m.group(2)), m.group(3), num(m.group(4))
        water = vol * pct / 100
        milk = vol - water
        if which == 'milk':
            return water * 100 / target - vol, 'dilute'
        return (vol * target / 100 - water) / (1 - target / 100), 'dilute'
    m = re.search(r'(\d+) ml of a (\d+)% alcohol solution is mixed with pure alcohol to make it a (\d+)% solution', s)
    if m:
        vol, p1, p2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return vol * (p2 - p1) / (100 - p2), 'strengthen'
    m = re.search(r'A (\d+)% sugar solution is mixed with water to make it a (\d+)% solution\. The ratio of the water '
                  r'added to the original solution', s)
    if m:
        p1, p2 = num(m.group(1)), num(m.group(2))
        return p1 / p2 - 1, 'dilute_ratio'

    # ---- mixture cost, profit and quantity --------------------------------
    m = re.search(r'mixes (\d+) kg of rice at ₹(\d+)/kg with (\d+) kg of rice at ₹(\d+)/kg and sells the mixture at '
                  r'₹(\d+)/kg\. His profit percent', s)
    if m:
        q1, c1, q2, c2, sp = [num(x) for x in m.groups()]
        cp = (q1 * c1 + q2 * c2) / (q1 + q2)
        return (sp - cp) * 100 / cp, 'profit'
    m = re.search(r'mixes (\d+) kg of rice at ₹(\d+)/kg with (\d+) kg at ₹(\d+)/kg\. The cost price per kg', s)
    if m:
        q1, c1, q2, c2 = [num(x) for x in m.groups()]
        return (q1 * c1 + q2 * c2) / (q1 + q2), 'cost'
    m = re.search(r'mixes (\d+) kg of (\w+) at ₹(\d+)/kg with (\d+) kg at ₹(\d+)/kg\. The average price per kg', s)
    if m:
        q1, c1, q2, c2 = num(m.group(1)), num(m.group(3)), num(m.group(4)), num(m.group(5))
        return (q1 * c1 + q2 * c2) / (q1 + q2), 'cost'
    m = re.search(r'How many kg of (\w+) at ₹(\d+)/kg must be mixed with (\d+) kg of (\w+) at ₹(\d+)/kg so that the '
                  r'mixture (?:costs|is worth) ₹(\d+)/kg', s)
    if m:
        c1, q2, c2, mean = num(m.group(2)), num(m.group(3)), num(m.group(5)), num(m.group(6))
        return q2 * (c2 - mean) / (mean - c1), 'quantity'
    m = re.search(r'mixes two varieties of rice costing ₹(\d+)/kg and ₹(\d+)/kg and sells the mixture at ₹([\d.]+)/kg, '
                  r'gaining (\d+)%', s)
    if m:
        c1, c2, sp, gain = num(m.group(1)), num(m.group(2)), num(m.group(3)), num(m.group(4))
        cp = sp * 100 / (100 + gain)
        return (c2 - cp) / (cp - c1), 'alligation_sell'

    # ---- a ratio that changes when something is added ---------------------
    m = re.search(r'mixture contains milk and water in the ratio (\d+) : (\d+)\. If (\d+) litres of water is added, the '
                  r'ratio becomes (\d+) : (\d+)\. The quantity of milk', s)
    if m:
        a, b, add, c, d = [num(x) for x in m.groups()]
        # milk = a·k, water = b·k; a·k/(b·k + add) = c/d  ->  k = c·add/(a·d − b·c)
        return a * c * add / (a * d - b * c), 'milk_quantity'
    m = re.search(r'mixture contains milk and water in the ratio (\d+) : (\d+)\. If (\d+) litres of milk is added, the '
                  r'ratio becomes (\d+) : (\d+)\. The quantity of milk in the original', s)
    if m:
        a, b, add, c, d = [num(x) for x in m.groups()]
        # (a·k + add)/(b·k) = c/d  ->  k = d·add/(b·c − a·d)
        return a * d * add / (b * c - a * d), 'milk_quantity'
    m = re.search(r'vessel contains milk and water in the ratio (\d+) : (\d+)\. How much water must be added to (\d+) '
                  r'litres of this mixture to make the ratio (\d+) : (\d+)', s)
    if m:
        a, b, vol, c, d = [num(x) for x in m.groups()]
        milk = vol * a / (a + b)
        water = vol * b / (a + b)
        return milk * d / c - water, 'add_water'
    m = re.search(r'vessel contains milk and water in the ratio (\d+) : (\d+)\. If (\d+) litres of water is added to '
                  r'(\d+) litres of this mixture, the new ratio', s)
    if m:
        a, b, add, vol = [num(x) for x in m.groups()]
        milk = vol * a / (a + b)
        water = vol * b / (a + b)
        return milk / (water + add), 'add_water_ratio'

    raise ValueError('unclassified stem')


def value_of(text):
    text = text.replace('₹', '').replace(',', '').replace('%', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return num(a.strip()) / num(b.strip())
    text = text.replace('litres', '').replace('litre', '').replace('kg', '').replace('ml', '').strip()
    try:
        return num(text)
    except Exception:
        return None


def main():
    qs = json.load(open('/tmp/b1270.json' if os.path.exists('/tmp/b1270.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        want = value_of(key)
        if want is None:
            bad.append((i, 'key', key))
            continue
        if abs(got - want) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

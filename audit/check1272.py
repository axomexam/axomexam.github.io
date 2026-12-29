#!/usr/bin/env python3
"""Batch 1272, RRB NTPC profit, loss and discount: recompute every key from the row's own numbers.

The families: profit or loss percent from cost and selling price, cost from selling price and a percent, the cost of m
articles equal to the selling price of n, a percent taken on the selling price, two articles sold at the same price one
at a profit and one at a loss, a discount on a marked price, a mark-up followed by a discount, the marked price behind a
discount and a profit, the marked to cost ratio, successive discounts, a false weight, a false weight on top of a profit,
buying and selling in lots, "had he sold it for ₹x more", a chain of two sellers, a selling price as a fraction of cost,
the lemon row, and buying cheaper while selling cheaper.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/profit-loss-discount/question-001.json'


def num(text):
    text = str(text).strip().replace(',', '')
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text)


def pct(text):
    return num(text.replace('%', '').strip())


def classify(stem):
    s = stem

    # ---- a plain cost and selling price -------------------------------------
    m = re.search(r'bought for ₹(\d+) is sold for ₹(\d+)\. The (profit|loss) percent', s)
    if m:
        cp, sp, kind = num(m.group(1)), num(m.group(2)), m.group(3)
        return abs(sp - cp) * 100 / cp, 'pct_cp_sp', dict(cp=cp, sp=sp, kind=kind)

    m = re.search(r'sold at a (profit|loss) of (\d+(?: \d+/\d+)?)%\. If the cost price is ₹(\d+), the selling price', s)
    if m:
        kind, p, cp = m.group(1), pct(m.group(2)), num(m.group(3))
        return cp * (100 + p) / 100 if kind == 'profit' else cp * (100 - p) / 100, 'sp_from_cp', \
            dict(cp=cp, p=p, kind=kind)

    # ---- cost from a selling price and a percent ----------------------------
    m = re.search(r'sold for ₹(\d+) at a (profit|loss) of (\d+(?: \d+/\d+)?)%\. Its cost price', s)
    if m:
        sp, kind, p = num(m.group(1)), m.group(2), pct(m.group(3))
        return sp * 100 / (100 + p) if kind == 'profit' else sp * 100 / (100 - p), 'cp_from_sp', \
            dict(sp=sp, p=p, kind=kind)
    m = re.search(r'sold at a (profit|loss) of (\d+(?: \d+/\d+)?)%\. If the selling price is ₹(\d+)', s)
    if m:
        kind, p, sp = m.group(1), pct(m.group(2)), num(m.group(3))
        return sp * 100 / (100 + p) if kind == 'profit' else sp * 100 / (100 - p), 'cp_from_sp', \
            dict(sp=sp, p=p, kind=kind)

    # ---- the cost of m articles equals the selling price of n ---------------
    m = re.search(r'cost price of (\d+) articles equals the selling price of (\d+) articles\. The (profit|loss) percent', s)
    if m:
        m_, n_, kind = num(m.group(1)), num(m.group(2)), m.group(3)
        return abs(m_ - n_) * 100 / n_, 'lots_cp_sp', dict(m=m_, n=n_, kind=kind)

    # ---- a percent taken on the selling price ------------------------------
    m = re.search(r'If the (profit|loss) is (\d+)% of the selling price, then the (?:profit|loss) percent on the cost '
                  r'price is', s)
    if m:
        kind, p = m.group(1), pct(m.group(2))
        if kind == 'profit':
            return p * 100 / (100 - p), 'pct_of_sp', dict(p=p, kind=kind)
        return p * 100 / (100 + p), 'pct_of_sp', dict(p=p, kind=kind)

    # ---- two articles at the same price, +x% and −x% -----------------------
    m = re.search(r'Two articles are sold, each for ₹(\d+), one at a profit of (\d+(?:\.\d+)?)% and the other at a loss '
                  r'of (\d+(?:\.\d+)?)%', s)
    if m:
        sp, p, q = num(m.group(1)), pct(m.group(2)), pct(m.group(3))
        cp = sp * 100 / (100 + p) + sp * 100 / (100 - q)
        return (2 * sp - cp) * 100 / cp, 'two_articles', dict(sp=sp, p=p, q=q, cp=cp, result=2 * sp)

    # ---- marked price, discount and cost -----------------------------------
    m = re.search(r'marked at ₹(\d+) is sold at a discount of (\d+)%\.(?:.*?)If the cost price is ₹(\d+), the (profit|loss) '
                  r'percent', s)
    if m:
        mp, d, cp = num(m.group(1)), pct(m.group(2)), num(m.group(3))
        sp = mp * (100 - d) / 100
        return abs(sp - cp) * 100 / cp, 'mp_discount_cp', dict(mp=mp, d=d, cp=cp, sp=sp)
    m = re.search(r'marked at ₹(\d+) is sold at a discount of (\d+)% at a (profit|loss) of (\d+(?:\.\d+)?)%\. Its cost '
                  r'price', s)
    if m:
        mp, d, kind, p = num(m.group(1)), pct(m.group(2)), m.group(3), pct(m.group(4))
        sp = mp * (100 - d) / 100
        return sp * 100 / (100 + p) if kind == 'profit' else sp * 100 / (100 - p), 'mp_disc_profit_cp', \
            dict(mp=mp, d=d, p=p, kind=kind, sp=sp)

    # ---- a mark-up then a discount ----------------------------------------
    m = re.search(r'marks his goods (\d+(?:\.\d+)?)% above cost and gives a discount of (\d+(?:\.\d+)?)%', s)
    if m:
        up, d = pct(m.group(1)), pct(m.group(2))
        return ((100 + up) * (100 - d) / 100) - 100, 'mark_discount', dict(up=up, d=d)
    m = re.search(r'marked price of an article is (\d+)% more than its cost price\. If a discount of (\d+)% is given', s)
    if m:
        up, d = pct(m.group(1)), pct(m.group(2))
        return ((100 + up) * (100 - d) / 100) - 100, 'mark_discount', dict(up=up, d=d)

    # ---- marked to cost ratio ---------------------------------------------
    m = re.search(r'If the profit is (\d+(?:\.\d+)?)% and the discount is (\d+(?:\.\d+)?)%, the ratio of the marked price to '
                  r'the cost price', s)
    if m:
        p, d = pct(m.group(1)), pct(m.group(2))
        return (100 + p) / (100 - d), 'mp_cp_ratio', dict(p=p, d=d)

    # ---- a discount percent ------------------------------------------------
    m = re.search(r'marked at ₹(\d+) is sold for ₹(\d+)\. The discount percent', s)
    if m:
        mp, sp = num(m.group(1)), num(m.group(2))
        return (mp - sp) * 100 / mp, 'discount_pct', dict(mp=mp, sp=sp)

    # ---- successive discounts ---------------------------------------------
    m = re.search(r'Two successive discounts of (\d+(?:\.\d+)?)% and (\d+(?:\.\d+)?)% are equivalent to a single discount '
                  r'of', s)
    if m:
        a, b = pct(m.group(1)), pct(m.group(2))
        return 100 - (100 - a) * (100 - b) / 100, 'successive', dict(a=a, b=b)
    m = re.search(r'marked at ₹(\d+) is sold after two successive discounts of (\d+)% and (\d+)%\. The selling price', s)
    if m:
        mp, a, b = num(m.group(1)), pct(m.group(2)), pct(m.group(3))
        return mp * (100 - a) * (100 - b) / 10000, 'successive_sp', dict(mp=mp, a=a, b=b)

    # ---- a false weight ----------------------------------------------------
    m = re.search(r'professes to sell at cost price but uses a weight of (\d+) g instead of 1 kg\. His gain percent', s)
    if m:
        w = num(m.group(1))
        return (1000 - w) * 100 / w, 'false_weight', dict(w=w)
    m = re.search(r'sells goods at a profit of (\d+(?:\.\d+)?)% and also uses a weight of (\d+) g instead of 1 kg\. His total '
                  r'gain percent', s)
    if m:
        p, w = pct(m.group(1)), num(m.group(2))
        return (100 + p) * 1000 / w - 100, 'profit_false_weight', dict(p=p, w=w)

    # ---- buying and selling in lots ---------------------------------------
    m = re.search(r'buys (\d+) articles for ₹(\d+) and sells (\d+) articles for ₹(\d+)\. His profit percent', s)
    if m:
        b_n, b_c, s_n, s_c = [num(x) for x in m.groups()]
        cp = b_c / b_n
        sp = s_c / s_n
        return (sp - cp) * 100 / cp, 'lots_buy_sell', dict(b_n=b_n, b_c=b_c, s_n=s_n, s_c=s_c, cp=cp, sp=sp)

    # ---- had he sold it for ₹x more or less -------------------------------
    m = re.search(r'sells an article at a (profit|loss) of (\d+(?:\.\d+)?)%\. Had he sold it for ₹(\d+) (more|less), he '
                  r'would have gained (\d+(?:\.\d+)?)%', s)
    if m:
        kind, p1, x, side, p2 = m.group(1), pct(m.group(2)), num(m.group(3)), m.group(4), pct(m.group(5))
        first = p1 if kind == 'profit' else -p1
        return x * 100 / abs(first - p2), 'had_sold', dict(p1=first, p2=p2, x=x, kind=kind, side=side)

    # ---- a chain of two sellers -------------------------------------------
    m = re.search(r'A sells an article to B at a (profit|loss) of (\d+(?:\.\d+)?)% and B sells it to C at a (profit|loss) '
                  r'of (\d+(?:\.\d+)?)%\. If C pays ₹(\d+)', s)
    if m:
        k1, p1, k2, p2, paid = m.group(1), pct(m.group(2)), m.group(3), pct(m.group(4)), num(m.group(5))
        f1 = (100 + p1) / 100 if k1 == 'profit' else (100 - p1) / 100
        f2 = (100 + p2) / 100 if k2 == 'profit' else (100 - p2) / 100
        return paid / (f1 * f2), 'chain', dict(p1=p1, k1=k1, p2=p2, k2=k2, paid=paid, f1=f1, f2=f2)

    # ---- the selling price as a fraction of cost --------------------------
    m = re.search(r'selling price is (\d+)/(\d+) of the cost price, the (profit|loss) percent', s)
    if m:
        a, b, kind = num(m.group(1)), num(m.group(2)), m.group(3)
        return abs(a - b) * 100 / b, 'sp_fraction', dict(a=a, b=b, kind=kind)
    m = re.search(r'cost price is (\d+)/(\d+) of the selling price, the (profit|loss) percent', s)
    if m:
        a, b, kind = num(m.group(1)), num(m.group(2)), m.group(3)
        return abs(b - a) * 100 / a, 'cp_fraction', dict(a=a, b=b, kind=kind)

    # ---- the lemon row -----------------------------------------------------
    m = re.search(r'sells (\d+) lemons for ₹(\d+) and loses (\d+)%\. How many lemons should he sell for ₹(\d+) to gain '
                  r'(\d+)%', s)
    if m:
        n1, price1, loss, price2, gain = [num(x) for x in m.groups()]
        cp_total = price1 * 100 / (100 - loss)
        cp_each = cp_total / n1
        return price2 * 100 / ((100 + gain) * cp_each), 'lemons', \
            dict(n1=n1, price1=price1, loss=loss, price2=price2, gain=gain, cp_total=cp_total, cp_each=cp_each)

    # ---- bought cheaper and sold cheaper -----------------------------------
    m = re.search(r'sells an article at a profit of (\d+(?:\.\d+)?)%\. Had he bought it (?:at|for) (\d+(?:\.\d+)?)% less and '
                  r'sold it for ₹(\d+) less, he would have gained (\d+(?:\.\d+)?)%', s)
    if m:
        p1, less, x, p2 = pct(m.group(1)), pct(m.group(2)), num(m.group(3)), pct(m.group(4))
        # SP1 = (100+p1)C, bought at (100−less)C, sold for x less, gain p2
        return x * 100 / ((100 + p1) - (100 - less) * (100 + p2) / 100), 'buy_less_sell_less', \
            dict(p1=p1, less=less, x=x, p2=p2)

    raise ValueError('unclassified stem')


def value_of(text):
    text = text.replace('₹', '').replace('%', '').replace(',', '').strip()
    if ':' in text:
        a, b = text.split(':')
        return num(a.strip()) / num(b.strip())
    if 'loss of' in text:
        return -pct(re.search(r'loss of (\d+(?:\.\d+)?)', text).group(1))
    if 'profit of' in text:
        return pct(re.search(r'profit of (\d+(?:\.\d+)?)', text).group(1))
    if 'no profit' in text:
        return Fraction(0)
    try:
        return num(text)
    except Exception:
        return None


def main():
    qs = json.load(open('/tmp/b1272.json' if os.path.exists('/tmp/b1272.json') else P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, d = classify(stem)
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

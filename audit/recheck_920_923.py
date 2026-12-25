#!/usr/bin/env python3
"""Independent recomputation of batches 920-923 straight from the stems.

Nothing here reads audit/facts92*.py, the explanations or the ledger. Each stem is parsed for the quantities it names
(money, rates, years, ratios) and the answer is worked out again from the formula the question type implies. The result
is compared with the keyed option. A stem no parser understands is reported as UNVERIFIED, never as a pass.
"""
import json
import math
import re
import sys

FILES = {
    920: 'data/exams/adre-grade-4/elementary-mathematics/problems-on-ages/question-001.json',
    921: 'data/exams/adre-grade-4/elementary-mathematics/profit-loss/question-001.json',
    922: 'data/exams/adre-grade-4/elementary-mathematics/ratio-proportion/question-001.json',
    923: 'data/exams/adre-grade-4/elementary-mathematics/simple-compound-interest/question-001.json',
}


WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9,
         'ten': 10, 'eleven': 11, 'twelve': 12, 'fifteen': 15, 'twenty': 20, 'thirty': 30, 'forty': 40,
         'fifty': 50, 'sixty': 60}


def words_to_digits(text):
    text = re.sub(r'\btwice\b', '2 times', text, flags=re.I)
    text = re.sub(r'\bthrice\b', '3 times', text, flags=re.I)

    def rep(m):
        return str(WORDS[m.group(0).lower()])
    return re.sub(r'\b(' + '|'.join(WORDS) + r')\b', rep, text, flags=re.I)


def money(s):
    return [float(x.replace(',', '')) for x in re.findall(r'₹\s*([\d,]+(?:\.\d+)?)', s)]


def pcts(s):
    return [float(x) for x in re.findall(r'([\d.]+)\s*%', s)]


def years(s):
    return [float(x) for x in re.findall(r'([\d.]+)\s*year', s)]


def months(s):
    return [float(x) for x in re.findall(r'([\d.]+)\s*month', s)]


def ints(s):
    return [float(x) for x in re.findall(r'(?<![\d.])(\d+(?:\.\d+)?)(?![\d%])', s)]


def ratios(s):
    return [(float(a), float(b)) for a, b in re.findall(r'(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)', s)]


def keyval(opt):
    t = opt.replace(',', '').replace('₹', '')
    m = re.match(r'^\s*(-?\d+(?:\.\d+)?)\s*:\s*(-?\d+(?:\.\d+)?)\s*:\s*(-?\d+(?:\.\d+)?)\s*$', t)
    if m:
        return ('r3', (float(m.group(1)), float(m.group(2)), float(m.group(3))), None)
    m = re.match(r'^\s*(-?\d+(?:\.\d+)?)\s*:\s*(-?\d+(?:\.\d+)?)\s*$', t)
    if m:
        return ('r', float(m.group(1)), float(m.group(2)))
    m = re.match(r'^\s*(-?\d+(?:\.\d+)?)', t)
    return ('n', float(m.group(1)), None) if m else (None, None, None)


def same(got, key):
    kind, a, b = keyval(key)
    if got is None or kind is None:
        return None
    if kind == 'r3':
        a3 = a
        if not isinstance(got, tuple) or len(got) != 3:
            return False
        return all(abs(got[i] / got[0] - a3[i] / a3[0]) < 1e-4 for i in range(1, 3))
    if kind == 'r':
        if not isinstance(got, tuple) or len(got) < 2:
            return False
        if abs(got[1]) < 1e-9 or abs(b) < 1e-9:
            return False
        return abs(got[0] / got[1] - a / b) < 1e-4
    if isinstance(got, tuple):
        return False
    return abs(got - a) <= 0.02 * max(1.0, abs(a))


# ------------------------------------------------------------------ 923
def solve923(s):
    S = s.replace(',', '')
    m, p, y, mo = money(S), pcts(S), years(S), months(S)
    low = S.lower()
    if not m:
        m = [float(x) for x in re.findall(r'(?<![\d.])(\d[\d]*(?:\.\d+)?)(?![\d.%])', S)]
    if 'doubles in' in low and 'four times' in low:
        return 3 * y[0]
    if 'double at' in low:
        return 100 / p[0]
    if 'second year alone' in low:
        return m[0] * p[0] / 100 * (1 + p[0] / 100)
    if 'half-yearly' in low:
        amt = m[0] * (1 + p[0] / 200) ** (2 * y[0])
        return amt - m[0] if 'interest' in low.split('.')[0] else amt
    if 'find the sum' in low and 'difference' in low:
        return m[0] / ((p[0] / 100) ** 2)
    if 'find the sum' in low and 'simple interest' in low:
        return m[0] * 100 / (p[0] * y[0])
    if 'find the sum' in low and 'compound' in low:
        return m[0] / ((1 + p[0] / 100) ** y[0] - 1)
    if 'difference between' in low:
        return m[0] * ((p[0] / 100) ** 2)
    if 'population' in low or 'increases by' in low:
        return m[0] * (1 + p[0] / 100) ** y[0]
    if 'depreciates' in low:
        return m[0] * (1 - p[0] / 100) ** y[0]
    if 'amounts to' in low:
        return ((m[1] / m[0]) ** (1 / y[0]) - 1) * 100
    if 'become' in low and 'rate' in low:
        return (m[1] - m[0]) * 100 / (m[0] * y[0])
    if 'find the rate' in low or 'what rate' in low or 'rate per annum' in low:
        if len(m) >= 2:
            return m[1] * 100 / (m[0] * y[0])
        return m[0] * 100 / (p[0] * y[0])
    if 'in what time' in low:
        return m[1] * 100 / (m[0] * p[0])
    if 'find the principal' in low or 'what sum will amount' in low or 'sum becomes' in low:
        if 'amount' in low or 'becomes' in low or 'amount to' in low:
            return m[0] / (1 + p[0] * y[0] / 100)
        return m[0] * 100 / (p[0] * y[0])
    if 'compound interest' in low or 'compounded annually' in low:
        amt = m[0] * (1 + p[0] / 100) ** y[0]
        return amt - m[0] if low.lstrip().startswith(('find the compound', 'the compound')) else amt
    if low.startswith('find the amount') or 'amount on' in low or 'amount when' in low:
        if 'simple' in low:
            return m[0] + m[0] * p[0] * y[0] / 100
        return m[0] * (1 + p[0] / 100) ** y[0]
    if mo:
        return m[0] * p[0] * (mo[0] / 12) / 100
    if 'simple interest' in low:
        return m[0] * p[0] * y[0] / 100
    return None


# ------------------------------------------------------------------ 921
def solve921(s):
    S = s.replace(',', '')
    m, p, r = money(S), pcts(S), ratios(S)
    c = ints(S)
    low = S.lower()
    if 'grams does he use' in low:
        return 1000 / (1 + p[0] / 100)
    if 'in place of 1 kg' in low and 'profit of' in low:
        return ((1 + p[0] / 100) * 1000 / c[0] - 1) * 100
    if 'instead of 1 kg' in low or 'in place of 1 kg' in low:
        return (1000 - c[0]) / c[0] * 100
    if 'two articles' in low or 'two tvs' in low:
        return p[0] * p[0] / 100
    if 'of the selling price' in low:
        return p[0] / (100 - p[0]) * 100 if 'profit' in low else p[0] / (100 + p[0]) * 100
    if 'equal to the loss' in low or 'equals the loss' in low:
        return (m[0] + m[1]) / 2
    if 'ratio of profit to cost price' in low:
        return r[0][0] / r[0][1] * 100
    if 'above the cost price' in low:
        return ((100 + p[0]) * (100 - p[1]) / 100) - 100
    if 'discount percentage gives a profit' in low:
        cp, mp = m[0], m[1]
        return (mp - cp * (1 + p[0] / 100)) / mp * 100
    if 'successive discounts' in low:
        return m[0] * (1 - p[0] / 100) * (1 - p[1] / 100)
    if 'find the discount percentage' in low:
        return (m[0] - m[1]) / m[0] * 100
    if 'profit is ₹' in low and 'more than' in low:
        return m[0] / ((p[0] - p[1]) / 100)
    if 'profit rises from' in low:
        return m[0] / ((p[1] - p[0]) / 100)
    if 'marked at' in low and 'profit of' in low and 'discount' in low:
        cp, mp = m[0], m[1]
        return (mp * (1 - p[0] / 100) - cp) / cp * 100
    mm = re.search(r'cost price of (\d+) articles is equal to the selling price of (\d+)', low)
    if mm:
        a, b = float(mm.group(1)), float(mm.group(2))
        return (a - b) / b * 100
    mm = re.search(r'selling price of (\d+) articles (?:is|equals) (?:equal to )?the cost price of (\d+)', low)
    if mm:
        a, b = float(mm.group(1)), float(mm.group(2))
        return abs(a - b) / a * 100
    if 'mark' in low and 'discount' in low and 'cost price' in low:
        if low.index('mark') < low.index('cost price'):
            mp, cp = m[0], m[1]
        else:
            cp, mp = m[0], m[1]
        d = p[0]
        return (mp * (1 - d / 100) - cp) / cp * 100
    if 'discount' in low:
        return m[0] * (1 - p[0] / 100)
    if 'find the cost price' in low:
        return m[0] / (1 + p[0] / 100) if 'profit' in low else m[0] / (1 - p[0] / 100)
    if 'find the selling price' in low:
        return m[0] * (1 + p[0] / 100) if 'profit' in low else m[0] * (1 - p[0] / 100)
    mm = re.search(r'buys (\d+) \w+ for ₹?(\d+) and sells (\d+) \w+ for ₹?(\d+)', low)
    if mm:
        a, price, b = (float(g) for g in mm.groups()[:3])
        return ((price / b) - (price / a)) / (price / a) * 100
    mm = re.search(r'bought for ₹?(\d+) is sold at a profit of (\d+)%s*,?\s*and another bought for ₹?(\d+) is sold at a profit of (\d+)', low)
    if mm:
        c1, p1, c2, p2 = (float(g) for g in mm.groups())
        return (c1 * p1 / 100 + c2 * p2 / 100) / (c1 + c2) * 100
    if 'ratio of cost price to selling price' in low:
        p0 = p[0]
        return (100.0, 100.0 + p0) if 'profit' in low else (100.0, 100.0 - p0)
    if 'profit of ₹' in low and 'cost price is' in low:
        return m[0] / m[1] * 100
    if 'loss of ₹' in low and 'cost price is' in low:
        return m[0] / m[1] * 100
    if len(m) >= 2 and ('bought' in low or 'costing' in low or 'bought for' in low):
        return abs(m[1] - m[0]) / m[0] * 100
    if len(m) >= 2:
        return (m[1] - m[0]) / m[0] * 100
    if 'profit of ₹' in low or 'loss of ₹' in low:
        return m[0] / m[1] * 100
    return None


# ------------------------------------------------------------------ 922
def solve922(s):
    raw = s
    S = s.replace(',', '')
    low = S.lower()
    r = ratios(S)
    m = money(S)
    plain = re.sub(r'\d+(?:\.\d+)?\s*:\s*(?:\d+(?:\.\d+)?|x|[a-z])', ' ', S)
    c = [float(x) for x in re.findall(r'(?<![\d.])(\d+(?:\.\d+)?)(?![\d%])', plain)]

    def ratio(a, b):
        return (a, b)

    mm = re.search(r'find x if (\d+), (\d+), x and (\d+) are in proportion', raw, re.I)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * d / b
    mm = re.search(r'find the value of x when x, (\d+), (\d+) and (\d+) are in proportion', raw, re.I)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * b / d
    if ('a : c' in low or 'x : z' in low or 'a : b : c' in low) and len(r) >= 2 and 'find a : b : c' not in low:
        (a, b), (c2, d) = r[0], r[1]
        return (a * c2, b * d)
    mm = re.search(r'if ([ab]) : (\d+(?:\.\d+)?) = (\d+(?:\.\d+)?) : (\d+(?:\.\d+)?)', low)
    if mm:
        b, c2, d = float(mm.group(2)), float(mm.group(3)), float(mm.group(4))
        return b * c2 / d
    mm = re.search(r'and ([ab]) = (\d+(?:\.\d+)?)', low)
    if mm:
        a, b = r[0]
        k = float(mm.group(2))
        return k * b / a if mm.group(1) == 'a' else k * a / b
    if ('divided among' in low or ('among' in low and 'divide' in low)):
        total = m[0]
        triple = re.search(r'(\d+)\s*:\s*(\d+)\s*:\s*(\d+)', S)
        if triple:
            a, b, c2 = (float(g) for g in triple.groups())
            if 'if a gets' in low:
                return m[-1] / a * c2
            letter = re.search(r"find ([A-Z])['\u2019]s", S, re.I)
            if letter:
                want = {'A': a, 'B': b, 'C': c2, 'P': a, 'Q': b, 'R': c2}[letter.group(1).upper()]
                return total * want / (a + b + c2)
    if 'mean proportional' in low:
        return math.sqrt(c[0] * c[1])
    if 'third proportional' in low:
        return c[1] * c[1] / c[0]
    if 'fourth proportional' in low:
        return c[1] * c[2] / c[0]
    if 'sub-duplicate' in low:
        return (math.sqrt(r[0][0]), math.sqrt(r[0][1]))
    if 'duplicate ratio' in low:
        return (r[0][0] ** 2, r[0][1] ** 2)
    if 'reciprocal ratio' in low:
        return (r[0][1], r[0][0])
    if 'compound ratio' in low:
        first = second = 1.0
        for a, b in r:
            first *= a
            second *= b
        return (first, second)
    if 'continued proportion' in low:
        return math.sqrt(c[0] * c[1])
    if 'percentage' in low:
        return r[0][0] / r[0][1] * 100
    if 'simplify' in low:
        return r[0]
    if 'added to each term' in low:
        (a, b), (x, y) = r[0], r[1]
        return (a * y - b * x) / (x - y)
    if 'lcm' in low:
        a, b, l = r[0][0], r[0][1], c[-1]
        return a * (l / (a * b / math.gcd(int(a), int(b))))
    if 'find (3a + 2b)' in low:
        a, b = r[0]
        return (3 * a + 2 * b, 3 * a - 2 * b)
    if 'find (2x + y)' in low:
        x, y = r[0]
        return (2 * x + y, x + 2 * y)
    if 'find a : b : c' in low:
        (a, b), (c2, d) = r[0], r[1]
        k = b * c2 // math.gcd(int(b), int(c2))
        return (a * k / b, b * k / b, d * k / c2)
    mm = re.search(r'(\d+(?:\.\d+)?)\s*:\s*x\s*::\s*(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)', S)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * d / b
    mm = re.search(r'(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)\s*=\s*(\d+(?:\.\d+)?)\s*:\s*x', S)
    if mm:
        a, b, c2 = (float(g) for g in mm.groups())
        return b * c2 / a
    mm = re.search(r'x\s*:\s*(\d+(?:\.\d+)?)\s*=\s*(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)', S)
    if mm:
        b, c2, d = (float(g) for g in mm.groups())
        return b * c2 / d
    mm = re.search(r'(\d+(?:\.\d+)?)\s*:\s*x\s*=\s*(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)', S)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * d / b
    mm = re.search(r'(\d+(?:\.\d+)?)\s*:\s*(\d+(?:\.\d+)?)\s*::\s*(\d+(?:\.\d+)?)\s*:\s*x', S)
    if mm:
        a, b, c2 = (float(g) for g in mm.groups())
        return b * c2 / a
    mm = re.search(r'find x if (\d+), (\d+), x and (\d+) are in proportion', raw, re.I)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * d / b
    mm = re.search(r'find the value of x when x, (\d+), (\d+) and (\d+) are in proportion', raw, re.I)
    if mm:
        a, b, d = (float(g) for g in mm.groups())
        return a * b / d
    if re.search(r'if [a-z]\s*:\s*[a-z]\s*=', low) and 'find' in low and low.count(':') >= 3:
        (a, b), (c2, d) = r[0], r[1]
        return (a * c2, b * d)
    if 'boys' in low and 'girls' in low:
        a, b = r[0]
        k = c[-1]
        if re.search(r'there are \d+ boys', low):
            return k * b / a
        return k * a / b
    if 'ratio of two quantities' in low:
        a, b = r[0]
        return c[-1] * b / a
    if 'ages of two persons' in low:
        a, b = r[0]
        return c[-1] / (a + b) * a
    if 'ages of a and b' in low:
        a, b = r[0]
        return c[-1] * a / b
    if 'ratio of two numbers' in low and 'smaller' in low and 'sum' not in low and 'difference' not in low:
        a, b = r[0]
        return c[-1] * b / a
    if 'ratio' in low and ('sum' in low or 'difference' in low or 'total' in low):
        a, b = r[0]
        t = c[-1]
        if 'difference' in low:
            return t / (max(a, b) - min(a, b)) * max(a, b)
        small = 'smaller' in low or 'younger' in low
        return t / (a + b) * (min(a, b) if small else max(a, b))
    if ('divided among' in low or ('among' in low and 'divide' in low)):
        total = m[0]
        triple = re.search(r'(\d+)\s*:\s*(\d+)\s*:\s*(\d+)', S)
        if triple:
            a, b, c2 = (float(g) for g in triple.groups())
            if 'if a gets' in low:
                return m[-1] / a * c2
            letter = re.search(r"find ([A-Z])['\u2019]s", S, re.I)
            if letter:
                want = {'A': a, 'B': b, 'C': c2, 'P': a, 'Q': b, 'R': c2}[letter.group(1)]
                return total * want / (a + b + c2)
    if 'if a gets' in low:
        triple = re.search(r'(\d+)\s*:\s*(\d+)\s*:\s*(\d+)', S)
        a, b, c2 = (float(g) for g in triple.groups())
        return m[1] / a * c2
    if ('among' in low and 'divide' in low) or 'divided among' in low:
        total = m[0]
        triple = re.search(r'(\d+)\s*:\s*(\d+)\s*:\s*(\d+)', S)
        if triple and re.search(r"find ([A-Z])['\u2019]s", S, re.I):
            a, b, c2 = (float(g) for g in triple.groups())
            want = {'A': a, 'B': b, 'C': c2, 'P': a, 'Q': b, 'R': c2}[
                re.search(r"find ([A-Z])['\u2019]s", S, re.I).group(1)]
            return total * want / (a + b + c2)
    if 'divide' in low and m:
        total = m[0]
        a, b = r[0]
        if 'larger' in low:
            return total * max(a, b) / (a + b)
        if 'smaller' in low:
            return total * min(a, b) / (a + b)
        return total * b / (a + b)
    if 'out of' in low and 'students' in low:
        a, b = r[0]
        return c[0] * b / (a + b)
    if "b's money" in low or "a's money" in low:
        a, b = r[0]
        return m[0] / (b - a) * a
    return None


# ------------------------------------------------------------------ 920
def solve920(s):
    S = words_to_digits(s.replace(',', ''))
    low = S.lower()
    c = [float(x) for x in re.findall(r'(?<![\d.])(\d+(?:\.\d+)?)(?![\d%])', S)]
    if 'twins' in low:
        return c[0] / 2
    if 'average age' in low:
        return c[0] * c[1]
    mm = re.search(r'present age of a is (\d+).*?(\d+) years ago', low)
    if mm:
        return float(mm.group(1)) - float(mm.group(2))
    mm = re.search(r'(\d+) years ago,? a was (\d+) years old.*?after (\d+) years', low)
    if mm:
        return float(mm.group(2)) + float(mm.group(1)) + float(mm.group(3))
    mm = re.search(r'after (\d+) years,? .*?will be (\d+) years old', low)
    if mm:
        return float(mm.group(2)) - float(mm.group(1))
    mm = re.search(r'age of [ab] after (\d+) years will be (\d+)', low)
    if mm:
        return float(mm.group(2)) - float(mm.group(1))
    mm = re.search(r'age of [ab] (\d+) years ago was (\d+)', low)
    if mm:
        return float(mm.group(2)) + float(mm.group(1))
    mm = re.search(r'(\d+) years ago,? a? ?(?:woman|man|she|he) was (\d+) years old', low)
    if mm:
        return float(mm.group(2)) + float(mm.group(1))
    mm = re.search(r'is (\d+(?:\.\d+)?) times.*?after (\d+) years,? the sum of their ages will be (\d+)', low)
    if mm:
        k, n, total = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return (total - 2 * n) / (k + 1)
    mm = re.search(r'after (\d+) years,? the sum of their ages will be (\d+)', low)
    if mm:
        return (float(mm.group(2)) - 2 * float(mm.group(1))) / 2
    mm = re.search(r'present ages of a and b are (\d+) and (\d+).*?after (\d+) years', low)
    if mm:
        return float(mm.group(1)) + float(mm.group(2)) + 2 * float(mm.group(3))
    mm = re.search(r'is (\d+) years old and b is (\d+) years old.*?(\d+) years ago', low)
    if mm:
        return float(mm.group(1)) + float(mm.group(2)) - 2 * float(mm.group(3))
    mm = re.search(r'(?:is|are) (\d+(?:\.\d+)?) times.*?sum of their ages is (\d+)', low)
    if mm:
        return float(mm.group(2)) / (float(mm.group(1)) + 1)
    mm = re.search(r'is (\d+(?:\.\d+)?) times.*?sum of their ages is (\d+)', low)
    if mm:
        return float(mm.group(2)) / (float(mm.group(1)) + 1)
    mm = re.search(r'sum of the ages of .*? is (\d+).*?is (\d+(?:\.\d+)?) times', low)
    if mm:
        return float(mm.group(1)) / (float(mm.group(2)) + 1)
    mm = re.search(r'is (\d+(?:\.\d+)?) times.*?after (\d+) years,? (?:a|the \w+) will be (\d+(?:\.\d+)?) times', low)
    if mm:
        t, n, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return n * (k - 1) / (t - k)
    mm = re.search(r'is (\d+(?:\.\d+)?) times.*?(\d+) years ago,? (?:a|he) was (\d+(?:\.\d+)?) times', low)
    if mm:
        t, n, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return n * (k - 1) / (k - t)
    mm = re.search(r'is (\d+) years older.*?in (\d+) years,? the father will be (\d+(?:\.\d+)?) times', low)
    if mm:
        d, n, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return (d + n - k * n) / (k - 1)
    mm = re.search(r'after how many years will a be (\d+(?:\.\d+)?) times', low)
    if mm:
        k = float(mm.group(1))
        return (c[0] - k * c[1]) / (k - 1)
    mm = re.search(r'after how many years will the father be (\d+(?:\.\d+)?) times', low)
    if mm:
        k = float(mm.group(1))
        return (c[0] - k * c[1]) / (k - 1)
    if 'difference in their ages' in low:
        return c[0]
    mm = re.search(r'sum of the ages of .*? is (\d+) and .*?difference is (\d+)', low)
    if mm:
        return (float(mm.group(1)) - float(mm.group(2))) / 2
    mm = re.search(r'sum of the ages of .*? is (\d+) and .*? is (\d+) years older', low)
    if mm:
        return (float(mm.group(1)) - float(mm.group(2))) / 2
    mm = re.search(r'sum of the ages of .*? is (\d+) and .*? is (\d+) years older', low)
    if mm:
        return (float(mm.group(1)) - float(mm.group(2))) / 2
    mm = re.search(r'sum of the ages of .*? is (\d+) and a is twice as old as b', low)
    if mm:
        return float(mm.group(1)) * 2 / 3
    mm = re.search(r'sum of the ages of .*? is (\d+) and .*? is twice as old as', low)
    if mm:
        return float(mm.group(1)) * 2 / 3
    mm = re.search(r'ratio (\d+) : (\d+).*?difference is (\d+)', low)
    if mm:
        a, b, d = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return d / (b - a) * a
    mm = re.search(r'ratio (\d+) : (\d+).*?sum is (\d+)', low)
    if mm:
        a, b, t = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return t / (a + b) * a
    mm = re.search(r'ratio (\d+) : (\d+).*?total age is (\d+)', low)
    if mm:
        a, b, t = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return t / (a + b) * a
    mm = re.search(r'ages of a and b are in the ratio (\d+) : (\d+).*?b is (\d+)', low)
    if mm:
        a, b, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return k * a / b
    mm = re.search(r'ratio of the ages .*? is (\d+) : (\d+).*?son is (\d+)', low)
    if mm:
        a, b, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return k * a / b
    mm = re.search(r'is (\d+) years older than b.*?a is (\d+)', low)
    if mm:
        return float(mm.group(2)) - float(mm.group(1))
    mm = re.search(r'is twice as old as b.*?a is (\d+)', low)
    if mm:
        return float(mm.group(1)) / 2
    mm = re.search(r'is (\d+) times as old as his son.*?son is (\d+)', low)
    if mm:
        return float(mm.group(1)) * float(mm.group(2))
    mm = re.search(r'difference in the ages of two brothers is (\d+).*?elder brother is (\d+)', low)
    if mm:
        return float(mm.group(2)) - float(mm.group(1))
    mm = re.search(r'(\w+) is (\d+) years older than (\w+)\. the sum of their ages is (\d+)\. what is (\w+)', low)
    if mm:
        elder, d, younger, total, asked = mm.group(1), float(mm.group(2)), mm.group(3), float(mm.group(4)), mm.group(5)
        return (total + d) / 2 if asked == elder else (total - d) / 2
    mm = re.search(r'ages of a and b are in the ratio (\d+) : (\d+).*?a is (\d+)', low)
    if mm:
        a, b, k = float(mm.group(1)), float(mm.group(2)), float(mm.group(3))
        return k * b / a
    mm = re.search(r'one-third of her age', low)
    if mm:
        return c[0] / 3
    return None


SOLVERS = {920: solve920, 921: solve921, 922: solve922, 923: solve923}


def main():
    total_ok = total_bad = total_unv = 0
    for batch, path in sorted(FILES.items()):
        d = json.load(open(path, encoding='utf8'))
        ok = bad = unv = 0
        for i, q in enumerate(d):
            stem = q['q']['en']
            key = q['options'][q['correct']]['en']
            try:
                got = SOLVERS[batch](stem)
            except Exception:
                got = None
            verdict = same(got, key)
            if verdict is None:
                unv += 1
                print(f'  UNVERIFIED {batch}/{i}: {stem[:76]} | key {key}')
            elif verdict:
                ok += 1
            else:
                bad += 1
                print(f'  MISMATCH   {batch}/{i}: script {got} vs key {key} | {stem[:76]}')
        print(f'batch {batch}: recomputed {ok}, mismatch {bad}, not machine-parseable {unv} of {len(d)}')
        total_ok += ok
        total_bad += bad
        total_unv += unv
    print(f'\nTOTAL recomputed {total_ok}, mismatch {total_bad}, unverified {total_unv}')
    return 1 if total_bad else 0


if __name__ == '__main__':
    sys.exit(main())

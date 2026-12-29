#!/usr/bin/env python3
"""Batch 1271, RRB NTPC problems on ages: recompute every key from the row's own numbers.

Every row is one linear condition, so the numbers are pulled out once (ratios, multipliers, years, a sum, a difference, a
product, a sum of squares) and then one solver is chosen by the wording. classify() returns (value, tag, data) so the
explanation can show the working.
"""
import json
import math
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/problems-on-ages/question-001.json'


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text)


WORDS = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
         'eleven': 11, 'twelve': 12, 'thirteen': 13, 'fourteen': 14, 'fifteen': 15, 'sixteen': 16, 'seventeen': 17,
         'eighteen': 18, 'nineteen': 19, 'twenty': 20}


def norm(stem):
    """Digits everywhere, so 'Four years ago' and 'three times' read like '4 years ago' and '3 times'."""
    s = re.sub(r'\btwice\b', '2 times', stem, flags=re.I)
    s = re.sub(r'\bthrice\b', '3 times', s, flags=re.I)
    for word in sorted(WORDS, key=len, reverse=True):
        s = re.sub(rf'\b{word}\b', str(WORDS[word]), s, flags=re.I)
    return s


def tokens(stem):
    t = {}
    t['ratios'] = [(num(a), num(b)) for a, b in re.findall(r'(\d+(?:\.\d+)?) : (\d+(?:\.\d+)?)', stem)]
    t['mults'] = [num(x) for x in re.findall(r'(\d+(?:\.\d+)?) times', stem)]
    after = re.search(r'(?:After|In) (\d+(?:\.\d+)?) years', stem) or \
        re.search(r'(\d+(?:\.\d+)?) years hence', stem)
    ago = re.search(r'(\d+(?:\.\d+)?) years ago', stem)
    t['ago'] = num(ago.group(1)) if ago else None
    t['after'] = num(after.group(1)) if after else None
    total = re.search(r'sum of[^.]*?(?:is|will be|becomes) (\d+) years', stem)
    t['total'] = num(total.group(1)) if total else None
    older = re.search(r'is (\d+) years older than', stem)
    t['older'] = num(older.group(1)) if older else None
    differ = re.search(r'differ by (\d+) years', stem) or \
        re.search(r'difference between the ages of A and B is (\d+) years', stem)
    t['differ'] = num(differ.group(1)) if differ else None
    prod = re.search(r'product of their ages (?:was|is) (\d+)', stem)
    t['product'] = num(prod.group(1)) if prod else None
    sq = re.search(r'sum of the squares of their ages is (\d+)', stem)
    t['squares'] = num(sq.group(1)) if sq else None
    return t


def who(stem):
    """The person the question asks about, read from the last clause only."""
    q = re.split(r'\.\s', stem)[-1]
    for pattern in (r'(?:present )?age of ([ABC])\b',
                    r"\b([ABC])'s (?:present )?age",
                    r'(?:present )?age of (?:the )?'
                    r'(granddaughter|grandson|son|father|daughter|mother|man|woman|elder|child)\b',
                    r"\b(granddaughter|grandson|son|father|daughter|mother|man|woman|elder|child)'s (?:present )?age"):
        m = re.search(pattern, q)
        if m:
            return m.group(1)
    return None


def classify(stem):
    stem = norm(stem)
    t = tokens(stem)
    w = who(stem)
    mults = t['mults']

    # ---- three ages ---------------------------------------------------------
    if re.search(r'ages of A, B and C are in the ratio (\d+) : (\d+) : (\d+)', stem):
        parts = [num(x) for x in re.search(r'ratio (\d+) : (\d+) : (\d+)', stem).groups()]
        if 'After' in stem and t['total']:
            present = t['total'] - 3 * t['after']
            unit = present / sum(parts)
            return unit * parts['ABC'.index(w)], 'three_ratio_after', \
                dict(parts=parts, total=t['total'], present=present, unit=unit, who=w, after=t['after'])
        unit = t['total'] / sum(parts)
        return unit * parts['ABC'.index(w)], 'three_ratio', \
            dict(parts=parts, total=t['total'], present=t['total'], unit=unit, who=w, after=None)
    if re.search(r'A is (?:twice|2 times) as old as B and B is (?:twice|2 times) as old as C', stem):
        c = t['total'] / 7
        return {'C': c, 'B': 2 * c, 'A': 4 * c}[w], 'three_chain', \
            dict(total=t['total'], c=c, who=w, older=0, b=c)
    if re.search(r'A is (?:twice|2 times) as old as B and C is (\d+) years older than B', stem):
        older = num(re.search(r'C is (\d+) years older than B', stem).group(1))
        b = (t['total'] - older) / 4
        return {'B': b, 'A': 2 * b, 'C': b + older}[w], 'three_chain', \
            dict(total=t['total'], c=b, who=w, older=older, b=b)
    if re.search(r'A is (?:twice|2 times) as old as B and B is (\d+) times as old as C', stem):
        k = num(re.search(r'B is (\d+) times as old as C', stem).group(1))
        c = t['total'] / (2 * k + k + 1)
        return {'C': c, 'B': k * c, 'A': 2 * k * c}[w], 'chain_multiple', \
            dict(k=k, total=t['total'], c=c, who=w)

    # ---- a ratio now, then after or before t years --------------------------
    if t['ratios'] and re.search(r'ratio (?:becomes|was|will be)|were in the ratio', stem):
        (a, b), (c, d) = t['ratios'][0], t['ratios'][1]
        if t['ago']:
            k = t['ago'] * (d - c) / (d * a - c * b)
            return (a * k if w == 'A' else b * k), 'ratio_shift', \
                dict(a=a, b=b, c=c, d=d, t=t['ago'], ago=True, k=k, who=w)
        k = t['after'] * (c - d) / (d * a - c * b)
        return (a * k if w == 'A' else b * k), 'ratio_shift', \
            dict(a=a, b=b, c=c, d=d, t=t['after'], ago=False, k=k, who=w)

    # ---- a ratio with one age given ----------------------------------------
    if t['ratios'] and re.search(r'If (A|B) is (\d+) years old', stem):
        a, b = t['ratios'][0]
        given_who = re.search(r'If (A|B) is', stem).group(1)
        given = num(re.search(r'If (?:A|B) is (\d+) years old', stem).group(1))
        return (given * b / a if given_who == 'A' else given * a / b), 'ratio_given', \
            dict(a=a, b=b, given=given, given_who=given_who, who=w)

    # ---- a sum with a ratio, a multiple, or an age difference ---------------
    if t['total'] and t['ratios'] and 'After' in stem and 'sum of their ages' in stem:
        a, b = t['ratios'][0]
        present = t['total'] - 2 * t['after']
        return present * (a if w == 'A' else b) / (a + b), 'ratio_sum_after', \
            dict(a=a, b=b, total=t['total'], after=t['after'], present=present, who=w)
    if t['total'] and re.search(r'ratio of their ages was', stem):
        a, b = t['ratios'][0]
        x = t['total'] - 2 * t['ago']
        return t['ago'] + x * a / (a + b), 'sum_ratio_ago', \
            dict(total=t['total'], ago=t['ago'], a=a, b=b, x=x, who='A')
    if t['total'] and t['ratios']:
        a, b = t['ratios'][0]
        first = w in ('A', 'man', 'father')
        return t['total'] * (a if first else b) / (a + b), 'ratio_sum', \
            dict(a=a, b=b, total=t['total'], who=w)
    if t['total'] and t['ago'] and mults and 'ratio' not in stem:
        k = mults[0]
        younger = (t['total'] + t['ago'] * (k - 1)) / (k + 1)
        return (younger if w in ('son', 'daughter') else t['total'] - younger), 'sum_times_ago', \
            dict(total=t['total'], k=k, t=t['ago'], younger=younger, who=w)
    if t['after'] and mults and 'the sum of their ages will be' in stem:
        k = mults[0]
        younger = (t['total'] - 2 * t['after']) / (k + 1)
        return (k * younger if w in ('A', 'man', 'father') else younger), 'sum_after_multiple', \
            dict(k=k, total=t['total'], after=t['after'], younger=younger, who=w)
    if t['total'] and t['after'] and mults and 'ratio' not in stem:
        k = mults[0]
        younger = (t['total'] + t['after'] - k * t['after']) / (k + 1)
        return (younger if w in ('son', 'daughter') else t['total'] - younger), 'sum_times_after', \
            dict(total=t['total'], k=k, t=t['after'], younger=younger, who=w)
    if t['total'] and re.search(r'ratio of their ages was', stem):
        a, b = t['ratios'][0]
        x = t['total'] - 2 * t['ago']
        return t['ago'] + x * a / (a + b), 'sum_ratio_ago', \
            dict(total=t['total'], ago=t['ago'], a=a, b=b, x=x, who='A')
    if t['total'] and re.search(r'A is \d+ years older than B and B is \d+ years older than C', stem):
        d1 = num(re.search(r'A is (\d+) years older than B', stem).group(1))
        d2 = num(re.search(r'B is (\d+) years older than C', stem).group(1))
        c = (t['total'] - d1 - 2 * d2) / 3
        return {'C': c, 'B': c + d2, 'A': c + d2 + d1}[w], 'chain_diff', \
            dict(d1=d1, d2=d2, total=t['total'], c=c, who=w)
    if t['total'] and re.search(r'A is \d+ years older than B\.', stem):
        b = (t['total'] - t['older']) / 2
        return (b + t['older'] if w == 'A' else b), 'sum_diff', \
            dict(older=t['older'], total=t['total'], b=b, who=w)
    if t['total'] and re.search(r'years (?:more|less) than (?:twice )?B', stem):
        more = re.search(r'(\d+) years (more|less) than', stem)
        size = num(more.group(1)) * (1 if more.group(2) == 'more' else -1)
        b = (t['total'] - size) / 2
        return (b + size if w == 'A' else b), 'sum_more', dict(size=size, total=t['total'], b=b, who=w)
    if re.search(r'age of a man is (\d+) times the sum of the ages of his (?:two|2)', stem):
        k = num(re.search(r'man is (\d+) times the sum', stem).group(1))
        span = t['after'] if t['after'] else t['ago']
        if 'equal to the sum' in stem:
            c = span
            return k * c, 'two_children', dict(k=k, t=span, k2=Fraction(1), c=c)
        k2 = mults[1]
        c = (k2 * 2 * span - span) / (k - k2)
        return k * c, 'two_children', dict(k=k, t=span, k2=k2, c=c)

    # ---- one age fixed by two statements ------------------------------------
    if t['ago'] and t['after'] and len(mults) >= 2:
        k, mm = mults[0], mults[1]
        # k times t years ago, m times t years hence
        s_age = (mm * t['after'] + k * t['ago'] - t['ago'] - t['after']) / (k - mm)
        s_age = (t['ago'] * (k - 1) + t['after'] * (mm - 1)) / (k - mm)
        elder = k * (s_age - t['ago']) + t['ago']
        return (s_age if w in ('son', 'daughter', 'B') else elder), 'before_and_after', \
            dict(k=k, m=mm, t=t['ago'], s=s_age, who=w)
    if t['after'] and mults and 'the sum of their ages will be' in stem:
        k = mults[0]
        younger = (t['total'] - 2 * t['after']) / (k + 1)
        return (k * younger if w in ('A', 'man', 'father') else younger), 'sum_after_multiple', \
            dict(k=k, total=t['total'], after=t['after'], younger=younger, who=w)
    if t['ago'] and mults and re.search(r'is \d+ years more than (?:the age of )?B', stem):
        more = num(re.search(r'is (\d+) years more than (?:the age of )?B', stem).group(1))
        k = mults[0]
        # (B + more) − t = k(B − t)
        b = (more + t['ago'] * (k - 1)) / (k - 1)
        return b + more, 'more_and_times_ago', dict(more=more, k=k, t=t['ago'], b=b)

    # ---- a difference -------------------------------------------------------
    if t['differ'] and t['ratios']:
        a, b = t['ratios'][0]
        unit = t['differ'] / (a - b)
        return (a * unit if w == 'A' else b * unit), 'diff_ratio', \
            dict(differ=t['differ'], a=a, b=b, unit=unit, who=w)
    if t['differ'] and t['ago'] and mults:
        k = mults[0]
        elder = (k * (t['differ'] + t['ago']) - t['ago']) / (k - 1)
        return elder, 'differ_before', dict(differ=t['differ'], ago=t['ago'], k=k, elder=elder)
    if t['older'] and t['after'] and mults:
        k = mults[0]
        son = t['older'] / (k - 1) - t['after']
        return son, 'diff_after', dict(older=t['older'], after=t['after'], k=k, son=son)
    if re.search(r"father(?:'s age)? is (?:twice|2 times) the age of his son\. If the difference", stem):
        differ = num(re.search(r'difference of their ages is (\d+)', stem).group(1))
        return 2 * differ, 'diff_ratio', dict(differ=differ, a=2, b=1, unit=differ, who='father')

    # ---- k times now, m times after or before ------------------------------
    if len(mults) >= 2 and (t['after'] or t['ago']):
        k, mm = mults[0], mults[1]
        if t['ago']:
            younger = t['ago'] * (mm - 1) / (mm - k)
            return (younger if w in ('son', 'daughter', 'granddaughter', 'B') else k * younger), 'times_shift', \
                dict(k=k, m=mm, t=t['ago'], ago=True, younger=younger, who=w)
        younger = t['after'] * (mm - 1) / (k - mm)
        return (younger if w in ('son', 'daughter', 'granddaughter', 'B') else k * younger), 'times_shift', \
            dict(k=k, m=mm, t=t['after'], ago=False, younger=younger, who=w)

    # ---- squares, products, averages, small word rows -----------------------
    if t['squares']:
        d = num(re.search(r'age of A is (\d+) years more than the age of B', stem).group(1))
        b = Fraction(round((-2 * d + math.sqrt(4 * d * d - 8 * (d * d - t['squares']))) / 4))
        return b + d, 'squares', dict(d=d, total=t['squares'], b=b)
    if t['product'] and t['ago']:
        f = t['total'] - t['ago']
        disc = f * f - 4 * (f * t['ago'] - t['ago'] * t['ago'] + t['product'])
        s_age = Fraction(round((f - math.sqrt(disc)) / 2))
        return (s_age if w == 'son' else t['total'] - s_age), 'product_ago', \
            dict(total=t['total'], ago=t['ago'], product=t['product'], s=s_age, who=w)
    if t['product']:
        k = mults[0]
        return Fraction(round(math.sqrt(float(t['product']) / float(k)))), 'product', \
            dict(k=k, product=t['product'])
    if re.search(r'average age of a husband and his wife is (\d+) years', stem):
        avg2 = num(re.search(r'wife is (\d+) years', stem).group(1))
        avg3 = num(re.search(r'family of (?:three|3) including the child is (\d+) years', stem).group(1))
        return 3 * avg3 - 2 * avg2, 'family_avg', dict(avg2=avg2, avg3=avg3)
    if re.search(r'average age of a group of', stem):
        m = re.search(r'group of (\d+) persons is (\d+) years\. If (\d+) persons aged (\d+) and (\d+) years', stem)
        n, avg, k, a, b = [num(x) for x in m.groups()]
        return (n * avg - a - b) / (n - k), 'avg_leave', dict(n=n, avg=avg, k=k, a=a, b=b)
    if re.search(r'father is (\d+) times as old as his son\. If the son is', stem):
        k = num(re.search(r'father is (\d+) times', stem).group(1))
        given = num(re.search(r'the son is (\d+)', stem).group(1))
        return k * given, 'times_given', dict(k=k, given=given)
    if re.search(r"father's age is (\d+) years more than (\d+) times his son's age", stem):
        more = num(re.search(r'age is (\d+) years more than', stem).group(1))
        k = num(re.search(r'more than (\d+) times', stem).group(1))
        father = num(re.search(r'the father is (\d+) years old', stem).group(1))
        return (father - more) / k, 'affine_given', dict(more=more, k=k, father=father, b=None)
    if re.search(r'age of A is (\d+) years more than (?:twice|2 times) the age of B\. If B is', stem):
        more = num(re.search(r'age of A is (\d+) years more than', stem).group(1))
        b = num(re.search(r'If B is (\d+) years', stem).group(1))
        return 2 * b + more, 'affine_given', dict(more=more, k=2, father=None, b=b)
    if re.search(r'father was \d+ years old when his son was born', stem):
        diff = num(re.search(r'father was (\d+) years old', stem).group(1))
        k = mults[0] if mults else Fraction(2)
        return diff / (k - 1), 'born_diff', dict(diff=diff, k=k)
    if re.search(r"son's present age is (?:one|1)-third of his father's age", stem):
        # f = 3s and 4(s − t) = 3s − t  ->  s = 3t, f = 9t
        return 9 * t['ago'], 'one_third', dict(t=t['ago'], s=3 * t['ago'])

    raise ValueError('unclassified stem')


def value_of(text):
    text = text.replace('years', '').replace('year', '').strip()
    if ' and ' in text:
        return None
    try:
        return num(text)
    except Exception:
        return None


def main():
    qs = json.load(open('/tmp/b1271.json' if os.path.exists('/tmp/b1271.json') else P, encoding='utf8'))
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
            continue
        if abs(got - want) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

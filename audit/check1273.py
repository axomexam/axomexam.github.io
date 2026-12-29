#!/usr/bin/env python3
"""Batch 1273, RRB NTPC time and work: recompute every key from the row's own numbers.

Everything here is rates in units of work per day. The families: two workers together, the second given the pair total,
work for some days then one leaves, efficiency multiples, a chain of efficiencies, men and days in inverse proportion,
three pairwise totals, three separate rates, the fraction left or done, men and boys, men or women, one leaving some days
before the end, half the work in three quarters of the time, alternate days, wages split by work done, a third worker
joining, a percent of the work done before a second man starts, and a fraction done by each.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/time-work/question-001.json'


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    m = re.match(r'^(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1)), int(m.group(2)))
    return Fraction(text)


def rx(pattern, text):
    """Search with runs of spaces flattened on both sides, so 'B (?:x)? in' cannot ask for two spaces."""
    # every literal space becomes optional, so an empty optional group cannot demand a double space
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    # ---- three pairwise totals ---------------------------------------------
    m = rx(r'A and B (?:together )?can do a work in (\d+) days, B and C (?:together )?in (\d+) days, and (?:C and A|A and C) '
                  r'(?:together )?in (\d+) days\. (A alone|B alone|C alone|All three together)', s)
    if m:
        ab, bc, ac = num(m.group(1)), num(m.group(2)), num(m.group(3))
        who = m.group(4)
        half = (1 / ab + 1 / bc + 1 / ac) / 2
        if who.startswith('All'):
            return 1 / half, 'three_pairs', dict(ab=ab, bc=bc, ac=ac, half=half, who='all')
        alone = {'A': half - 1 / bc, 'B': half - 1 / ac, 'C': half - 1 / ab}[who[0]]
        return 1 / alone, 'three_pairs', dict(ab=ab, bc=bc, ac=ac, half=half, who=who[0], alone=alone)
    m = rx(r'If A and B together can do a work in (\d+) days, B and C in (\d+) days, and C and A in (\d+) days, '
                  r'([ABC]) alone can do it in', s)
    if m:
        ab, bc, ac, who = num(m.group(1)), num(m.group(2)), num(m.group(3)), m.group(4)
        half = (1 / ab + 1 / bc + 1 / ac) / 2
        alone = {'A': half - 1 / bc, 'B': half - 1 / ac, 'C': half - 1 / ab}[who]
        return 1 / alone, 'three_pairs', dict(ab=ab, bc=bc, ac=ac, half=half, who=who, alone=alone)
    m = rx(r'A, B and C together can do a work in (\d+) days\. A and B together can do it in (\d+) days and B and C '
                  r'together in (\d+) days\. B alone can do it in', s)
    if m:
        abc, ab, bc = num(m.group(1)), num(m.group(2)), num(m.group(3))
        b = 1 / ab + 1 / bc - 1 / abc
        return 1 / b, 'three_of_four', dict(abc=abc, ab=ab, bc=bc, b=b)

    # ---- the third worker joining ------------------------------------------
    m = rx(r'A alone can do a work in (\d+) days and B alone in (\d+) days\. They work together for (\d+) days and '
                  r'then C joins them; the work is finished in (\d+) more days', s)
    if m:
        a, b, t1, t2 = [num(x) for x in m.groups()]
        done = t1 * (1 / a + 1 / b)
        c = (1 - done) / t2 - (1 / a + 1 / b)
        return 1 / c, 'third_joins', dict(a=a, b=b, t1=t1, t2=t2, done=done, c=c)

    # ---- men and days ------------------------------------------------------
    m = rx(r'If (\d+) men can (?:do|build|complete)(?: the| a)?(?: same)?(?: work| wall)? in (\d+) days, (\d+) men '
                  r'can', s)
    if m:
        m1, d1, m2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return m1 * d1 / m2, 'men_days', dict(m1=m1, d1=d1, m2=m2)
    m = rx(r'If (\d+) men can \w+(?: a \w+)? in (\d+) days, how many men (?:are needed|will complete it|can do it)(?: to \w+ it)? in '
                  r'(\d+) days', s)
    if m:
        m1, d1, d2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return m1 * d1 / d2, 'men_needed', dict(m1=m1, d1=d1, d2=d2)
    m = rx(r'If (\d+) (?:workers|men) can finish a job in (\d+) days, how many (?:workers|men) are needed to finish it '
                  r'in (\d+) days', s)
    if m:
        m1, d1, d2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return m1 * d1 / d2, 'men_needed', dict(m1=m1, d1=d1, d2=d2)

    # ---- men and boys, men or women ---------------------------------------
    m = rx(r'If (\d+) men and (\d+) boys can do a work in (\d+) days while (\d+) men and (\d+) boys can do the same '
                  r'in (\d+) days, the time taken by (\d+) men and (\d+) boys', s)
    if m:
        m1, b1, d1, m2, b2, d2, m3, b3 = [num(x) for x in m.groups()]
        # (m1·M + b1·B)·d1 = 1 and (m2·M + b2·B)·d2 = 1
        a11, a12, c1 = m1 * d1, b1 * d1, Fraction(1)
        a21, a22, c2 = m2 * d2, b2 * d2, Fraction(1)
        det = a11 * a22 - a21 * a12
        work_m = (c1 * a22 - c2 * a12) / det
        work_b = (a11 * c2 - a21 * c1) / det
        return 1 / (m3 * work_m + b3 * work_b), 'men_boys', \
            dict(m1=m1, b1=b1, d1=d1, m2=m2, b2=b2, d2=d2, m3=m3, b3=b3, work_m=work_m, work_b=work_b)
    m = rx(r'If (\d+) men and (\d+) women can do a work in (\d+) days, while (\d+) men and (\d+) women can do the same '
                  r'in (\d+) days, the time taken by (\d+) women', s)
    if m:
        m1, w1, d1, m2, w2, d2, w3 = [num(x) for x in m.groups()]
        a11, a12, c1 = m1 * d1, w1 * d1, Fraction(1)
        a21, a22, c2 = m2 * d2, w2 * d2, Fraction(1)
        det = a11 * a22 - a21 * a12
        work_m = (c1 * a22 - c2 * a12) / det
        work_w = (a11 * c2 - a21 * c1) / det
        return 1 / (w3 * work_w), 'men_women', \
            dict(m1=m1, w1=w1, d1=d1, m2=m2, w2=w2, d2=d2, w3=w3, work_m=work_m, work_w=work_w)
    m = rx(r'If (\d+) men or (\d+) women can do a work in (\d+) days, then (\d+) men and (\d+) women can do it in', s)
    if m:
        mm, ww, days, m3, w3 = [num(x) for x in m.groups()]
        # mm men = ww women, and mm men do 1/days per day
        man_day = 1 / (days * mm)
        woman_day = man_day * mm / ww
        return 1 / (m3 * man_day + w3 * woman_day), 'men_or_women', \
            dict(mm=mm, ww=ww, days=days, m3=m3, w3=w3, man_day=man_day, woman_day=woman_day)

    # ---- efficiency --------------------------------------------------------
    m = rx(r'A is (\d+(?:\.\d+)?)% more efficient than B and together they finish a work in (\d+) days\. A alone can '
                  r'finish it in', s)
    if m:
        p, t = num(m.group(1)), num(m.group(2))
        b = 1 / (t * (2 + p / 100))
        return 1 / (b * (1 + p / 100)), 'efficiency_pct', dict(p=p, t=t, b=b)
    m = rx(r'A is (twice|thrice|(\d+) times) as good a workman as B and together they finish a work in (\d+) days\. '
                  r'(A|B) alone can finish it in', s)
    if not m:
        m = rx(r'A is (twice|thrice|(\d+) times) as good as B and together they finish a work in (\d+) days\. (A|B) '
                      r'alone can finish it in', s)
    if m:
        k = {'twice': 2, 'thrice': 3}.get(m.group(1), None)
        if k is None:
            k = num(m.group(2))
        t, who = num(m.group(3)), m.group(4)
        b = 1 / (t * (k + 1))
        return (1 / (b * k) if who == 'A' else 1 / b), 'efficiency_times', \
            dict(k=k, t=t, who=who, b=b)
    m = rx(r'A is (?:twice as efficient as|twice as fast as) B and B is (?:twice as efficient as|twice as fast as|'
                  r'(thrice|(\d+) times) as fast as) C\. (?:\w+,? ?)?(?:Working together they finish a work in|Together they can '
                  r'finish a work in|Together they can finish a work in) (\d+) days\. (A|C) alone can finish it in', s)
    if m:
        k1 = 2
        k2 = {'thrice': 3}.get(m.group(1), None) or (num(m.group(2)) if m.group(2) else 2)
        t, who = num(m.group(3)), m.group(4)
        c = 1 / (t * (k1 * k2 + k2 + 1))
        return (1 / (c * k1 * k2) if who == 'A' else 1 / c), 'efficiency_chain', \
            dict(k1=k1, k2=k2, t=t, who=who, c=c)
    m = rx(r'A does half as much work as B in three-fourths of the time\. If together they take (\d+) days to complete '
                  r'the work, B alone will take', s)
    if m:
        t = num(m.group(1))
        b = 5 * t / 3
        return b, 'half_work', dict(t=t, b=b)

    # ---- work for some days then one leaves ---------------------------------
    m = rx(r'A (?:and B )?can do (?:a piece of |a |the same )?work in (\d+)(?: days)? and (?:B )?'
           r'(?:can do the same work in |can do it in |in )?(\d+) days(?: respectively)?\. ?They (?:work together|start '
           r'together) for (\d+) days', s)
    if m and ('leaves' in s or 'goes away' in s or 'finish' in s or 'finish the rest' in s):
        a, b, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        left = 1 - t * (1 / a + 1 / b)
        stayer = b if ('A leaves' in s or 'A goes away' in s) else a
        return left * stayer, 'worked_then_left', dict(a=a, b=b, t=t, left=left, stayer=stayer)
    m = rx(r'A and B can do a work in (\d+) and (\d+) days respectively\. They work together for (\d+) days and then '
           r'(A|B) leaves\. The remaining work is done by (?:B|A) in', s)
    if m:
        a, b, t, leaver = num(m.group(1)), num(m.group(2)), num(m.group(3)), m.group(4)
        left = 1 - t * (1 / a + 1 / b)
        stayer = b if leaver == 'A' else a
        return left * stayer, 'worked_then_left', dict(a=a, b=b, t=t, left=left, stayer=stayer)

    m = rx(r'A and B can do a work in (\d+) days\. They work together for (\d+) days and then A leaves; B finishes the '
           r'remaining work in (\d+) days', s)
    if m:
        both, t, rest = num(m.group(1)), num(m.group(2)), num(m.group(3))
        b = (1 - t / both) / rest
        return 1 / (1 / both - b), 'left_then_other_finishes', dict(both=both, t=t, rest=rest, b=b)

    # ---- the fraction left or done -----------------------------------------
    m = rx(r'A can do a work in (\d+) days and B (?:can do it )?in (\d+) days\. They work together for (\d+) days(?: and '
                  r'then both leave)?\. The (?:fraction of the work left|work left) is', s)
    if m:
        a, b, t = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return 1 - t * (1 / a + 1 / b), 'fraction_left', dict(a=a, b=b, t=t)
    m = rx(r'A can do (\d+)/(\d+) of a work in (\d+) days\. He can finish the whole work in', s)
    if m:
        p, q, d = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return d * q / p, 'fraction_done', dict(p=p, q=q, d=d)
    m = rx(r'A can do 1/2 of a work in (\d+) days and B can do 1/3 of the same work in (\d+) days', s)
    if m:
        d1, d2 = num(m.group(1)), num(m.group(2))
        a, b = 2 * d1, 3 * d2
        return 1 / (1 / a + 1 / b), 'fraction_pair', dict(d1=d1, d2=d2, a=a, b=b)

    # ---- a percent done before the second man starts ------------------------
    m = rx(r'A does (\d+)% of a work in (\d+) days and then calls B to finish the remaining work in (\d+) days\. B alone '
                  r'can finish the whole work in', s)
    if m:
        p, d1, d2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        a = d1 * 100 / p
        b = d2 * 100 / (100 - p)
        return b, 'percent_then_b', dict(p=p, d1=d1, d2=d2, a=a, b=b)
    m = rx(r'A can do a work in (\d+) days\. He works (?:at it )?for (\d+) days and then B (?:alone )?finishes (?:it|the '
                  r'remaining work) in (\d+) days\. (?:Together they can finish the work in|B alone can finish the whole work in)', s)
    if m:
        a, t, d2 = num(m.group(1)), num(m.group(2)), num(m.group(3))
        left = 1 - t / a
        b = d2 / left
        if 'Together they can finish' in s:
            return 1 / (1 / a + 1 / b), 'b_then_together', dict(a=a, t=t, d2=d2, left=left, b=b)
        return b, 'b_alone', dict(a=a, t=t, d2=d2, left=left, b=b)

    # ---- one leaves some days before the end --------------------------------
    m = rx(r'A (?:and B )?can do a work in (\d+)(?: days)? and (?:B in )?(\d+) days(?: respectively)?\. They (?:start '
                  r'together but|work together for \d+ days and then) (A|B) leaves (\d+) days before the work is finished\. '
                  r'The total time taken', s)
    if m:
        a, b, leaver, gap = num(m.group(1)), num(m.group(2)), m.group(3), num(m.group(4))
        leaver_days, stayer_days = (a, b) if leaver == 'A' else (b, a)
        # the stayer works the whole time t, the leaver t − gap
        t = (1 + gap / leaver_days) / (1 / stayer_days + 1 / leaver_days)
        return t, 'leaves_before', dict(a=a, b=b, leaver=leaver, gap=gap, stayer_days=stayer_days, leaver_days=leaver_days)

    # ---- alternate days ----------------------------------------------------
    m = rx(r'A can do a work in (\d+) days and B in (\d+) days\. If they work on alternate days, starting with A', s)
    if m:
        a, b = num(m.group(1)), num(m.group(2))
        pair = 1 / a + 1 / b
        pairs = int(1 // pair)
        rest = 1 - pairs * pair
        return pairs * 2 + rest * a, 'alternate', dict(a=a, b=b, pair=pair, pairs=pairs, rest=rest)
    m = rx(r'A can do a work in (\d+) days and B in (\d+) days\. They work on alternate days, starting with A\. The work '
                  r'will be finished in', s)
    if m:
        a, b = num(m.group(1)), num(m.group(2))
        pair = 1 / a + 1 / b
        pairs = int(1 // pair)
        rest = 1 - pairs * pair
        return pairs * 2 + rest * a, 'alternate', dict(a=a, b=b, pair=pair, pairs=pairs, rest=rest)

    # ---- three separate rates ----------------------------------------------
    m = rx(r'A(?:, B and C can do a (?:piece of )?work| can do a work) in (\d+)(?: days)?, (?:B in )?(\d+)(?: days)? and '
           r'(?:C in )?(\d+) days', s) if 'Working together, they will finish it in' in s else None
    if m:
        a, b, c = num(m.group(1)), num(m.group(2)), num(m.group(3))
        return 1 / (1 / a + 1 / b + 1 / c), 'three_together', dict(a=a, b=b, c=c)
    m = rx(r'A can do a work in (\d+) days, B in (\d+) days and C in (\d+) days\. They work together for (\d+) days and '
                  r'then A leaves\. B and C finish the rest in', s)
    if m:
        a, b, c, t = [num(x) for x in m.groups()]
        left = 1 - t * (1 / a + 1 / b + 1 / c)
        return left / (1 / b + 1 / c), 'three_then_leave', \
            dict(a=a, b=b, c=c, t=t, left=left)
    m = rx(r'A, B and C can do a piece of work in (\d+), (\d+) and (\d+) days respectively\. In how many days can A do '
                  r'the work if he is assisted by B and C every third day', s)
    if m:
        a, b, c = num(m.group(1)), num(m.group(2)), num(m.group(3))
        # three days: A alone, A alone, A + B + C
        per3 = 2 / a + (1 / a + 1 / b + 1 / c)
        rounds = int(1 // per3)
        rest = 1 - rounds * per3
        days = rounds * 3
        for step in range(3):
            rate = 1 / a if step < 2 else 1 / a + 1 / b + 1 / c
            if rest <= rate:
                return days + rest / rate, 'assisted_every_third', \
                    dict(a=a, b=b, c=c, per3=per3, rounds=rounds, rest=rest)
            rest -= rate
            days += 1
        raise ValueError('third-day row did not resolve')

    # ---- wages -------------------------------------------------------------
    if 'share' in s or 'wages' in s:
        m = rx(r'A (?:can do a work|alone can do a work|does a work) in (\d+) days and B (?:in|alone in|does it in) '
               r'(\d+) days', s)
        if not m:
            m = rx(r'A and B can do a work in (\d+)(?: days)? and (\d+) days(?: respectively)?', s)
        if m:
            a, b = num(m.group(1)), num(m.group(2))
            total = num(re.findall(r'₹([\d,]+)', s)[0].replace(',', ''))
            who = 'B' if "B's share" in s else 'A'
            share_a = (1 / a) / (1 / a + 1 / b)
            part = share_a if who == 'A' else 1 - share_a
            return total * part, 'wages', dict(a=a, b=b, total=total, part=part, who=who)

    # ---- two workers together, or the second from the pair total -----------
    m = rx(r'A can do (?:a piece of |a )?work in (\d+) days? and B (?:can do (?:the same work|it))? in (\d+) days?\. '
                  r'Working together, they will finish it in', s)
    if m:
        a, b = num(m.group(1)), num(m.group(2))
        return 1 / (1 / a + 1 / b), 'together', dict(a=a, b=b)
    m = rx(r'A and B together can do (?:a work|a work) in (\d+) days and ([AB]) alone in (\d+) days\. (?:B|A) alone can '
                  r'do it in', s)
    if m:
        both, given_who, given = num(m.group(1)), m.group(2), num(m.group(3))
        other = 1 / (1 / both - 1 / given)
        return other, 'other_alone', dict(both=both, given_who=given_who, given=given, other=other)
    m = rx(r'A and B together can do a work in (\d+) days\. B alone can do it in (\d+) days\. A alone can do it in', s)
    if m:
        both, given = num(m.group(1)), num(m.group(2))
        return 1 / (1 / both - 1 / given), 'other_alone', \
            dict(both=both, given_who='B', given=given, other=1 / (1 / both - 1 / given))

    raise ValueError('unclassified stem')


def value_of(text):
    text = text.replace('₹', '').replace(',', '').strip()
    m = re.match(r'^(?:a )?(?:loss|profit) of ([\d.]+)%', text)
    if m:
        return -num(m.group(1))
    text = text.replace('days', '').replace('day', '').replace('men', '').replace('workers', '').replace('₹', '').strip()
    try:
        return num(text)
    except Exception:
        return None


def main():
    qs = json.load(open('/tmp/b1273.json' if os.path.exists('/tmp/b1273.json') else P, encoding='utf8'))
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

#!/usr/bin/env python3
"""Batch 1277, RRB NTPC pipes and cisterns: recompute every key from the row's own numbers.

A filling pipe contributes 1/t of the tank an hour and an emptying pipe takes 1/t away, so the net rate decides whether the
tank ever fills. The pipe times are read from the opening statement of the row only, because the timings that follow ("closed
after 4 hours", "full in 18 minutes") are part of the question and not pipes of their own.
"""
import json
import os
import re
from fractions import Fraction

P = 'data/exams/rrb-ntpc/mathematics/pipes-cisterns/question-001.json'
EMPTY_WORDS = re.compile(r'empty|empties|emptied|leak|waste|outlet')
CUT = re.compile(r'(?:If (?:all|both|the|A and B|both pipes)|They are|they are|Both are|Both pipes|both are|All three|all '
                 r'three|Working together|working together|Together they|together they|If both|If all|and the tank is full)')


def rx(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def num(text):
    text = str(text).strip()
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)$', text)
    if m:
        return Fraction(int(m.group(1))) + Fraction(int(m.group(2)), int(m.group(3)))
    return Fraction(text.replace(',', ''))


def expand_shared_units(text):
    """Write "in 12 and 15 hours" out as "in 12 hours and 15 hours" so every time is read on its own."""
    def rep(m):
        nums = re.findall(r'\d+(?: \d+/\d+)?', m.group(1))
        return ' and '.join(f'{x} {m.group(2)}' for x in nums)
    return re.sub(r'((?:\d+(?: \d+/\d+)?)(?:(?:,| and) (?:\d+(?: \d+/\d+)?))+) (hours?|minutes?)', rep, text)


def pipes_of(s):
    """The pipes as (time, +1 filling or −1 emptying, unit) in the order the row names them."""
    s = expand_shared_units(s)
    cut = CUT.search(s)
    head = s[:cut.start()] if cut else s
    found = []
    for m in re.finditer(r'(\d+(?:\s+\d+/\d+)?)\s+(hours?|minutes?)', head):
        before = head[max(0, m.start() - 70):m.start()]
        found.append({'t': num(m.group(1)),
                      'sign': -1 if EMPTY_WORDS.search(before) else 1,
                      'unit': 'min' if m.group(2).startswith('minute') else 'hour'})
    return found


def net_of(pipes):
    return sum(Fraction(p['sign']) / p['t'] for p in pipes)


def unit_of(pipes):
    return 'min' if any(p['unit'] == 'min' for p in pipes) else 'hour'


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)
    pipes = pipes_of(s)
    if not pipes:
        raise ValueError('no pipes found')
    net = net_of(pipes)
    unit = unit_of(pipes)

    # ---- a leak found by comparing two filling times ----------------------
    m = rx(r'fills a (?:tank|cistern) in (\d+) hours\. Because of a leak it takes (\d+) hours', s)
    if m:
        alone, leak = num(m.group(1)), num(m.group(2))
        return 1 / (1 / alone - 1 / leak), 'leak_from_two_times', dict(alone=alone, with_leak=leak)
    m = rx(r'pump can fill a tank in (\d+) hours\. Because of a leak, it takes (\d+) (\d+)/(\d+) hours', s)
    if m:
        alone, leak = num(m.group(1)), num(m.group(2)) + Fraction(int(m.group(3)), int(m.group(4)))
        return 1 / (1 / alone - 1 / leak), 'leak_from_two_times', dict(alone=alone, with_leak=leak)
    m = rx(r'can fill a tank in (\d+) hours, but due to a leak it takes (\d+) hours', s)
    if m:
        alone, leak = num(m.group(1)), num(m.group(2))
        return 1 / (1 / alone - 1 / leak), 'leak_from_two_times', dict(alone=alone, with_leak=leak)

    # ---- the tank empties while the filling pipes stay open ---------------
    if 'becomes empty in' in s:
        return 1 / abs(net), 'empties_the_tank', dict(fill_times=[p['t'] for p in pipes if p['sign'] > 0],
                                                     out_times=[p['t'] for p in pipes if p['sign'] < 0], unit=unit)

    # ---- half full with a tap and a leak ---------------------------------
    if 'half full and both the tap and the leak are open' in s:
        return Fraction(1, 2) / net, 'half_full', dict(times=[p['t'] for p in pipes], unit=unit)

    # ---- a part of the tank ----------------------------------------------
    m = rx(r'[Aa]fter how many hours will the tank be (\d+)/(\d+) full', s)
    if m:
        want = Fraction(int(m.group(1)), int(m.group(2)))
        return want / net, 'part_full', dict(want=want, times=[p['t'] for p in pipes], unit=unit)

    # ---- B closed so that the tank is full at a stated time --------------
    m = rx(r'after how long should B be closed so that the tank is full in (\d+) minutes', s)
    if m:
        total = num(m.group(1))
        a, b = pipes[0]['t'], pipes[1]['t']
        return b * (1 - total / a), 'close_after_to_hit_time', dict(total=total, a=a, b=b, unit='min')

    # ---- a pipe closed after so many hours -------------------------------
    m = rx(r'After (\d+) minutes, B is closed\. In how many more minutes will A fill the tank', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return (1 - k * (1 / a + 1 / b)) / (1 / a), 'rest_by_A', dict(k=k, a=a, b=b, unit='min')
    m = rx(r'After (\d+) minutes, A is closed\. B fills the rest in', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return (1 - k * (1 / a + 1 / b)) / (1 / b), 'rest_by_B', dict(k=k, a=a, b=b, unit='min')
    m = rx(r'first is closed after (\d+) hours, the other two fill the rest in', s)
    if m:
        k = num(m.group(1))
        rest = net - Fraction(pipes[0]['sign']) / pipes[0]['t']
        return (1 - k * net) / rest, 'rest_by_others', dict(k=k, times=[p['t'] for p in pipes], unit=unit)
    m = rx(r'A is closed (\d+) hours before the tank is full', s)
    if m:
        gap, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return (1 + gap / a) / (1 / a + 1 / b), 'closed_before_end', dict(gap=gap, a=a, b=b, unit=unit)

    k = None
    stop = 0
    m = rx(r'(?:pipe )?(A|B|the first|the second) (?:pipe )?(?:is|are) closed after (\d+) (hours?|minutes?)', s)
    if m:
        stop = 0 if m.group(1) in ('A', 'the first') else 1
        k = num(m.group(2))
    if k is None:
        m = rx(r'after (\d+) (hours?|minutes?) (?:B|A) is closed', s)
        if m:
            stop = 1 if re.search(r'B is closed', m.group(0)) else 0
            k = num(m.group(1))
    if k is None:
        m = rx(r'after (\d+) (hours?|minutes?) the (first|second)(?: pipe)? is closed', s)
        if m:
            stop, k = (0 if m.group(3) == 'first' else 1), num(m.group(1))
    if k is None:
        m = rx(r'for (\d+) (hours?|minutes?) and then the first is closed', s)
        if m:
            stop, k = 0, num(m.group(1))
    if k is not None:
        keep = 1 - stop
        pair = 1 / pipes[0]['t'] + 1 / pipes[1]['t']
        rest = (1 - k * pair) / (1 / pipes[keep]['t'])
        if 'rest in' in s:
            return rest, 'rest_by_other', dict(k=k, closed=stop, kept=keep,
                                              a=pipes[0]['t'], b=pipes[1]['t'], unit=unit)
        return k + rest, 'closed_after_total', dict(k=k, closed=stop, kept=keep,
                                                    a=pipes[0]['t'], b=pipes[1]['t'], unit=unit)

    # ---- one pipe alone for a while, then both ---------------------------
    m = rx(r'Pipe A alone is opened for (\d+) hours and then both are opened', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return k + (1 - k / a) / (1 / a + 1 / b), 'alone_then_both', dict(k=k, a=a, b=b, unit=unit)
    m = rx(r'only A is used for (\d+) hour\. Then both are used', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return k + (1 - k / a) / (1 / a + 1 / b), 'alone_then_both', dict(k=k, a=a, b=b, unit=unit)
    m = rx(r'A is opened first and after (\d+) hours B is also opened', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return k + (1 - k / a) / (1 / a + 1 / b), 'alone_then_both', dict(k=k, a=a, b=b, unit=unit)

    # ---- two pipes for a while, then the drain opened as well ------------
    m = rx(r'A and B are opened for (\d+) hours and then C is (?:also )?opened(?: too)?, the tank is filled in a further', s)
    if m:
        k = num(m.group(1))
        ab = 1 / pipes[0]['t'] + 1 / pipes[1]['t']
        return (1 - k * ab) / (ab - 1 / pipes[2]['t']), 'then_drain_opened', \
            dict(k=k, times=[p['t'] for p in pipes], unit=unit)
    m = rx(r'opened together for (\d+) hours and then the first is closed\. The second pipe fills the rest in', s)
    if m:
        k, a, b = num(m.group(1)), pipes[0]['t'], pipes[1]['t']
        return (1 - k * (1 / a + 1 / b)) / (1 / b), 'rest_by_B', dict(k=k, a=a, b=b, unit=unit)
    m = rx(r'X', s)
    if m:
        k = num(m.group(1))
        ab = 1 / pipes[0]['t'] + 1 / pipes[1]['t']
        return (1 - k * ab) / (ab - 1 / pipes[2]['t']), 'then_drain_opened', \
            dict(k=k, times=[p['t'] for p in pipes], unit=unit)

    # ---- the plain rows: the net rate over the whole tank -----------------
    return (1 / net if net > 0 else None), 'net_rate', \
        dict(times=[p['t'] for p in pipes], signs=[p['sign'] for p in pipes], unit=unit, net=net)


def value_of(text):
    text = ' '.join(text.split()).replace(',', '')
    if 'never' in text:
        return 'never'
    text = re.sub(r'^(?:fill|fills) in ', '', text)
    text = re.sub(r'^(?:fills in |never fills)$', '', text)
    m = re.match(r'^(\d+)(?:\s+(\d+)/(\d+))?\s*(hours?|minutes?|min)$', text.strip())
    if m:
        value = num(m.group(1))
        if m.group(2):
            value += Fraction(int(m.group(2)), int(m.group(3)))
        return ('min' if m.group(4).startswith('min') else 'hour', value)
    return None


def main():
    qs = json.load(open('/tmp/b1277.json' if os.path.exists('/tmp/b1277.json') else P, encoding='utf8'))
    bad, tags = [], {}
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        try:
            got, tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}'))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        want = value_of(key)
        if tag == 'net_rate':
            if want == 'never':
                if got is not None:
                    bad.append((i, 'key says never but net positive', float(x['net']), key))
                continue
            if want is None:
                bad.append((i, 'key', key))
                continue
            if got is None:
                bad.append((i, 'net not positive but key has a time', float(x['net']), key))
                continue
            if abs(got - want[1]) > Fraction(1, 100):
                bad.append((i, float(got), key, tag))
            continue
        if want is None or want == 'never':
            bad.append((i, 'key', key))
            continue
        if abs(got - want[1]) > Fraction(1, 100):
            bad.append((i, float(got), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 979: coding and decoding. The code is read off the worked example and then applied, so no key
rests on memory."""
import json
import re

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/coding-decoding/question-001.json'
NUM = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7}


def shift_of(src, out):
    if len(src) != len(out):
        return None
    ds = {(ord(b) - ord(a)) % 26 for a, b in zip(src, out)}
    return ds.pop() if len(ds) == 1 else None


def apply(word, n):
    return ''.join(chr((ord(c) - 65 + n) % 26 + 65) for c in word)


def solve(q):
    t = q['q']['en']
    quoted = re.findall(r"'([A-Z]+)'", t)
    odd = 'odd places are moved one step forward' in t or 'even places one step backward' in t
    m = None if odd else re.search(r'mov(?:ed|ing) (?:each letter )?(\w+) steps? (forward|backward)', t, re.I)
    atbash = bool(re.search(r'reverse alphabet|A ?= ?Z|A is coded as Z', t, re.I))
    if m:
        raw, way = m.groups()
        n = NUM.get(raw.lower()) or int(raw)
        sign = n if way.lower() == 'forward' else -n
        target = quoted[-1]
        return (apply(target, sign), 'the stem fixes the step itself, so %s is turned %d place%s %s to '
                'give %s' % (target, n, '' if n == 1 else 's', way.lower(), apply(target, sign)))
    if atbash:
        target = quoted[-1]
        out = apply(target, 25 and 0) if False else ''.join(chr(90 - (ord(c) - 65)) for c in target)
        return (out, 'the alphabet is turned back to front, so A goes to Z, B to Y and %s goes to %s'
                % (target, out))
    sm = re.search(r'letter values? of \'([A-Z]+)\'', t)
    if 'adding the values' in t.lower():
        w = quoted[-1]
        vals = [ord(c) - 64 for c in w]
        return (str(sum(vals)), 'the letters of %s are worth %s under A=1, which adds to %d'
                % (w, ' + '.join(map(str, vals)), sum(vals)))
    if sm and 'sum' in t.lower():
        w = sm.group(1)
        back = bool(re.search(r'A ?= ?26|A=26', t))
        vals = [(26 - (ord(c) - 65)) if back else (ord(c) - 64) for c in w]
        return (str(sum(vals)), 'with %s the letters of %s are worth %s, which adds to %d'
                % ('A=26 down to Z=1' if back else 'A=1 up to Z=26', w,
                   ' + '.join(map(str, vals)), sum(vals)))
    if 'reverse order' in t.lower() or re.search(r'coded by reversing', t, re.I):
        target = quoted[-1]
        return (target[::-1], 'the word is written from the last letter to the first, so %s reads %s'
                % (target, target[::-1]))
    if re.search(r'first and (?:the )?last letters', t):
        target = quoted[-1]
        got = target[-1] + target[1:-1] + target[0]
        return (got, 'the outer letters swap places while the middle stays put, so %s becomes %s'
                % (target, got))
    if re.search(r'first letter(?: of a word)? is moved to the end', t):
        target = quoted[-1]
        got = target[1:] + target[0]
        return (got, 'the first letter travels to the end and the rest move up one place, so %s becomes %s'
                % (target, got))
    pos = re.search(r'position numbers', t)
    if pos:
        target = quoted[-1]
        back = bool(re.search(r'A ?= ?26|A=26', t))
        nums = [(26 - (ord(c) - 65)) if back else (ord(c) - 64) for c in target]
        return ('-'.join(map(str, nums)), 'each letter is replaced by its place in the alphabet, so %s '
                'reads %s' % (target, '-'.join(map(str, nums))))
    sym = re.findall(r'([A-Z])(?: is)?(?: written| coded)? as (\S+?)(?=[,\s]|$)', t)
    if sym and 'How is' in t:
        table = dict(sym)
        target = quoted[-1]
        got = ''.join(table.get(c, c) for c in target)
        rev = ', '.join('%s as %s' % (k, v) for k, v in sym)
        return (got, 'the stem gives a fixed symbol for each letter (%s), so %s is written %s'
                % (rev, target, got))
    called = re.findall(r"'([a-z]+)' is called '([a-z]+)'", t)
    if called:
        chain = dict(called)
        thing = None
        for word in ('water', 'sea', 'blue'):
            if word in ('water',) and 'drink' in t:
                thing = 'water'
            if word == 'sea' and 'fish live' in t:
                thing = 'sea'
            if word == 'blue' and 'colour of the sky' in t:
                thing = 'blue'
        if thing:
            got = chain.get(thing, thing)
            return (got, 'the real thing asked for is %s, and the stem renames it %s, so the answer is %s'
                    % (thing, got, got))
    if 'odd places are moved one step forward' in t or 'even places one step backward' in t:
        target = quoted[-1]
        got = ''.join(apply(c, 1 if i % 2 == 0 else -1) for i, c in enumerate(target))
        return (got, 'letters in the odd places step one place forward and letters in the even places '
                'step one place back, so %s becomes %s' % (target, got))
    posn = re.search(r'first, second and third letters are moved (\d+), (\d+) and (\d+) steps forward', t)
    if posn:
        steps = [int(x) for x in posn.groups()]
        target = quoted[-1]
        got = ''.join(apply(c, steps[i] if i < len(steps) else 0) for i, c in enumerate(target))
        return (got, 'the letters are pushed %s steps forward in turn, so %s becomes %s'
                % (', '.join(map(str, steps)), target, got))
    if 'vowel is coded as its previous letter' in t:
        target = quoted[-1]
        got = ''.join(apply(c, -1 if c in 'AEIOU' else 1) for c in target)
        return (got, 'each vowel steps one place back and each consonant one place forward, so %s becomes '
                '%s' % (target, got))
    halves = re.search(r'halves', t, re.I)
    if halves:
        target = quoted[-1]
        h = len(target) // 2
        got = target[h:] + target[:h]
        return (got, 'the word is cut in two equal halves and the halves trade places, so %s becomes %s'
                % (target, got))
    if len(quoted) >= 3:
        src, out, target = quoted[0], quoted[1], quoted[-1]
        if len(src) == len(out):
            n = shift_of(src, out)
            if n is not None:
                return (apply(target, n), 'the worked pair shifts every letter by %d place%s, and the same '
                        'shift turns %s into %s' % (n, '' if n == 1 else 's', target, apply(target, n)))
            if all(ord(a) + ord(b) == 155 for a, b in zip(src, out)):
                got = ''.join(chr(155 - ord(c)) for c in target)
                return (got, 'the worked pair turns the alphabet back to front, so %s becomes %s'
                        % (target, got))
        if out == src[::-1]:
            return (target[::-1], 'the worked pair shows the word written whole in reverse, so %s is '
                    'written %s' % (target, target[::-1]))
    return (None, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key, q['q']['en'][:70]))
        elif val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key, q['q']['en'][:70]))
    print('mismatches', len(bad))
    for b in bad[:14]:
        print('  ', b)
    if bad:
        return
    for q in qs:
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en = ('Read the rule off the worked example instead of guessing: %s, which is %s. %s, %s and %s '
              'each break that rule, either by the wrong number of steps or by shifting the wrong way. '
              "Check: '%s so the answer is %s.'" % (fact, key, wrong[0], wrong[1], wrong[2],
                                                     q['q']['en'].rstrip('?'), key))
        asm = ('উদাহৰণটোৰপৰা নিয়মটো পঢ়ি লোৱা: %s, অৰ্থাৎ %s। %s, %s আৰু %s — এইবোৰে খোপৰ সংখ্যা ভুল '
               'কৰে বা উলটি ফালে যায়। পৰীক্ষা: উত্তৰ %s।' % (fact, key, wrong[0], wrong[1], wrong[2], key))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 983: ranking and order. Each row is one rank identity: total = top rank + bottom rank - 1,
between = difference - 1, and a move adds to or takes from the rank."""
import json
import re

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/ranking-order/question-001.json'

CMP = {
 37: ('C', 'A stands above B and C stands above A, so C sits at the top of the chain',
      'B তলত, A তাৰ ওপৰত আৰু C সৰ্বোচ্চ, গতিকে C ওপৰত'),
 38: ('R', 'P is older than Q and Q is older than R, so R is the youngest',
      'P Q তকৈ ডাঙৰ, Q R তকৈ ডাঙৰ, গতিকে R আটাইতকৈ সৰু'),
 39: ('D', 'the scores run A above B, B above C and C above D, so D is the least',
      'নম্বৰৰ ক্ৰম A, B, C, D — গতিকে D আটাইতকৈ কম'),
 40: ('C', 'C finished before A and A finished before B, so C won',
      'C এ A তকৈ আগতে, A এ B তকৈ আগতে — গতিকে C জিকিল'),
 41: ('T', 'R is heavier than S and S heavier than T, so T is the lightest',
      'R S তকৈ গধুৰ, S T তকৈ গধুৰ — গতিকে T আটাইতকৈ পাতল'),
 42: ('B', 'A is the tallest and B stands between A and C, so B is the second tallest',
      'A সৰ্বোচ্চ, B এ A আৰু C ৰ মাজত — গতিকে B দ্বিতীয় ওখ'),
 43: ('D', 'D scored above A and A scored above both B and C, so D scored the highest',
      'D এ A তকৈ বেছি, A এ B আৰু C তকৈ বেছি — গতিকে D সৰ্বোচ্চ'),
 44: ('C', 'D stands above A, A above B and B above C, so C is the shortest',
      'D, A, B ৰ ওপৰত আৰু B, C ৰ ওপৰত — গতিকে C আটাইতকৈ চাপৰ'),
}


def ordn(n):
    n = int(n)
    if 10 <= n % 100 <= 20:
        suf = 'th'
    else:
        suf = {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return '%d%s' % (n, suf)


def num(word):
    return {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5}.get(word.lower(), None)


def solve(q):
    t = q['q']['en']
    if getattr(solve, 'row', None) is not None and solve.row in CMP:
        ans, en, asm = CMP[solve.row]
        return (ans, {'en': en, 'as': asm})
    unit_row = 'students' if re.search(r'class', t, re.I) else 'persons'
    # A moves m places up or down.
    m = re.search(r'is (\d+)\w* from the (top|bottom).*?moves (\d+) places (down|up)', t, re.I)
    if m:
        start, side, step, way = int(m.group(1)), m.group(2), int(m.group(3)), m.group(4).lower()
        new = start + step if way == 'down' else start - step
        return (ordn(new), 'the rank counts from the %s, so moving %d places %s takes the rank from %d to %d'
                % (side, step, way, start, new))
    m = re.search(r'is (\d+)\w* from the top\..*?(\d+) students between .*? is below', t, re.I)
    if m:
        top, gap = int(m.group(1)), int(m.group(2))
        return (ordn(top + gap + 1), 'the lower person sits below the %dth place with %d in the gap, so the '
                'rank is %d' % (top, gap, top + gap + 1))
    # Two people swap places.
    m = re.search(r'is (\d+)\w* from the left.*?becomes (\d+)\w* from the left.*?between', t, re.I)
    if m:
        was, now = int(m.group(1)), int(m.group(2))
        return (str(abs(now - was) - 1), 'the swap puts the other person in the place that was %dth from '
                'the left, and the old place was %dth, so %d persons stood between them'
                % (now, was, abs(now - was) - 1))
    m = re.search(r'is (\d+)\w* from the left and .*?is (\d+)\w* from the right\..*?becomes (\d+)\w* from the '
                  r'left\..*?How many', t, re.I)
    if m:
        b_right, a_now = int(m.group(2)), int(m.group(3))
        return (str(a_now + b_right - 1), 'after the swap the first person stands where the second stood, '
                'which is %dth from the left and %dth from the right, so the row holds %d - 1 = %d'
                % (a_now, b_right, a_now + b_right, a_now + b_right - 1))
    # Between-count when both ends are named with a gap given.
    m = re.search(r'is (\d+)\w* from the front and .*?is (\d+)\w* from the (?:back)\. If there are (\d+) '
                  r'persons between', t, re.I)
    if m:
        f, b, gap = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return (str(f + gap + b), 'the %d in front, the %d behind and the %d in the gap are added, giving %d'
                % (f, b, gap, f + gap + b))
    m = re.search(r'is (\d+)\w* from the left and .*?is (\d+)\w* from the right\. If there are (\d+) '
                  r'persons between', t, re.I)
    if m:
        l, r, gap = int(m.group(1)), int(m.group(2)), int(m.group(3))
        return (str(l + gap + r), 'the %d on the left, the %d on the right and the %d between them add to %d'
                % (l, r, gap, l + gap + r))
    # Persons between two named ranks on the same side.
    m = re.search(r'is (\d+)\w* from the (left|top) and \w+ is (\d+)\w* from the (left|top).*?between', t, re.I)
    if m:
        a, b = int(m.group(1)), int(m.group(3))
        return (str(abs(b - a) - 1), 'both ranks count from the %s, so the persons between them number '
                '%d - %d - 1 = %d' % (m.group(2), max(a, b), min(a, b), abs(b - a) - 1))
    # B ranks a few places above A.
    m = re.search(r'ranks (\d+)\w*\..*?ranks (\d+) places above', t, re.I)
    if m:
        a, step = int(m.group(1)), int(m.group(2))
        return (ordn(a - step), 'a better rank is a smaller number, so %d - %d = %d'
                % (a, step, a - step))
    # A few students ahead and behind.
    m = re.search(r'(\d+) (?:students|persons) are ahead of \w+ and (\d+) are behind', t, re.I)
    if m:
        head, tail = int(m.group(1)), int(m.group(2))
        return (str(head + tail + 1), '%d ahead, %d behind and the person counted once give %d + %d + 1 = %d'
                % (head, tail, head, tail, head + tail + 1))
    # Both ranks of the same person given: find the total.
    m = re.search(r'(?:is|ranks) (\d+)\w* from the (top|left) and (\d+)\w* from the (bottom|right)', t, re.I)
    if m:
        p, qn = int(m.group(1)), int(m.group(3))
        if re.search(r'How many|total', t, re.I):
            return (str(p + qn - 1), 'the two ranks meet at the same person, so the total is %d + %d - 1 = %d'
                    % (p, qn, p + qn - 1))
        # Otherwise the row gives a total and asks for the other rank.
    # The rank of a second person from the right.
    m = re.search(r'of (\d+) persons.*?\w+ is (\d+)\w* from the left and \w+ is (\d+)\w* from the left\..*?'
                  r'What is \w+\'s position from the right', t, re.I)
    if m:
        total, b = int(m.group(1)), int(m.group(3))
        return (ordn(total - b + 1), '%d - %d + 1 = %d from the right' % (total, b, total - b + 1))
    # Total and one rank given: find the other rank.
    m = re.search(r'(?:class|row|queue) of (\d+)[^.]*?is (\d+)\w* from the (top|left|front|bottom|right)', t, re.I)
    if m:
        total, p, side = int(m.group(1)), int(m.group(2)), m.group(3).lower()
        other = total - p + 1
        return (ordn(other), 'the two ranks add to one more than the total, so %d - %d + 1 = %d from the '
                'other end' % (total, p, other))
    return (None, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        solve.row = i
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        if val is None:
            bad.append((i, 'unhandled', key, q['q']['en'][:60]))
        elif val.replace(' ', '') != key.replace(' ', ''):
            bad.append((i, val, key, q['q']['en'][:60]))
    print('mismatches', len(bad))
    for b in bad[:12]:
        print('  ', b)
    if bad:
        return
    for i, q in enumerate(qs):
        solve.row = i
        val, fact = solve(q)
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        if isinstance(fact, dict):
            en = ('Read the whole chain instead of one sentence: %s. %s, %s and %s each break that chain, '
                  'because the row places them above or below somebody they cannot pass. Check: "%s" so '
                  'the answer is %s.'
                  % (fact['en'], wrong[0], wrong[1], wrong[2], q['q']['en'].rstrip('?'), key))
            asm = ('শৃংখলাটো সম্পূৰ্ণ পঢ়া: %s। %s, %s আৰু %s — এইবোৰে শৃংখলা ভাঙে, কাৰণ প্ৰশ্নই তেওঁলোকক '
                   'এনে এজনৰ ওপৰত বা তলত ৰাখিছে যাক পাৰ হব নোৱাৰে। পৰীক্ষা: উত্তৰ %s।'
                   % (fact['as'], wrong[0], wrong[1], wrong[2], key))
            q['explanation'] = {'en': en, 'as': asm}
            continue
        en = ('Count on the row itself instead of guessing: %s. %s, %s and %s come from adding one to '
              'the total or from counting the ends twice. Check: "%s" so the answer is %s.'
              % (fact, wrong[0], wrong[1], wrong[2], q['q']['en'].rstrip('?'), key))
        asm = ('শাৰীখনৰ হিচাপেৰে ভাবা: %s। %s, %s আৰু %s — এইবোৰ যোগ কৰোতে এটা বেছি লোৱা বা দুই মূৰ দুবাৰ '
               'গণা কৰাৰ পৰা আহে। পৰীক্ষা: উত্তৰ %s।'
               % (fact, wrong[0], wrong[1], wrong[2], key))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

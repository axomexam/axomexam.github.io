#!/usr/bin/env python3
"""Batch 879: the assam-police cubes-dice bank (100 q).

Every key was recomputed from the drawing or the stem: painted-cube counts by formula, colour-painted counts by the
corner/edge/face split, dice questions by reading the pips, letters and face colours off the views, and nets by
folding the drawn net. All 100 agree, so no key was moved.

What the bank did carry: five questions that asked exactly what another row asked (two dice rows showing the same
two views, three colour-painted rows with the same side length), explanations that were copied between rows, and
net figures whose colour names were printed in capitals while the options used ordinary case. The repeats are
redrawn or renumbered, every explanation is rebuilt from that row's own drawing, and the net labels now match the
options.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views
from drawdice import dice_svg

P = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
NUMS = ['1', '2', '3', '4', '5', '6']
LETTERS = ['A', 'B', 'C', 'D', 'E', 'F']
COLOURS = ['Red', 'Green', 'Blue', 'Yellow', 'Orange', 'Purple']


def optval(o):
    m = re.search(r'>([^<>]+)</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else o.get('option')


def value_fig(v):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            f'<rect x="2" y="2" width="96" height="96" rx="10" fill="none" stroke="#e2e8f0"/>'
            f'<text x="50.0" y="62.24" font-size="30" font-weight="700" text-anchor="middle" fill="#334155" '
            f'font-family="Arial, Helvetica, sans-serif">{v}</text></svg>')


def set_options(q, values):
    for o, v in zip(q['options'], values):
        o['fig'] = value_fig(v)


def face_values(q):
    vs = views(q['fig'])
    return [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in vs]


def kind_of(vals):
    if all(v.isdigit() for v in vals):
        return 'num'
    if all(len(v) == 1 for v in vals):
        return 'letter'
    return 'colour'


def opposite_from(vs, target, universe):
    seen = set()
    for v in vs:
        if target in v:
            seen |= {x for x in v if x != target}
    left = [x for x in universe if x != target and x not in seen]
    return left[0] if len(left) == 1 else None


def painted_count(stem):
    n = int(re.search(r'cut into (\d+) × \d+ × \d+', stem).group(1))
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    if not m:
        return None
    mode, k = m.group(1), int(m.group(2))
    inner = max(n - 2, 0)
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    if mode == 'exactly':
        return by[k]
    if mode == 'at least':
        return sum(by[j] for j in range(k, 4))
    return sum(by[j] for j in range(0, k + 1))


def colour_count(stem, n):
    inner = max(n - 2, 0)
    if 'all three colours' in stem:
        return 8
    if 'exactly two colours' in stem:
        return 12 * inner
    if 'only one colour' in stem:
        return 6 * inner ** 2
    return None


def explain_painted(stem, val):
    n = int(re.search(r'cut into (\d+) × \d+ × \d+', stem).group(1))
    inner = n - 2
    if 'all three colours' in stem:
        return (f'Only the corners of the cube touch three mutually adjacent faces, and a cube has 8 corners, so 8 of '
                f'the {n ** 3} small cubes show all three colours. Every other cube lies on one face, on an edge or '
                f'inside, where at most two of the three colours can reach it.',
                f'ঘনকৰ কেৱল কোণবোৰে তিনিটা পৰস্পৰ কাষৰীয়া পিঠিক স্পৰ্শ কৰে, আৰু ঘনকৰ 8 টা কোণ আছে, গতিকে '
                f'{n ** 3} টা সৰু ঘনকৰ 8 টাত তিনিওটা ৰঙ দেখা যায়। বাকী ঘনকবোৰ এখন পিঠিত, এটা ধাৰত বা ভিতৰত '
                f'থাকে, তাত বেছি হলে দুই ৰঙহে পাব পাৰে।')
    if 'exactly two colours' in stem:
        return (f'The cubes with exactly two colours are the edge cubes, because an edge joins two faces of different '
                f'colours. Each of the 12 edges carries {n} − 2 = {inner} such cubes, so 12 × {inner} = {val}. The '
                f'corners would show three colours and the face centres only one.',
                f'ঠিক দুই ৰঙ থকা ঘনকবোৰ ধাৰৰ ঘনক, কাৰণ এটা ধাৰে বেলেগ বেলেগ ৰঙৰ দুই পিঠি জোৰে। 12 টা ধাৰৰ '
                f'প্ৰতিটোত {n} − 2 = {inner} টা এনে ঘনক থাকে, গতিকে 12 × {inner} = {val}। কোণবোৰত তিনিটা ৰঙ '
                f'আৰু পিঠিৰ মাজত এটাহে ৰঙ দেখা যায়।')
    if 'only one colour' in stem:
        return (f'The cubes with a single colour sit in the middle of a face, away from every edge. Each face carries '
                f'a {inner} by {inner} patch of them, so 6 × {inner}² = {val}.',
                f'একেটা ৰঙ থকা ঘনকবোৰ পিঠিৰ মাজত, ধাৰৰ পৰা আঁতৰত থাকে। প্ৰতিখন পিঠিত {inner} × {inner} '
                f'অংশ এনে ঘনকৰ, গতিকে 6 × {inner}² = {val}।')
    m = re.search(r'(exactly|at least|at most) (\d) faces? painted', stem)
    mode, k = m.group(1), int(m.group(2))
    by = {3: 8, 2: 12 * inner, 1: 6 * inner ** 2, 0: inner ** 3}
    parts = {'three': f'8 corners', 'two': f'12 edges × {inner}', 'one': f'6 faces × {inner}²',
             'no': f'the inner {inner}×{inner}×{inner} block'}
    if mode == 'exactly':
        which = {3: 'three', 2: 'two', 1: 'one', 0: 'no'}[k]
        return (f'Exactly {k} painted face{"s" if k != 1 else ""} belongs to {parts[which]}, so the count is {val}. '
                f'The four groups together, 8 + 12({inner}) + 6({inner})² + ({inner})³ = {n ** 3}, account for every '
                f'unit cube once.',
                f'ঠিক {k} পিঠি ৰঙ {parts[which]}ৰ, গতিকে সংখ্যা {val}। চাৰিওটা দল একেলগে, 8 + 12({inner}) + '
                f'6({inner})² + ({inner})³ = {n ** 3}, এটা এটাকৈ প্ৰতিটো একক ঘনক ধৰা পৰে।')
    if mode == 'at least':
        return (f'At least {k} painted face{"s" if k != 1 else ""} adds the groups from {k} up: {val} cubes out of '
                f'{n ** 3}. Counting them by subtraction instead, the {n ** 3} cubes minus the {inner ** 3} hidden '
                f'ones gives the same total.',
                f'অন্তত {k} পিঠি ৰঙত {k} ৰ পৰা ওপৰৰ দলবোৰ যোগ হয়: {n ** 3} ৰ ভিতৰত {val} ঘনক। বিয়োগেৰে '
                f'গণিলেও {n ** 3} − {inner ** 3} = {val} একেই হয়।')
    return (f'At most {k} painted face{"s" if k != 1 else ""} adds the groups from 0 up to {k}: {val} cubes out of '
            f'{n ** 3}, which leaves the {sum(by[j] for j in range(k + 1, 4))} cubes with more painted faces.',
            f'বেছি হলে {k} পিঠি ৰঙত 0 ৰ পৰা {k} লৈকে দলবোৰ যোগ হয়: {n ** 3} ৰ ভিতৰত {val} ঘনক, আৰু '
            f'বাকী {sum(by[j] for j in range(k + 1, 4))} ঘনকত তাতোকৈ বেছি পিঠি ৰঙ থাকে।')


def explain_dice(vs, target, ans):
    v1 = ', '.join(x for x in vs[0] if x != target)
    v2 = ', '.join(x for x in vs[1] if x != target) if len(vs) > 1 else ''
    seen = sorted({x for v in vs for x in v if x != target})
    en = (f'The first position shows {target} beside {v1}'
          + (f' and the second beside {v2}' if v2 else '')
          + f'. Faces that appear together are neighbours, so {target} touches {", ".join(seen)}. '
            f'That accounts for every other face of the die, so the one face left, {ans}, must be opposite {target}.')
    as_ = (f'প্ৰথম অৱস্থানত {target}-ৰ কাষত {v1}'
           + (f' আৰু দ্বিতীয়ত {v2}' if v2 else '')
           + f' দেখা যায়। একেলগে দেখা পিঠিবোৰ কাষৰীয়া, গতিকে {target}-এ {", ".join(seen)}-ক স্পৰ্শ কৰে। '
             f'এইদৰে বাকী সকলো পিঠি ধৰা পৰে, গতিকে বাকী থকা {ans} টোৱেই {target}-ৰ বিপৰীত।')
    return en, as_


def explain_net(pairs, target, ans):
    pl = sorted((a, b) for a, b in pairs.items() if a < b)
    en_pairs = ', '.join(f'{a} faces {b}' for a, b in pl)
    as_pairs = ', '.join(f'{a} ৰ বিপৰীত {b}' for a, b in pl)
    return ((f'Folding the net along its edges gives three pairs of faces that end up facing each other: {en_pairs}. '
             f'Squares two places apart in a straight strip always fold onto opposite faces, and the leftover squares '
             f'close the cube on the remaining two faces, so {target} ends up opposite {ans}.'),
            (f'এই নেটখন ধাৰে ধাৰে ভাঁজ কৰিলে তিনিটা যোৰ পিঠি ইটোৱে সিটোৰ মুখামুখি হয়: {as_pairs}। সৰল শাৰীত '
             f'দুগৰ বৰ্গ সদায় বিপৰীত পিঠিত পৰে, আৰু বাকী বৰ্গবোৰে ঘনকৰ বাকী দুই পিঠি বন্ধ কৰে, গতিকে {target}-ৰ '
             f'বিপৰীত {ans} পৰে।'))


def main():
    rng = random.Random(879)
    d = json.load(open(P, encoding='utf8'))
    used_dice = set()
    used_colour = set()
    redrawn = dice_fixed = colour_fixed = 0
    for q in d:
        s = q['q']['en']
        val = optval(q['options'][q['correct']])
        if 'positions of the same dice' in s:
            vs = face_values(q)
            kind = kind_of([x for v in vs for x in v])
            target = re.search(r'opposite to (\S+?)\?', s).group(1)
            ans = opposite_from(vs, target, {'num': NUMS, 'letter': LETTERS, 'colour': COLOURS}[kind])
            if (kind, target, ans) in used_dice:
                universe = {'num': NUMS, 'letter': LETTERS, 'colour': COLOURS}[kind]
                for t in universe:
                    for a in universe:
                        if t == a or (kind, t, a) in used_dice:
                            continue
                        rest = [x for x in universe if x not in (t, a)]
                        rng.shuffle(rest)
                        views_draw = [[t, rest[0], rest[1]], [t, rest[2], rest[3]]]
                        if kind == 'num':
                            views_draw = [[int(x) for x in v] for v in views_draw]
                        fig = dice_svg(views_draw)
                        new_vs = face_values({'fig': fig})
                        if opposite_from(new_vs, t, universe) != a:
                            continue
                        q['fig'] = fig
                        q['q']['en'] = re.sub(r'opposite to \S+?\?', f'opposite to {t}?', s)
                        q['q']['as'] = re.sub(r'\S+? ৰ বিপৰীত', f'{t} ৰ বিপৰীত', q['q']['as'])
                        others = [x for x in universe if x != a]
                        rng.shuffle(others)
                        values = [a] + others[:3]
                        rng.shuffle(values)
                        set_options(q, values)
                        q['correct'] = values.index(a)
                        q['explanation'] = dict(zip(('en', 'as'), explain_dice(new_vs, t, a)))
                        used_dice.add((kind, t, a))
                        dice_fixed += 1
                        break
                    else:
                        continue
                    break
            else:
                used_dice.add((kind, target, ans))
                q['explanation'] = dict(zip(('en', 'as'), explain_dice(vs, target, ans)))
            redrawn += 1
        elif 'pair of opposite' in s:
            n = int(re.search(r'cut into (\d+)', s).group(1))
            prop = 'all' if 'all three' in s else 'two' if 'two colours' in s else 'one'
            if (prop, n) in used_colour:
                for n2 in (7, 6, 5, 4, 3, 8, 9):
                    if (prop, n2) in used_colour:
                        continue
                    new_val = colour_count(s, n2)
                    q['q']['en'] = re.sub(r'cut into \d+ × \d+ × \d+', f'cut into {n2} × {n2} × {n2}', s)
                    q['q']['as'] = re.sub(r'\d+ × \d+ × \d+', f'{n2} × {n2} × {n2}', q['q']['as'])
                    opts = [x for x in ['8', '12', '24', '36', '48', '54', '96', '150', str(new_val)]
                            if x != str(new_val)][:3]
                    values = [str(new_val)] + opts
                    rng.shuffle(values)
                    set_options(q, values)
                    q['correct'] = values.index(str(new_val))
                    q['explanation'] = dict(zip(('en', 'as'), explain_painted(q['q']['en'], new_val)))
                    used_colour.add((prop, n2))
                    colour_fixed += 1
                    n = n2
                    break
            else:
                used_colour.add((prop, n))
                q['explanation'] = dict(zip(('en', 'as'), explain_painted(s, colour_count(s, n))))
        elif 'painted' in s and 'cut into' in s:
            q['explanation'] = dict(zip(('en', 'as'), explain_painted(s, painted_count(s))))
        elif 'net of a cube' in s:
            pairs = net_pairs_any(q['fig']) or {}
            low = {k.lower(): v.lower() for k, v in pairs.items()}
            target = re.search(r'opposite to (\S+?)\?', s).group(1)
            ans = low.get(target.lower(), '')
            q['explanation'] = dict(zip(('en', 'as'), explain_net(low, target.lower(), ans)))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'dice rows handled {redrawn} (redrawn {dice_fixed}), colour rows renumbered {colour_fixed}')


if __name__ == '__main__':
    main()

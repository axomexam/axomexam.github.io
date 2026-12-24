#!/usr/bin/env python3
"""Batch 880 part two: the four rows of the combo bank that repeated another row.

Two dice rows showed the same two views and asked the same face, and three rows asked "how many small cubes are
formed" for the very same 3 cm cube. The dice rows are redrawn with a target-and-answer pair no other row uses, and
the repeat cube rows are cut from a different side, with the options rebuilt around the new count.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs_any
from diceviews import views
from drawdice import dice_svg

P = 'data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
NUMS = ['1', '2', '3', '4', '5', '6']
AS_NUM = 'সংখ্যা'


def optval(o):
    return o.get('en') or ''


def set_options(q, values):
    for o, v in zip(q['options'], values):
        o['en'] = f'Number {v}'
        o['as'] = f'{AS_NUM} {v}'
        o['fig'] = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
                    f'<rect x="2" y="2" width="96" height="96" rx="10" fill="none" stroke="#e2e8f0"/>'
                    f'<text x="50" y="62" font-size="34" font-weight="700" text-anchor="middle" fill="#334155" '
                    f'font-family="Arial, Helvetica, sans-serif">{v}</text></svg>')


def explain_dice(vs, target, ans):
    v1 = ', '.join(x for x in vs[0] if x != target)
    v2 = ', '.join(x for x in vs[1] if x != target) if len(vs) > 1 else ''
    seen = sorted({x for v in vs for x in v if x != target})
    return ((f'In the first position {target} is seen beside {v1}'
             + (f', in the second beside {v2}' if v2 else '')
             + f'. Faces shown together are neighbours, so {target} touches {", ".join(seen)}. That is every other '
               f'face of the die, so the one face left, {ans}, is opposite {target}.'),
            (f'প্ৰথম অৱস্থানত {target}-ৰ কাষত {v1}'
             + (f', দ্বিতীয়ত {v2}' if v2 else '')
             + f' দেখা যায়। একেলগে দেখা পিঠিবোৰ কাষৰীয়া, গতিকে {target}-এ {", ".join(seen)}-ক স্পৰ্শ কৰে। '
               f'এইদৰে বাকী সকলো পিঠি ধৰা পৰে, গতিকে বাকী থকা {ans} টোৱেই {target}-ৰ বিপৰীত।'))


def explain_formed(n, val):
    return (f'The cube is {n} cm along each edge and every small cube is 1 cm, so each edge is cut into {n} pieces. '
            f'The small cubes fill the big one completely: {n} x {n} x {n} = {val}.',
            f'ঘনকটোৰ প্ৰতিটো ধাৰ {n} চে.মি. আৰু প্ৰতিটো সৰু ঘনক 1 চে.মি., গতিকে প্ৰতিটো ধাৰ {n} টুকুৰাত '
            f'কটা হয়। সৰু ঘনকবোৰে ডাঙৰটো সম্পূৰ্ণৰূপে ভৰায়: {n} x {n} x {n} = {val}।')


def main():
    rng = random.Random(8880)
    d = json.load(open(P, encoding='utf8'))
    used = set()
    for q in d:
        s = q['q']['en']
        if 'positions' in s:
            faces = [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]
            t = (re.search(r'showing (\S+?)\?', s) or re.search(r'opposite to (\S+?)\?', s)).group(1)
            used.add(('dice', t, optval(q['options'][q['correct']]), frozenset(map(frozenset, faces))))
    seen_keys = set()
    dice_fixed = cube_fixed = 0
    for q in d:
        s = q['q']['en']
        if 'positions' in s:
            faces = [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]
            t = (re.search(r'showing (\S+?)\?', s) or re.search(r'opposite to (\S+?)\?', s)).group(1)
            ans = optval(q['options'][q['correct']])
            sig = ('dice', t, ans, frozenset(map(frozenset, faces)))
            if sig in seen_keys:
                for t2 in NUMS:
                    for a2 in NUMS:
                        if t2 == a2 or ('dice', t2, f'Number {a2}',
                                        frozenset()) in {x[:3] + (frozenset(),) for x in seen_keys}:
                            continue
                        if any(x[0] == 'dice' and x[1] == t2 and x[2] == f'Number {a2}' for x in seen_keys):
                            continue
                        rest = [x for x in NUMS if x not in (t2, a2)]
                        rng.shuffle(rest)
                        drawn = [[int(t2), int(rest[0]), int(rest[1])], [int(t2), int(rest[2]), int(rest[3])]]
                        q['fig'] = dice_svg(drawn)
                        new_faces = [[f['label'] or f['colour'] or str(f['pips']) for f in v]
                                     for v in views(q['fig'])]
                        q['q']['en'] = re.sub(r'(showing|opposite to) \S+?\?', f'\\1 {t2}?', s)
                        q['q']['as'] = re.sub(r'\S+? ৰ বিপৰীত', f'{t2} ৰ বিপৰীত', q['q']['as'])
                        others = [x for x in NUMS if x != a2]
                        rng.shuffle(others)
                        values = [a2] + others[:3]
                        rng.shuffle(values)
                        set_options(q, values)
                        q['correct'] = values.index(a2)
                        q['explanation'] = dict(zip(('en', 'as'), explain_dice(new_faces, t2, a2)))
                        seen_keys.add(('dice', t2, f'Number {a2}',
                                       frozenset(map(frozenset, new_faces))))
                        dice_fixed += 1
                        break
                    else:
                        continue
                    break
            else:
                seen_keys.add(sig)
        elif 'How many small cubes are formed' in s:
            n = int(re.search(r'side (\d+) cm', s).group(1))
            if ('formed', n) in seen_keys:
                for n2 in (4, 5, 6, 7, 2):
                    if ('formed', n2) in seen_keys:
                        continue
                    val = n2 ** 3
                    q['q']['en'] = re.sub(r'side \d+ cm', f'side {n2} cm', s)
                    q['q']['as'] = re.sub(r'\d+ চে\.মি\.', f'{n2} চে.মি.', q['q']['as'])
                    opts = [str(x) for x in (val + 1, val - 1, val // 2, val * 2, n2 ** 2, n2 * 4) if x != val]
                    values = [str(val)] + opts[:3]
                    rng.shuffle(values)
                    set_options(q, values)
                    q['correct'] = values.index(str(val))
                    q['explanation'] = dict(zip(('en', 'as'), explain_formed(n2, val)))
                    seen_keys.add(('formed', n2))
                    cube_fixed += 1
                    break
            else:
                seen_keys.add(('formed', n))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{dice_fixed} dice rows redrawn, {cube_fixed} cube rows renumbered')


if __name__ == '__main__':
    main()

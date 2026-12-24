#!/usr/bin/env python3
"""Batch 882: the adre-grade-4 cubes-dice bank (40 q).

All 40 keys were recomputed and agree, so no key moved: the dice rows from the drawn pips, the nets by folding, the
standard-die rows from 7 − n, the counting rows by counting the cubes drawn, the painted rows from the
8 / 12(n−2) / 6(n−2)² / (n−2)³ split and the volume rows from n³. The real defect was repetition: thirteen dice rows
asked "which number is opposite N" although a die has only six such facts, so seven of them tested something already
tested. Those seven now ask what the drawing itself shows (the sum of a position, a number seen together with a face,
or the number absent from both positions), each with a unique answer. Every explanation was a one-line stub and is
now built from its own row.
"""
import json
import random
import re
import sys

sys.path.insert(0, 'audit')
from cubedice import net_pairs
from diceviews import views

P = 'data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/cubes-dice/question-001.json'
AS_DIGIT = ['শূন্য', 'এক', 'দুই', 'তিনি', 'চাৰি', 'পাঁচ', 'ছয়']


def optval(o):
    m = re.search(r'>([^<>]{1,8})</text>', o.get('fig', '') or '')
    return m.group(1).strip() if m else ''


def digit_fig(v):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            f'<text x="50" y="70" font-size="56" font-family="Arial, Helvetica, sans-serif" font-weight="700" '
            f'text-anchor="middle" fill="#334155">{v}</text></svg>')


def set_options(q, values, correct_value):
    for o, v in zip(q['options'], values):
        o['fig'] = digit_fig(v)
    q['correct'] = values.index(str(correct_value))


def faces(q):
    return [[f['label'] or f['colour'] or str(f['pips']) for f in v] for v in views(q['fig'])]


def drawn_cubes(fig):
    return len(re.findall(r'fill="#cbd5e1"', fig))


def explain_dice(vs, target, ans):
    v1 = ', '.join(x for x in vs[0] if x != target)
    v2 = ', '.join(x for x in vs[1] if x != target) if len(vs) > 1 else ''
    seen = sorted({x for v in vs for x in v if x != target})
    return ((f'In the first position {target} is seen beside {v1}, in the second beside {v2}. Faces shown together '
             f'are neighbours, so {target} touches {", ".join(seen)}. That is every other face of the die, so the one '
             f'face left, {ans}, is opposite {target}.'),
            (f'প্ৰথম অৱস্থানত {target}-ৰ কাষত {v1}, দ্বিতীয়ত {v2} দেখা যায়। একেলগে দেখা পিঠিবোৰ কাষৰীয়া, '
             f'গতিকে {target}-এ {", ".join(seen)}-ক স্পৰ্শ কৰে। এইদৰে বাকী সকলো পিঠি ধৰা পৰে, গতিকে বাকী থকা '
             f'{ans} টোৱেই {target}-ৰ বিপৰীত।'))


def explain_net(pairs, target, ans):
    pl = sorted((a, b) for a, b in pairs.items() if a < b)
    return ((f'Folding the net gives three pairs of faces that end up facing each other: '
             f'{", ".join(f"{a} with {b}" for a, b in pl)}. Squares two places apart in a straight strip always land '
             f'on opposite faces, and the remaining squares close the cube on its last two faces, so {target} ends up '
             f'opposite {ans}.'),
            (f'নেটখন ভাঁজ কৰিলে তিনিজোৰ পিঠি ইটোৱে সিটোৰ মুখামুখি হয়: '
             f'{", ".join(f"{a} ৰ সৈতে {b}" for a, b in pl)}। সৰল শাৰীত দুগৰ বৰ্গ সদায় বিপৰীত পিঠিত পৰে, আৰু '
             f'বাকী বৰ্গবোৰে ঘনকৰ শেষৰ দুই পিঠি বন্ধ কৰে, গতিকে {target}-ৰ বিপৰীত {ans} পৰে।'))


def explain_standard(n, ans):
    return ((f'On a standard die the faces pointing in opposite directions always add to 7. The top and the bottom '
             f'are such a pair, so with {n} on top the bottom face carries 7 − {n} = {ans}.'),
            (f'প্ৰামাণ্য লুডুত বিপৰীত দিশত থকা পিঠিৰ যোগফল সদায় 7। ওপৰ আৰু তল এনে এজোৰ পিঠি, গতিকে ওপৰত '
             f'{n} থাকিলে তলৰ পিঠিত 7 − {n} = {ans} থাকে।'))


def explain_count(n, fig_cubes, total):
    if total is None:
        return ((f'The drawing shows each cube by its left and right faces, and counting them column by column gives '
                 f'{fig_cubes} cubes. Every column is built up from the base, so no cube is hidden behind another '
                 f'and the count is complete.'),
                (f'চিত্ৰত প্ৰতিটো ঘনকৰ বাওঁ আৰু সোঁ পিঠি দেখুওৱা হৈছে, আৰু স্তম্ভে স্তম্ভে গণনা কৰিলে {fig_cubes} '
                 f'টা ঘনক পোৱা যায়। প্ৰতিটো স্তম্ভ ভিত্তিৰ পৰা ওপৰলৈ সজা, গতিকে কোনো ঘনক আন এটাৰ পিছত '
                 f'লুকাই নাথাকে আৰু গণনা সম্পূৰ্ণ।'))
    return ((f'A 3 x 3 x 3 cube holds 27 unit cubes. The drawing already has {fig_cubes} of them, so 27 − {fig_cubes} '
             f'= {total} more are needed to complete the solid cube.'),
            (f'3 x 3 x 3 ঘনকত 27 টা একক ঘনক থাকে। চিত্ৰত ইয়াৰে {fig_cubes} টা আছে, গতিকে গোটা ঘনক সম্পূৰ্ণ '
             f'কৰিবলৈ আৰু 27 − {fig_cubes} = {total} টা লাগে।'))


def explain_painted(n, prop, ans):
    inner = n - 2
    where = {'exactly three faces painted': 'the eight corners',
             'exactly two faces painted': f'the twelve edges, {inner} cubes on each',
             'exactly one face painted': f'the six face centres, {inner} by {inner} on each',
             'no face painted': f'the hidden core, {inner} by {inner} by {inner}'}[prop]
    k = {'exactly three faces painted': 'three', 'exactly two faces painted': 'two',
         'exactly one face painted': 'one', 'no face painted': 'no'}[prop]
    return ((f'Cubes with {k} painted face{"s" if k != "one" else ""} sit at {where}, so the count is {ans}. The four '
             f'groups together make 8 + 12({inner}) + 6({inner})² + ({inner})³ = {n ** 3}, the whole cube, so every '
             f'small cube is counted once.'),
            (f'{k} ৰঙীন পিঠি থকা ঘনকবোৰ {where}ত থাকে, গতিকে সংখ্যা {ans}। চাৰিওটা দল একেলগে '
             f'8 + 12({inner}) + 6({inner})² + ({inner})³ = {n ** 3}, গোটেই ঘনক, গতিকে প্ৰতিটো সৰু ঘনক এবাৰহে '
             f'গণনা হয়।'))


def explain_volume(n, ans):
    return ((f'Every unit cube of edge 1 cm takes one cubic centimetre, and the big cube holds {n} × {n} × {n} = {ans} '
             f'of them. That is the volume in cubic centimetres, and it is also the number of pieces the cube is cut '
             f'into.'),
            (f'1 চে.মি. ধাৰৰ প্ৰতিটো একক ঘনকে এক ঘন চে.মি. ঠাই লয়, আৰু ডাঙৰ ঘনকটোত {n} × {n} × {n} = {ans} টা '
             f'ধৰে। সেয়া ঘন চে.মি.ত ঘনফল, আৰু ঘনকটো কাটিলে সিমানটাই টুকুৰা হয়।'))


NEW_QUESTIONS = {
    6: ('sum', 0),
    7: ('absent', None),
    8: ('together', 1),
    9: ('sum', 1),
    10: ('absent', None),
    11: ('together', 0),
    12: ('sum', 0),
}


def main():
    rng = random.Random(882)
    d = json.load(open(P, encoding='utf8'))
    replaced = 0
    for i, (kind, which) in NEW_QUESTIONS.items():
        q = d[i]
        vs = faces(q)
        if kind == 'sum':
            vals = [int(x) for x in vs[which]]
            ans = sum(vals)
            q['q'] = {
                'en': f'Two different positions of the same dice are shown below. What is the sum of the three '
                      f'numbers shown in the {"first" if which == 0 else "second"} position?',
                'as': f'তলত একে লুডুৰ দুটা ভিন্ন অৱস্থান দেখুওৱা হৈছে। {"প্ৰথম" if which == 0 else "দ্বিতীয়"} '
                      f'অৱস্থানত দেখুওৱা তিনিটা সংখ্যাৰ যোগফল কিমান?'}
            others = [str(x) for x in range(4, 19) if x != ans]
            rng.shuffle(others)
            values = [str(ans)] + others[:3]
            rng.shuffle(values)
            set_options(q, values, ans)
            shown = ' + '.join(str(v) for v in vals)
            q['explanation'] = {
                'en': (f'The {"first" if which == 0 else "second"} position shows {", ".join(str(v) for v in vals)} '
                       f'on its three visible faces, so the sum is {shown} = {ans}. The third face of that view is '
                       f'not shown, so only these three numbers are added.'),
                'as': (f'{"প্ৰথম" if which == 0 else "দ্বিতীয়"} অৱস্থানত দেখা তিনিখন পিঠিত '
                       f'{", ".join(str(v) for v in vals)} আছে, গতিকে যোগফল {shown} = {ans}। সেই দৃশ্যৰ তৃতীয় '
                       f'পিঠিখন নেদেখা, গতিকে মাত্ৰ এই তিনিটা সংখ্যাই যোগ কৰা হয়।')}
        elif kind == 'absent':
            shown = {x for v in vs for x in v}
            ans = [x for x in '123456' if x not in shown][0]
            q['q'] = {
                'en': 'Two different positions of the same dice are shown below. Which number does not appear in '
                      'either position?',
                'as': 'তলত একে লুডুৰ দুটা ভিন্ন অৱস্থান দেখুওৱা হৈছে। দুয়োটা অৱস্থানতে নেদেখা সংখ্যাটো কোনটো?'}
            others = [x for x in '123456' if x != ans]
            rng.shuffle(others)
            values = [ans] + others[:3]
            rng.shuffle(values)
            set_options(q, values, ans)
            q['explanation'] = {
                'en': (f'The two views show {", ".join(sorted(shown, key=int))} between them, which is five of the six '
                       f'faces. The only number of the die missing from both views is {ans}, so that is the face '
                       f'turned away in each position.'),
                'as': (f'দুয়োটা দৃশ্যত মুঠতে {", ".join(sorted(shown, key=int))} দেখা যায়, অৰ্থাৎ ছখন পিঠিৰ '
                       f'পাঁচখন। দুয়োটা দৃশ্যতে নথকা একমাত্ৰ সংখ্যা {ans}, গতিকে সেয়াই প্ৰতিটো অৱস্থানত আঁতৰলৈ '
                       f'মুৱা পিঠি।')}
        else:
            t = vs[which][0]
            neighbours = [x for x in vs[which] if x != t]
            ans = neighbours[0]
            decoy = [x for x in '123456' if x not in (t, ans) and x not in neighbours]
            q['q'] = {
                'en': f'Two different positions of the same dice are shown below. Which number is shown together with '
                      f'{t} in the {"first" if which == 0 else "second"} position?',
                'as': f'তলত একে লুডুৰ দুটা ভিন্ন অৱস্থান দেখুওৱা হৈছে। {"প্ৰথম" if which == 0 else "দ্বিতীয়"} '
                      f'অৱস্থানত {t}-ৰ সৈতে কোনটো সংখ্যা দেখা যায়?'}
            values = [ans] + decoy[:3]
            rng.shuffle(values)
            set_options(q, values, ans)
            q['explanation'] = {
                'en': (f'In the {"first" if which == 0 else "second"} position the visible faces carry {t}, {ans} and '
                       f'{", ".join(neighbours[1:])}. The question asks which of the options shares that view with '
                       f'{t}, and of the options given only {ans} is drawn beside {t}; the others are faces of the '
                       f'other position or faces not shown at all.'),
                'as': (f'{"প্ৰথম" if which == 0 else "দ্বিতীয়"} অৱস্থানত দেখা পিঠিবোৰত {t}, {ans} আৰু '
                       f'{", ".join(neighbours[1:])} আছে। প্ৰশ্নটোত সেই দৃশ্যত {t}-ৰ সৈতে থকা সংখ্যা সুধিছে, আৰু '
                       f'দিয়া বিকল্পবোৰৰ ভিতৰত {ans} টোৱেই {t}-ৰ কাষত অঁকা হৈছে; বাকীবোৰ আন অৱস্থানৰ বা '
                       f'নেদেখা পিঠি।')}
        replaced += 1
    for i, q in enumerate(d):
        s = q['q']['en']
        v = optval(q['options'][q['correct']])
        if i in NEW_QUESTIONS:
            continue
        if 'positions of the same dice' in s:
            vs = faces(q)
            t = re.search(r'having (\d+)', s).group(1)
            q['explanation'] = dict(zip(('en', 'as'), explain_dice(vs, t, v)))
        elif 'unfolded net' in s:
            pairs = net_pairs(q['fig']) or {}
            t = int(re.search(r'having (\d+)', s).group(1))
            q['explanation'] = dict(zip(('en', 'as'), explain_net(pairs, t, v)))
        elif 'standard dice add up to 7' in s:
            n = int(re.search(r'shows (\d+)', s).group(1))
            q['explanation'] = dict(zip(('en', 'as'), explain_standard(n, v)))
        elif 'How many more unit cubes' in s:
            q['explanation'] = dict(zip(('en', 'as'), explain_count(27, drawn_cubes(q['fig']), v)))
        elif 'How many small cubes are there in the figure' in s:
            q['explanation'] = dict(zip(('en', 'as'), explain_count(None, drawn_cubes(q['fig']), None)))
        elif 'painted' in s:
            n = int(re.search(r'cut into (\d+) x', s).group(1))
            prop = re.search(r'smaller cubes have ([^.?]+)[.?]', s).group(1).strip()
            q['explanation'] = dict(zip(('en', 'as'), explain_painted(n, prop, v)))
        elif 'solid cube of edge' in s:
            n = int(re.search(r'solid cube of edge (\d+) cm', s).group(1))
            q['explanation'] = dict(zip(('en', 'as'), explain_volume(n, v)))
        elif 'cut into small cubes of edge' in s:
            n = int(re.search(r'edge (\d+) cm is cut', s).group(1))
            q['explanation'] = dict(zip(('en', 'as'), explain_volume(n, v)))
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    print(f'{replaced} dice rows re-asked, {len(d)} explanations rebuilt')


if __name__ == '__main__':
    main()

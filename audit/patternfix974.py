#!/usr/bin/env python3
"""Batch 974: rewrites every explanation against the drawing that decides it."""
import json

import pattern974 as p
import render

AS_DIR = {'up': 'ওপৰমুৱা', 'down': 'তলমুৱা', 'left': 'বাওঁমুৱা', 'right': 'সোঁমুৱা'}
AS_SIDE = {'top': 'ওপৰ', 'bottom': 'তল', 'left': 'বাওঁ', 'right': 'সোঁ'}
AS_SIZE = ['সৰু', 'মজলীয়া', 'ডাঙৰ']
AS_SHADE = ['ৰঙহীন', 'ৰঙীন']
EN_SIZE = ['small', 'medium', 'large']


def as_dir(w):
    return AS_DIR.get(w, w)


def build(q, i):
    run = p.run_with_gap(q['fig'])
    OPTS = [[e for e in p.parse(o['fig']) if e['k'] != 'text'] for o in q['options']]
    opt = OPTS[q['correct']]
    label = q['options'][q['correct']].get('option', 'A')
    ans = 'option ' + label
    t = q['explanation']['en'].lower()
    k = run.index(None)
    if 'turns' in t:
        faces = [p.facing(g) for g in run if g]
        faces.append(p.facing(opt))
        en = ('Every arrow turns one quarter clockwise from the card before it, so the run ends on the '
              '%s arrow: %s. Check: %s. No other option keeps that quarter turn.'
              % (p.facing(opt), ans, ' then '.join(faces)))
        asm = ('কাঁড়ডাল প্ৰতিবাৰে 90 ডিগ্ৰী ঘড়ীৰ দিশে ঘুৰে, সেয়ে শৃংখলাটো %s কাঁড়ত ৰয়: %s। পৰীক্ষা: %s। '
               'আন কোনো বিকল্পই এই নিয়ম ৰাখি নাযায়।'
               % (as_dir(p.facing(opt)), ans, ' -> '.join(as_dir(f) for f in faces)))
    elif 'arrow' in t and 'alternate' in t:
        faces = [p.facing(g) for g in run if g] + [p.facing(opt)]
        en = ('The arrows point up and down in turn and never repeat a direction twice, so the gap takes '
              'the %s arrow: %s. Check: %s. No other card continues the alternation.'
              % (p.facing(opt), ans, ' then '.join(faces)))
        asm = ('কাঁড়বোৰ ওপৰ-তল পালমোন কৰি থাকে, সেয়ে ফাঁকটোত %s কাঁড় পৰে: %s। পৰীক্ষা: %s। '
               'আন কোনো কাৰ্ডে এই পালমোন ৰাখি নাযায়।'
               % (as_dir(p.facing(opt)), ans, ' -> '.join(as_dir(f) for f in faces)))
    elif 'sides' in t or 'heptagon' in t:
        sides = [p.counted(g)['corners'] for g in run if g] + [p.counted(opt)['corners']]
        en = ('Each figure carries one more side than the figure before it, so the run climbs to a '
              '%d-sided shape: %s. Check: %s sides. No other option adds exactly one side.'
              % (p.counted(opt)['corners'], ans, ', '.join(map(str, sides))))
        asm = ('প্ৰতিটো চিত্ৰৰ আগৰটোতকৈ এটা বাহু বেছি, সেয়ে শৃংখলাটো %d বাহুৰ চিত্ৰলৈ আগবাঢ়ে: %s। '
               'পৰীক্ষা: %s বাহু। আন কোনো বিকল্পই এটা বাহু যোগ নকৰে।'
               % (p.counted(opt)['corners'], ans, ', '.join(map(str, sides))))
    elif 'size grows' in t:
        stem = sorted({p.radius_of(g) for g in run if g})
        rad = [p.radius_of(g) if g else p.radius_of(opt) for g in run]
        rank = min(2, max(0, round((p.radius_of(opt) - stem[0]) / (stem[-1] - stem[0]) * 2)))
        en = ('The circles grow from small to medium to large and then start again, so the gap takes the '
              '%s circle: %s. Check: radii %s. No other option sits in that place in the cycle.'
              % (EN_SIZE[rank], ans, ', '.join('%.1f' % r for r in rad)))
        asm = ('বৃত্তবোৰ সৰুৰপৰা মজলীয়া আৰু ডাঙৰলৈ বাঢ়ে, তাৰ পিছত পুনৰ আৰম্ভ হয়, সেয়ে ফাঁকটোত %s বৃত্ত '
               'পৰে: %s। পৰীক্ষা: ব্যাসাৰ্ধ %s। আন কোনো বিকল্পই চক্ৰটোৰ এই স্থানত নপৰে।'
               % (AS_SIZE[rank], ans, ', '.join('%.1f' % r for r in rad)))
    elif 'dots increase' in t:
        drawn = [p.counted(g)['circle'] for j, g in enumerate(run) if j != k]
        m = max(drawn)
        need = m * (m + 1) // 2 - sum(drawn)
        en = ('One dot is added from card to card, so the run holds 1 up to %d dots and the gap carries '
              '%d dots: %s. Check: %s dots drawn, %d + %d = %d. No other option fits that count.'
              % (m, need, ans, sorted(drawn), sum(drawn), need, m * (m + 1) // 2))
        asm = ('কাৰ্ডে কাৰ্ডে এটা বিন্দু বাঢ়ে, সেয়ে শৃংখলা 1 ৰপৰা %d বিন্দুলৈ যায় আৰু ফাঁকত %d বিন্দু '
               'পৰে: %s। পৰীক্ষা: %s বিন্দু আঁকা আছে, %d + %d = %d। আন কোনো বিকল্পই এই গণনা মিলােৱা নাই।'
               % (m, need, ans, sorted(drawn), sum(drawn), need, m * (m + 1) // 2))
    elif 'circles alternate' in t:
        shades = [p.counted(g)['dark'] for g in run if g] + [p.counted(opt)['dark']]
        want = p.counted(opt)['dark']
        en = ('The circles are unshaded and shaded in turn, so the gap takes the %s circle: %s. Check: %s. '
              'No other option keeps the alternation.'
              % ('shaded' if want else 'unshaded', ans,
                 ' then '.join('shaded' if s else 'unshaded' for s in shades)))
        asm = ('বৃত্তবোৰ পালমোন কৰি ৰঙহীন আৰু ৰঙীন হয়, সেয়ে ফাঁকটোত %s বৃত্ত পৰে: %s। পৰীক্ষা: %s। '
               'আন কোনো বিকল্পই এই পালমোন ৰাখি নাযায়।'
               % (AS_SHADE[1 if want else 0], ans,
                  ' -> '.join(AS_SHADE[1 if s else 0] for s in shades)))
    elif 'group' in t:
        kinds = [p.item_kind(g) if g else p.item_kind(opt) for g in run]
        name = {'c': 'circle', 'p': 'polygon', 'r': 'square'}.get(p.item_kind(opt), 'shape')
        en = ('The three shapes repeat in the same order, so the gap carries the %s the order puts next: '
              '%s. Check: %s. No other option keeps the order.'
              % (name, ans, ', '.join(kinds)))
        asm = ('তিনিওটা আকৃতি একে ক্ৰমত পুনৰাবৃত্তি হয়, সেয়ে ফাঁকটোত ক্ৰম অনুসৰি অহা আকৃতিটোৱেই থাকে: %s। '
               'পৰীক্ষা: %s। আন কোনো বিকল্পই এই ক্ৰম ৰাখি নাযায়।' % (ans, ', '.join(kinds)))
    else:
        sides = [p.dot_side(g) for g in run if g] + [p.dot_side(opt)]
        sides = [x for x in sides if x] or ['top']
        want = p.dot_side(opt)
        en = ('The dot steps one place clockwise around its square each time, so the gap carries the dot at '
              'the %s: %s. Check: %s. No other option keeps that step.'
              % (want, ans, ' then '.join(sides)))
        asm = ('বিন্দুটো প্ৰতিবাৰে বৰ্গটোৰ চাৰিওপাশে ঘড়ীৰ দিশে এখোজ আগবাঢ়ে, সেয়ে ফাঁকটোত বিন্দুটো %s থাকে: '
               '%s। পৰীক্ষা: %s। আন কোনো বিকল্পই এই খোজ ৰাখি নাযায়।'
               % (AS_SIDE.get(want, want), ans, ' -> '.join(AS_SIDE.get(s, s) for s in sides)))
    asm = asm.replace('option ' + label, 'বিকল্প ' + label)
    return en, asm


def main():
    qs = json.load(open(p.P, encoding='utf8'))
    for i, q in enumerate(qs):
        en, asm = build(q, i)
        q['explanation'] = {'en': en, 'as': asm}
    render.save(p.P, qs)
    print('rewrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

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


def grid_build(q):
    """The six grid rows: the rule is tested over rows and columns with the card put in the gap."""
    grid, centres = p.grid_map([e for e in p.parse(q['fig']) if e['k'] != 'text'])
    if not grid:
        return None
    t = q['explanation']['en'].lower()
    label = q['options'][q['correct']].get('option', 'A')
    cards = [[e for e in p.parse(o['fig']) if e['k'] != 'text'] for o in q['options']]
    opt = cards[q['correct']]
    at = lambda r, c: grid.get((r, c), [])
    if 'dot position' in t or ('dot' in t and 'shifts' in t):
        rows = [' then '.join(str(p.dot_side(at(r, c))) for c in range(3)) for r in range(3)]
        en = ('The dot walks one place clockwise round its square from card to card, so every row and '
              'every column reads a different side in order: top, right, bottom, left. The gap takes the '
              'card with the dot at the %s, option %s. Check: %s. No other card keeps the walk.'
              % (p.dot_side(opt), label, '; '.join(rows)))
        asm = ('বিন্দুটো কাৰ্ডে কাৰ্ডে বৰ্গটোৰ চাৰিওপাশে ঘড়ীৰ দিশে এখোজ আগবাঢ়ে, সেয়ে প্ৰতিটো শাৰী আৰু স্তম্ভই '
               'আলাদা পাশ দিয়ে: ওপৰ, সোঁ, তল, বাওঁ। ফাঁকত বিন্দুটো %s থকা কাৰ্ড পৰে, বিকল্প %s। পৰীক্ষা: %s। '
               'আন কোনো কাৰ্ডে এই খোজ ৰাখি নাযায়।'
               % (p.SIDES and {'top': 'ওপৰ', 'right': 'সোঁ', 'bottom': 'তল', 'left': 'বাওঁ'}.get(p.dot_side(opt)), label, '; '.join(rows)))
        return en, asm
    if 'turns' in t:
        rows = [' then '.join(str(p.facing(at(r, c))) for c in range(3)) for r in range(3)]
        en = ('The arrow turns one quarter clockwise along each row and each column, so every line reads '
              'four different directions in order. The gap takes the %s arrow, option %s. Check: %s. No '
              'other card keeps the turn.' % (p.facing(opt), label, '; '.join(rows)))
        asm = ('কাঁড়ডাল প্ৰতিটো শাৰী আৰু স্তম্ভত 90 ডিগ্ৰী ঘড়ীৰ দিশে ঘুৰে, সেয়ে প্ৰতিটো শাৰীয়ে চাৰি দিশ '
               'ক্ৰমে পঢ়ে। ফাঁকত %s কাঁড় পৰে, বিকল্প %s। পৰীক্ষা: %s। আন কোনো কাৰ্ডে এই ঘূৰ্ণন ৰাখি নাযায়।'
               % (AS_DIR.get(p.facing(opt), ''), label, '; '.join(rows)))
        return en, asm
    if 'exactly two figures are shaded' in t:
        dark = [[int(bool(p.counted(at(r, c))['dark'])) for c in range(3)] for r in range(3)]
        en = ('Every row and every column carries exactly two shaded figures, so the gap must be shaded '
              'as well. The gap takes option %s. Check: the shaded counts are %s. No other card keeps two '
              'shaded figures in its row and its column.' % (label, dark))
        asm = ('প্ৰতিটো শাৰী আৰু প্ৰতিটো স্তম্ভত ঠিক দুটা চিত্ৰ ৰঙীন, সেয়ে ফাঁকটোও ৰঙীন হব লাগে। ফাঁকত বিকল্প %s '
               'পৰে। পৰীক্ষা: ৰঙীনৰ গণনা %s। আন কোনো কাৰ্ডে নিজৰ শাৰী আৰু স্তম্ভত দুটা ৰঙীন ৰাখি নাযায়।'
               % (label, dark))
        return en, asm
    if 'dots' in t:
        counts = [[p.counted(at(r, c))['circle'] for c in range(3)] for r in range(3)]
        en = ('The dots rise by the same step along every row and down every column, so the gap carries '
              'the count that completes both lines. The gap takes option %s. Check: the drawn counts are '
              '%s. No other card keeps one step.' % (label, counts))
        asm = ('প্ৰতিটো শাৰী আৰু স্তম্ভত বিন্দু একে জোখেৰে বাঢ়ে, সেয়ে ফাঁকত দুয়ো দিশ পূৰ কৰা সংখ্যাটো পৰে। '
               'ফাঁকত বিকল্প %s পৰে। পৰীক্ষা: আঁকা সংখ্যা %s। আন কোনো কাৰ্ডে একে জোখ ৰাখি নাযায়।'
               % (label, counts))
        return en, asm
    kinds = [[p.item_kind(at(r, c)) for c in range(3)] for r in range(3)]
    en = ('Each column holds one and the same shape from top to bottom, and the third row is unshaded '
          'like the first, so the gap takes that column\'s shape unshaded. The gap takes option %s. '
          'Check: the shapes by row are %s. No other card keeps a single shape down its column.' % (label, kinds))
    asm = ('প্ৰতিটো স্তম্ভত ওপৰৰপৰা তললৈ একেই আকৃতি থাকে, সেয়ে ফাঁকত সেই স্তম্ভৰ আকৃতিয়েই শাৰীয়ে বিচৰা '
           'ৰঙেৰে পৰে। ফাঁকত বিকল্প %s পৰে। পৰীক্ষা: শাৰী অনুসৰি আকৃতি %s। আন কোনো কাৰ্ডে স্তম্ভত একেই '
           'আকৃতি ৰাখি নাযায়।' % (label, kinds))
    return en, asm


def build(q, i):
    grid = grid_build(q)
    if grid:
        return grid
    run = p.run_with_gap(q['fig'])
    OPTS = [[e for e in p.parse(o['fig']) if e['k'] != 'text'] for o in q['options']]
    opt = OPTS[q['correct']]
    label = q['options'][q['correct']].get('option', 'A')
    ans = 'option ' + label
    t = q['explanation']['en'].lower()
    k = run.index(None) if None in run else 0
    if 'mirror' in t:
        en = ('The right half of the drawing is the mirror image of the left half, so the missing half '
              'has to copy it across the fold line. That is option %s. Check: fold the uncovered half '
              'over the gap and the two halves meet. No other option mirrors the half that is drawn.'
              % ans)
        asm = ('চিত্ৰৰ সোঁ আধা বাওঁ আধাৰ দাপোণ-প্ৰতিবিম্ব, সেয়ে হেৰোৱা আধাই ভাঁজ ৰেখাৰ সিটো পাৰে সেইটো '
               'নকল কৰিব লাগে। সেইটো বিকল্প %s। পৰীক্ষা: আধা ভাঁজ কৰি চালে দুয়ো আধা মিলে। আন কোনো বিকল্পই '
               'আঁকা আধাৰ প্ৰতিবিম্ব নহয়।' % ans)
        asm = asm.replace('option ' + label, 'বিকল্প ' + label)
        return en, asm
    if 'turns' in t:
        faces = [p.facing(g) or 'flat' for g in run if g]
        faces.append(p.facing(opt) or 'flat')
        en = ('Every arrow turns one quarter clockwise from the card before it, so the run ends on the '
              '%s arrow: %s. Check: %s. No other option keeps that quarter turn.'
              % (p.facing(opt) or 'flat', ans, ' then '.join(faces)))
        asm = ('কাঁড়ডাল প্ৰতিবাৰে 90 ডিগ্ৰী ঘড়ীৰ দিশে ঘুৰে, সেয়ে শৃংখলাটো %s কাঁড়ত ৰয়: %s। পৰীক্ষা: %s। '
               'আন কোনো বিকল্পই এই নিয়ম ৰাখি নাযায়।'
               % (as_dir(p.facing(opt) or 'flat'), ans, ' -> '.join(as_dir(f) for f in faces)))
    elif 'arrow' in t and 'alternate' in t:
        faces = [p.facing(g) or 'flat' for g in run if g] + [p.facing(opt) or 'flat']
        en = ('The arrows point up and down in turn and never repeat a direction twice, so the gap takes '
              'the %s arrow: %s. Check: %s. No other card continues the alternation.'
              % (p.facing(opt) or 'flat', ans, ' then '.join(faces)))
        asm = ('কাঁড়বোৰ ওপৰ-তল পালমোন কৰি থাকে, সেয়ে ফাঁকটোত %s কাঁড় পৰে: %s। পৰীক্ষা: %s। '
               'আন কোনো কাৰ্ডে এই পালমোন ৰাখি নাযায়।'
               % (as_dir(p.facing(opt) or 'flat'), ans, ' -> '.join(as_dir(f) for f in faces)))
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
    elif 'square' in t and ('alternate' in t or 'in turn' in t):
        kinds = [p.item_kind(g) for g in run if g]
        want = p.item_kind(opt)
        en = ('The unshaded circle and the shaded square take turns, so the gap carries the %s again: %s. '
              'Check: %s. No other option keeps the pair alternating.'
              % ('circle' if want == 'c' else 'square', ans, ', '.join(kinds)))
        asm = ('ৰঙহীন বৃত্ত আৰু ৰঙীন বৰ্গই পালমোন কৰি আহে, সেয়ে ফাঁকত পুনৰ %s পৰে: %s। পৰীক্ষা: %s। '
               'আন কোনো বিকল্পই এই যোৰৰ পালমোন ৰাখি নাযায়।'
               % ('বৃত্ত' if want == 'c' else 'বৰ্গ', ans, ', '.join(kinds)))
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

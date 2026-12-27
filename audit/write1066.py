"""Batch 1066: rebuild the figure-analogy drawings, options and explanations from one stated rotation."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1066')
import fig
import render

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-analogy/'
     'question-001.json')
DIR_EN = {0: 'up', 90: 'right', 180: 'down', 270: 'left'}
POS_EN = {0: 'top', 90: 'right', 180: 'bottom', 270: 'left'}
DIR_AS = {0: 'ওপৰমুৱা', 90: 'সোঁমুৱা', 180: 'তলমুৱা', 270: 'বাওঁমুৱা'}
SHAPE_EN = {'arrow': 'Arrow pointing %s', 'triangle': 'Triangle pointing %s'}
SHAPE_AS = {'arrow': '%s কাঁড়', 'triangle': '%s ত্ৰিভুজ'}


def rot(p, r):
    x, y = p[0] - 50, p[1] - 50
    for _ in range((r // 90) % 4):
        x, y = y, -x
    return (50 + x, 50 + y)


def shape(which, r, dx=0.0, dy=0.0):
    """Segments of one figure, drawn in a panel at (dx, dy)."""
    if which == 'arrow':
        segs = [((50, 80), (50, 42))] + [((50, 18), (66, 40)), ((66, 40), (34, 40)), ((34, 40), (50, 18))]
    else:
        segs = [((50, 14), (82, 82)), ((82, 82), (18, 82)), ((18, 82), (50, 14))]
    return [((rot(a, r)[0] + dx, rot(a, r)[1] + dy), (rot(b, r)[0] + dx, rot(b, r)[1] + dy)) for a, b in segs]


def svg_of(segs, frame=False):
    body = ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#334155" stroke-width="5" '
                   'stroke-linecap="round"/>' % (a[0], a[1], b[0], b[1]) for a, b in segs)
    fr = ('<rect x="1" y="1" width="98" height="98" rx="8" fill="#ffffff" stroke="#e2e8f0" '
          'stroke-width="1.4"/>') if frame else ''
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            + fr + body + '</svg>')


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        which = 'arrow' if i % 2 == 0 else 'triangle'
        rel = [90, 180, 270][i % 3]
        rA = (i * 7) % 4 * 90
        rC = (i * 5 + 90) % 4 * 90
        rB, rD = (rA + rel) % 360, (rC + rel) % 360
        xs = [15, 135, 275, 395]
        panels = ''.join(
            '<rect x="%d" y="10" width="100" height="100" rx="8" fill="none" stroke="#e2e8f0"/>' % x for x in xs)
        marks = ('<text x="125" y="70" font-size="30" font-family="Arial" text-anchor="middle" fill="#94a3b8">:</text>'
                 '<text x="255" y="70" font-size="30" font-family="Arial" text-anchor="middle" fill="#94a3b8">::</text>'
                 '<text x="385" y="70" font-size="30" font-family="Arial" text-anchor="middle" fill="#94a3b8">:</text>'
                 '<text x="445" y="76" font-size="46" font-family="Arial" text-anchor="middle" fill="#cbd5e1">?</text>')
        drawn = ''
        for r, x in ((rA, xs[0]), (rB, xs[1]), (rC, xs[2])):
            drawn += ''.join('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="#334155" stroke-width="5" '
                             'stroke-linecap="round"/>' % (a[0] + x, a[1] + 10, b[0] + x, b[1] + 10)
                             for a, b in shape(which, r))
        q['fig'] = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 510 120" width="510" height="120">'
                    + panels + marks + drawn + '</svg>')
        poses = [rD] + [(rD + 90 * n) % 360 for n in (1, 2, 3)]
        order = [(i + n) % 4 for n in range(4)]
        opts = []
        for n in order:
            p = poses[n]
            opts.append({'option': 'ABCD'[len(opts)], 'fig': svg_of(shape(which, p), frame=True),
                         'en': SHAPE_EN[which] % DIR_EN[p], 'as': SHAPE_AS[which] % DIR_AS[p]})
        q['options'] = opts
        q['correct'] = [n for n, o in enumerate(opts) if o['fig'] == svg_of(shape(which, rD), frame=True)][0]
        turn = {90: '90 degrees clockwise', 180: '180 degrees', 270: '90 degrees anticlockwise'}[rel]
        turn_as = {90: '90 ডিগ্ৰী ঘড়ীৰ দিশত', 180: '180 ডিগ্ৰী', 270: '90 ডিগ্ৰী ঘড়ীৰ বিপৰীতে'}[rel]
        en = ('Figure A points %s and figure B points %s, so B is A turned %s. Figure C points %s, and turning it '
              'the same way makes it point %s, which is the figure in option %s. '
              'Check: "%s".' % (DIR_EN[rA], DIR_EN[rB], turn, DIR_EN[rC], DIR_EN[rD],
                                opts[q['correct']]['option'], opts[q['correct']]['en']))
        as_ = ('A ৰ মূৰ %s আৰু B ৰ মূৰ %s, সেয়ে B হৈছে A ক %s ঘূৰাই পোৱা চিত্ৰ। C ৰ মূৰ %s, ইয়াক একেদৰে ঘূৰালে '
               'মূৰটো %s হয়, যিটো %s নম্বৰ বিকল্পৰ চিত্ৰ। পৰীক্ষা: "%s"।'
               % (DIR_AS[rA], DIR_AS[rB], turn_as, DIR_AS[rC], DIR_AS[rD],
                  opts[q['correct']]['option'], opts[q['correct']]['as']))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if fig.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'rows the checker cannot confirm:', bad)


if __name__ == '__main__':
    main()

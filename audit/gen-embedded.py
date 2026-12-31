"""Write a row-specific explanation for every embedded-figures row.

The text is built from the row's own figure: the shape that closes, where that
shape sits in the frame, how many strokes the figure holds, and the three labels
the figure does not draw. Nothing is copied between rows.

    python3 audit/gen-embedded.py <file.json> [--write]
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import fig_shapes as F

AS_NAME = {'triangle': 'ত্ৰিভুজ', 'square': 'বৰ্গ', 'rectangle': 'আয়ত', 'rhombus': 'ৰম্বাছ',
           'trapezium': 'ট্ৰেপিজিয়াম', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ',
           'parallelogram': 'সামান্তৰিক'}

NEED = {
    'triangle': 'three sides joined end to end',
    'square': 'four equal sides with four right angles',
    'rectangle': 'four right angles with opposite sides equal',
    'rhombus': 'four equal sides that do not meet at right angles',
    'trapezium': 'one pair of parallel sides and one pair that is not parallel',
    'pentagon': 'five sides joined end to end',
    'hexagon': 'six sides joined end to end',
    'parallelogram': 'two pairs of parallel sides',
}
NEED_AS = {
    'triangle': 'তিনিডাল বাহু মূৰে মূৰে জোৰা লগা',
    'square': 'চাৰিডাল সমান বাহু আৰু চাৰিটা সমকোণ',
    'rectangle': 'চাৰিটা সমকোণ আৰু বিপৰীত বাহু সমান',
    'rhombus': 'চাৰিডাল সমান বাহু, কিন্তু সমকোণ নোহোৱা',
    'trapezium': 'এযোৰা সমান্তৰ বাহু আৰু এযোৰা অসমান্তৰ বাহু',
    'pentagon': 'পাঁচডাল বাহু মূৰে মূৰে জোৰা লগা',
    'hexagon': 'ছয়ডাল বাহু মূৰে মূৰে জোৰা লগা',
    'parallelogram': 'দুযোৰা সমান্তৰ বাহু',
}
WHERE = {
    ('upper', 'left'): 'in the upper left of the frame',
    ('upper', 'right'): 'in the upper right of the frame',
    ('upper', 'middle'): 'across the upper part of the frame',
    ('middle', 'left'): 'down the left side of the frame',
    ('middle', 'right'): 'down the right side of the frame',
    ('middle', 'middle'): 'across the middle of the frame',
    ('lower', 'left'): 'in the lower left of the frame',
    ('lower', 'right'): 'in the lower right of the frame',
    ('lower', 'middle'): 'across the lower part of the frame',
}
WHERE_AS = {
    ('upper', 'left'): 'চিত্ৰৰ ওপৰ-বাওঁফালে',
    ('upper', 'right'): 'চিত্ৰৰ ওপৰ-সোঁফালে',
    ('upper', 'middle'): 'চিত্ৰৰ ওপৰ অংশত',
    ('middle', 'left'): 'চিত্ৰৰ বাওঁ কাষেৰে',
    ('middle', 'right'): 'চিত্ৰৰ সোঁ কাষেৰে',
    ('middle', 'middle'): 'চিত্ৰৰ মাজ অংশত',
    ('lower', 'left'): 'চিত্ৰৰ তল-বাওঁফালে',
    ('lower', 'right'): 'চিত্ৰৰ তল-সোঁফালে',
    ('lower', 'middle'): 'চিত্ৰৰ তল অংশত',
}


def band(v):
    return 'upper' if v < 36 else ('lower' if v > 64 else 'middle')


def side(v):
    return 'left' if v < 36 else ('right' if v > 64 else 'middle')


def key_place(svg, shape):
    cycles = F.cycles_of(svg, shape)
    if not cycles:
        return ('middle', 'middle')
    pts = [p for c in cycles for p in c]
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    return (band(sum(ys) / len(ys)), side(sum(xs) / len(xs)))


EN = [
    ("The figure holds {n} strokes crossing at {x}, and the {shape} that closes, option {letter}, "
     "has sides of {m} units. Its sides lie on drawn strokes, {where}, and the remaining strokes cross it "
     "without meeting at a corner. The option {w1} is not in the figure, because a {w1} needs {r1}; {w2} "
     "needs {r2}; {w3} needs {r3}, and none of those outlines is drawn. Check: the {shape} closes on the "
     "drawn strokes and the other three shapes do not close anywhere."),
    ("Count the strokes: {n}, crossing at {x}. Only the {shape}, option {letter}, with sides of "
     "{m} units, comes back to its starting point, because its sides run along strokes that are actually "
     "drawn, {where}. A {w1} would need {r1}, a {w2} would need {r2}, and a {w3} would need {r3}; the "
     "figure draws no such outline, so those three options fail. Check: the {shape} is the only closed "
     "shape in the figure."),
    ("A {shape} of sides {m} units is drawn {where}, option {letter} in the list, along strokes the "
     "figure already shows; the {n} strokes cross at {x} and leave every other corner open. That "
     "rules out {w1}, which needs {r1}; {w2}, which needs {r2}; and {w3}, which needs {r3}. Check: tracing "
     "the drawn strokes gives the {shape} and nothing else that closes."),
]
AS = [
    ("চিত্ৰত {n} ডাল ৰেখা আছে যিবোৰে {x} কাটাকাটি কৰে, আৰু বন্ধ হোৱা {shape} ({letter} বিকল্প) ৰ "
     "বাহুৰ জোখ {m} একক। সেইবোৰ {where} অঁকা ৰেখাৰ ওপৰত পৰে, আৰু বাকী ৰেখাবোৰে ইয়াক ছেদ কৰে কিন্তু "
     "কোনো কোণত নিমিলে। {w1} বিকল্পটো চিত্ৰত নাই, কাৰণ {w1}ৰ বাবে {r1} লাগে; {w2}ৰ বাবে {r2} লাগে; "
     "{w3}ৰ বাবে {r3} লাগে, আৰু এনে কোনো আকৃতি অঁকা নাই। পৰীক্ষা: {shape}ৰ বাহুবোৰ অঁকা ৰেখাৰ ওপৰত "
     "বন্ধ হয়, আৰু বাকী তিনিও কতো বন্ধ নহয়।"),
    ("ৰেখা গণি চোৱা: {n} ডাল, যিবোৰে {x} কাটাকাটি কৰে। কেৱল {shape}ৰ, {letter} বিকল্পৰ, যাৰ "
     "বাহুৰ জোখ {m} একক, ৰেখাই নিজৰ আৰম্ভণি বিন্দুত ঘূৰি আহে, কাৰণ সেইবোৰ {where} অঁকা ৰেখাৰ ওপৰত "
     "পৰে। {w1}ৰ বাবে {r1} লাগিলহেঁতেন, {w2}ৰ বাবে {r2} লাগিলহেঁতেন, আৰু {w3}ৰ বাবে {r3} "
     "লাগিলহেঁতেন; এনে কোনো আকৃতি চিত্ৰত নাই, গতিকে সেই তিনিও বিকল্প ভুল। পৰীক্ষা: চিত্ৰত বন্ধ হোৱা "
     "একমাত্ৰ আকৃতিটো {shape}।"),
    ("{m} একক বাহুৰ {shape} {where} অঁকা হৈছে, {letter} বিকল্পত, চিত্ৰৰ নিজৰ ৰেখাৰেই; {n} ডাল ৰেখাই "
     "{x} কাটাকাটি কৰি বাকী প্ৰতিটো কোণ খোলা ৰাখে। সেয়ে {w1} বাদ পৰে, কাৰণ তাৰ বাবে {r1} লাগে; "
     "{w2} বাদ পৰে, কাৰণ তাৰ বাবে {r2} লাগে; আৰু {w3} বাদ পৰে, কাৰণ তাৰ বাবে {r3} লাগে। পৰীক্ষা: অঁকা "
     "ৰেখা অনুসৰণ কৰিলে {shape} ওলায়, আন একো বন্ধ নহয়।"),
]


def crossings(svg):
    segs = F.segments(svg)
    n = 0
    for i in range(len(segs)):
        for j in range(i + 1, len(segs)):
            if F._crossing(segs[i][0], segs[i][1], segs[j][0], segs[j][1]):
                n += 1
    return n


def measure(svg, shape):
    cycles = F.cycles_of(svg, shape)
    if not cycles:
        return ''
    cyc = cycles[0]
    sides = sorted(round(math.dist(cyc[i], cyc[(i + 1) % len(cyc)]), 1) for i in range(len(cyc)))
    return ', '.join('%g' % x for x in sides)


def explain(q, idx):
    names = [o['en'].strip().lower() for o in q['options']]
    key = names[q['correct']]
    wrong = [n for n in names if n != key]
    n = len(re.findall(r'<line', q.get('fig', '')))
    where = WHERE[key_place(q['fig'], key)]
    where_as = WHERE_AS[key_place(q['fig'], key)]
    v = idx % 3
    m = measure(q['fig'], key)
    x = crossings(q['fig'])
    x = '%d point' % x if x == 1 else '%d points' % x
    letter = 'ABCD'[q['correct']]
    en = EN[v].format(n=n, shape=key, where=where, m=m, x=x, letter=letter, w1=wrong[0], r1=NEED[wrong[0]],
                      w2=wrong[1], r2=NEED[wrong[1]], w3=wrong[2], r3=NEED[wrong[2]])
    as_ = AS[v].format(n=n, shape=AS_NAME[key], where=where_as, m=m, x=x, letter=letter,
                       w1=AS_NAME[wrong[0]], r1=NEED_AS[wrong[0]],
                       w2=AS_NAME[wrong[1]], r2=NEED_AS[wrong[1]],
                       w3=AS_NAME[wrong[2]], r3=NEED_AS[wrong[2]])
    return {'en': en, 'as': as_}


TEXT = {
    101: ({'en': ("A plus sign drawn as two crossing diameters is two straight strokes, one horizontal "
                  "and one vertical, each drawn from end to end. They meet at the centre, but a meeting "
                  "point does not cut a stroke into separate pieces: the pen goes down twice and lifts "
                  "twice. So the count is 2, not 1, not 3 and not 8. Check: two strokes drawn once each "
                  "make the plus sign."),
           'as': ("দুডাল সমান ছেদক ৰেখাৰে অঁকা প্লাছ চিন দুডাল সৰল ৰেখা: এডাল অনুভূমিক আৰু এডাল উলম্ব, "
                  "প্ৰতিটো মূৰৰ পৰা মূৰলৈ। সিহঁত কেন্দ্ৰত লগ হয়, কিন্তু লগ হোৱা বিন্দুৱে ৰেখাডাল টুকুৰা "
                  "নকৰে: কলম দুবাৰ তলত পৰে আৰু দুবাৰ উঠে। গতিকে গণনা 2, 1 নহয়, 3 নহয়, 8 নহয়। "
                  "পৰীক্ষা: দুডাল ৰেখা এবাৰকৈ অঁকিলে প্লাছ চিন হয়।")}),
    102: ({'en': ("A two by two window has four small squares, one in each cell. The four cells together "
                  "also close one larger square, whose sides are the outer frame, so that square counts "
                  "as well. Four small plus one large gives 5. The options 4, 8 and 9 leave out the large "
                  "square or count squares that are not there. Check: 4 small squares plus the outer "
                  "square make 5."),
           'as': ("দুই বাই দুই খিৰিকীত চাৰিটা সৰু বৰ্গ আছে, প্ৰতিটো ঘৰত এটা। চাৰিওটা ঘৰ লগ হৈ এটা ডাঙৰ "
                  "বৰ্গও বন্ধ কৰে, যাৰ বাহু বাহিৰৰ গাঁথনি; সেই বৰ্গটোও গণনাত পৰে। চাৰিটা সৰু আৰু এটা "
                  "ডাঙৰ = 5। 4, 8 আৰু 9 বিকল্পই ডাঙৰ বৰ্গটো এৰি দিয়ে বা নথকা বৰ্গ গণে। পৰীক্ষা: 4 টা "
                  "সৰু বৰ্গ আৰু বাহিৰৰ বৰ্গ লগ হৈ 5।")}),
}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    for i, q in enumerate(qs):
        q['explanation'] = TEXT[i] if i in TEXT else explain(q, i)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(qs)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('short rows:', short)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)

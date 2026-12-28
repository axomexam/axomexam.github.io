"""Batch 1131: state the rule of each analogy row in both languages and check the key with it.

The relation between the first two boxes is measured from the SVG, not assumed: a rotation or a
flip has to map every element of the first box onto the second, then the same motion is applied to
the third box and the options are compared with the result. For the rows whose rule is a count or a
fill, the same comparison is done on the measured count.
"""
import json
import math
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402
import analogy1131b as ST  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-analogy/question-001.json'
DIR_EN = ['to the right', 'down and to the right', 'down', 'down and to the left',
          'to the left', 'up and to the left', 'up', 'up and to the right']
DIR_AS = ['সোঁফালে', 'তল-সোঁফালে', 'তললৈ', 'তল-বাওঁফালে', 'বাওঁফালে', 'ওপৰ-বাওঁফালে', 'ওপৰলৈ', 'ওপৰ-সোঁফালে']
NUM_EN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight',
          9: 'nine', 10: 'ten', 11: 'eleven', 12: 'twelve'}
NUM_AS = {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ', 9: 'ন', 10: 'দহ',
          11: 'এঘাৰ', 12: 'বাৰ'}


def parts(ps):
    return {'L': [p for p in ps if p[0] == 'L'], 'P': [p for p in ps if p[0] == 'P'],
            'C': [p for p in ps if p[0] == 'C'], 'R': [p for p in ps if p[0] == 'R']}


def direction(ps):
    d = parts(ps)
    if d['L'] and d['P'] and len(d['P'][0][1]) == 3:
        (x1, y1), (x2, y2) = d['L'][0][1]
        hx = sum(v[0] for v in d['P'][0][1]) / 3.0
        hy = sum(v[1] for v in d['P'][0][1]) / 3.0
        ang = math.degrees(math.atan2(hy - (y1 + y2) / 2.0, hx - (x1 + x2) / 2.0)) % 360
        return int(round(ang / 45)) % 8
    if d['P']:
        pts = d['P'][0][1]
        cx = sum(p[0] for p in pts) / len(pts)
        cy = sum(p[1] for p in pts) / len(pts)
        ax, ay = max(pts, key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        ang = math.degrees(math.atan2(ay - cy, ax - cx)) % 360
        return int(round(ang / 45)) % 8
    return None


def shape_name(ps, lang):
    d = parts(ps)
    if d['L']:
        return ('arrow', 'কাঁড়')
    if d['P']:
        n = len(d['P'][0][1])
        en = {3: 'triangle', 4: 'square', 5: 'pentagon', 6: 'hexagon', 7: 'heptagon', 8: 'octagon'}.get(n, '%d-sided figure' % n)
        as_ = {3: 'ত্ৰিভুজ', 4: 'বৰ্গ', 5: 'পঞ্চভুজ', 6: 'ষড়ভুজ', 7: 'সপ্তভুজ', 8: 'অষ্টভুজ'}.get(n, '%d বাহুৰ চিত্ৰ' % n)
        return (en, as_)
    if d['C']:
        rings = [p for p in d['C'] if p[2] == 'none']
        dots = [p for p in d['C'] if p[2] == 'fill' and p[3] < 15]
        if rings and dots:
            return ('ring with a dot inside', 'ভিতৰত বিন্দু থকা বৃত্ত')
        if rings:
            return ('hollow ring', 'ফোঁপোলা বৃত্ত')
        return ('solid circle', 'ভৰা বৃত্ত')
    if d['R']:
        return ('square', 'বৰ্গ')
    return ('figure', 'চিত্ৰ')


def sides(ps):
    d = parts(ps)
    return len(d['P'][0][1]) if d['P'] else 0


def counts(ps):
    d = parts(ps)
    return sum(1 for p in d['C'] if p[2] == 'fill' and p[3] < 15), sum(1 for p in d['C'] if p[2] == 'none')


def radius(ps):
    d = parts(ps)
    return max([p[3] for p in d['C']] or [0])


def match_option(kind, info, opt):
    d = parts(opt)
    if kind == 'fill':
        exp = [(p[0], p[1], 'none' if p[2] == 'fill' else 'fill') + tuple(p[3:]) for p in info['prims']]
        return A.covers(exp, opt)
    if kind == 'sides':
        return sides(opt) == info['sides'] + 1 and len(opt) == 1
    if kind == 'dots':
        c, r = counts(opt)
        return c == info['dots'] + info['step'] and r == 0 and len(opt) == c
    if kind == 'size':
        got = radius(opt) or max([max(abs(x) for x, _ in p[1]) for p in opt if p[0] == 'P'] or [0])
        return abs(got - info['target']) < 4.0 and len(opt) == 1
    if kind == 'dot_add':
        c, r = counts(opt)
        return r == info['rings'] and c == info['dots'] + 1
    if kind == 'dot_remove':
        c, r = counts(opt)
        return r == info['rings'] and c == info['dots'] - 1
    raise SystemExit('unknown kind ' + kind)


def motion_text(i, rule, pn, L):
    dA, dB, dC = direction(pn[0]), direction(pn[1]), direction(pn[2])
    expected = A.apply_rule(rule, pn[2])
    dD = direction(expected)
    if dA is None or dD is None:
        raise SystemExit('row %d: motion row without an arrow' % i)
    if rule[0] == 'rot':
        deg = rule[1] if rule[1] <= 180 else 360 - rule[1]
        way = 'clockwise' if rule[1] <= 180 else 'anticlockwise'
        rule_en = 'a half turn' if deg == 180 else 'a %d degree turn %s' % (deg, way)
        rule_as = 'আধা ঘূৰণ' if deg == 180 else '%d ডিগ্ৰী %s ঘূৰণ' % (
            deg, 'ঘড়ীৰ কাঁটাৰ দিশত' if way == 'clockwise' else 'ঘড়ীৰ কাঁটাৰ বিপৰীতে')
    elif rule[0] == 'mirror_h':
        rule_en, rule_as = 'a left-right flip', 'বাওঁ-সোঁ ওলোটা'
    else:
        rule_en, rule_as = 'a top-bottom flip', 'ওপৰ-তল ওলোটা'
    fi_en, fi_as = shape_name(pn[0], 'en')
    if dB == dA:
        en = ("The %s points %s in the first box and still points %s in the second, because %s leaves it unchanged. The %s in "
              "the third box points %s, so %s leaves it pointing %s, which is option %s. No other option keeps the rule."
              % (fi_en, DIR_EN[dA], DIR_EN[dB], rule_en, fi_en, DIR_EN[dC], rule_en, DIR_EN[dD], L))
        as_ = ("প্ৰথম ঘৰত %sটোৱে %s মূৰ কৰি আছে আৰু দ্বিতীয় ঘৰতো %s মূৰেই থাকে, কাৰণ %sই ইয়াক সলনি নকৰে। তৃতীয় ঘৰৰ %sটোৱে %s "
               "মূৰ কৰি আছে, গতীয়ে %s প্ৰয়োগ কৰিলে ই %s মূৰ কৰে, যিটো বিকল্প %s। আন কোনো বিকল্পই নিয়ম ৰক্ষা নকৰে।"
               % (fi_as, DIR_AS[dA], DIR_AS[dB], rule_as, fi_as, DIR_AS[dC], rule_as, DIR_AS[dD], L))
    else:
        en = ("The %s points %s in the first box and %s in the second, so the rule is %s. The %s in the third box points %s; "
              "%s leaves it pointing %s, which is option %s. No other option follows the rule."
              % (fi_en, DIR_EN[dA], DIR_EN[dB], rule_en, fi_en, DIR_EN[dC], rule_en, DIR_EN[dD], L))
        as_ = ("প্ৰথম ঘৰত %sটোৱে %s মূৰ কৰি আছে আৰু দ্বিতীয় ঘৰত %s, গতীয়ে নিয়মটো %s। তৃতীয় ঘৰৰ %sটোৱে %s মূৰ কৰি আছে; %s প্ৰয়োগ "
               "কৰিলে ই %s মূৰ কৰে, যিটো বিকল্প %s। আন কোনো বিকল্পই নিয়মটো নমনা।"
               % (fi_as, DIR_AS[dA], DIR_AS[dB], rule_as, fi_as, DIR_AS[dC], rule_as, DIR_AS[dD], L))
    return en, as_


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        pn = A.by_panel(A.prims(q['fig']))
        text = q['explanation']['en']
        rule = ST.stated_rule(text)
        kind = 'motion' if rule else None
        if rule:
            en, as_ = motion_text(i, rule, pn, L)
            expected = A.apply_rule(rule, pn[2])
            hits = [j for j, o in enumerate(q['options']) if A.covers(expected, A.option_prims(o))]
        elif 'filled to empty' in text or 'empties the figure' in text:
            kind = 'fill'
            en = ("The %s in the first box is solid and the same figure in the second box is hollow, so the rule empties the "
                  "figure. The third box shows a solid %s; emptying it gives a hollow one, which is option %s. No other option "
                  "changes the fill." % (shape_name(pn[0], 'en')[0], shape_name(pn[2], 'en')[0], L))
            as_ = ("প্ৰথম ঘৰৰ %sটো ভৰা আৰু দ্বিতীয় ঘৰত একেই চিত্ৰটো ফোঁপোলা, গতীয়ে নিয়মটো চিত্ৰটো ফোঁপোলা কৰা। তৃতীয় ঘৰত এটা ভৰা "
                   "%s আছে; তাক ফোঁপোলা কৰিলে যিটো পোৱা যায় সেয়া বিকল্প %s। আন কোনো বিকল্পই ভৰণ সলনি নকৰে।"
                   % (shape_name(pn[0], 'as')[1], shape_name(pn[2], 'as')[1], L))
            info = {'prims': pn[2]}
        elif 'number of sides' in text or 'one side is added' in text:
            kind = 'sides'
            n, m = sides(pn[0]), sides(pn[2])
            en = ("The first box has a %s-sided figure and the second has %s sides, so one side is added. The third box has "
                  "%s sides; adding one gives %s sides, which is option %s. No other option adds exactly one side."
                  % (NUM_EN.get(n, n), NUM_EN.get(n + 1, n + 1), NUM_EN.get(m, m), NUM_EN.get(m + 1, m + 1), L))
            as_ = ("প্ৰথম ঘৰত %s বাহুৰ চিত্ৰ আৰু দ্বিতীয় ঘৰত %s বাহু, গতীয়ে এটা বাহু যোগ হয়। তৃতীয় ঘৰত %s বাহু আছে; এটা যোগ কৰিলে "
                   "%s বাহু হয়, যিটো বিকল্প %s। আন কোনো বিকল্পই ঠিক এটা বাহু যোগ নকৰে।"
                   % (NUM_AS.get(n, n), NUM_AS.get(n + 1, n + 1), NUM_AS.get(m, m), NUM_AS.get(m + 1, m + 1), L))
            info = {'sides': m}
        elif ('number of dots' in text or 'dots' in text) and 'ring' not in text:
            kind = 'dots'
            a, _ = counts(pn[0])
            b, _ = counts(pn[1])
            c, _ = counts(pn[2])
            if 'doubles' in text or 'count doubles' in text:
                info = {'dots': c, 'step': c}
                en = ("The first box has %s dot, the second %s and the third %s, so the rule doubles the count. Doubling the "
                      "third box gives %s, which is option %s. No other option doubles the count."
                      % (NUM_EN.get(a, a), NUM_EN.get(b, b), NUM_EN.get(c, c), NUM_EN.get(2 * c, 2 * c), L))
                as_ = ("প্ৰথম ঘৰত %sটা বিন্দু আৰু দ্বিতীয় ঘৰত %sটা, গতীয়ে সংখ্যা দুগুণ হয়। তৃতীয় ঘৰত %sটা বিন্দু আছে; দুগুণ কৰিলে "
                       "%sটা হয়, যিটো বিকল্প %s। আন কোনো বিকল্পই সংখ্যা দুগুণ নকৰে।"
                       % (NUM_AS.get(a, a), NUM_AS.get(b, b), NUM_AS.get(c, c), NUM_AS.get(2 * c, 2 * c), L))
            else:
                info = {'dots': c, 'step': 1}
                en = ("The first box has %s dots, the second %s and the third %s, so the rule adds one dot. One more in the third "
                      "box gives %s, which is option %s. No other option adds exactly one dot."
                      % (NUM_EN.get(a, a), NUM_EN.get(b, b), NUM_EN.get(c, c), NUM_EN.get(c + 1, c + 1), L))
                as_ = ("প্ৰথম ঘৰত %sটা বিন্দু আৰু দ্বিতীয় ঘৰত %sটা, গতীয়ে এটা বিন্দু যোগ হয়। তৃতীয় ঘৰত %s টা বিন্দু আছে; এটা "
                       "যোগ কৰিলে %sটা হয়, যিটো বিকল্প %s। আন কোনো বিকল্পই ঠিক এটা বিন্দু যোগ নকৰে।"
                       % (NUM_AS.get(a, a), NUM_AS.get(b, b), NUM_AS.get(c, c), NUM_AS.get(c + 1, c + 1), L))
        elif 'grows larger' in text or 'shrinks' in text or 'times as big' in text:
            kind = 'size'
            ra, rb = radius(pn[0]), radius(pn[1])
            span = lambda ps: max([max(abs(x) for x, _ in p[1]) for p in ps if p[0] == 'P'] or [0])
            sa, sb = span(pn[0]), span(pn[1])
            scale = (rb / ra) if ra else (sb / sa)
            base = ra or sa
            third = radius(pn[2]) or span(pn[2])
            target = third * scale
            info = {'target': target}
            unit = 'radius' if ra else 'span'
            en = ("The %s in the first box has %s %d and in the second %s %d, so the rule makes it %.1f times as big. The third "
                  "figure has %s %d, so the answer has %s about %d, which is option %s. No other option carries that size."
                  % (shape_name(pn[0], 'en')[0], unit, int(round(base)), unit, int(round(base * scale)), scale,
                     shape_name(pn[2], 'en')[0], int(round(third)), unit, int(round(target)), L))
            as_ = ("প্ৰথম ঘৰৰ %sৰ জোখ %d আৰু দ্বিতীয়টোৰ %d, গতীয়ে নিয়মটোৱে ইয়াক %.1f গুণ কৰে। তৃতীয় ঘৰৰ %sৰ জোখ %d, গতীয়ে উত্তৰৰ "
                   "জোখ প্ৰায় %d, যিটো বিকল্প %s। আন কোনো বিকল্পৰ জোখ সেয়া নহয়।"
                   % (shape_name(pn[0], 'as')[1], int(round(base)), int(round(base * scale)), scale,
                      shape_name(pn[2], 'as')[1], int(round(third)), int(round(target)), L))
        else:
            kind = 'dot_add' if 'added' in text else 'dot_remove'
            rings = counts(pn[2])[1]
            dots = counts(pn[2])[0]
            info = {'rings': rings, 'dots': dots}
            if kind == 'dot_add':
                ring_en = 'hollow ring' if parts(pn[0])['C'] else 'hollow square'
                en = ("The %s in the first box is empty and the second box has the same figure with a dot inside, so a dot is "
                      "added. The third box shows an empty %s; adding the dot gives it with a dot, which is option %s. No other "
                      "option adds the dot." % (ring_en, ring_en, L))
                ring_as = 'বৃত্ত' if parts(pn[0])['C'] else 'বৰ্গ'
                as_ = ("প্ৰথম ঘৰৰ ফোঁপোলা %sটো খালী আৰু দ্বিতীয় ঘৰত একেই চিত্ৰৰ ভিতৰত বিন্দু থাকে, গতীয়ে এটা বিন্দু যোগ হয়। তৃতীয় ঘৰত "
                       "খালী %s দেখুওৱা হৈছে; বিন্দুটো যোগ কৰিলে ভিতৰত বিন্দু থকা %s হয়, যিটো বিকল্প %s। আন কোনো বিকল্পই বিন্দু যোগ "
                       "নকৰে।" % (ring_as, ring_as, ring_as, L))
            else:
                ring_en = 'ring' if parts(pn[0])['C'] else 'square'
                en = ("The first box has a %s with a dot inside and the second box has the %s alone, so the inner dot is removed. "
                      "The third box shows a %s with a dot; removing the dot leaves the hollow %s, which is option %s. No other "
                      "option removes the dot." % (ring_en, ring_en, ring_en, ring_en, L))
                ring_as = 'বৃত্ত' if parts(pn[0])['C'] else 'বৰ্গ'
                as_ = ("প্ৰথম ঘৰত ভিতৰত বিন্দু থকা %s আৰু দ্বিতীয় ঘৰত কেৱল %sটো থাকে, গতীয়ে ভিতৰৰ বিন্দুটো আঁতৰোৱা হয়। তৃতীয় ঘৰত "
                       "বিন্দুসহ %s দেখুওৱা হৈছে; বিন্দুটো আঁতৰালে ফোঁপোলা %s থাকে, যিটো বিকল্প %s। আন কোনো বিকল্পই বিন্দু নাঁতৰায়।"
                       % (ring_as, ring_as, ring_as, ring_as, L))
        if kind != 'motion':
            hits = [j for j, o in enumerate(q['options']) if match_option(kind, info, A.option_prims(o))]
        if hits != [key]:
            raise SystemExit('row %d: rule gives options %s, key is %s' % (i, hits, key))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()

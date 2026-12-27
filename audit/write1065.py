"""Batch 1065: give rows 80-119 a figure that really holds the keyed shape, fix the labels, rebuild explanations."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1065')
import fix as F
import render
from svg import kinds, segments, covered

AS_KIND = {'circle': 'বৃত্ত', 'square': 'বৰ্গ', 'rectangle': 'আয়ত', 'triangle': 'ত্ৰিভুজ',
           'quadrilateral': 'চতুৰ্ভুজ', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ', 'octagon': 'অষ্টভুজ',
           'heptagon': 'সপ্তভুজ', 'nonagon': 'নৱভুজ', 'decagon': 'দশভুজ', 'star': 'তৰা',
           'straight lines': 'সৰলৰেখা'}


def as_kind(k):
    if k in AS_KIND:
        return AS_KIND[k]
    m = re.match(r'(\d+)-sided polygon$', k)
    return '%s-বাহু বহুভুজ' % m.group(1) if m else k


def edge_report(qfig, osvg):
    """How many sides of the option are carried by the drawing, and a sample of them."""
    eo, co = F.shape(osvg)
    eq = segments(qfig)
    if co:
        hit = [c for c in F.circles(qfig) if abs(c[2] - co[2]) < 1.0]
        return (1, 1, []) if hit else (0, 1, [])
    best, segs = -1, []
    anchors = {(round(x, 1), round(y, 1)) for e in eq for x, y in e}
    for ax, ay in anchors:
        dx, dy = ax - eo[0][0][0], ay - eo[0][0][1]
        used = []
        for e in eo:
            moved = ((e[0][0] + dx, e[0][1] + dy), (e[1][0] + dx, e[1][1] + dy))
            for a, b in eq:
                if covered(moved, [(a, b)]):
                    used.append((a, b))
                    break
        if len(used) > best:
            best, segs = len(used), used
    return max(best, 0), len(eo), segs


def explain(q, i):
    k = q['correct']
    key = q['options'][k]
    ks = [x for x in kinds(key['fig']) if x != 'straight lines']
    got, total, sample = edge_report(q['fig'], key['fig'])
    fails = []
    for j in range(len(q['options'])):
        if j == k:
            continue
        g, t, _ = edge_report(q['fig'], q['options'][j]['fig'])
        fails.append((q['options'][j], max(t - g, 0), t))
    shape_en = ' + '.join(ks) if ks else 'figure'
    shape_as = ' + '.join(as_kind(x) for x in ks) if ks else 'চিত্ৰ'
    pts = ', '.join('(%.0f,%.0f)-(%.0f,%.0f)' % (e[0][0], e[0][1], e[1][0], e[1][1]) for e in sample)
    if ks and ks[0] == 'circle':
        other_en = ', '.join(o['en'] for o, _, _ in fails)
        other_as = ', '.join(o['as'] for o, _, _ in fails)
        en = ('The drawing carries a circle of the same radius as the one drawn in option %s, and no other option '
              'matches anything in it: %s neither have a curve nor a closed figure there, so they cannot be the hidden '
              'shape. Check: "%s".' % (key['option'], other_en, key['en']))
        as_ = ('চিত্ৰখনত %s নম্বৰ বিকল্পত অঁকা বৃত্তটোৰ সৈতে একে ব্যাসাৰ্ধৰ এটা বৃত্ত আছে, আন কোনো বিকল্পৰ আকৃতি '
               'তাৰ লগত নিমিলে: %s ৰ কোনো বক্ৰ বা বন্ধ চিত্ৰ তাত নাই, সেয়ে সেইবোৰ লুকোৱা আকৃতি নহয়। পৰীক্ষা: "%s"।'
               % (key['option'], other_as, key['as']))
        return en, as_
    miss_en = '; '.join('option %s needs %d of its %d sides that are not drawn' % (o['option'], m, t)
                        for o, m, t in fails if m)
    miss_as = '; '.join('%s নম্বৰ বিকল্পৰ %d টা বাহুৰ %d টা আঁকা নাই' % (o['option'], t, m)
                        for o, m, t in fails if m)
    en = ('Every side of the %s in option %s lies on a line that is already drawn — %s — so those lines close to form '
          'the figure and it is the only one that closes. %s, so no other choice can be traced in the drawing. '
          'Check: "%s".' % (shape_en, key['option'], pts, miss_en, key['en']))
    as_ = ('%s নম্বৰ বিকল্পৰ %s ৰ প্ৰতিটো বাহু ইতিমধ্যে অঁকা এডাল ৰেখাৰ ওপৰত পৰে — %s — সেয়ে সেই ৰেখাবোৰে '
           'মিলি চিত্ৰটো বন্ধ কৰে আৰু কেৱল সিয়েই বন্ধ হয়। %s, সেয়ে আন কোনো বিকল্প চিত্ৰখনত আঁকিব নোৱাৰি। '
           'পৰীক্ষা: "%s"।' % (key['option'], shape_as, pts, miss_as, key['as']))
    return en, as_


def main():
    qs = json.load(open(F.F, encoding='utf8'))
    regen, relab = 0, 0
    for i, q in enumerate(qs):
        v = F.verdict(q)
        if len(v) == 1 and v[0] == q['correct']:
            continue
        for seed in range(60):
            new = F.build(q['options'][q['correct']]['fig'], seed)
            if not new:
                break
            trial = dict(q, fig=new)
            v2 = F.verdict(trial)
            if len(v2) == 1 and v2[0] == q['correct']:
                q['fig'] = new
                regen += 1
                break
        else:
            raise SystemExit('could not repair row %d' % i)
    for q in qs:
        before = [(o['en'], o['as']) for o in q['options']]
        for o in q['options']:
            en, as_ = F.relabel(o)
            if (en, as_) != (o['en'], o['as']):
                o['en'], o['as'] = en, as_
                relab += 1
        seen = {}
        for n, o in enumerate(q['options']):
            if o['en'] in seen:  # a relabel must never make two options read the same
                o['en'], o['as'] = before[n]
            else:
                seen[o['en']] = n
    for i, q in enumerate(qs):
        en, as_ = explain(q, i)
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F.F, qs)
    print('figures regenerated', regen, 'labels fixed', relab, 'explanations', len(qs))
    bad = [i for i, q in enumerate(qs) if F.verdict(q) != [q['correct']]]
    print('rows still unverified:', bad)


if __name__ == '__main__':
    main()

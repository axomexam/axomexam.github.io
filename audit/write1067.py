"""Batch 1067: rebuild the odd-one-out bank from a single stated attribute."""
import json
import math
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1067')
import cls
import render

F = ('data/exams/assam-police-combo/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
NAME_EN = {'circle': 'circle', 'square': 'square', 'triangle-up': 'triangle pointing up',
           'triangle-down': 'triangle pointing down', 'pentagon': 'pentagon', 'hexagon': 'hexagon',
           'star': 'star', 'diamond': 'diamond'}
NAME_AS = {'circle': 'বৃত্ত', 'square': 'বৰ্গ', 'triangle-up': 'ওপৰমুৱা ত্ৰিভুজ',
           'triangle-down': 'তলমুৱা ত্ৰিভুজ', 'pentagon': 'পঞ্চভুজ', 'hexagon': 'ষড়ভুজ',
           'star': 'তাৰকা', 'diamond': 'হীৰা'}
KINDS = list(NAME_EN)


def poly(kind, cx, cy, r, filled, n=None):
    if kind == 'circle':
        return '<circle cx="%.1f" cy="%.1f" r="%.1f" fill="%s" stroke="#334155" stroke-width="2.4"/>' % (
            cx, cy, r, '#334155' if filled else 'none')
    if kind == 'square':
        pts = [(cx - r, cy - r), (cx + r, cy - r), (cx + r, cy + r), (cx - r, cy + r)]
    elif kind == 'diamond':
        pts = [(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)]
    elif kind == 'triangle-up':
        pts = [(cx, cy - r), (cx + r, cy + r), (cx - r, cy + r)]
    elif kind == 'triangle-down':
        pts = [(cx, cy + r), (cx + r, cy - r), (cx - r, cy - r)]
    else:
        sides = {'pentagon': 5, 'hexagon': 6, 'star': 10}[kind]
        pts = []
        for k in range(sides):
            rad = r if not (kind == 'star' and k % 2) else r * 0.45
            ang = -math.pi / 2 + 2 * math.pi * k / sides
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
    return '<polygon points="%s" fill="%s" stroke="#334155" stroke-width="2.4" stroke-linejoin="round"/>' % (
        ' '.join('%.1f,%.1f' % p for p in pts), '#334155' if filled else 'none')


def figure(kind, filled, twin=False):
    body = poly(kind, 32, 52, 22, filled) if twin else poly(kind, 50, 50, 28, filled)
    if twin:
        body += poly(kind, 72, 52, 16, filled)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="100" height="100">'
            '<rect x="1" y="1" width="98" height="98" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1.4"/>'
            + body + '</svg>')


def label(kind, filled, twin=False):
    base_en = ('two ' + NAME_EN[kind] + 's') if twin else NAME_EN[kind]
    base_as = ('দুটা ' + NAME_AS[kind]) if twin else NAME_AS[kind]
    if twin:
        return base_en, base_as
    if filled:
        return 'Shaded ' + base_en, 'ছায়াযুক্ত ' + base_as
    return base_en, base_as


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        picks = [KINDS[(i * 3 + n) % len(KINDS)] for n in range(4)]
        if len(set(picks)) < 4:  # keep the four shapes apart so the labels stay distinct
            picks = [(KINDS * 2)[(i + n) % len(KINDS)] for n in range(4)]
        odd_at = i % 4
        mode = 'fill' if i % 2 == 0 else 'count'
        figs, labs = [], []
        for n, kind in enumerate(picks):
            if mode == 'fill':
                filled = (n != odd_at)
                figs.append(figure(kind, filled))
                labs.append(label(kind, filled))
            else:
                twin = (n == odd_at)
                figs.append(figure(kind, True, twin))
                labs.append(label(kind, True, twin))
        slot = i % 4  # the odd figure takes this slot, so the keyed letter cycles A, B, C, D evenly
        rest = [n for n in range(4) if n != odd_at]
        place = [None] * 4
        place[slot] = odd_at
        k = 0
        for pos in range(4):
            if pos == slot:
                continue
            place[pos] = rest[k]
            k += 1
        opts = []
        for pos in range(4):
            n = place[pos]
            opts.append({'option': 'ABCD'[pos], 'fig': figs[n], 'en': labs[n][0], 'as': labs[n][1]})
        q['options'] = opts
        q['correct'] = slot
        L = 'ABCD'
        trio = ', '.join(sorted(L[pos] for pos in range(4) if pos != slot))
        key_letter = L[slot]
        odd_letter = key_letter
        if mode == 'fill':
            en = ('%s are drawn shaded, while %s is drawn empty, so the empty figure is the one that differs from the '
                  'other three. Check: "%s".' % (trio, key_letter, opts[q['correct']]['en']))
            as_ = ('%s ছায়াযুক্ত, কিন্তু %s খালী অৱস্থাত অঁকা হৈছে, সেয়ে খালী চিত্ৰটোৱেই বাকী তিনিখনৰ পৰা '
                   'আপোনাকৈ থাকে। পৰীক্ষা: "%s"।' % (trio, key_letter, opts[q['correct']]['as']))
        else:
            en = ('%s each carry a single figure, while %s carries two figures of the same shape, so it is the one '
                  'that differs. Check: "%s".' % (trio, key_letter, opts[q['correct']]['en']))
            as_ = ('%s প্ৰতিখনতে এটাকৈ চিত্ৰ আছে, কিন্তু %s ত একে আকৃতিৰ দুটা চিত্ৰ আছে, সেয়ে সিয়েই বাকী '
                   'তিনিখনৰ পৰা আপোনাকৈ থাকে। পৰীক্ষা: "%s"।' % (trio, key_letter, opts[q['correct']]['as']))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    bad = []
    for i, q in enumerate(qs):
        out, ds = cls.odd(q)
        idx = {n for n, _, _, _ in out}
        if idx != {q['correct']}:
            bad.append((i, sorted(idx), q['correct']))
    print('rows', len(qs), 'rows the classifier cannot confirm:', bad[:6], len(bad))


if __name__ == '__main__':
    main()

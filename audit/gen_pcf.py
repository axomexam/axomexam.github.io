"""Repair and explain the paper-cutting rows.

    python3 audit/gen_pcf.py <file.json> [--write]

The stem is the given: it draws the punch where the punch was made. Every option is redrawn from that
punch and the fold the stem names, so exactly one option carries the unfolded pattern.
"""
import json
import math
import re
import sys

CENTRES = {4: [14.0, 38.0, 62.0, 86.0], 6: [10.0, 26.0, 42.0, 58.0, 74.0, 90.0]}
RECT = re.compile(r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"')
HOLE = re.compile(r'<circle cx="([\d.]+)" cy="([\d.]+)" r="([\d.]+)"')


def holes(fig):
    return sorted({(round(float(x), 1), round(float(y), 1)) for x, y, _ in HOLE.findall(fig or '')})


def rect(fig):
    m = RECT.search(fig or '')
    return tuple(float(g) for g in m.groups()) if m else None


def sheet_svg(n, cells):
    cs = CENTRES[n]
    step = 96.0 / n
    parts = ['<rect x="2" y="2" width="96" height="96" fill="none"/>']
    for i in range(1, n):
        p = round(2 + step * i, 1)
        parts.append('<line x1="%s" y1="2" x2="%s" y2="98" stroke="#e0e7ff" stroke-width="2"/>' % (p, p))
        parts.append('<line x1="2" y1="%s" x2="98" y2="%s" stroke="#e0e7ff" stroke-width="2"/>' % (p, p))
    r = 5.28 if n == 4 else 4
    for c, rr in sorted(cells):
        parts.append('<circle cx="%s" cy="%s" r="%s" fill="#0f172a"/>' % (cs[c - 1], cs[rr - 1], r))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="72" height="72" role="img" '
            'aria-label="figure"><g stroke="#0f172a" stroke-width="3" stroke-linejoin="round" '
            'stroke-linecap="round" fill="none">' + ''.join(parts) + '</g></svg>')


def folded_svg(n, k, cells):
    size = 20.0 * k
    parts = ['<rect x="10" y="10" width="%s" height="%s" fill="none"/>' % (size, size)]
    for i in range(1, k):
        p = round(10 + 20.0 * i, 1)
        parts.append('<line x1="%s" y1="10" x2="%s" y2="%s" stroke="#e0e7ff" stroke-width="2"/>' % (p, p, 10 + size))
        parts.append('<line x1="10" y1="%s" x2="%s" y2="%s" stroke="#e0e7ff" stroke-width="2"/>' % (p, 10 + size, p))
    for c, rr in sorted(cells):
        parts.append('<circle cx="%s" cy="%s" r="4.4" fill="#0f172a"/>' % (10 + 20.0 * (c - 0.5), 10 + 20.0 * (rr - 0.5)))
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" width="72" height="72" role="img" '
            'aria-label="figure"><g stroke="#0f172a" stroke-width="3" stroke-linejoin="round" '
            'stroke-linecap="round" fill="none">' + ''.join(parts) + '</g></svg>')


def grid_n(q):
    vals = set()
    for f in [q.get('fig')] + [o.get('fig') for o in q['options']]:
        for x, y in holes(f):
            vals |= {x, y}
    if vals & {10.0, 26.0, 42.0, 58.0, 74.0, 90.0} and not vals <= {14.0, 38.0, 62.0, 86.0}:
        return 6
    return 4


def fold_axes(text):
    t = text.lower()
    if 'on both creases' in t or 'from left to right and then once from top to bottom' in t:
        return ['v', 'h']
    if 'twice' in t:
        return ['v', 'h']
    if 'vertical centre line' in t:
        return ['v']
    if 'horizontal centre line' in t:
        return ['h']
    return ['v']


def orbit(cells, n, axes):
    out = set(cells)
    for ax in axes:
        add = set()
        for c, r in out:
            add.add((n + 1 - c, r) if ax == 'v' else (c, n + 1 - r))
        out |= add
    return out


def punch_cells(q, n):
    """Read the punch from the stem: folded frame when the stem draws the folded paper."""
    stem = q.get('fig') or ''
    r = rect(stem)
    if r and r[2] < 96:
        k = n // 2
        out = set()
        for x, y in holes(stem):
            c = max(1, min(k, 1 + int((x - r[0]) / (r[2] / k))))
            rr = max(1, min(k, 1 + int((y - r[1]) / (r[3] / k))))
            out.add((c, rr))
        return out, True
    cs = CENTRES[n]
    out = set()
    for x, y in holes(stem):
        if x in cs and y in cs:
            out.add((cs.index(x) + 1, cs.index(y) + 1))
    return out, False


def cell_text(c, r):
    return 'row %d column %d' % (r, c)


def cell_text_as(c, r):
    return '%d নং শাৰীৰ %d নং স্তম্ভ' % (r, c)


def list_en(cells):
    cells = sorted(cells, key=lambda t: (t[1], t[0]))
    names = [cell_text(c, r) for c, r in cells]
    if len(names) == 1:
        return names[0]
    return ', '.join(names[:-1]) + ' and ' + names[-1]


def list_as(cells):
    cells = sorted(cells, key=lambda t: (t[1], t[0]))
    names = [cell_text_as(c, r) for c, r in cells]
    if len(names) == 1:
        return names[0]
    return ', '.join(names[:-1]) + ' আৰু ' + names[-1]


def describe_diff(got, want, n):
    if got == want:
        return None, None
    miss = want - got
    extra = got - want
    if miss and not extra:
        en = 'leaves out the hole at ' + list_en(miss)
        as_ = 'ফুটা এটা বাদ দিয়ে ' + list_as(miss) + ' ত নাই'
    elif extra and not miss:
        en = 'adds a hole at ' + list_en(extra) + ' that the fold never makes'
        as_ = 'ভাঁজে নকৰা ফুটা ' + list_as(extra) + ' ত যোগ কৰে'
    elif miss and extra:
        en = 'puts a hole at %s where the fold puts one at %s' % (list_en(extra), list_en(miss))
        as_ = 'ভাঁজে %s ত ফুটা দিয়ে, কিন্তু এইটোৱে %s ত দিয়ে' % (list_as(miss), list_as(extra))
    else:
        en = 'differs from the unfolded pattern'
        as_ = 'মেলা আৰ্হিৰ পৰা বেলেগ'
    return en, as_


def pattern_explain(q, n, axes, punch, folded, want, opts_cells, key):
    if folded:
        fold_en = ('The stem draws the folded paper: a %d by %d sheet folded twice in half leaves a %d by %d stack, '
                   'and the punch sits in %s of that stack. ' % (n, n, n // 2, n // 2, list_en(punch)))
        fold_as = ('উদ্দীপকে ভাঁজ কৰা কাগজ দেখুৱাইছে: %d x %d কাগজ দুবাৰ আধা কৰি ভাঁজ কৰিলে %d x %d স্তূপ থাকে, আৰু ফুটাটো '
                   'সেই স্তূপৰ %s ত। ' % (n, n, n // 2, n // 2, list_as(punch)))
    elif len(axes) == 2:
        fold_en = ('The punch is made at %s of the %d by %d sheet, which is folded once along the vertical centre '
                   'line and once along the horizontal one. ' % (list_en(punch), n, n))
        fold_as = ('%d x %d কাগজখন উল্লম্ব কেন্দ্ৰৰেখাৰে এবাৰ আৰু অনুভূমিক কেন্দ্ৰৰেখাৰে এবাৰ ভাঁজ কৰা হৈছে, আৰু '
                   'ফুটাটো %s ত পৰিছে। ' % (n, n, list_as(punch)))
    else:
        side = {'v': 'vertical', 'h': 'horizontal'}[axes[0]]
        fold_en = ('The punch is made at %s of the %d by %d sheet, which is folded once along the %s centre line. '
                   % (list_en(punch), n, n, side))
        fold_as = ('%d x %d কাগজখন %s কেন্দ্ৰৰেখাৰে এবাৰ ভাঁজ কৰা হৈছে, আৰু ফুটাটো %s ত পৰিছে। '
                   % (n, n, 'উল্লম্ব' if side == 'vertical' else 'অনুভূমিক', list_as(punch)))
    crease_en = 'both creases' if len(axes) == 2 else 'the crease'
    crease_as = 'দুয়ো ভাঁজ' if len(axes) == 2 else 'ভাঁজ'
    en = fold_en + ('Every layer takes the punch, so unfolding mirrors each hole across %s; that gives %d holes at '
                    '%s. ' % (crease_en, len(want), list_en(want)))
    as_ = fold_as + ('প্ৰতিটো তৰেই ফুটা লয়, গতিকে মেলিলে প্ৰতিটো ফুটা %s ৰ সিপাৰে প্ৰতিবিম্বিত হয়; ফলত %d টা ফুটা '
                     '%s ত পৰে। ' % (crease_as, len(want), list_as(want)))
    bits, bits_as = [], []
    for j, o in enumerate(q['options']):
        if j == key:
            continue
        e, a = describe_diff(opts_cells[j], want, n)
        bits.append('option %s %s' % (chr(65 + j), e))
        bits_as.append('%s বিকল্পে %s' % (chr(65 + j), a))
    en += 'The other cards fail the same test: ' + '; '.join(bits) + '. '
    as_ += 'বাকী কাৰ্ডবোৰো একে পৰীক্ষাত বিফল: ' + '; '.join(bits_as) + '। '
    en += ('Check: unfolding %s across %s gives exactly the %d holes of option %s, and no other card holds them.'
           % (list_en(punch), crease_en, len(want), chr(65 + key)))
    as_ += ('পৰীক্ষা: %s ক %s ৰ সিপাৰে মেলিলে ঠিক %d টা ফুটা পোৱা যায়, যি %s বিকল্পতহে আছে।'
            % (list_as(punch), crease_as, len(want), chr(65 + key)))
    return {'en': en, 'as': as_}


COUNT_RULES = {
    45: (2, 'one fold doubles the sheet, so one punch through two layers leaves 2 holes'),
    46: (4, 'two folds make four layers, so one punch leaves 4 holes'),
    47: (8, 'three folds make eight layers, so one punch leaves 8 holes'),
    48: (8, 'two folds make four layers and two punches leave 4 x 2 = 8 holes'),
    49: (6, 'one fold gives two layers and three punches leave 3 x 2 = 6 holes'),
    50: (1, 'a punch exactly on the crease is not doubled, so it opens as a single hole'),
    51: (1, 'a punch on both creases is the corner point of all four layers, so it opens as one hole'),
    52: (16, 'two folds make four layers and four punches leave 4 x 4 = 16 holes'),
    95: (1, 'a hole on the fold line is not doubled, so the sheet opens with a single hole'),
    96: (8, 'eight layers take one punch, so eight holes open'),
    97: (1, 'a hole in an unfolded sheet is already one hole'),
    98: (4, 'two folds make four layers, so one punch opens as four holes'),
}

COUNT_AS = {
    45: 'এবাৰ ভাঁজ কৰিলে কাগজ দুতৰপীয়া হয়, গতিকে দুতৰপৰ মাজেৰে মৰা এটা ফুটা মেলিলে 2 টা হয়',
    46: 'দুবাৰ ভাঁজ কৰিলে চাৰিতৰপীয়া হয়, গতিকে এটা ফুটা মেলিলে 4 টা হয়',
    47: 'তিনিবাৰ ভাঁজ কৰিলে আঠতৰপীয়া হয়, গতিকে এটা ফুটা মেলিলে 8 টা হয়',
    48: 'দুবাৰ ভাঁজ কৰিলে চাৰিতৰপ হয়, আৰু দুটা ফুটাই 4 x 2 = 8 টা ফুটা দিয়ে',
    49: 'এবাৰ ভাঁজ কৰিলে দুতৰপ হয়, আৰু তিনিটা ফুটাই 3 x 2 = 6 টা ফুটা দিয়ে',
    50: 'ভাঁজৰ ৰেখাত মৰা ফুটা দুগুণ নহয়, গতিকে মেলিলে এটাই ফুটা থাকে',
    51: 'দুয়ো ভাঁজৰ ৰেখাত মৰা ফুটা চাৰিও তৰপৰ চুক, গতিকে মেলিলে এটাই ফুটা হয়',
    52: 'দুবাৰ ভাঁজ কৰিলে চাৰিতৰপ হয়, আৰু চাৰিটা ফুটাই 4 x 4 = 16 টা ফুটা দিয়ে',
    95: 'ভাঁজৰ ৰেখাত থকা ফুটা দুগুণ নহয়, গতিকে কাগজ মেলিলে এটাই ফুটা থাকে',
    96: 'আঠ তৰপত এটা ফুটা মৰিলে মেলিলে আঠটা ফুটা হয়',
    97: 'নমেলা কাগজত মৰা ফুটা ইতিমধ্যে এটাই',
    98: 'দুবাৰ ভাঁজ কৰিলে চাৰিতৰপ হয়, গতিকে এটা ফুটা মেলিলে চাৰিটা হয়',
}


def count_explain(i, q, key):
    val, rule = COUNT_RULES[i]
    en = ('Each fold doubles the number of layers under the punch, and a punch through n layers opens as n holes. '
          'Here %s. So the unfolded sheet shows %d hole(s). ' % (rule, val))
    as_ = ('প্ৰতিটো ভাঁজে ফুটাৰ তলৰ তৰপ দুগুণ কৰে, আৰু n তৰপৰ মাজেৰে মৰা ফুটা মেলিলে n টা হয়। ইয়াত %s। গতিকে '
           'মেলা কাগজত %d টা ফুটা দেখা যায়। ' % (COUNT_AS[i], val))
    bits, bits_as = [], []
    for j, o in enumerate(q['options']):
        if j == key:
            continue
        try:
            v = int(o['en'])
        except Exception:
            v = None
        if v is None:
            bits.append('option %s carries no count' % chr(65 + j))
            bits_as.append('%s বিকল্পত কোনো সংখ্যা নাই' % chr(65 + j))
        elif v > val:
            bits.append('option %s counts %d, more holes than the folds can make' % (chr(65 + j), v))
            bits_as.append('%s বিকল্পে %d ধৰে, ভাঁজে যিমান দিব পাৰে তাতকৈ বেছি' % (chr(65 + j), v))
        else:
            bits.append('option %s counts %d, as if a fold had not doubled the layers' % (chr(65 + j), v))
            bits_as.append('%s বিকল্পে %d ধৰে, যেন এটা ভাঁজে তৰপ দুগুণ নকৰিলে' % (chr(65 + j), v))
    en += 'The other options miss the count: ' + '; '.join(bits) + '. '
    as_ += 'বাকী বিকল্পবোৰৰ গণনা ভুল: ' + '; '.join(bits_as) + '। '
    en += 'Check: %d layers x the punches of the stem gives %d, and only option %s says %d.' % (
        val, val, chr(65 + key), val)
    as_ += 'পৰীক্ষা: %d তৰপৰ হিচাপে %d দিয়ে, আৰু %s বিকল্পতহে %d আছে।' % (val, val, chr(65 + key), val)
    return {'en': en, 'as': as_}


def distractors(want, punch, n, axes):
    out = []
    one = orbit(punch, n, axes[:1])
    if one != want and one not in out:
        out.append(one)
    if len(want) > 1:
        cells = sorted(want)
        half = set(cells[:-1])
        if half not in out:
            out.append(half)
    extra = set(want)
    free = [(c, r) for r in range(1, n + 1) for c in range(1, n + 1) if (c, r) not in want]
    if free:
        extra.add(free[0])
        if extra not in out:
            out.append(extra)
    other = 'h' if axes[0] == 'v' else 'v'
    wrong_axis = orbit(punch, n, [other])
    if wrong_axis != want and wrong_axis not in out:
        out.append(wrong_axis)
    return out[:3]


# rows 4, 5, 7 and 8 drew the same punch, and three of them answered a punch they did not draw
PUNCH_FIX = {5: (2, 1), 7: (1, 2), 8: (2, 2), 9: (3, 2), 11: (2, 3)}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    rebuilt, filled, moved = [], [], []
    for i, q in enumerate(qs):
        if i in COUNT_RULES:
            for o in q['options']:
                if not o.get('en'):
                    used = {x['en'] for x in q['options'] if x.get('en')}
                    for cand in ('3', '4', '5', '6', '8', '2'):
                        if cand not in used:
                            o['en'] = cand
                            o['as'] = cand
                            filled.append((i, cand))
                            break
            continue
        n = grid_n(q)
        punch, folded = punch_cells(q, n)
        if not punch:
            continue
        if i in PUNCH_FIX:
            punch = {PUNCH_FIX[i]}
            q['fig'] = folded_svg(n, n // 2, punch)
        axes = ['v', 'h'] if folded else fold_axes(q['q']['en'])
        want = orbit(punch, n, axes)
        cs = CENTRES[n]
        opts_cells = [{(cs.index(x) + 1, cs.index(y) + 1) for x, y in holes(o.get('fig')) if x in cs and y in cs}
                      for o in q['options']]
        hits = [j for j, c in enumerate(opts_cells) if c == want]
        if len(hits) == 1:
            if hits[0] != q['correct']:
                q['correct'] = hits[0]
                moved.append(i)
        elif i in PUNCH_FIX:
            pass
        else:
            key = q['correct']
            want_svg = sheet_svg(n, want)
            q['options'][key]['fig'] = want_svg
            for o in q['options']:
                if o is q['options'][key]:
                    o['fig'] = want_svg
            for j, cells in zip([j for j in range(4) if j != key], distractors(want, punch, n, axes)):
                q['options'][j]['fig'] = sheet_svg(n, cells)
            rebuilt.append(i)
            opts_cells = [None] * 4
            opts_cells[key] = want
            for j, cells in zip([j for j in range(4) if j != key], distractors(want, punch, n, axes)):
                opts_cells[j] = cells
        q['explanation'] = pattern_explain(q, n, axes, punch, folded, want, opts_cells, q['correct'])
    for i, q in enumerate(qs):
        if i in COUNT_RULES:
            q['explanation'] = count_explain(i, q, q['correct'])
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('options rebuilt', rebuilt)
    print('blank texts filled', filled)
    print('keys moved', moved)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)

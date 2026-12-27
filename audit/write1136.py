"""Batch 1136: name the rule that fills the empty cell and the figure it demands, in both languages."""
import json
import sys

sys.path.insert(0, 'audit')
import grid1136 as G  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/pattern-completion/question-001.json'
SHAPE_EN = {'C': 'circle', 'R': 'square', 'L': 'line'}
SHAPE_AS = {'C': 'বৃত্ত', 'R': 'বৰ্গ', 'L': 'ৰেখা'}
POLY_EN = {3: 'triangle', 4: 'quadrilateral', 5: 'pentagon', 6: 'hexagon'}
POLY_AS = {3: 'ত্ৰিভুজ', 4: 'চতুৰ্ভুজ', 5: 'পঞ্চভুজ', 6: 'ষড়ভুজ'}
NUM_EN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight'}
NUM_AS = {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ'}
DIR_EN = {(-1, 0): 'up', (1, 0): 'down', (0, -1): 'left', (0, 1): 'right'}
DIR_AS = {'up': 'ওপৰমুখী', 'down': 'তলমুখী', 'left': 'বাওঁমুখী', 'right': 'সোঁমুখী'}


def figure(sg):
    """'a filled square', 'an arrow pointing left', 'three hollow circles'"""
    items = []
    for item in sg:
        if len(item) == 4:
            items.append(item)
        else:
            k, geo, ex = item
            items.append((k, 'fill', geo, ex))
    kinds = []
    for k, f, geo, ex in items:

        if k == 'P':
            kinds.append(('poly', len(geo), f))
        elif k == 'C':
            kinds.append(('circle', ex, f))
        elif k == 'R':
            w = max(p[0] for p in geo) - min(p[0] for p in geo)
            h = max(p[1] for p in geo) - min(p[1] for p in geo)
            kinds.append(('square' if abs(w - h) <= 3 else 'rect', None, f))
        elif k == 'L':
            kinds.append(('line', None, f))
        else:
            kinds.append((k, None, f))
    arrow = None
    if len(items) == 2 and any(x[0] == 'line' for x in kinds) and any(x[0] == 'poly' for x in kinds):
        line = [x for x in items if x[0] == 'L'][0]
        head = [x for x in items if x[0] == 'P'][0]
        hx = sum(p[0] for p in head[2]) / len(head[2])
        hy = sum(p[1] for p in head[2]) / len(head[2])
        far = max(line[2], key=lambda p: (p[0] - hx) ** 2 + (p[1] - hy) ** 2)
        dx, dy = hx - far[0], hy - far[1]
        if abs(dx) > abs(dy):
            arrow = 'right' if dx > 0 else 'left'
        else:
            arrow = 'down' if dy > 0 else 'up'
    if arrow:
        return ('an arrow pointing %s' % arrow, '%s কাঁ‌ড়' % DIR_AS[arrow], 'filled')
    names_en, names_as = [], []
    for kind, size, fill in kinds:
        if kind == 'poly':
            names_en.append(POLY_EN.get(size, '%d-sided figure' % size))
            names_as.append(POLY_AS.get(size, '%d বাহুৰ চিত্ৰ' % size))
        elif kind == 'circle':
            names_en.append('circle' if (size or 0) >= 15 else 'dot')
            names_as.append('বৃত্ত' if (size or 0) >= 15 else 'বিন্দু')
        elif kind == 'square':
            names_en.append('square')
            names_as.append('বৰ্গ')
        elif kind == 'rect':
            names_en.append('rectangle')
            names_as.append('আয়ত')
        else:
            names_en.append(SHAPE_EN.get(kind, kind))
            names_as.append(SHAPE_AS.get(kind, kind))
    fill = kinds[0][2] if kinds else 'fill'
    fill_en = 'filled' if fill == 'fill' else ('hollow' if fill == 'none' else '')
    fill_as = 'ভৰা' if fill == 'fill' else ('ফোঁপোলা' if fill == 'none' else '')
    if len(names_en) == 1:
        return ('a %s %s' % (fill_en, names_en[0]), 'এটা %s %s' % (fill_as, names_as[0]), fill)
    return ('%s %s %ss' % (NUM_EN.get(len(names_en), len(names_en)), fill_en, names_en[0]),
            '%sটা %s %s' % (NUM_AS.get(len(names_as), len(names_as)), fill_as, names_as[0]), fill)


ORDER = ['col', 'row', 'parity', 'anti']


FILL_EN = {'col': 'the fill follows the column', 'row': 'the fill follows the row',
           'parity': 'the fill alternates like a checkerboard', 'anti': 'the fill runs along the anti-diagonal'}
FILL_AS = {'col': 'ভৰণ স্তম্ভ অনুসৰি সলনি হয়', 'row': 'ভৰণ শাৰী অনুসৰি সলনি হয়',
           'parity': 'ভৰণ দবা-বোৰ্ডৰ দৰে পাল পাতি সলনি হয়', 'anti': 'ভৰণ প্ৰতিকোণ ৰেখাৰে সলনি হয়'}


def rule_en(rules, want, count, turn):
    rules = [r for r in ORDER if r in rules] + sorted(r for r in rules if r.startswith('shift'))
    for r in rules:
        if r == 'col':
            return 'every column repeats the same figure'
        if r == 'row':
            return 'every row repeats the same figure'
        if r == 'parity':
            return 'the figures alternate like a checkerboard'
        if r == 'anti':
            return 'the same figure runs along the anti-diagonal'
        if r.startswith('shift'):
            dr, dc = [int(v) for v in r.split()[1].split(',')]
            bits = []
            if dr:
                bits.append('%d row%s %s' % (abs(dr), '' if abs(dr) == 1 else 's', 'down' if dr > 0 else 'up'))
            if dc:
                bits.append('%d column%s %s' % (abs(dc), '' if abs(dc) == 1 else 's', 'across' if dc > 0 else 'back'))
            return 'the same figure repeats %s' % ' and '.join(bits)
    if count is not None:
        return 'the number of marks grows by one along every row and every column'
    if turn is not None:
        return 'each cell is the one beside it turned a quarter turn clockwise'
    return 'the figures follow the same rule down the columns and across the rows'


def rule_as(rules, want, count, turn):
    rules = [r for r in ORDER if r in rules] + sorted(r for r in rules if r.startswith('shift'))
    for r in rules:
        if r == 'col':
            return 'প্ৰতিটো স্তম্ভত একে চিত্ৰই থাকে'
        if r == 'row':
            return 'প্ৰতিটো শাৰীত একে চিত্ৰই থাকে'
        if r == 'parity':
            return 'চিত্ৰবোৰ দবা-বোৰ্ডৰ দৰে পাল পাতি আহে'
        if r == 'anti':
            return 'একে চিত্ৰই প্ৰতিকোণ ৰেখাৰে আহে'
        if r.startswith('shift'):
            dr, dc = [int(v) for v in r.split()[1].split(',')]
            bits = []
            if dr:
                bits.append('%d শাৰী %s' % (abs(dr), 'তলত' if dr > 0 else 'ওপৰত'))
            if dc:
                bits.append('%d ঘৰ %s' % (abs(dc), 'কাষত' if dc > 0 else 'পিছফালে'))
            return 'একে চিত্ৰই %s পুনৰ আহে' % ' আৰু '.join(bits)
    if count is not None:
        return 'প্ৰতিটো শাৰী আৰু প্ৰতিটো স্তম্ভত চিহ্নৰ সংখ্যা এটাকৈ বাঢ়ে'
    if turn is not None:
        return 'প্ৰতিটো ঘৰ কাষৰ ঘৰটো ঘড়ীৰ দিশে 90 ডিগ্ৰী ঘূৰালে যি পোৱা যায়, সেয়াই'
    return 'স্তম্ভ আৰু শাৰীত একেই নিয়ম চলি থাকে'


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        s = G.solve(q)
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        if s is None:
            raise SystemExit('row %d does not read as a 3x3 grid with one gap' % i)
        want, count, turn = s['want'], s.get('count'), s.get('turn')
        if want:
            fig_en, fig_as, _ = figure(want[0])
            if want[1] and want[1][0] == 'none':
                fig_en = fig_en.replace('a filled', 'a hollow')
                fig_as = fig_as.replace('ভৰা', 'ফোঁপোলা')
        elif count is not None:
            fig_en, fig_as, _ = figure(s['opts'][key])
        else:
            fig_en, fig_as, _ = figure(turn)
        others = []
        others_as = []
        for j, o in enumerate(s['opts']):
            if j == key:
                continue
            e, a, _ = figure(o)
            others.append('%s is %s' % ('ABCD'[j], e))
            others_as.append('%s হৈছে %s' % ('ABCD'[j], a))
        fill_en = ''
        fill_as = ''
        for r in s.get('fill_rules', []):
            if r in FILL_EN:
                fill_en = '; ' + FILL_EN[r]
                fill_as = '; ' + FILL_AS[r]
                break
        en = ('The empty cell is row %d, column %d, and %s%s. That makes it %s; only option %s shows it, while %s.'
              % (s['row'], s['col'], rule_en(s['rules'], want, count, turn), fill_en, fig_en, L, ', '.join(others)))
        as_ = ('খালী ঘৰটো %d নং শাৰীৰ %d নং স্তম্ভত, আৰু %s%s। তাতে সেই ঘৰটো হয় %s; কেৱল বিকল্প %s তেই সেয়া আছে, '
               'আনহাতে %s।' % (s['row'], s['col'], rule_as(s['rules'], want, count, turn), fill_as, fig_as, L,
                                ', '.join(others_as)))
        q['explanation'] = {'en': en, 'as': as_}
        texts.append(en)
    import collections
    dup = [x for x, n in collections.Counter(texts).items() if n > 1]
    if dup:
        idx = collections.defaultdict(list)
        for i, x in enumerate(texts):
            idx[x].append(i)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)))


if __name__ == '__main__':
    main()

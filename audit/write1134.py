"""Batch 1134: describe each mirror/water row from its drawing and say which option reflects it."""
import json
import sys

sys.path.insert(0, 'audit')
import mirror1134 as M  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/mirror-water-image/question-001.json'
CORNER_EN = {('top', 'left'): 'top-left', ('top', 'right'): 'top-right', ('top', 'middle'): 'top centre',
             ('middle', 'left'): 'left', ('middle', 'right'): 'right', ('middle', 'middle'): 'centre',
             ('bottom', 'left'): 'bottom-left', ('bottom', 'right'): 'bottom-right',
             ('bottom', 'middle'): 'bottom centre'}
CORNER_AS = {('top', 'left'): 'ওপৰ-বাওঁ', ('top', 'right'): 'ওপৰ-সোঁ', ('top', 'middle'): 'ওপৰ-মাজ',
             ('middle', 'left'): 'বাওঁ', ('middle', 'right'): 'সোঁ', ('middle', 'middle'): 'মাজ',
             ('bottom', 'left'): 'তল-বাওঁ', ('bottom', 'right'): 'তল-সোঁ', ('bottom', 'middle'): 'তল-মাজ'}
SWAP = {('top', 'left'): ('top', 'right'), ('top', 'right'): ('top', 'left'),
        ('middle', 'left'): ('middle', 'right'), ('middle', 'right'): ('middle', 'left'),
        ('bottom', 'left'): ('bottom', 'right'), ('bottom', 'right'): ('bottom', 'left'),
        ('top', 'middle'): ('bottom', 'middle'), ('bottom', 'middle'): ('top', 'middle')}
EDGE_EN = {'left': 'left edge', 'right': 'right edge', 'top': 'top edge', 'bottom': 'bottom edge'}
EDGE_AS = {'left': 'বাওঁ কাষ', 'right': 'সোঁ কাষ', 'top': 'ওপৰ কাষ', 'bottom': 'তল কাষ'}
OPP = {'left': 'right', 'right': 'left', 'top': 'bottom', 'bottom': 'top'}


def bbox(shapes_):
    xs, ys = [], []
    for s in shapes_:
        for x, y in s[1]:
            r = s[3] if s[0] == 'C' and len(s) > 3 and isinstance(s[3], float) else 0
            xs += [x - r, x + r]
            ys += [y - r, y + r]
    return (min(xs), min(ys), max(xs), max(ys))


def place(shapes_, shape):
    x0, y0, x1, y1 = bbox(shapes_)
    cx = sum(p[0] for p in shape[1]) / len(shape[1])
    cy = sum(p[1] for p in shape[1]) / len(shape[1])
    fx = (cx - x0) / max(1.0, x1 - x0)
    fy = (cy - y0) / max(1.0, y1 - y0)
    vx = 'left' if fx < 0.4 else ('right' if fx > 0.6 else 'middle')
    vy = 'top' if fy < 0.4 else ('bottom' if fy > 0.6 else 'middle')
    return (vy, vx), round(cx - x0), round(cy - y0)


def hand_word(vec):
    dx, dy = vec
    horiz = 'right' if dx > 3 else ('left' if dx < -3 else '')
    vert = 'down' if dy > 3 else ('up' if dy < -3 else '')
    word = '-'.join([w for w in (vert, horiz) if w]) or 'none'
    return word, {'up': 'ওপৰলৈ', 'down': 'তললৈ', 'left': 'বাওঁফালে', 'right': 'সোঁফালে',
                  'up-left': 'ওপৰ-বাওঁফালে', 'up-right': 'ওপৰ-সোঁফালে', 'down-left': 'তল-বাওঁফালে',
                  'down-right': 'তল-সোঁফালে', 'none': 'একে দিশে'}.get(word, word)


def describe(shapes_):
    """(clause EN, clause AS, the part that breaks the symmetry EN, AS, where that part sits)"""
    rings = [s for s in shapes_ if s[0] == 'C' and s[3] >= 15]
    dots = [s for s in shapes_ if s[0] == 'C' and s[3] < 15]
    rects = [s for s in shapes_ if s[0] == 'R']
    paths = [s for s in shapes_ if s[0] == 'P']
    lines = [s for s in shapes_ if s[0] == 'L']
    if rings and dots and lines:
        vecs = [((s[1][1][0] - s[1][0][0]), (s[1][1][1] - s[1][0][1])) for s in lines]
        e1, a1 = hand_word(vecs[0])
        e2, a2 = hand_word(vecs[1])
        me, ma = hand_word((vecs[1][0] * -1, vecs[1][1]))
        return ('a hollow ring with a dot at its centre and one hand pointing %s, the other %s' % (e1, e2),
                'এটা ফোঁপোলা বৃত্ত, মাজত এটা বিন্দু, এডাল কাঁ‌টা %s আনডাল %s' % (a1, a2),
                'a left-right reflection keeps the %s hand and turns the %s hand to %s' % (e1, e2, me),
                'বাওঁ-সোঁ প্ৰতিবিম্বত %s কাঁ‌টা তেনেদৰেই থাকি %s কাঁ‌টা %s হ’ব' % (a1, a2, ma), None)
    if rings and paths:
        pos, dx, dy = place(shapes_, paths[0])
        return ('a hollow ring with a filled quarter at its %s side' % CORNER_EN[pos],
                'এটা ফোঁপোলা বৃত্ত, যাৰ %s ফালে এটা ভৰা চতুৰ্থাংশ' % CORNER_AS[pos],
                'the quarter sits %d right and %d down from the corner of the drawing' % (dx, dy),
                'চতুৰ্থাংশটো চিত্ৰৰ কোণৰ পৰা %d সোঁফালে আৰু %d তললৈ' % (dx, dy), pos)
    if rings and dots:
        pos, dx, dy = place(shapes_, dots[0])
        return ('a hollow ring with a filled dot at its %s' % CORNER_EN[pos],
                'এটা ফোঁপোলা বৃত্ত, যাৰ %s এটা ভৰা বিন্দু' % CORNER_AS[pos],
                'the dot sits %d right and %d down from the corner of the drawing' % (dx, dy),
                'বিন্দুটো চিত্ৰৰ কোণৰ পৰা %d সোঁফালে আৰু %d তললৈ' % (dx, dy), pos)
    if rects and dots:
        pos, dx, dy = place(shapes_, dots[0])
        return ('a hollow square with a filled dot at its %s corner' % CORNER_EN[pos],
                'এটা ফোঁপোলা বৰ্গ, যাৰ %s কোণত এটা ভৰা বিন্দু' % CORNER_AS[pos],
                'the dot sits %d right and %d down from the corner of the drawing' % (dx, dy),
                'বিন্দুটো চিত্ৰৰ কোণৰ পৰা %d সোঁফালে আৰু %d তললৈ' % (dx, dy), pos)
    if paths and dots:
        pos, dx, dy = place(shapes_, dots[0])
        return ('a hollow hexagon with a filled dot at its %s' % CORNER_EN[pos],
                'এটা ফোঁপোলা ষড়ভুজ, যাৰ %s এটা ভৰা বিন্দু' % CORNER_AS[pos],
                'the dot sits %d right and %d down from the corner of the drawing' % (dx, dy),
                'বিন্দুটো চিত্ৰৰ কোণৰ পৰা %d সোঁফালে আৰু %d তললৈ' % (dx, dy), pos)
    if rects:
        num_en = {2: 'two', 3: 'three', 4: 'four'}
        num_as = {2: 'দুই', 3: 'তিনি', 4: 'চাৰি'}
        widths = sorted({round(abs(s[1][1][0] - s[1][0][0])) for s in rects})
        long_bar = max(rects, key=lambda s: max(abs(s[1][1][0] - s[1][0][0]), abs(s[1][1][1] - s[1][0][1])))
        pos, dx, dy = place(shapes_, long_bar)
        vertical = abs(long_bar[1][1][1] - long_bar[1][0][1]) >= abs(long_bar[1][1][0] - long_bar[1][0][0])
        edge = pos[1] if vertical else pos[0]
        return ('built from %s bars of width %s' % (num_en.get(len(rects), len(rects)),
                                                    ', '.join(str(w) for w in widths)),
                '%s ডাল দণ্ডৰে (প্ৰস্থ %s) গঠিত' % (num_as.get(len(rects), len(rects)),
                                                ', '.join(str(w) for w in widths)),
                'the longest bar runs down the %s' % EDGE_EN.get(edge, edge),
                'আটাইতকৈ দীঘল দণ্ডডাল %s থাকে' % EDGE_AS.get(edge, edge), ('edge', edge))
    return ('a plain figure', 'এটা সাধাৰণ চিত্ৰ', 'it has no single part worth naming',
            'ইয়াৰ নামাকৰণযোগ্য এটা অংশ নাই', None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        shapes_ = M.shapes_of(M.inner(M.strip_guides(q['fig']))[0])
        want = 'mirror' if 'mirror image' in q['q']['en'] else 'water'
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        kinds = [M.inner(o['fig'])[1] for o in q['options']]
        desc_en, desc_as, part_en, part_as, where = describe(shapes_)
        if where is None:
            effect_en = effect_as = None
        elif isinstance(where, tuple) and where[0] == 'edge':
            edge = where[1]
            tgt = OPP[edge] if (want == 'mirror' and edge in ('left', 'right')) or \
                               (want == 'water' and edge in ('top', 'bottom')) else edge
            effect_en = ' and has to end up on the %s' % EDGE_EN.get(tgt, tgt)
            effect_as = ', আৰু সেয়া %s লৈ যাব' % EDGE_AS.get(tgt, tgt)
        else:
            tgt = SWAP[where]
            effect_en = ' and has to end up at the %s' % CORNER_EN[tgt]
            effect_as = ', আৰু সেয়া %s লৈ যাব' % CORNER_AS[tgt]
        if want == 'mirror':
            head = 'A mirror image reverses the figure left to right'
            head_as = 'দাপোন প্ৰতিবিম্বে চিত্ৰটো বাওঁ-সোঁ ওলোটাই দিয়ে'
        else:
            head = 'A water image reverses the figure top to bottom'
            head_as = 'জল প্ৰতিবিম্বে চিত্ৰটো ওপৰ-তল ওলোটাই দিয়ে'
        others = []
        others_as = []
        for j, k in enumerate(kinds):
            if j == key:
                continue
            others.append('%s is %s' % ('ABCD'[j], {'same': 'the figure unchanged', 'half': 'the half turn',
                                                    'water': 'the top-bottom reflection',
                                                    'mirror': 'the left-right reflection'}[k]))
            others_as.append('%s হৈছে %s' % ('ABCD'[j], {'same': 'অপৰিৱৰ্তিত চিত্ৰ', 'half': 'আধা ঘূৰণ',
                                                         'water': 'ওপৰ-তল প্ৰতিবিম্ব',
                                                         'mirror': 'বাওঁ-সোঁ প্ৰতিবিম্ব'}[k]))
        tail_en = ', so none of them can be the answer.'
        tail_as = ', সেয়ে সেইবোৰো উত্তৰ নহয়।'
        if effect_en:
            body_en = '%s, so %s%s.' % (head, part_en, effect_en)
            body_as = '%s, সেয়ে %s%s।' % (head_as, part_as, effect_as)
        else:
            body_en = '%s, and %s.' % (head, part_en)
            body_as = '%s, আৰু %s।' % (head_as, part_as)
        en = ('The given figure is %s. %s Only option %s is that reflection; %s%s'
              % (desc_en, body_en, L, ', '.join(others), tail_en))
        as_ = ('দিয়া চিত্ৰটো %s। %s কেৱল বিকল্প %s তেই সেই প্ৰতিবিম্ব; %s%s'
               % (desc_as, body_as, L, ', '.join(others_as), tail_as))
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

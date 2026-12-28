"""Batch 1133: name the rule each series row carries, in both languages, and check the key with it."""
import json
import sys

sys.path.insert(0, 'audit')
import analogy1131 as A  # noqa: E402
import series1133 as S  # noqa: E402
import series1133b as B  # noqa: E402
import render  # noqa: E402

F = 'data/exams/assam-police/logical-reasoning/non-verbal-reasoning/figure-series/question-002.json'
DIR_EN = S.DIRS
DIR_AS = ['সোঁফালে', 'তল-সোঁফালে', 'তললৈ', 'তল-বাওঁফালে', 'বাওঁফালে', 'ওপৰ-বাওঁফালে', 'ওপৰলৈ', 'ওপৰ-সোঁফালে']
NUM_EN = {1: 'one', 2: 'two', 3: 'three', 4: 'four', 5: 'five', 6: 'six', 7: 'seven', 8: 'eight',
          9: 'nine', 10: 'ten', 12: 'twelve', 16: 'sixteen'}
NUM_AS = {1: 'এক', 2: 'দুই', 3: 'তিনি', 4: 'চাৰি', 5: 'পাঁচ', 6: 'ছয়', 7: 'সাত', 8: 'আঠ', 9: 'ন', 10: 'দহ',
          12: 'বাৰ', 16: 'ষোল্ল'}
SHAPE_EN = {'polygon3': 'triangle', 'polygon4': 'square', 'polygon5': 'pentagon', 'polygon6': 'hexagon',
            'rect': 'square', 'circle': 'circle', 'dot': 'dot', 'line': 'line'}
SHAPE_AS = {'polygon3': 'ত্ৰিভুজ', 'polygon4': 'বৰ্গ', 'polygon5': 'পঞ্চভুজ', 'polygon6': 'ষড়ভুজ',
            'rect': 'বৰ্গ', 'circle': 'বৃত্ত', 'dot': 'বিন্দু', 'line': 'ৰেখা'}


def shape_of(panel):
    k = B.kinds(panel)
    for name in k:
        if name != 'line':
            return name
    return k[0] if k else 'figure'


def figures(panel):
    k = B.kinds(panel)
    return 'plus' if k.count('line') == 2 and len(k) == 2 and B.line_angles(panel) == (0, 2) else (
        'cross' if len(k) == 2 and B.line_angles(panel) == (1, 3) else shape_of(panel))


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        ps = S.panels(q['fig'])
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        L = 'ABCD'[key]
        out, _ = B.test_row(q)
        fam = [n for n, hits in out.items() if hits == [key]]
        if not fam:
            raise SystemExit('row %d: no family gives the key' % i)
        fam = fam[0]
        if fam == 'turn' and B.dir8(ps[0]) is not None:
            d = [B.dir8(p) for p in ps]
            step = (d[1] - d[0]) % 8
            deg = step * 45 if step <= 4 else (8 - step) * 45
            way_en = 'clockwise' if step <= 4 else 'anticlockwise'
            way_as = 'ঘড়ীৰ কাঁটাৰ দিশত' if step <= 4 else 'ঘড়ীৰ কাঁটাৰ বিপৰীতে'
            nxt = (d[2] + step) % 8
            en = ("At every step the arrow turns %d degrees %s: it points %s in the first box, %s in the second and %s in "
                  "the third, so the answer points %s. That is option %s, and the other options point the other ways."
                  % (deg, way_en, DIR_EN[d[0]], DIR_EN[d[1]], DIR_EN[d[2]], DIR_EN[nxt], L))
            as_ = ("প্ৰতিটো স্তৰত কাঁড়টো %d ডিগ্ৰী %s ঘূৰে: প্ৰথম ঘৰত %s, দ্বিতীয়ত %s আৰু তৃতীয়ত %s মূৰ কৰি আছে, গতীয়ে উত্তৰটোৱে %s "
                   "মূৰ কৰিব। সেয়া বিকল্প %s, বাকী বিকল্পবোৰে আন দিশ দেখুৱায়।"
                   % (deg, way_as, DIR_AS[d[0]], DIR_AS[d[1]], DIR_AS[d[2]], DIR_AS[nxt], L))
        elif fam == 'turn':
            t = [B.tri_angle(p) % 120 for p in ps]
            step = (t[1] - t[0]) % 120
            nxt = (t[2] + step) % 120
            other = 120 - step
            en = ("The triangle's corners sit at %d, %d and %d degrees, so it advances %d degrees at every step, which reads "
                  "as %d degrees the other way because an equilateral triangle repeats every 120 degrees. The answer is the "
                  "triangle at %d degrees, and only option %s carries that turn."
                  % (t[0], t[1], t[2], step, other, nxt, L))
            as_ = ("ত্ৰিভুজৰ কোণবোৰ %d, %d আৰু %d ডিগ্ৰীত আছে, গতীয়ে ই প্ৰতিটো স্তৰত %d ডিগ্ৰী আগবাঢ়ে, যিটো এটা সমবাহু ত্ৰিভুজ "
                   "প্ৰতি 120 ডিগ্ৰীত পুনৰাবৃত্তি হোৱাৰ বাবে %d ডিগ্ৰী ওলোটা বুলি দেখা যায়। উত্তৰটো %d ডিগ্ৰীৰ ত্ৰিভুজ, কেৱল বিকল্প "
                   "%s ত সেই ঘূৰণ আছে।" % (t[0], t[1], t[2], step, other, nxt, L))
        elif fam == 'line':
            v = [B.line_angles(p)[0] for p in ps]
            step = (v[1] - v[0]) % 4
            nxt = (v[2] + step) % 4
            deg = {1: 45, 2: 90, 3: 135}[step]
            way_en = 'clockwise' if step == 1 else ('anticlockwise' if step == 3 else 'through')
            way_as = {'1': 'ঘড়ীৰ কাঁটাৰ দিশত', '3': 'ঘড়ীৰ কাঁটাৰ বিপৰীতে'}.get(str(step), 'মাজেৰে')
            en = ("The line turns %d degrees %s at every step: it lies at %d, %d and %d degrees from the horizontal, so the "
                  "answer lies at %d degrees. Only option %s draws the line that way."
                  % (deg, way_en, v[0] * 45, v[1] * 45, v[2] * 45, nxt * 45, L))
            as_ = ("ৰেখাডাল প্ৰতিটো স্তৰত %d ডিগ্ৰী %s ঘূৰে: ই অনুভূমিকৰ পৰা %d, %d আৰু %d ডিগ্ৰীত আছে, গতীয়ে উত্তৰটো %d ডিগ্ৰীত থাকিব। "
                   "কেৱল বিকল্প %s ত ৰেখাডাল তেনেকৈ আছে।" % (deg, way_as, v[0] * 45, v[1] * 45, v[2] * 45, nxt * 45, L))
        elif fam == 'lines':
            la = [B.line_angles(p) for p in ps]
            name_en = ['plus sign', 'cross']
            name_as = ['প্লাছ চিহ্ন', 'ক্ৰছ চিহ্ন']
            cur = 0 if la[0] == (0, 2) else 1
            en = ("The figure alternates between the %s and the %s: the three boxes show %s, %s and %s, so the answer is "
                  "the %s. Only option %s draws it."
                  % (name_en[0], name_en[1], name_en[0 if la[0] == (0, 2) else 1],
                     name_en[0 if la[1] == (0, 2) else 1], name_en[0 if la[2] == (0, 2) else 1],
                     name_en[1 - cur], L))
            as_ = ("চিত্ৰটোৱে %s আৰু %s ৰ মাজত সলনি হয়: তিনিওটা ঘৰত %s, %s আৰু %s আছে, গতীয়ে উত্তৰটো %s। কেৱল বিকল্প %s ত সেয়া "
                   "আছে।" % (name_as[0], name_as[1], name_as[0 if la[0] == (0, 2) else 1],
                             name_as[0 if la[1] == (0, 2) else 1], name_as[0 if la[2] == (0, 2) else 1],
                             name_as[1 - cur], L))
        elif fam == 'fill':
            f = [B.fills(p)[0] for p in ps]
            nxt = f[1]
            sh = shape_of(ps[0])
            en = ("The %s alternates between filled and empty: it is %s in the first box, %s in the second and %s in the "
                  "third, so the answer is %s. Only option %s shows that."
                  % (SHAPE_EN.get(sh, sh), 'filled' if f[0] == 'fill' else 'empty', 'filled' if f[1] == 'fill' else 'empty',
                     'filled' if f[2] == 'fill' else 'empty', 'filled' if nxt == 'fill' else 'empty', L))
            as_ = ("%sটো ভৰা আৰু ফোঁপোলাৰ মাজত সলনি হয়: প্ৰথম ঘৰত %s, দ্বিতীয়ত %s আৰু তৃতীয়ত %s, গতীয়ে উত্তৰটো %s। কেৱল বিকল্প "
                   "%s ত সেয়া আছে।" % (SHAPE_AS.get(sh, sh), 'ভৰা' if f[0] == 'fill' else 'ফোঁপোলা',
                                        'ভৰা' if f[1] == 'fill' else 'ফোঁপোলা', 'ভৰা' if f[2] == 'fill' else 'ফোঁপোলা',
                                        'ভৰা' if nxt == 'fill' else 'ফোঁপোলা', L))
        elif fam == 'kind':
            k = [shape_of(p) for p in ps]
            en = ("The shape alternates between the %s and the %s: the boxes hold %s, %s and %s, so the answer is the %s. "
                  "Only option %s draws it."
                  % (SHAPE_EN.get(k[0], k[0]), SHAPE_EN.get(k[1], k[1]), SHAPE_EN.get(k[0], k[0]),
                     SHAPE_EN.get(k[1], k[1]), SHAPE_EN.get(k[2], k[2]), SHAPE_EN.get(k[1], k[1]), L))
            as_ = ("আকৃতিটো %s আৰু %s ৰ মাজত সলনি হয়: ঘৰবোৰত %s, %s আৰু %s আছে, গতীয়ে উত্তৰটো %s। কেৱল বিকল্প %s ত সেয়া আছে।"
                   % (SHAPE_AS.get(k[0], k[0]), SHAPE_AS.get(k[1], k[1]), SHAPE_AS.get(k[0], k[0]),
                      SHAPE_AS.get(k[1], k[1]), SHAPE_AS.get(k[2], k[2]), SHAPE_AS.get(k[1], k[1]), L))
        elif fam == 'dots':
            c = [B.dots(p) for p in ps]
            if c[1] == 2 * c[0] and c[2] == 2 * c[1]:
                nxt, rule_en, rule_as = 2 * c[2], 'doubles', 'দুগুণ হয়'
            elif c[1] * 2 == c[0] and c[2] * 2 == c[1]:
                nxt, rule_en, rule_as = c[2] // 2, 'is halved', 'আধা হয়'
            else:
                nxt = c[2] + (c[1] - c[0])
                rule_en = 'grows by %s' % NUM_EN.get(abs(c[1] - c[0]), abs(c[1] - c[0])) if c[1] > c[0] else \
                    'falls by %s' % NUM_EN.get(abs(c[1] - c[0]), abs(c[1] - c[0]))
                rule_as = '%s টা বাঢ়ে' % NUM_AS.get(abs(c[1] - c[0]), abs(c[1] - c[0])) if c[1] > c[0] else \
                    '%s টা কমে' % NUM_AS.get(abs(c[1] - c[0]), abs(c[1] - c[0]))
            en = ("The number of dots %s at every step: the three boxes carry %s, %s and %s dots, so the answer carries %s. "
                  "Only option %s holds that many."
                  % (rule_en, NUM_EN.get(c[0], c[0]), NUM_EN.get(c[1], c[1]), NUM_EN.get(c[2], c[2]),
                     NUM_EN.get(nxt, nxt), L))
            as_ = ("বিন্দুৰ সংখ্যা প্ৰতিটো স্তৰত %s: তিনিওটা ঘৰত %s, %s আৰু %s টা বিন্দু আছে, গতীয়ে উত্তৰত %s টা থাকিব। কেৱল বিকল্প "
                   "%s ত সিমান আছে।" % (rule_as, NUM_AS.get(c[0], c[0]), NUM_AS.get(c[1], c[1]), NUM_AS.get(c[2], c[2]),
                                        NUM_AS.get(nxt, nxt), L))
        elif fam == 'sides':
            s = [B.side_count(p) for p in ps]
            nxt = s[2] + (s[1] - s[0])
            up = s[1] > s[0]
            en = ("The number of sides %s at every step: the boxes hold %s, %s and %s sides, so the answer has %s sides. "
                  "Only option %s has that many."
                  % ('grows by one' if up else 'falls by one', NUM_EN.get(s[0], s[0]), NUM_EN.get(s[1], s[1]),
                     NUM_EN.get(s[2], s[2]), NUM_EN.get(nxt, nxt), L))
            as_ = ("বাহুৰ সংখ্যা প্ৰতিটো স্তৰত %s: ঘৰবোৰত %s, %s আৰু %s বাহু আছে, গতীয়ে উত্তৰত %s বাহু থাকিব। কেৱল বিকল্প %s ত "
                   "সিমান আছে।" % ('এটা বাঢ়ে' if up else 'এটা কমে', NUM_AS.get(s[0], s[0]), NUM_AS.get(s[1], s[1]),
                                    NUM_AS.get(s[2], s[2]), NUM_AS.get(nxt, nxt), L))
        elif fam == 'size':
            sp = [B.span(p) for p in ps]
            sh = shape_of(ps[0])
            order = ('small, medium and large' if sp[0] < sp[2] else 'large, medium and small')
            en = ("The %s changes size at every step: the boxes measure %d, %d and %d across, so the answers run %s and the "
                  "next one is the %s of them. Only option %s carries that size."
                  % (SHAPE_EN.get(sh, sh), sp[0], sp[1], sp[2], order,
                     'largest' if sp[0] < sp[2] else 'smallest', L))
            as_ = ("%sটোৰ জোখ প্ৰতিটো স্তৰত সলনি হয়: ঘৰবোৰৰ জোখ %d, %d আৰু %d, গতীয়ে উত্তৰবোৰ %s আৰু পৰৱৰ্তীটো সেয়া সৰ্বাধিক "
                   "নহয় সৰ্বনিম্ন। কেৱল বিকল্প %s ৰ জোখ সেয়া।"
                   % (SHAPE_AS.get(sh, sh), sp[0], sp[1], sp[2],
                      'সৰুৰ পৰা ডাঙৰলৈ' if sp[0] < sp[2] else 'ডাঙৰৰ পৰা সৰুলৈ', L))
        elif fam == 'length':
            ln = [B.length(p) for p in ps]
            en = ("The arrow gets longer at every step: it measures %d, %d and %d from tail to tip, so the answer is longer "
                  "than %d. Only option %s is longer." % (ln[0], ln[1], ln[2], ln[2], L))
            as_ = ("কাঁড়ডাল প্ৰতিটো স্তৰত দীঘল হয়: নেজৰ পৰা মূৰলৈ ইয়াৰ জোখ %d, %d আৰু %d, গতীয়ে উত্তৰটো %d তকৈ দীঘল। কেৱল বিকল্প "
                   "%s দীঘল।" % (ln[0], ln[1], ln[2], ln[2], L))
        else:
            raise SystemExit('row %d: family %s has no sentence' % (i, fam))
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

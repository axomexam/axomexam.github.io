"""Write the explanations of the non-verbal bank from the geometry each row actually draws."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/general-non-verbal-reasoning/question-001.json'
LETTER = 'ABCD'


def rots(svg):
    return [int(x) for x in re.findall(r'rotate\((-?\d+)', svg)]


def flip(svg):
    if 'scale(-1 1)' in svg:
        return 'h'
    if 'scale(1 -1)' in svg:
        return 'v'
    return ''


def sides(svg):
    m = re.findall(r'<polygon points="([^"]+)"', svg)
    return [len(x.split()) for x in m]


def circles(svg):
    return svg.count('<circle')


def shaded(svg):
    return '#a5b4fc' in svg


def option_desc(o, series_rots, expect):
    s = o['fig']
    r = rots(s)
    f = flip(s)
    if f == 'v':
        return 'the water image, flipped top to bottom'
    if f == 'h':
        return 'the mirror image, flipped left to right'
    if not r:
        return 'the figure unchanged'
    deg = r[0] % 360
    if deg == expect:
        return 'the figure at %d degrees' % deg
    if deg in series_rots:
        return 'the figure at %d degrees, which repeats a figure already in the series' % deg
    return 'the figure at %d degrees' % deg


FACTS = {
 82: ("Each cube has six faces, and joining two cubes face to face hides the two faces that touch, so 12 − 2 = 10 faces "
      "remain on the outside, option B.",
      "প্ৰতিটো ঘনকৰ ছয়খন পিঠি থাকে, আৰু দুটা ঘনক মুখামুখি যোৰা কৰিলে চুই থকা দুখন পিঠি লুকাই যায়, গতিকে 12 − 2 = 10 খন "
      "পিঠি বাহিৰত থাকে, বিকল্প B।"),
 83: ("A triangle has three sides, a quadrilateral four, a pentagon five and a hexagon six, so the triangle has the fewest, "
      "option C.",
      "ত্ৰিভুজৰ তিনিটা বাহু, চতুৰ্ভুজৰ চাৰিটা, পঞ্চভুজৰ পাঁচটা আৰু ষড়ভুজৰ ছয়টা, গতিকে ত্ৰিভুজৰ বাহু আটাইতকৈ কম, বিকল্প C।"),
 84: ("The twelve numbers on a clock face sit round a circle, and the number opposite 3 is the one twelve hours away on that "
      "circle, which is 9, option C.",
      "ঘড়ীৰ বাৰটা সংখ্যা এটা বৃত্তত ক্ৰমে থাকে, আৰু 3 ৰ বিপৰীত সংখ্যাটো সেই বৃত্তত বাৰ ঘণ্টা আঁতৰৰ, অৰ্থাৎ 9, বিকল্প C।"),
 85: ("A sphere has the same curve in every direction and no edges or corners to stop it, so it rolls any way, option D. A "
      "cube and a cuboid roll only along an edge, and a cone rolls in a circle around its point.",
      "গোলকৰ প্ৰতিদিশে একে বক্ৰতা, কোনো ধাৰ বা চুক নাই, গতিকে যিকোনো দিশে গড় খায়, বিকল্প D। ঘনক আৰু আয়তঘনক কেৱল ধাৰেৰে "
      "গড় খায়, আৰু শংকু নিজৰ আগটোৰ চাৰিওফালে বৃত্তত ঘূৰে।"),
 86: ("Two distinct circles cut each other at most twice, once on each side of the line joining their centres, so the "
      "maximum is 2, option D.",
      "দুটা বেলেগ বৃত্তই সৰ্বাধিক দুবাৰ কাটে, কেন্দ্ৰ সংযোগী ৰেখাৰ দুই ফালে এটা এটা, গতিকে সৰ্বাধিক 2, বিকল্প D।"),
 87: ("A pyramid with a triangular base is a tetrahedron: one triangular base plus three triangular side faces makes 4 "
      "faces, option D.",
      "ত্ৰিভুজীয় ভূমিৰ পিৰামিড এটা চতুষ্তলক: এটা ত্ৰিভুজীয় ভূমি আৰু তিনিটা ত্ৰিভুজীয় পাৰ্শ্ব পিঠি লগে 4 খন পিঠি, বিকল্প D।"),
 88: ("Turning a square through 45 degrees inside its own plane leaves the same square, now standing on a corner, which is "
      "why it looks like a diamond, option D. It does not become a rectangle, a circle or a triangle.",
      "বৰ্গ এটাক নিজৰ সমতলতে 45 ডিগ্ৰী ঘূৰালে একেই বৰ্গটো এটা চুকত ৰৈ থাকে, সেয়ে হীৰাৰ দৰে দেখা যায়, বিকল্প D। ই "
      "আয়তক্ষেত্ৰ, বৃত্ত বা ত্ৰিভুজ নহয়।"),
 89: ("A cone has one circular base, one curved surface and a single point where the curved surface meets, so it has 1 "
      "vertex, option A.",
      "শংকুৰ এটা বৃত্তীয় ভূমি, এটা বক্ৰ পৃষ্ঠ আৰু বক্ৰ পৃষ্ঠই লগা এটা মাথোঁ বিন্দু থাকে, গতিকে 1 টা শীৰ্ষবিন্দু, বিকল্প A।"),
 90: ("A cylinder has two flat circular faces joined by a curved surface, and the curve meets each face along a whole "
      "circle, so no point is a corner and the vertex count is 0, option A.",
      "চিলিণ্ডাৰৰ দুখন সমতল বৃত্তীয় পিঠি বক্ৰ পৃষ্ঠেৰে যোৰা খাই থাকে, আৰু বক্ৰতাই প্ৰতিখন পিঠিক গোটেই বৃত্তটোৰে লগ কৰে, "
      "গতিকে কোনো বিন্দু চুক নহয়, শীৰ্ষবিন্দু 0, বিকল্প A।"),
 91: ("Euler's relation V − E + F = 2 needs at least four faces before the numbers can come out positive, and the "
      "tetrahedron is the smallest polyhedron with 4 faces, option B.",
      "অয়লাৰৰ V − E + F = 2 ৰ বাবে অন্ততঃ চাৰিখন পিঠি লাগে, আৰু চতুষ্তলক 4 খন পিঠিৰ আটাইতকৈ সৰু বহুতলক, বিকল্প B।"),
 92: ("A circular base with a single point above it is a cone, option C. A cylinder has two circles and no point, a sphere "
      "has no flat face and a cube has square faces.",
      "বৃত্তীয় ভূমিৰ ওপৰত এটা বিন্দু থকা ঘনক শংকু, বিকল্প C। চিলিণ্ডাৰত দুটা বৃত্ত আৰু বিন্দু নাই, গোলকত সমতল পিঠি নাই, "
      "ঘনকৰ পিঠি বৰ্গ।"),
 93: ("At 6 o'clock the minute hand points at 12 and the hour hand at 6, which are opposite each other on the circle, so the "
      "angle is 180 degrees, option D.",
      "6 বজাত মিনিটৰ কাঁ‌টে 12 লৈ আৰু ঘণ্টাৰ কাঁ‌টে 6 লৈ মূখ কৰে, দুয়ো বৃত্তত বিপৰীত, গতিকে কোণ 180 ডিগ্ৰী, বিকল্প D।"),
 94: ("A transversal across two parallel lines makes alternate interior angles equal, option D. They are equal but not "
      "generally 90 or 180 degrees, and they are never complementary.",
      "দুটা সমান্তৰাল ৰেখাক ছেদ কৰা ৰেখাই একান্তৰ অন্তঃকোণ সমান কৰে, বিকল্প D। সিহঁত সমান, কিন্তু সাধাৰণতে 90 বা 180 "
      "ডিগ্ৰী নহয়, আৰু কেতিয়াও পূৰক নহয়।"),
 95: ("A triangular prism has two triangular bases and three rectangular side faces, so 2 + 3 = 5 faces, option D.",
      "ত্ৰিভুজীয় প্ৰিজমৰ দুখন ত্ৰিভুজীয় ভূমি আৰু তিনিখন আয়তীয় পাৰ্শ্ব পিঠি থাকে, গতিকে 2 + 3 = 5 খন পিঠি, বিকল্প D।"),
 96: ("A square pyramid stands on one square base and rises to a single point, and the four triangles that close it in are its side faces, so 1 + 4 = 5 faces in all, option A.",
      "বৰ্গীয় পিৰামিডৰ এটা বৰ্গীয় ভূমি আৰু চাৰিখন ত্ৰিভুজীয় পাৰ্শ্ব পিঠি, গতিকে 1 + 4 = 5 খন পিঠি, বিকল্প A।"),
 97: ("A square pyramid has the four corners of its square base plus the single point where the four side faces meet at the top, so 4 + 1 = 5 vertices in all, option A.",
      "বৰ্গীয় পিৰামিডৰ ভূমিৰ চাৰিটা চুক আৰু চাৰিওফালৰ পিঠিয়ে ওপৰত লগা এটা বিন্দু, গতিকে 4 + 1 = 5 টা শীৰ্ষবিন্দু, বিকল্প A।"),
 98: ("A square pyramid has four edges round its square base and four sloping edges rising from the corners to the top, "
      "so 4 + 4 = 8 edges, option A.",
      "বৰ্গীয় পিৰামিডৰ বৰ্গীয় ভূমিৰ চাৰিটা ধাৰ আৰু চুকৰ পৰা ওপৰলৈ উঠা চাৰিটা ঢালু ধাৰ, গতিকে 4 + 4 = 8 টা ধাৰ, বিকল্প A।"),
 99: ("A rhombus has four equal sides but its corners need not be right angles, so it is not a square, option B. A rectangle "
      "has equal angles but not equal sides, and a trapezium with unequal sides does not have four equal sides.",
      "ৰম্বছৰ চাৰিওটা বাহু সমান কিন্তু চুকবোৰ সমকোণ নহ'বও পাৰে, সেয়ে ই বৰ্গ নহয়, বিকল্প B। আয়তক্ষেত্ৰৰ কোণ সমান কিন্তু "
      "বাহু নহয়, আৰু অসম বাহুৰ ট্ৰেপিজিয়ামৰ চাৰিওটা বাহু সমান নহয়।"),
 100: ("Joining each vertex to a single point inside the triangle splits it into three, and each of those three is cut again "
      "by the line to the opposite side, so 3 + 3 = 6 small triangles appear, option C.",
      "প্ৰতিটো শীৰ্ষবিন্দুক ভিতৰৰ এটা বিন্দুলৈ যোগ কৰিলে ত্ৰিভুজটো তিনি ভাগ হয়, আৰু সেই তিনি ভাগক বিপৰীত বাহুলৈ যোৱা "
      "ৰেখাই পুনৰ কাটে, গতিকে 3 + 3 = 6 টা সৰু ত্ৰিভুজ, বিকল্প C।"),
 101: ("A cylinder is the solid with two circular faces and one curved surface joining them, option D. A cone has one "
      "circular face, a sphere has none and a cube has square faces.",
      "চিলিণ্ডাৰত দুখন বৃত্তীয় পিঠি আৰু সিহঁতক যোৰা এটা বক্ৰ পৃষ্ঠ থাকে, বিকল্প D। শংকুৰ এটা বৃত্তীয় পিঠি, গোলকৰ একো নাই, "
      "ঘনকৰ পিঠি বৰ্গ।"),
 102: ("Each new line cuts every line already drawn, and it adds one region for each such cut plus one, so the third line "
      "adds 3 regions to the 4 already there: 4 + 3 = 7, option D.",
      "প্ৰতিটো নতুন ৰেখাই আগতে টনা প্ৰতিটো ৰেখাক কাটে, আৰু প্ৰতিটো কাটত এটা অঞ্চল আৰু এটা বাঢ়ে, গতিকে তৃতীয় ৰেখাই "
      "আগৰ 4 ত 3 যোগ কৰে: 4 + 3 = 7, বিকল্প D।"),
 103: ("Each number is double the one before it, so the term after 16 is 16 × 2 = 32, option C. The other options are other "
      "quantities of this row: 24 adds 8 instead of doubling, 30 adds 14, and 36 adds 20.",
      "প্ৰতিটো সংখ্যা আগৰটোৰ দুগুণ, গতিকে 16 ৰ পিছৰ পদ 16 × 2 = 32, বিকল্প C। আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: 24 "
      "দুগুণ নকৰি 8 যোগ, 30 ত 14 যোগ, আৰু 36 ত 20 যোগ।"),
 104: ("A sphere is curved everywhere, so it has no vertex at all, option D. A cube has 8 vertices, a cone 1 and a cylinder "
      "none but it does have two flat faces and edges.",
      "গোলক চাৰিওফালে বক্ৰ, গতিকে একো শীৰ্ষবিন্দু নাই, বিকল্প D। ঘনকৰ 8 টা শীৰ্ষবিন্দু, শংকুৰ 1, আৰু চিলিণ্ডাৰৰ নাই কিন্তু "
      "দুখন সমতল পিঠি আৰু ধাৰ আছে।"),
}



AS_DESC = {
    'the water image, flipped top to bottom': 'পানীৰ প্ৰতিবিম্ব, ওপৰ-তল ওলোটা',
    'the mirror image, flipped left to right': 'দাপোণৰ প্ৰতিবিম্ব, বাওঁ-সোঁ ওলোটা',
    'the figure unchanged': 'চিত্ৰটো অপৰিৱৰ্তিত',
    'with a circle': 'বৃত্তসহ',
    'no circle': 'বৃত্ত নাই',
    'shaded': 'ৰঙিন',
    'open': 'খোলা',
    'the vertical flip': 'উল্লম্ব প্ৰতিফলন',
    'the horizontal flip': 'অনুভূমিক প্ৰতিফলন',
}


def as_desc(feat):
    if feat in AS_DESC:
        return AS_DESC[feat]
    m = re.match(r'the figure at (\d+) degrees(.*)', feat)
    if m:
        tail = ', শৃংখলাত থকা এটা চিত্ৰৰ পুনৰাবৃত্তি' if 'repeats' in feat else ''
        return 'চিত্ৰটো %s ডিগ্ৰীত%s' % (m.group(1), tail)
    m = re.match(r'(\d+) dots', feat)
    if m:
        return '%s টা বিন্দু' % m.group(1)
    m = re.match(r'(\d+) sides', feat)
    if m:
        return '%s টা বাহু' % m.group(1)
    return '%s' % feat


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        stem = q['q']['en'].lower()
        K = LETTER[q['correct']]
        m = re.search(r'\b(arrow|flag|t-shape|f-shape|pentagon|star|hexagon|triangle|square|figure)\b', stem)
        shape = m.group(1) if m else 'figure'
        if i in FACTS:
            q['explanation'] = {'en': FACTS[i][0], 'as': FACTS[i][1]}
            continue
        opts = q['options']
        series = rots(q['fig'])
        if 'water image' in stem:
            feats = ['the vertical flip' if flip(o['fig']) == 'v' else option_desc(o, [], None) for o in opts]
            en = ('A water image of the %s is that %s reflected in a horizontal line: the top and bottom swap and the left '
                  'and right stay where they are. Only option %s is that reflection, so it is the answer.' % (shape, shape, K))
            as_ = ('পানীৰ প্ৰতিবিম্ব অনুভূমিক ৰেখাত প্ৰতিফলন: ওপৰ-তল সলনি হয় আৰু বাওঁ-সোঁ একে থাকে। কেৱল বিকল্প %s '
                   'তেই সেই প্ৰতিফলন আছে, সেয়ে সেয়াই উত্তৰ।' % K)
        elif 'mirror image' in stem:
            feats = ['the horizontal flip' if flip(o['fig']) == 'h' else option_desc(o, [], None) for o in opts]
            en = ('A vertical mirror reverses the %s left to right and leaves the top and bottom alone. Only option %s is '
                  'that reflection, so it is the answer.' % (shape, K))
            as_ = ('উল্লম্ব দাপোণে চিত্ৰক বাওঁ-সোঁ ওলোটা কৰে আৰু ওপৰ-তল একে ৰাখে। কেৱল বিকল্প %s তেই সেই প্ৰতিফলন '
                   'আছে, সেয়ে সেয়াই উত্তৰ।' % K)
        elif 'rotated through' in stem or 'turned through' in stem:
            deg = int(re.search(r'(180|270|90)', stem).group(1))
            feats = [option_desc(o, series, deg) for o in opts]
            en = ('A turn of the %s through %d degrees carries its top round to the position %d degrees away, so the answer '
                  'is the option that shows exactly that turn, option %s.' % (shape, deg, deg, K))
            as_ = ('%d ডিগ্ৰী ঘূৰালে চিত্ৰৰ ওপৰৰ অংশ %d ডিগ্ৰী আঁতৰৰ অৱস্থানলৈ যায়, গতিকে উত্তৰ সেই ঘূৰণটো দেখুওৱা '
                   'বিকল্প, বিকল্প %s।' % (deg, deg, K))
        elif 'analogy' in stem:
            feats = [option_desc(o, series, None) for o in opts]
            en = ('The pair sets the rule: the second %s is the first turned a quarter turn clockwise. The third %s must '
                  'therefore be turned the same quarter turn, which gives option %s.' % (shape, shape, K))
            as_ = ('যোৰটোৱে নিয়ম দিয়ে: দ্বিতীয় চিত্ৰ প্ৰথমটোক ঘড়ীৰ দিশে চতুৰ্থাংশ ঘূৰাই পোৱা। গতিকে তৃতীয় চিত্ৰটোক '
                   'একে চতুৰ্থাংশ ঘূৰালে বিকল্প %s পোৱা যায়।' % K)
        elif 'comes next' in stem or 'continues the series' in stem:
            if series:
                step = series[1] - series[0]
                expect = (series[-1] + step) % 360
                feats = [option_desc(o, series, expect) for o in opts]
                en = ('The %s turns %d degrees clockwise at every step, and the series already runs %s, so the next figure '
                      'is %d + %d = %d degrees, option %s.'
                      % (shape, step, ', '.join('%d°' % r for r in series), series[-1], step, expect, K))
                as_ = ('প্ৰতিটো খোজত চিত্ৰ %d ডিগ্ৰী ঘড়ীৰ দিশে ঘূৰে, আৰু শৃংখলাটোত ইতিমধ্যে %s আছে, গতিকে পৰৱৰ্তী '
                       'চিত্ৰ %d + %d = %d ডিগ্ৰী, বিকল্প %s।'
                       % (step, ', '.join('%d°' % r for r in series), series[-1], step, expect, K))
            else:
                counts = [circles(x) for x in re.findall(r'<svg.*?</svg>', q['fig'], re.S)]
                expect = counts[-1] + 1
                feats = ['%d dots' % circles(o['fig']) for o in opts]
                en = ('Each %s carries one dot more than the one before, and the series shows %s dots, so the next figure '
                      'has %d, option %s.' % (shape, ', '.join(map(str, counts)), expect, K))
                as_ = ('প্ৰতিটো চিত্ৰত আগৰটোতকৈ এটা বিন্দু বেছি, আৰু শৃংখলাটোত %s টা বিন্দু আছে, গতিকে পৰৱৰ্তী চিত্ৰত '
                       '%d টা, বিকল্প %s।' % (', '.join(map(str, counts)), expect, K))
        elif 'odd one out' in stem:
            sd = [sides(o['fig'])[0] if sides(o['fig']) else 0 for o in opts]
            run = sorted(sd[j] for j in range(4) if j != q['correct'])
            en = ('The other three figures have %d, %d and %d sides, which are consecutive, while option %s has %d sides '
                  'and falls outside that run, so it is the odd one out.'
                  % (run[0], run[1], run[2], K, sd[q['correct']]))
            as_ = ('আন তিনিটা চিত্ৰত ক্ৰমে %d, %d আৰু %d টা বাহু, যিবোৰ ক্ৰমিক, কিন্তু বিকল্প %s ত %d টা বাহু, যি সেই '
                   'শাৰীৰ বাহিৰত, সেয়ে সেয়াই বেলেগ।' % (run[0], run[1], run[2], K, sd[q['correct']]))
            feats = ['%d sides' % s for s in sd]
        elif 'does not belong' in stem:
            counts = [(sides(o['fig']) or [0])[0] for o in opts]
            en = ('Three options carry a small circle inside the outline and one does not; the four figures have %s sides, '
                  'and the one without the circle is option %s, so it does not belong with the other three.'
                  % (', '.join(map(str, counts)), K))
            as_ = ('তিনিটা বিকল্পত বাহুৰ ভিতৰত এটা সৰু বৃত্ত আছে আৰু এটাত নাই; বৃত্ত নথকা চিত্ৰটো বিকল্প %s, সেয়ে সেয়াই '
                   'আন তিনিটাৰ লগত নিমিলে।' % K)
            feats = ['with a circle' if circles(o['fig']) else 'no circle' for o in opts]
        elif 'shaded' in stem:
            nkey = (sides(opts[q['correct']]['fig']) or [0])[0]
            en = ('Three of the four figures have their inner shape shaded and one is left open; the open figure is option '
                  '%s, the one with %d sides, so it is the different one.' % (K, nkey))
            as_ = ('চাৰিখনৰ তিনিৰ ভিতৰৰ আকৃতি ৰঙিন আৰু এখন খোলা; খোলা চিত্ৰখন বিকল্প %s, সেয়ে সেয়াই বেলেগ।' % K)
            feats = ['shaded' if shaded(o['fig']) else 'open' for o in opts]
        elif 'hidden' in stem:
            en = ('The square with both diagonals and the midline drawn across it contains the quadrant square from the top '
                  'left corner to the centre, which has four sides, option %s.' % K)
            as_ = ('দুয়ো কৰ্ণ আৰু মাজৰ ৰেখা টনা বৰ্গটোত ওপৰ-বাওঁ চুকৰ পৰা কেন্দ্ৰলৈকে এটা চাৰিবাহু বৰ্গ লুকাই আছে, বিকল্প %s।' % K)
            feats = ['%d sides' % (sides(o['fig'])[0] if sides(o['fig']) else 0) for o in opts]
        elif 'die' in stem:
            if 'two views' in stem:
                face = int(re.search(r'show (\d)', stem).group(1))
                seen = re.findall(r'(\d), (\d), (\d) and then (\d), (\d), (\d)', stem)
                others = sorted({int(x) for x in seen[0]} - {face}) if seen else []
                en = ('The face showing %d appears in both views, and the numbers it touches are %s, which is four of the '
                      'other five numbers. Only %d is left, so %d must be on the opposite face, option %s.'
                      % (face, ', '.join(map(str, others)), 7 - face, 7 - face, K))
                as_ = ('প্ৰথম দৃশ্যই দেখুৱায় যে সংখ্যাটোৱে সেই পিঠিৰ আন দুটা সংখ্যাক স্পৰ্শ কৰে, আৰু দ্বিতীয় দৃশ্যই তাক '
                       'স্পৰ্শ কৰা আৰু দুটা যোগ কৰে, গতিকে চাৰিটা সংখ্যাই স্পৰ্শ কৰে আৰু কেৱল ষষ্ঠটো বিপৰীত হ\'ব পাৰে, '
                       'বিকল্প %s।' % K)
            else:
                n = int(re.search(r'(?:showing|face with) (\d)', stem).group(1))
                lead = ('The die drawn in the figure is a standard one, so the two faces it shows are opposite each other '
                        'when their numbers add to seven: the face opposite %d is 7 − %d = %d, option %s.'
                        if 'figure shows' in stem else
                        'On a plain standard die the faces in opposite positions always add up to seven, so the face '
                        'opposite the %d is 7 − %d = %d, option %s.')
                en = lead % (n, n, 7 - n, K)
                as_ = ('প্ৰামাণ্য লুডুত বিপৰীত পিঠিৰ সংখ্যাৰ যোগফল সাত, গতিকে %d ৰ বিপৰীত পিঠিত 7 − %d = %d, বিকল্প %s.'
                       % (n, n, 7 - n, K))
            feats = [o['en'] for o in opts]
        elif 'how many' in stem:
            n = int(opts[q['correct']]['en'])
            kind = 'squares' if 'square' in stem else ('rectangles' if 'rectangle' in stem else 'triangles')
            en = ('Counting by size in the grid, the figure holds %d %s: the small cells first, then every larger %s the '
                  'lines complete, option %s.' % (n, kind, kind[:-1], K))
            as_ = ('গ্ৰিডত আকাৰ অনুসৰি গণনা কৰিলে চিত্ৰটোত %d টা %s আছে: প্ৰথমে সৰু কোঠাবোৰ, তাৰ পিছত ৰেখাই সম্পূৰ্ণ '
                   'কৰা ডাঙৰবোৰ, বিকল্প %s।' % (n, 'বৰ্গ' if kind == 'squares' else ('আয়ত' if kind == 'rectangles' else 'ত্ৰিভুজ'), K))
            feats = [o['en'] for o in opts]
        else:
            en = 'The answer is option %s.' % K
            as_ = 'উত্তৰটো বিকল্প %s।' % K
            feats = [o['en'] for o in opts]
        tail_en = ', '.join('option %s shows %s' % (LETTER[j], feats[j]) for j in range(4) if j != q['correct'])
        tail_as = ', '.join('বিকল্প %s ত %s' % (LETTER[j], as_desc(feats[j])) for j in range(4) if j != q['correct'])
        q['explanation'] = {
            'en': en + ' The other options are other quantities of this row: %s.' % tail_en,
            'as': as_ + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % tail_as,
        }
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main('--write' in sys.argv)

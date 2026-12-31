"""Write the explanations of the figure-series file from the rule each row's own figures carry.

The rule and the fourth figure are computed from the SVG transforms, so the text quotes the
rotations, corner positions and side counts that are actually printed in that row, and names
what each wrong option shows instead. Five rows carry no figure and are written by hand.
"""
import json
import sys

sys.path.insert(0, 'audit')
import fig_series as F

P = 'data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/figure-series/question-001.json'
LETTER = 'ABCD'
CORNER_NAME_EN = ['top right', 'bottom right', 'bottom left', 'top left']
CORNER_NAME_AS = ['ওপৰ সোঁ', 'তল সোঁ', 'তল বাও', 'ওপৰ বাও']


def corners_index(pt):
    return F.CORNERS.index(pt)


def describe(f):
    """a short phrase for one figure"""
    return f


def opt_name(o):
    """what one option shows, for the rows where the shape itself is the material"""
    bits = []
    bits.append('shaded shape' if o['fill'] != 'none' else 'unshaded shape')
    if o['base'][0] == 'poly':
        bits.append('with %d sides' % o['base'][1])
    if o['rot']:
        bits.append('turned %g degrees' % o['rot'])
    return ' '.join(bits)


def opt_name_as(o):
    bits = ['ৰঙিন আকৃতি' if o['fill'] != 'none' else 'বেৰঙা আকৃতি']
    if o['base'][0] == 'poly':
        bits.append('%d বাহুৰ' % o['base'][1])
    if o['rot']:
        bits.append('%g ডিগ্ৰী ঘূৰোৱা' % o['rot'])
    return ' '.join(bits)


def shape_name(o):
    if o['base'][0] == 'circle':
        return 'circle'
    return '%d-sided' % o['base'][1]


def shape_name_as(o):
    if o['base'][0] == 'circle':
        return 'বৃত্ত'
    return '%d বাহুৰ' % o['base'][1]


def rule_text(series, rule_name, want, opts, key):
    """(english, assamese) for a figure row, quoting the values this row actually prints"""
    a, b, c = series
    if rule_name.startswith('turns'):
        step = float(rule_name.split()[1])
        turn_en = 'clockwise' if (step % 360) < 180 else 'anticlockwise'
        turn_as = 'সোঁফালে' if (step % 360) < 180 else 'বাওঁফালে'
        others = ', '.join('%s at %g degrees' % (LETTER[j], o['rot'])
                           for j, o in enumerate(opts) if j != key)
        others_as = ', '.join('%s %g ডিগ্ৰীত' % (LETTER[j], o['rot'])
                              for j, o in enumerate(opts) if j != key)
        en = ('The same %s figure turns %g degrees %s at every step, standing at %g, %g and %g degrees. '
              'The fourth figure must stand at %g degrees, which is option %s, while %s sit at other angles '
              'and break the step.'
              % (shape_name(a), step, turn_en, a['rot'], b['rot'], c['rot'], want['rot'], LETTER[key], others))
        as_ = ("একেই %s আকৃতিয়ে প্ৰতি পদক্ষেপে %g ডিগ্ৰী %s ঘূৰে, %g, %g আৰু %g ডিগ্ৰীত থিয় হৈ। "
               "চতুৰ্থ চিত্ৰখন %g ডিগ্ৰীত থিয় হব লাগিব, যি বিকল্প %s, আনহাতে %s আন কোণত আছে আৰু পদক্ষেপ ভাঙে।"
               % (shape_name_as(a), step, turn_as, a['rot'], b['rot'], c['rot'], want['rot'], LETTER[key],
                  others_as))
        return en, as_
    if rule_name.startswith('the dot'):
        seq = ', '.join(CORNER_NAME_EN[corners_index(x['dot'])] for x in series)
        seq_as = ', '.join(CORNER_NAME_AS[corners_index(x['dot'])] for x in series)
        others = ', '.join('%s at the %s' % (LETTER[j], CORNER_NAME_EN[corners_index(o['dot'])])
                           for j, o in enumerate(opts) if j != key)
        others_as = ', '.join('%s এ %s কোণত' % (LETTER[j], CORNER_NAME_AS[corners_index(o['dot'])])
                              for j, o in enumerate(opts) if j != key)
        en = ('The %s outline never moves and only the dot travels, walking one corner round at every step from '
              'the %s. The fourth figure must carry the dot at the %s, which is option %s, while %s leave it on '
              'corners the walk has already left behind.'
              % (shape_name(a), seq, CORNER_NAME_EN[corners_index(want['dot'])], LETTER[key], others))
        as_ = ("%s বাহ্যৰেখা কেতিয়াও নচৰে, কেৱল টোপালটো ঘূৰে, প্ৰতি পদক্ষেপে এটা কোণ আগবাঢ়ি %s ৰ পৰা। "
               "চতুৰ্থ চিত্ৰত টোপালটো %s কোণত থাকিব লাগিব, যি বিকল্প %s, আনহাতে %s য়ে টোপালটো ইতিমধ্যে এৰি "
               "অহা কোণত ৰাখে।"
               % (shape_name_as(a), seq_as, CORNER_NAME_AS[corners_index(want['dot'])], LETTER[key], others_as))
        return en, as_
    if rule_name.startswith('the shading'):
        fills = ['shaded' if x['fill'] != 'none' else 'unshaded' for x in series]
        fills_as = ['ৰঙিন' if x['fill'] != 'none' else 'বেৰঙা' for x in series]
        others = ', '.join('%s is %s' % (LETTER[j], 'shaded' if o['fill'] != 'none' else 'unshaded')
                           for j, o in enumerate(opts) if j != key)
        others_as = ', '.join('%s %s' % (LETTER[j], 'ৰঙিন' if o['fill'] != 'none' else 'বেৰঙা')
                              for j, o in enumerate(opts) if j != key)
        en = ('The %s outline and its %g degree turn never change, but the fill flips at every step: %s, %s and '
              '%s. The fourth figure must be %s, which is option %s, while %s carry the other fill or another '
              'shape.'
              % (shape_name(a), a['rot'], fills[0], fills[1], fills[2],
                 'shaded' if want['fill'] != 'none' else 'unshaded', LETTER[key], others))
        as_ = ("%s বাহ্যৰেখা আৰু তাৰ %g ডিগ্ৰীৰ ঘূৰ্ণন কেতিয়াও নসলনি, কিন্তু ৰং প্ৰতি পদক্ষেপে সলনি হয়: %s, "
               "%s আৰু %s। চতুৰ্থ চিত্ৰখন %s হব লাগিব, যি বিকল্প %s, আনহাতে %s য়ে আন ৰং বা আন আকৃতি বহন কৰে।"
               % (shape_name_as(a), a['rot'], fills_as[0], fills_as[1], fills_as[2],
                  'ৰঙিন' if want['fill'] != 'none' else 'বেৰঙা', LETTER[key], others_as))
        return en, as_
    if rule_name.startswith('one more side'):
        sides = [x['base'][1] for x in series]
        others = ', '.join('%s has %d' % (LETTER[j], o['base'][1])
                           for j, o in enumerate(opts) if j != key)
        others_as = ', '.join('%s ত %d' % (LETTER[j], o['base'][1])
                              for j, o in enumerate(opts) if j != key)
        en = ('The polygon gains one side at every step, running %d, %d and %d sides with the same %g degree '
              'turn. The fourth figure needs %d sides, which is option %s, while %s lie outside the count.'
              % (sides[0], sides[1], sides[2], a['rot'], want['base'][1], LETTER[key], others))
        as_ = ("বহুভুজে প্ৰতি পদক্ষেপে এটা বাহু বঢ়ায়, %d, %d আৰু %d বাহু, একেই %g ডিগ্ৰী ঘূৰ্ণনৰ সৈতে। "
               "চতুৰ্থ চিত্ৰত %d বাহু লাগিব, যি বিকল্প %s, আনহাতে %s হিচাপৰ বাহিৰত।"
               % (sides[0], sides[1], sides[2], a['rot'], want['base'][1], LETTER[key], others_as))
        return en, as_
    others = ', '.join('%s shows the %s' % (LETTER[j], opt_name(o))
                       for j, o in enumerate(opts) if j != key)
    others_as = ', '.join('%s এ %s দেখুৱায়' % (LETTER[j], opt_name_as(o))
                          for j, o in enumerate(opts) if j != key)
    en = ('The first and the third figure are identical, a %s %s shape at %g degrees, so the series repeats one '
          'figure and then the other. The fourth must be the second figure again, which is option %s, while %s '
          'break that alternation.'
          % (shape_name(a), 'shaded' if a['fill'] != 'none' else 'unshaded', a['rot'], LETTER[key], others))
    as_ = ("প্ৰথম আৰু তৃতীয় চিত্ৰ একেই, %g ডিগ্ৰীত এটা %s %s আকৃতি, গতিকে শৃংখলাটোৱে এখন চিত্ৰ তাৰ পিছত "
           "আনখনৰ পুনৰাবৃত্তি কৰে। চতুৰ্থখন দ্বিতীয় চিত্ৰখনেই হব লাগিব, যি বিকল্প %s, আনহাতে %s য়ে এই "
           "পৰ্যায়ক্ৰম ভাঙে।"
           % (a['rot'], shape_name_as(a), 'ৰঙিন' if a['fill'] != 'none' else 'বেৰঙা', LETTER[key], others_as))
    return en, as_


HAND = {
    96: ("A quarter turn to the right takes every vertical line to the horizontal position and every horizontal "
         "line to the vertical, so a vertical line ends up horizontal. It cannot stay vertical, a line has no "
         "single point to collapse into, and the diagonal position needs a turn of forty-five degrees, not "
         "ninety. Check: ninety degrees clockwise turns a vertical line horizontal.",
         "সোঁফালে চাৰি ভাগৰ এভাগ ঘূৰ্ণনে প্ৰতিটো উলম্ব ৰেখাক অনুভূমিক স্থানলৈ আৰু প্ৰতিটো অনুভূমিক ৰেখাক উলম্বলৈ "
         "লৈ যায়, গতিকে উলম্ব ৰেখা অনুভূমিক হয়। ই উলম্ব হৈ নাথাকে, ৰেখাৰ এটা বিন্দু নাই যাত লীন হ'ব, আৰু কৰ্ণ "
         "অৱস্থানৰ বাবে পঞ্চল্লিশ ডিগ্ৰী ঘূৰ্ণন লাগে, নব্বৈ নহয়। পৰীক্ষা: নব্বৈ ডিগ্ৰী সোঁফালে ঘূৰালে উলম্ব "
         "ৰেখা অনুভূমিক হয়।"),
    97: ("The count of shaded squares rises by one at each step, one, then two, then three, and the grid has "
         "four cells in all, so the fourth figure fills every cell and shows four shaded squares. Zero would "
         "empty the grid again, two would step backwards, and five is impossible because a two by two grid has "
         "only four cells. Check: one, two, three, four shaded in a two by two grid.",
         "ৰঙিন ঘৰৰ সংখ্যা প্ৰতি পদক্ষেপে এটা বাঢ়ে, এক, তাৰ পিছত দুই, তাৰ পিছত তিন, আৰু গ্ৰিডত মুঠ চাৰিটা "
         "ঘৰ, গতিকে চতুৰ্থ চিত্ৰত সকলো ঘৰ ভৰি চাৰিটা ৰঙিন ঘৰ দেখুৱাব। শূন্যই গ্ৰিড পুনৰ ৰিক্ত কৰিব, দুইয়ে পিছলৈ "
         "যাব, আৰু পাঁচ অসম্ভৱ কাৰণ দুই-গুণ-দুই গ্ৰিডত মাত্ৰ চাৰিটা ঘৰ। পৰীক্ষা: এক, দুই, তিন, চাৰি ৰঙিন।"),
    98: ("The arrow steps a quarter turn clockwise each time: north to east, east to south, so the next step "
         "carries it from south to west. North and east are positions the series has already passed, and south "
         "is where it stands now, so only west continues the turn. "
         "Check: north, east, south, west, a quarter turn clockwise each time.",
         "কাঁড়ডালে প্ৰতিবাৰে সোঁফালে চাৰি ভাগৰ এভাগ ঘূৰে: উত্তৰৰ পৰা পূব, পূবৰ পৰা দক্ষিণ, গতিকে পৰৱৰ্তী "
         "পদক্ষেপে ইয়াক দক্ষিণৰ পৰা পশ্চিমলৈ লৈ যায়। উত্তৰ আৰু পূবে শৃংখলাই ইতিমধ্যে পাৰ হোৱা স্থান, আৰু দক্ষিণ "
         "এতিয়াৰ স্থান, গতিকে কেৱল পশ্চিমে ঘূৰ্ণন আগবঢ়ায়। পৰীক্ষা: উত্তৰ, পূব, দক্ষিণ, পশ্চিম।"),
    99: ("A full turn of three hundred and sixty degrees brings every point of the figure back to where it "
         "started, so the result is the original figure itself. A mirror image needs a reflection, a water image "
         "needs a flip across a horizontal axis, and the size never changes under rotation. "
         "Check: three hundred and sixty degrees returns the original figure.",
         "তিনিশ ষাঠি ডিগ্ৰীৰ পূৰ্ণ ঘূৰ্ণনে চিত্ৰৰ প্ৰতিটো বিন্দুক আৰম্ভণিৰ ঠাইলৈ ঘূৰাই আনে, গতিকে ফল মূল চিত্ৰখনেই। "
         "প্ৰতিবিম্বৰ বাবে প্ৰতিফলন লাগে, জল প্ৰতিবিম্বৰ বাবে অনুভূমিক অক্ষৰ ওপৰেৰে ওলোটাই দিব লাগে, আৰু ঘূৰ্ণনত "
         "আকাৰ কেতিয়াও নসলনি। পৰীক্ষা: তিনিশ ষাঠি ডিগ্ৰীয়ে মূল চিত্ৰ ঘূৰাই আনে।"),
    100: ("A turn inside the plane changes only the direction the sides face, never their lengths or the right "
          "angles between them, so the shape stays a rectangle. It becomes a square only if the sides were "
          "already equal, a circle needs curved sides, and a triangle needs one side fewer. "
          "Check: a rectangle turned ninety degrees in its own plane stays a rectangle.",
          "সমতলৰ ভিতৰত ঘূৰ্ণনে কেৱল বাহুবোৰে চোৱা দিশ সলায়, কেতিয়াও দৈৰ্ঘ্য বা মাজৰ সমকোণ নসলায়, গতিকে আকৃতি "
          "আয়তেই থাকে। বাহুবোৰ আগৰে পৰা সমান হ'লেহে ই বৰ্গ হয়, বৃত্তৰ বাবে বক্ৰ বাহু লাগে, আৰু ত্ৰিভুজৰ বাবে "
          "এটা বাহু কম লাগে। পৰীক্ষা: আয়তক নিজ সমতলত নব্বৈ ডিগ্ৰী ঘূৰালে আয়তেই থাকে।"),
}


def main():
    d = json.load(open(P, encoding='utf8'))
    qs = d['questions'] if isinstance(d, dict) else d
    written = 0
    for i, q in enumerate(qs):
        if i in HAND:
            en, as_ = HAND[i]
        else:
            res, err = F.solve(q)
            if err:
                raise SystemExit('row %d unsolved: %s' % (i, err))
            name, key = res
            series = F.figures(q['fig'])
            want = [r[1] for r in F.rules(series) if r[0] == name][0]
            opts = [F.figures(o['fig'])[0] for o in q['options']]
            en, as_ = rule_text(series, name, want, opts, key)
        q['explanation'] = {'en': en.strip(), 'as': as_.strip()}
        written += 1
    sys.path.insert(0, 'audit')
    import render
    render.save(P, d)
    print('rows', written)


if __name__ == '__main__':
    main()

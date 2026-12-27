"""Batch 1064: repair the venn-diagrams bank - key moves, stem term swaps and rebuilt explanations."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1064')
import render
from lex import AS_NEW, STEM_SWAP, INNER

F = ('data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/venn-diagrams/'
     'question-001.json')
INNER_TEXT = 'One circle inside another, and the third overlaps the inner circle'
FAMILY = [(0, 9), (10, 19), (20, 29), (30, 49), (50, 59), (60, 69), (70, 79), (80, 89), (90, 99)]
KEYPLAY = ['Three separate circles', 'Three circles one inside another',
           'One circle inside another, and the third separate',
           'One circle inside another, and the third overlaps the inner circle',
           'Two separate circles inside a third circle', 'Two overlapping circles inside a third circle',
           'Two overlapping circles and one separate', 'Three mutually overlapping circles',
           'One circle overlaps each of two separate circles']


def family(i):
    return next(n for n, (a, b) in enumerate(FAMILY) if a <= i <= b)


def triple(stem):
    m = re.search(r'represents (.+?)\?', stem)
    body = m.group(1)
    a, rest = body.split(', ', 1)
    b, c = rest.rsplit(' and ', 1)
    return a, b, c


def as_terms(stem_as):
    body = stem_as.split(' মাজৰ সম্পৰ্ক')[0]
    first, rest = body.split(', ', 1)
    b, c = rest.split(' আৰু ', 1)
    return first, b, c.rstrip('ৰ')


def explain(i, t, ta):
    """t: three English terms, ta: three Assamese terms."""
    x, y, z = t
    xa, ya, za = ta
    f = family(i)
    if f == 0:
        en = ('%s, %s and %s share no member: nothing in %s is in %s, nothing in %s is in %s and nothing in %s is in %s. Three groups that never '
              'share a member are drawn as three circles that do not touch. Any option that nests or overlaps them '
              'would put one member in two of the groups at once. Check: "Three separate circles."'
              % (x, y, z, x, y, y, z, z, x))
        as_ = ('%s, %s আৰু %sৰ মাজত এটাও সদস্য সাধাৰণ নহয়: কোনো %s %s নহয়, কোনো %s %s নহয় আৰু কোনো %s %s নহয়। '
               'এনেকুৱা তিনিটা দল তিনিটা পৃথক বৃত্তৰে দেখুওৱা হয়। কোনো সদস্যক দুটা দলত একেলগে ৰখা বিকল্পই ভুল। '
               'পৰীক্ষা: "তিনিটা পৃথক বৃত্ত"।' % (xa, ya, za, xa, ya, ya, za, za, xa))
    elif f == 1:
        en = ('All %s are %s and all %s are %s, so the first group sits inside the second and the second inside '
              'the third. The reverse fails — not all %s are %s — so the three are not one single circle but '
              'three circles one inside the next. Check: "Three circles one inside another."' % (x, y, y, z, z, y))
        as_ = ('প্ৰতিটো %s %s, আৰু প্ৰতিটো %s %s, সেয়ে প্ৰথম দল দ্বিতীয়টোৰ ভিতৰত আৰু দ্বিতীয়টো তৃতীয়টোৰ ভিতৰত পৰে। '
               'ওলোটা সত্য নহয় — প্ৰতিটো %s %s নহ’বও পাৰে — সেয়ে তিনিটা বৃত্ত এটাৰ ভিতৰত আনটো হিচাপে আঁকা হয়। '
               'পৰীক্ষা: "এটাৰ ভিতৰত আনটো এনেদৰে তিনিটা বৃত্ত"।' % (xa, ya, ya, za, za, ya))
    elif f == 2:
        en = ('All %s are %s, so that pair becomes one circle drawn inside the other. %s shares no member with '
              'either of them, so its circle has to stand apart instead of touching the nested pair. '
              'Check: "One circle inside another, and the third separate."' % (x, y, z))
        as_ = ('প্ৰতিটো %s %s, সেয়ে সেই যোৰ এটা বৃত্ত আনটোৰ ভিতৰত আঁকা হয়। %sৰ লগত সেই দুয়োটাৰে এটাও সদস্য '
               'সাধাৰণ নহয়, সেয়ে তাৰ বৃত্তই পৃথক হৈ ৰয়। পৰীক্ষা: "এটা বৃত্ত আনটোৰ ভিতৰত, তৃতীয়টো পৃথক"।'
               % (xa, ya, za))
    elif f == 3:
        inner, outer, third, ex_en, ex_as = INNER[i]
        en = ('All %s are %s, so that pair nests into one circle inside another. The third class, %s, also reaches '
              'into the inner circle — %s — so its circle crosses the inner circle, not just the outer one. '
              'Check: "One circle inside another, and the third overlaps the inner circle."' % (x, y, z, ex_en))
        as_ = ('প্ৰতিটো %s %s, সেয়ে সেই যোৰ এটা বৃত্তৰ ভিতৰত আনটো হিচাপে পৰে। %s এনে এটা শ্ৰেণী যি ভিতৰৰ বৃত্তটোলৈকো '
               'আগবাঢ়ে — %s — সেয়ে তাৰ বৃত্তই ভিতৰৰ বৃত্তটোও কটাকটি কৰে, কেৱল বাহিৰটো নহয়। '
               'পৰীক্ষা: "এটা বৃত্ত আনটোৰ ভিতৰত, তৃতীয়টো ভিতৰৰ বৃত্তটোৰ সৈতে কটাকটি কৰে"।' % (xa, ya, za, ex_as))
    elif f == 4:
        en = ('All %s are %s and all %s are %s, while nothing in %s is in %s, so both small groups lie inside the third '
              'circle and their two circles do not touch. Check: "Two separate circles inside a third circle."'
              % (x, z, y, z, x, y))
        as_ = ('প্ৰতিটো %s %s আৰু প্ৰতিটো %s %s, কিন্তু কোনো %s %s নহয়, সেয়ে সৰু দুয়োটা দল তৃতীয় বৃত্তটোৰ ভিতৰত '
               'আৰু সিহঁতৰ দুটা বৃত্তে ইটোৱে সিটোক নুচুৱে। পৰীক্ষা: "তৃতীয় এটা বৃত্তৰ ভিতৰত দুটা পৃথক বৃত্ত"।'
               % (xa, za, ya, za, xa, ya))
    elif f == 5:
        en = ('Some %s are %s and some are not, and both groups lie inside %s, so the two circles partly overlap and '
              'the whole pair sits inside the third circle. Check: "Two overlapping circles inside a third circle."'
              % (x, y, z))
        as_ = ('কিছু %s %s আৰু কিছু নহয়, আৰু দুয়োটা দল %sৰ ভিতৰত, সেয়ে দুটা বৃত্ত আংশিক কটাকটি কৰি তৃতীয় বৃত্তটোৰ '
               'ভিতৰত থাকে। পৰীক্ষা: "তৃতীয় এটা বৃত্তৰ ভিতৰত দুটা কটাকটি কৰা বৃত্ত"।' % (xa, ya, za))
    elif f == 6:
        en = ('Some %s are %s and some are not, so those two circles partly overlap, while %s has nothing in common '
              'with either of them and stands as a separate circle. Check: "Two overlapping circles and one '
              'separate."' % (x, y, z))
        as_ = ('কিছু %s %s আৰু কিছু নহয়, সেয়ে সেই দুটা বৃত্ত আংশিক কটাকটি কৰে, আনহাতে %sৰ লগত দুয়োটাৰে একো '
               'সাধাৰণ নাই, সেয়ে সি পৃথক বৃত্ত হৈ ৰয়। পৰীক্ষা: "দুটা কটাকটি কৰা বৃত্ত আৰু এটা পৃথক"।' % (xa, ya, za))
    elif f == 7:
        en = ('Each pair of these three groups shares members — some %s are %s, some %s are %s and some %s are %s — '
              'and none of the three sits inside another, so all three circles cross one another. '
              'Check: "Three mutually overlapping circles."' % (x, y, x, z, y, z))
        as_ = ('এই তিনিওটা দলৰ প্ৰতিটো যোৰে সদস্য ভাগ কৰে — কিছু %s %s, কিছু %s %s আৰু কিছু %s %s — আৰু তিনিওটাৰ '
               'এটাও আনটোৰ ভিতৰত নপৰে, সেয়ে তিনিওটা বৃত্ত পৰস্পৰ কটাকটি কৰে। '
               'পৰীক্ষা: "তিনিওটা পৰস্পৰ কটাকটি কৰা বৃত্ত"।' % (xa, ya, xa, za, ya, za))
    else:
        en = ('Nothing in %s is in %s and neither of those two groups overlaps the other, but every member of %s belongs to one of them, so the %s '
              'circle cuts across both separate circles. Check: "One circle overlaps each of two separate circles."'
              % (x, y, x, x))
        as_ = ('কোনো %s %s নহয় আৰু সিহঁতৰ এটাও %s নহয়, কিন্তু প্ৰতিটো %s এই দুয়োটা দলৰ এটাত পৰে, সেয়ে %sৰ '
               'বৃত্তই পৃথক দুয়োটা বৃত্ত কটাকটি কৰে। পৰীক্ষা: "এটা বৃত্তই পৃথক দুটা বৃত্তৰ প্ৰতিটোকে কটাকটি কৰে"।'
               % (xa, ya, za, xa, xa))
    return en, as_


def main():
    qs = json.load(open(F, encoding='utf8'))
    en2as = {}
    for q in qs:
        t, ta = triple(q['q']['en']), as_terms(q['q']['as'])
        for a, b in zip(t, ta):
            en2as.setdefault(a, b)
    en2as.update(AS_NEW)
    changed_stem = 0
    moved = 0
    for i, q in enumerate(qs):
        t = list(triple(q['q']['en']))
        ta = list(as_terms(q['q']['as']))
        if i in STEM_SWAP:
            old, new = STEM_SWAP[i]
            if old in t:  # idempotent: a second run finds the replacement already in place
                j = t.index(old)
                t[j] = new
                ta[j] = en2as[new]
            q['q']['en'] = 'Which relationship best represents %s, %s and %s?' % tuple(t)
            q['q']['as'] = '%s, %s আৰু %sৰ মাজৰ সম্পৰ্ক কোনটোৱে সঠিকভাৱে দেখুৱায়?' % tuple(ta)
            changed_stem += 1
        if i in range(30, 40):
            idx = [j for j, o in enumerate(q['options']) if o['en'] == INNER_TEXT]
            assert len(idx) == 1, (i, idx)
            if q['correct'] != idx[0]:
                q['correct'] = idx[0]
                moved += 1
        en, as_ = explain(i, t, ta)
        q['explanation'] = {'en': en, 'as': as_}
        fam = family(i)
        key_text = q['options'][q['correct']]['en']
        assert key_text == KEYPLAY[fam], (i, fam, key_text)
    render.save(F, qs)
    print('rows', len(qs), 'stems changed', changed_stem, 'keys moved', moved)
    for i in (30, 32, 61, 62, 87):
        print(i, qs[i]['q']['en'], '|', qs[i]['options'][qs[i]['correct']]['en'])


if __name__ == '__main__':
    main()

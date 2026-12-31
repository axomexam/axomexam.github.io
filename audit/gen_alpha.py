"""Write the explanations of the alphabet-test / word-formation file.

Every row is solved from its own stem, so the text carries the row's own letters, values and
counts and rejects each wrong option by the number or place it actually shows.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import alpha
from alpha import AZ, val

P = alpha.P
LETTER = 'ABCD'


def ordinal(n):
    if 10 <= n % 100 <= 20:
        return '%dth' % n
    return '%d%s' % (n, {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th'))


def wrong(opts, key):
    return [(LETTER[j], o) for j, o in enumerate(opts) if j != key]


def sum_text(q):
    m = (re.search(r'WORD (\w+)\?', q['q']['en'].upper())
         or re.search(r'OF (\w+)\?', q['q']['en'].upper()))
    w = m.group(1)
    vals = [(c, val(c)) for c in w]
    total = sum(v for _, v in vals)
    parts = ', '.join('%s is %d' % (c, v) for c, v in vals[:-1]) + ' and %s is %d' % vals[-1]
    add = ' + '.join(str(v) for _, v in vals)
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s gives %s, %+d' % (L, o, int(o) - total) for L, o in wrong(opts, q['correct']))
    en = ('Counting A as 1 and running on to Z as 26, %s, so %s adds to %s = %d, which is option %s. '
          'The other options miss the sum: %s, so each of them drops, adds or repeats a value.'
          % (parts, w, add, total, LETTER[q['correct']], others))
    as_ = ('A ক 1 ধৰি Z লৈ 26 লৈ যোৱা হ’লে %s, গতিকে %s ৰ যোগফল %s = %d, যি বিকল্প %s। '
           'আন বিকল্পবোৰ যোগফলত নাখায়: %s, গতিকে প্ৰতিটোৱে এটা মান এৰে, বঢ়ায় বা পুনৰাবৃত্তি কৰে।'
           % (parts, w, add, total, LETTER[q['correct']], others))
    return en, as_


def step_text(q):
    s = q['q']['en'].upper()
    m = re.search(r'(\d+)(?:ST|ND|RD|TH) TO THE (RIGHT|LEFT) OF ([A-Z])\b', s)
    n, side, base = int(m.group(1)), m.group(2), m.group(3)
    step = 1 if side == 'RIGHT' else -1
    chain = [AZ[AZ.index(base) + step * k] for k in range(1, n + 1)]
    opts = [o['en'] for o in q['options']]
    key = opts[q['correct']]
    def off(o):
        d = val(o) - val(base)
        if d == 0:
            return 'the same letter'
        return '%d places to the %s' % (abs(d), 'right' if d > 0 else 'left')
    others = ', '.join('option %s holds %s, %s' % (L, o, off(o)) for L, o in wrong(opts, q['correct']))
    en = ('Counting one letter at a time from %s, the steps run %s, so the %s place to the %s is %s, which is '
          'option %s. The other options stand elsewhere: %s, so none of them is that place.'
          % (base, ', '.join(chain), ordinal(n), side.lower(), key, LETTER[q['correct']], others))
    as_ = ('%s ৰ পৰা এটা এটা আখৰ গণি যোৱা হ’লে পদক্ষেপবোৰ %s, গতিকে %s ঠাই %s ফালে %s, যি বিকল্প %s। '
           'আন বিকল্পবোৰ আন ঠাইত: %s, গতিকে কোনোটোৱেই সেই ঠাই নহয়।'
           % (base, ', '.join(chain), ordinal(n), 'সোঁ' if side == 'RIGHT' else 'বাওঁ', key,
              LETTER[q['correct']], others))
    return en, as_


def middle_text(q):
    m = re.search(r'MIDDLE OF ([A-Z]) AND ([A-Z])', q['q']['en'].upper())
    a, b = m.group(1), m.group(2)
    mid = (val(a) + val(b)) // 2
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s holds %s at value %d' % (L, o, val(o)) for L, o in wrong(opts, q['correct']))
    en = ('%s is %d and %s is %d, so the letter exactly halfway carries the value (%d + %d) / 2 = %d, which is '
          '%s, option %s. The other options are off centre: %s, so none of them sits midway between %d and %d.'
          % (a, val(a), b, val(b), val(a), val(b), mid, AZ[mid - 1], LETTER[q['correct']], others,
             val(a), val(b)))
    as_ = ('%s ৰ মান %d আৰু %s ৰ মান %d, গতিকে ঠিক মাজৰ আখৰৰ মান (%d + %d) / 2 = %d, যি %s, বিকল্প %s। '
           'আন বিকল্পবোৰ কেন্দ্ৰৰ পৰা আঁতৰত: %s, গতিকে কোনোটোৱেই %d আৰু %d ৰ ঠিক মাজত নাই।'
           % (a, val(a), b, val(b), val(a), val(b), mid, AZ[mid - 1], LETTER[q['correct']], others,
              val(a), val(b)))
    return en, as_


def between_text(q):
    m = re.search(r'BETWEEN ([A-Z]) AND ([A-Z])', q['q']['en'].upper())
    a, b = m.group(1), m.group(2)
    lo, hi = sorted([val(a), val(b)])
    letters = ', '.join(AZ[lo:hi - 1])
    cnt = hi - lo - 1
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s offers %s' % (L, o) for L, o in wrong(opts, q['correct']))
    en = ('%s is %d and %s is %d, so the letters strictly between them are %s, %d in all, which is option %s. '
          'The other options do not follow from the two positions: %s, while %d - %d - 1 leaves exactly %d.'
          % (a, val(a), b, val(b), letters, cnt, LETTER[q['correct']], others, hi, lo, cnt))
    as_ = ('%s ৰ মান %d আৰু %s ৰ মান %d, গতিকে সিহঁতৰ মাজৰ আখৰবোৰ %s, মুঠ %d, যি বিকল্প %s। '
           'আন বিকল্পবোৰ দুয়ো স্থানৰ পৰা নাহে: %s, অথচ %d - %d - 1 এ ঠিক %d এৰে।'
           % (a, val(a), b, val(b), letters, cnt, LETTER[q['correct']], others, hi, lo, cnt))
    return en, as_


def reverse_text(q):
    n = int(re.search(r'IS (\d+)', q['q']['en'], re.I).group(1))
    rev = AZ[::-1]
    key = rev[n - 1]
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s holds %s, the %s place' % (L, o, ordinal(26 - val(o) + 1))
                       for L, o in wrong(opts, q['correct']))
    en = ('Reversing the alphabet puts Z first and A last, so the %s place from the left holds %s, which is '
          'option %s. The other options stand at other places in that reversed row: %s.'
          % (ordinal(n), key, LETTER[q['correct']], others))
    as_ = ('বৰ্ণমালা ওলোটা কৰিলে Z প্ৰথম আৰু A শেষত পৰে, গতিকে বাওঁফালৰ পৰা %s ঠাইত %s, যি বিকল্প %s। '
           'আন বিকল্পবোৰ সেই ওলোটা শাৰীত আন ঠাইত: %s।' % (ordinal(n), key, LETTER[q['correct']], others))
    return en, as_


def right_end_text(q):
    n = int(re.search(r'IS (\d+)', q['q']['en'], re.I).group(1))
    key = AZ[-n]
    left = 26 - n + 1
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s holds %s, the %s from the left' % (L, o, ordinal(val(o)))
                       for L, o in wrong(opts, q['correct']))
    en = ('Counting back %d places from Z lands on %s, which is the %s letter from the left, so option %s holds '
          'the answer. The other options sit elsewhere: %s, so none of them is %d places from the right end.'
          % (n, key, ordinal(left), LETTER[q['correct']], others, n))
    as_ = ('Z ৰ পৰা %d ঠাই পিছলৈ গণিলে %s পোৱা যায়, যি বাওঁফালৰ পৰা %s আখৰ, গতিকে বিকল্প %s ত উত্তৰ আছে। '
           'আন বিকল্পবোৰ আন ঠাইত: %s, গতিকে কোনোটোৱেই সোঁমাজৰ পৰা %d ঠাই নহয়।'
           % (n, key, ordinal(left), LETTER[q['correct']], others, n))
    return en, as_


def sorted_text(q):
    w = re.search(r'WORD (\w+) ARE', q['q']['en'].upper()).group(1)
    srt = sorted(w)
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s holds %s, the %s letter of the sorted word'
                       % (L, o, ordinal(srt.index(o) + 1))
                       for L, o in wrong(opts, q['correct']))
    en = ('Sorting %s letter by letter gives %s, so the third place is held by %s, which is option %s. '
          'The other options fall elsewhere in that order: %s.'
          % (w, ', '.join(srt), srt[2], LETTER[q['correct']], others))
    as_ = ('%s ৰ আখৰবোৰ সজাই দিলে %s পোৱা যায়, গতিকে তৃতীয় ঠাইত %s, যি বিকল্প %s। '
           'আন বিকল্পবোৰ সেই ক্ৰমত আন ঠাইত পৰে: %s।'
           % (w, ', '.join(srt), srt[2], LETTER[q['correct']], others))
    return en, as_


def word_ends_text(q):
    w = re.search(r'WORD (\w+)\?', q['q']['en'].upper()).group(1)
    first, last = w[0], w[-1]
    lo, hi = sorted([val(first), val(last)])
    cnt = hi - lo - 1
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s offers %s' % (L, o) for L, o in wrong(opts, q['correct']))
    en = ('%s opens with %s (%d) and closes with %s (%d), so the letters between those two values number %d - '
          '%d - 1 = %d, which is option %s. The other options do not follow from the two end letters: %s.'
          % (w, first, val(first), last, val(last), hi, lo, cnt, LETTER[q['correct']], others))
    as_ = ('%s ৰ আৰম্ভণি %s (%d) আৰু শেষ %s (%d), গতিকে সেই দুই মানৰ মাজৰ আখৰ %d - %d - 1 = %d, যি বিকল্প %s। '
           'আন বিকল্পবোৰ দুই মূৰৰ আখৰৰ পৰা নাহে: %s।'
           % (w, first, val(first), last, val(last), hi, lo, cnt, LETTER[q['correct']], others))
    return en, as_


def word_middle_text(q):
    w = re.search(r'WORD (\w+)\?', q['q']['en'].upper()).group(1)
    mid = w[len(w) // 2]
    opts = [o['en'] for o in q['options']]
    others = ', '.join('option %s holds %s, the %s letter' % (L, o, ordinal(w.index(o) + 1))
                       for L, o in wrong(opts, q['correct']))
    en = ('%s carries %d letters, so its middle place is the %s, and that letter is %s, which is option %s. '
          'The other options are read off other places in the word: %s.'
          % (w, len(w), ordinal(len(w) // 2 + 1), mid, LETTER[q['correct']], others))
    as_ = ('%s ত %d আখৰ আছে, গতিকে মাজৰ ঠাই %s, আৰু সেই আখৰ %s, যি বিকল্প %s। '
           'আন বিকল্পবোৰ শব্দৰ আন ঠাইৰ পৰা লোৱা: %s।'
           % (w, len(w), ordinal(len(w) // 2 + 1), mid, LETTER[q['correct']], others))
    return en, as_


def swap_text(q):
    w = re.search(r'WORD (\w+) ARE', q['q']['en'].upper()).group(1)
    new = w[-1] + w[1:-1] + w[0]
    opts = [o['en'] for o in q['options']]
    def where(o):
        i = new.index(o)
        return 'the %s letter of %s' % (ordinal(i + 1), new)
    others = ', '.join('option %s holds %s, %s' % (L, o, where(o)) for L, o in wrong(opts, q['correct']))
    en = ('Swapping the first and last letters of %s turns %s into %s, and the second letter of that word is '
          '%s, which is option %s. The other options sit at other places: %s.'
          % (w, w, new, new[1], LETTER[q['correct']], others))
    as_ = ('%s ৰ প্ৰথম আৰু শেষ আখৰ সলনি কৰিলে %s ৰ পৰা %s হয়, আৰু সেই শব্দৰ দ্বিতীয় আখৰ %s, যি বিকল্প %s। '
           'আন বিকল্পবোৰ আন ঠাইত: %s।'
           % (w, w, new, new[1], LETTER[q['correct']], others))
    return en, as_


def formation_text(q):
    src = re.search(r'FROM (\w+)\?', q['q']['en'].upper()).group(1)
    opts = [o['en'] for o in q['options']]
    key = opts[q['correct']]
    from collections import Counter
    need = Counter(key)
    have = Counter(src)
    short = [c for c in need if need[c] > have[c]]
    detail = ', '.join('%s needs %d but %s supplies %d' % (c, need[c], src, have[c]) for c in short)
    ok = [o for o in opts if o != key]
    en = ('%s offers the letters %s, and %s cannot be built from them because %s. The other three are '
          'constructible: %s each use only letters that %s supplies in the needed number, so the word that '
          'cannot be formed is option %s.'
          % (src, ', '.join(sorted(set(src))), key, detail, ', '.join(ok), src, LETTER[q['correct']]))
    as_ = ('%s ত আখৰবোৰ %s, আৰু সেইবোৰৰ পৰা %s নহয় কাৰণ %s। বাকী তিনিটা গঠন কৰিব পাৰি: %s ৰ প্ৰতিটোৱে '
           'কেৱল %s ত থকা পৰিমাণৰ আখৰহে ব্যৱহাৰ কৰে, গতিকে যি শব্দ গঠন নহয় সেয়া বিকল্প %s।'
           % (src, ', '.join(sorted(set(src))), key, detail, ', '.join(ok), src, LETTER[q['correct']]))
    return en, as_


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        s = q['q']['en'].upper()
        if 'CANNOT BE FORMED' in s:
            en, as_ = formation_text(q)
        elif 'LETTER VALUES' in s or 'VALUE OF' in s:
            en, as_ = sum_text(q)
        elif 'TO THE RIGHT OF' in s or 'TO THE LEFT OF' in s:
            en, as_ = step_text(q)
        elif 'REVERSE ORDER' in s:
            en, as_ = reverse_text(q)
        elif 'FROM THE RIGHT END' in s:
            en, as_ = right_end_text(q)
        elif 'BETWEEN THE FIRST AND LAST' in s:
            en, as_ = word_ends_text(q)
        elif 'MIDDLE OF' in s and ' AND ' in s:
            en, as_ = middle_text(q)
        elif 'BETWEEN' in s and ' AND ' in s:
            en, as_ = between_text(q)
        elif 'ALPHABETICAL ORDER' in s:
            en, as_ = sorted_text(q)
        elif 'MIDDLE OF THE WORD' in s:
            en, as_ = word_middle_text(q)
        elif 'INTERCHANGED' in s:
            en, as_ = swap_text(q)
        else:
            raise SystemExit('row %d: no family for %r' % (i, q['q']['en']))
        q['explanation'] = {'en': en.strip(), 'as': as_.strip()}
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()

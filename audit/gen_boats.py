"""Write the explanations of the boats-and-streams file from each row's own numbers.

Each row is recomputed, and every wrong option is checked against the same row: for a row that
asks for the boat's speed the wrong speeds are put back into the round trip and their time is
quoted; for the rest the wrong numbers are named as the other speed or time the stem allows.
"""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import boats

P = boats.P
LETTER = 'ABCD'


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def n(stem):
    return [float(x) for x in re.findall(r'\d+(?:\.\d+)?', stem)]


def close(a, b):
    return abs(a - b) < 0.011


def build(q):
    """(english, assamese) for one row"""
    stem = q['q']['en']
    s = stem.lower()
    v = n(stem)
    opts = [o['en'] for o in q['options']]
    key = opts[q['correct']]
    K = LETTER[q['correct']]
    parts_en, parts_as = [], []
    others = [(LETTER[j], o) for j, o in enumerate(opts) if j != q['correct']]

    if 'ratio of the' in s:
        b, st = v[0], v[1]
        down, up = b + st, b - st
        head_en = ('The time taken runs as the inverse of the speed, so the downstream time stands to the upstream '
                   'time as %s does to %s, that is %s : %s, option %s. Downstream the boat makes %s km/h and upstream '
                   '%s km/h, and the slower leg takes the longer time.'
                   % (fmt(up), fmt(down), fmt(up), fmt(down), K, fmt(down), fmt(up)))
        head_as = ('সময় গতিৰ ওলোটা অনুপাতত চলে, গতিকে অনুকূল সময় আৰু প্ৰতিকূল সময়ৰ অনুপাত %s আৰু %s ৰ দৰে, '
                   'অৰ্থাৎ %s : %s, বিকল্প %s। অনুকূলত নাওৱে %s কিমি/ঘণ্টা আৰু প্ৰতিকূলত %s কিমি/ঘণ্টা, আৰু লেহেমীয়া ভাগটোৱে '
                   'বেছি সময় লয়।' % (fmt(up), fmt(down), fmt(up), fmt(down), K, fmt(down), fmt(up)))
        for L, o in others:
            a, bb = [float(x) for x in o.split(':')]
            if close(a, down) and close(bb, up):
                en, as_ = 'the same ratio turned upside down', 'একেই অনুপাত ওলোটা কৰি'
            elif close(a, b) and close(bb, st):
                en, as_ = 'the boat speed to the stream speed, not the two times', 'নাৱৰ গতি আৰু সোঁতৰ গতি, সময় নহয়'
            elif close(a, st) and close(bb, b):
                en, as_ = 'the stream speed to the boat speed', 'সোঁতৰ গতি আৰু নাৱৰ গতি'
            else:
                en, as_ = 'neither of the two times', 'দুয়ো সময়ৰ কোনোটোৱেই নহয়'
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    if 'and returns in' in s and 'speed of the boat' in s:
        d, t, st = v[0], v[1], v[2]
        b = boats.solve(stem)[1]
        head_en = ('With the boat at %s km/h the downstream leg runs at %s km/h and takes %s / %s = %s hours, while '
                   'the upstream leg runs at %s km/h and takes %s / %s = %s hours, and %s + %s = %s hours, exactly the '
                   'time the stem gives, so option %s is the speed.'
                   % (fmt(b), fmt(b + st), fmt(d), fmt(b + st), fmt(d / (b + st)), fmt(b - st), fmt(d), fmt(b - st),
                      fmt(d / (b - st)), fmt(d / (b + st)), fmt(d / (b - st)), fmt(t), K))
        head_as = ('নাৱৰ গতি %s কিমি/ঘণ্টা হ’লে অনুকূল ভাগ %s কিমি/ঘণ্টাত %s / %s = %s ঘণ্টা আৰু প্ৰতিকূল ভাগ %s '
                   'কিমি/ঘণ্টাত %s / %s = %s ঘণ্টা লাগে, মুঠ %s + %s = %s ঘণ্টা, ঠিক প্ৰশ্নত দিয়া সময়, গতিকে বিকল্প '
                   '%s গতি।' % (fmt(b), fmt(b + st), fmt(d), fmt(b + st), fmt(d / (b + st)), fmt(b - st), fmt(d),
                                 fmt(b - st), fmt(d / (b - st)), fmt(d / (b + st)), fmt(d / (b - st)), fmt(t), K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if abs(x - st) <= 0.011:
                parts_en.append('option %s holds %s, the speed of the stream itself' % (L, o))
                parts_as.append('বিকল্প %s ত %s, সোঁতৰ গতিয়েই' % (L, o))
                continue
            if x > st:
                tt = d / (x + st) + d / (x - st)
                parts_en.append('option %s holds %s, at which the round trip takes %s hours, not %s'
                                % (L, o, fmt(tt), fmt(t)))
                parts_as.append('বিকল্প %s ত %s, তাত যোৱা-অহা %s ঘণ্টা লাগে, %s নহয়' % (L, o, fmt(tt), fmt(t)))
            else:
                parts_en.append('option %s holds %s, which is slower than the stream, so the boat could not come back'
                                % (L, o))
                parts_as.append('বিকল্প %s ত %s, যি সোঁততকৈও লেহেমীয়া, গতিকে নাও ঘূৰি আহিব নোৱাৰে' % (L, o))
        return head_en, head_as, parts_en, parts_as

    if 'and returns the same distance' in s:
        d, b, st = v[0], v[1], v[2]
        td, tu = d / (b + st), d / (b - st)
        head_en = ('Downstream the boat makes %s + %s = %s km/h and covers %s km in %s / %s = %s hours; upstream it '
                   'makes %s - %s = %s km/h and needs %s / %s = %s hours. The trip therefore takes %s + %s = %s hours, '
                   'which is option %s.'
                   % (fmt(b), fmt(st), fmt(b + st), fmt(d), fmt(d), fmt(b + st), fmt(td), fmt(b), fmt(st),
                      fmt(b - st), fmt(d), fmt(b - st), fmt(tu), fmt(td), fmt(tu), fmt(td + tu), K))
        head_as = ('অনুকূলত নাওৱে %s + %s = %s কিমি/ঘণ্টা কৰি %s কিমি %s / %s = %s ঘণ্টাত যায়; প্ৰতিকূলত %s - %s = %s '
                   'কিমি/ঘণ্টা কৰি %s / %s = %s ঘণ্টা লাগে। গতিকে যোৱা-অহা %s + %s = %s ঘণ্টা, যি বিকল্প %s।'
                   % (fmt(b), fmt(st), fmt(b + st), fmt(d), fmt(d), fmt(b + st), fmt(td), fmt(b), fmt(st),
                      fmt(b - st), fmt(d), fmt(b - st), fmt(tu), fmt(td), fmt(tu), fmt(td + tu), K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if close(x, td):
                en, as_ = 'the downstream time alone', 'কেৱল অনুকূল সময়'
            elif close(x, tu):
                en, as_ = 'the upstream time alone', 'কেৱল প্ৰতিকূল সময়'
            elif close(x, 2 * td):
                en, as_ = 'twice the downstream time', 'অনুকূল সময়ৰ দুগুণ'
            else:
                en, as_ = ('%s %s than the true time' % (fmt(abs(x - td - tu)), 'more' if x > td + tu else 'less'),
                           'প্ৰকৃত সময়তকৈ %s %s' % (fmt(abs(x - td - tu)), 'বেছি' if x > td + tu else 'কম'))
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    if 'takes' in s and 'certain distance' in s:
        t, b, st = v[0], v[1], v[2]
        d = boats.solve(stem)[1]
        head_en = ('A distance of %s km takes %s / %s = %s hours downstream and %s / %s = %s hours upstream, and '
                   '%s + %s = %s hours, the time given, so the distance is %s km, option %s.'
                   % (fmt(d), fmt(d), fmt(b + st), fmt(d / (b + st)), fmt(d), fmt(b - st), fmt(d / (b - st)),
                      fmt(d / (b + st)), fmt(d / (b - st)), fmt(t), fmt(d), K))
        head_as = ('%s কিমি দূৰত্ব অনুকূলত %s / %s = %s ঘণ্টা আৰু প্ৰতিকূলত %s / %s = %s ঘণ্টা লাগে, মুঠ %s + %s = %s '
                   'ঘণ্টা, প্ৰশ্নত দিয়া সময়, গতিকে দূৰত্ব %s কিমি, বিকল্প %s।'
                   % (fmt(d), fmt(d), fmt(b + st), fmt(d / (b + st)), fmt(d), fmt(b - st), fmt(d / (b - st)),
                      fmt(d / (b + st)), fmt(d / (b - st)), fmt(t), fmt(d), K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if close(x, b + st) or close(x, b - st):
                en, as_ = 'one of the two speeds, not a distance', 'দুয়ো গতিৰ এটা, দূৰত্ব নহয়'
            else:
                tt = x / (b + st) + x / (b - st)
                en = 'at which the round trip takes %s hours, not %s' % (fmt(tt), fmt(t))
                as_ = 'তাত যোৱা-অহা %s ঘণ্টা লাগে, %s নহয়' % (fmt(tt), fmt(t))
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    if 'covers' in s and 'downstream in' in s:
        d, t1, t2 = v[0], v[1], v[2]
        down, up = d / t1, d / t2
        boat, stream = (down + up) / 2, (down - up) / 2
        if 'speed of the boat' in s:
            head_en = ('The downstream speed is %s / %s = %s km/h and the upstream speed is %s / %s = %s km/h. The '
                       'boat speed is half their sum, (%s + %s) / 2 = %s km/h, option %s.'
                       % (fmt(d), fmt(t1), fmt(down), fmt(d), fmt(t2), fmt(up), fmt(down), fmt(up), fmt(boat), K))
            head_as = ('অনুকূল গতি %s / %s = %s কিমি/ঘণ্টা আৰু প্ৰতিকূল গতি %s / %s = %s কিমি/ঘণ্টা। নাৱৰ গতি সিহঁতৰ '
                       'যোগফলৰ আধা, (%s + %s) / 2 = %s কিমি/ঘণ্টা, বিকল্প %s।'
                       % (fmt(d), fmt(t1), fmt(down), fmt(d), fmt(t2), fmt(up), fmt(down), fmt(up), fmt(boat), K))
        else:
            head_en = ('The downstream speed is %s / %s = %s km/h and the upstream speed is %s / %s = %s km/h. The '
                       'stream speed is half their difference, (%s - %s) / 2 = %s km/h, option %s.'
                       % (fmt(d), fmt(t1), fmt(down), fmt(d), fmt(t2), fmt(up), fmt(down), fmt(up), fmt(stream), K))
            head_as = ('অনুকূল গতি %s / %s = %s কিমি/ঘণ্টা আৰু প্ৰতিকূল গতি %s / %s = %s কিমি/ঘণ্টা। সোঁতৰ গতি '
                       'সিহঁতৰ পাৰ্থক্যৰ আধা, (%s - %s) / 2 = %s কিমি/ঘণ্টা, বিকল্প %s।'
                       % (fmt(d), fmt(t1), fmt(down), fmt(d), fmt(t2), fmt(up), fmt(down), fmt(up), fmt(stream), K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if close(x, down):
                en, as_ = 'the downstream speed', 'অনুকূল গতি'
            elif close(x, up):
                en, as_ = 'the upstream speed', 'প্ৰতিকূল গতি'
            elif close(x, boat):
                en, as_ = 'the boat speed', 'নাৱৰ গতি'
            elif close(x, stream):
                en, as_ = 'the stream speed', 'সোঁতৰ গতি'
            else:
                en, as_ = 'neither half the sum nor half the difference', 'যোগফলৰ আধা বা পাৰ্থক্যৰ আধা নহয়'
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    if 'goes' in s and 'in a stream of speed' in s:
        b, d, st = v[0], v[1], v[2]
        down = 'downstream' in s
        speed = b + st if down else b - st
        word = 'downstream' if down else 'upstream'
        head_en = ('%s the boat makes %s %s %s = %s km/h, so %s km takes %s / %s = %s hours, which is option %s.'
                   % (word.capitalize(), fmt(b), '+' if down else '-', fmt(st), fmt(speed), fmt(d), fmt(d),
                      fmt(speed), fmt(d / speed), K))
        head_as = ('%s নাওৱে %s %s %s = %s কিমি/ঘণ্টা কৰে, গতিকে %s কিমি %s / %s = %s ঘণ্টাত যায়, যি বিকল্প %s।'
                   % ('অনুকূলত' if down else 'প্ৰতিকূলত', fmt(b), '+' if down else '-', fmt(st), fmt(speed),
                      fmt(d), fmt(d), fmt(speed), fmt(d / speed), K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if close(x, d / (b - st)):
                en, as_ = 'the time against the stream', 'সোঁতৰ বিপৰীতে যোৱা সময়'
            elif close(x, d / (b + st)):
                en, as_ = 'the time with the stream', 'সোঁতৰ লগে লগে যোৱা সময়'
            elif close(x, d / b):
                en, as_ = 'the time in still water', 'স্থিৰ পানীত যোৱা সময়'
            elif close(x, 2 * d / (b + st)) or close(x, 2 * d / (b - st)):
                en, as_ = 'twice one of the two times', 'দুয়ো সময়ৰ এটাৰ দুগুণ'
            else:
                en, as_ = 'no time this trip allows', 'এই যাত্ৰাৰ কোনো সময় নহয়'
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    # the remaining families: a single speed from two given speeds
    b, st = v[0], v[1]
    if 'downstream speed of a boat is' in s or 'speed of a boat downstream is' in s:
        down, up = b, st
        boat, stream = (down + up) / 2, (down - up) / 2
        head_en = ('The boat speed is half the sum of the two speeds, (%s + %s) / 2 = %s km/h, and the stream speed '
                   'is half their difference, (%s - %s) / 2 = %s km/h; the stem asks for %s, which is option %s.'
                   % (fmt(down), fmt(up), fmt(boat), fmt(down), fmt(up), fmt(stream),
                      'the boat speed' if 'speed of the boat' in s else 'the stream speed', K))
        head_as = ('নাৱৰ গতি দুই গতিৰ যোগফলৰ আধা, (%s + %s) / 2 = %s কিমি/ঘণ্টা, আৰু সোঁতৰ গতি পাৰ্থক্যৰ আধা, '
                   '(%s - %s) / 2 = %s কিমি/ঘণ্টা; প্ৰশ্নই %s সুধিছে, যি বিকল্প %s।'
                   % (fmt(down), fmt(up), fmt(boat), fmt(down), fmt(up), fmt(stream),
                      'নাৱৰ গতি' if 'speed of the boat' in s else 'সোঁতৰ গতি', K))
        for L, o in others:
            x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
            if close(x, down):
                en, as_ = 'the downstream speed', 'অনুকূল গতি'
            elif close(x, up):
                en, as_ = 'the upstream speed', 'প্ৰতিকূল গতি'
            elif close(x, boat):
                en, as_ = 'the boat speed', 'নাৱৰ গতি'
            else:
                en, as_ = 'the stream speed', 'সোঁতৰ গতি'
            parts_en.append('option %s holds %s, %s' % (L, o, en))
            parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
        return head_en, head_as, parts_en, parts_as

    down = 'downstream' in s
    head_en = ('The boat speed in still water is %s km/h and the stream adds %s km/h %s, so the %s speed is %s %s %s '
               '= %s km/h, which is option %s.'
               % (fmt(b), fmt(st), 'with it' if down else 'against it', 'downstream' if down else 'upstream',
                  fmt(b), '+' if down else '-', fmt(st), fmt(b + st if down else b - st), K))
    head_as = ('স্থিৰ পানীত নাৱৰ গতি %s কিমি/ঘণ্টা আৰু সোঁতে %s কিমি/ঘণ্টা %s যোগায়, গতিকে %s গতি %s %s %s = %s '
               'কিমি/ঘণ্টা, যি বিকল্প %s।'
               % (fmt(b), fmt(st), 'সহায় কৰে' if down else 'বাধা দিয়ে',
                  'অনুকূল' if down else 'প্ৰতিকূল', fmt(b), '+' if down else '-', fmt(st),
                  fmt(b + st if down else b - st), K))
    for L, o in others:
        x = float(re.match(r'-?\d+(?:\.\d+)?', o).group(0))
        if close(x, b):
            en, as_ = 'the still-water speed, with no stream', 'স্থিৰ পানীৰ গতি, সোঁত নোহোৱাকৈ'
        elif close(x, st):
            en, as_ = 'the stream speed alone', 'কেৱল সোঁতৰ গতি'
        elif close(x, b - st) or close(x, b + st):
            en, as_ = 'the speed the other way', 'আন দিশৰ গতি'
        else:
            en, as_ = 'no speed this row allows', 'এই শাৰীৰ কোনো গতি নহয়'
        parts_en.append('option %s holds %s, %s' % (L, o, en))
        parts_as.append('বিকল্প %s ত %s, %s' % (L, o, as_))
    return head_en, head_as, parts_en, parts_as


def main():
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        head_en, head_as, parts_en, parts_as = build(q)
        en = head_en + ' The other options are other quantities of this row: %s.' % ', '.join(parts_en)
        as_ = head_as + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(parts_as)
        q['explanation'] = {'en': en, 'as': as_}
    import render
    render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()

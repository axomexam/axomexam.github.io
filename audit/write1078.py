"""Batch 1078: direction sense — repair the rows whose answer sits in the stem, then explain the vectors."""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1078')
import ds
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/direction-sense/'
     'question-001.json')
AS_DIR = {'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূব', 'west': 'পশ্চিম',
          'north-east': 'উত্তৰ-পূব', 'north-west': 'উত্তৰ-পশ্চিম',
          'south-east': 'দক্ষিণ-পূব', 'south-west': 'দক্ষিণ-পশ্চিম'}


def opts_from(values, slot, as_map=None):
    return [{'option': 'ABCD'[n], 'en': v,
             'as': (as_map or {}).get(v, v) if not str(v)[0].isdigit() else v}
            for n, v in enumerate(values)]


def repair(qs):
    changed = []
    for i in range(40, 50):
        q = qs[i]
        legs_ = ds.legs(q['q']['en'])
        if len(legs_) != 3:
            continue
        mid = legs_[1]
        extra = 2
        q['q']['en'] = q['q']['en'].replace('%d km %s' % mid, '%d km %s, then %d km %s'
                                            % (mid[0], mid[1], extra, mid[1]))
        answer = mid[0] + extra
        vals = [answer, answer + 1, answer + 2, answer + 3]
        slot = q['correct']
        vals.remove(answer)
        vals.insert(slot, answer)
        q['options'] = [{'option': 'ABCD'[n], 'en': '%d km' % v, 'as': '%d কিমি' % v}
                        for n, v in enumerate(vals)]
        q['answer'] = {'en': '%d km' % answer, 'as': '%d কিমি' % answer}
        changed.append(i)
    for i in range(50, 60):
        q = qs[i]
        legs_ = ds.legs(q['q']['en'])
        if len(legs_) != 3:
            continue
        a, b, c = legs_
        second = (b[0], b[1])
        third = (c[0], b[1])
        total = second[0] + third[0]
        q['q']['en'] = ('A man walks %d km %s, then %d km %s, and then %d km %s. In which direction is he from '
                        'the starting point?' % (a[0], a[1], second[0], second[1], third[0], third[1]))
        diag = {(1, 1): 'north-east', (-1, 1): 'north-west', (1, -1): 'south-east', (-1, -1): 'south-west'}
        x, y = ds.net(ds.legs(q['q']['en']))
        want = diag[((x > 0) - (x < 0), (y > 0) - (y < 0))]
        others = [d for d in ('north-east', 'north-west', 'south-east', 'south-west') if d != want][:3]
        slot = q['correct']
        vals = others[:slot] + [want] + others[slot:]
        q['options'] = opts_from(vals, slot, AS_DIR)
        q['answer'] = {'en': want, 'as': AS_DIR[want]}
        changed.append(i)
    for i in range(70, 80):
        q = qs[i]
        low = q['q']['en'].lower()
        when = 'sunrise' if ('sunrise' in low or 'dawn' in low) else 'sunset'
        q['q']['en'] = ('At %s, a man stands with the sun in front of him. Which direction is his shadow?'
                        % when)
        q['q']['as'] = ('সূৰ্যোদয়ৰ সময়ত মানুহজনে সূৰ্যক সন্মুখত লৈ থিয় হৈ আছে। তেওঁৰ ছাঁ কোন দিশত পৰিব?'
                        if when == 'sunrise' else
                        'সূৰ্যাস্তৰ সময়ত মানুহজনে সূৰ্যক সন্মুখত লৈ থিয় হৈ আছে। তেওঁৰ ছাঁ কোন দিশত পৰিব?')
        want = 'west' if when == 'sunrise' else 'east'
        vals = ['west', 'east', 'north', 'south']
        slot = q['correct']
        if vals[slot] != want:
            other = vals[slot]
            vals[vals.index(want)], vals[slot] = other, want
        q['options'] = opts_from(vals, slot, AS_DIR)
        q['answer'] = {'en': want, 'as': AS_DIR[want]}
        changed.append(i)
    q = qs[89]
    if 'clockwise and then 270° clockwise' in q['q']['en']:
        q['q']['en'] = ('A man is facing east. He turns 270° anticlockwise and then 90° clockwise. Which direction '
                        'is he facing now?')
        want = 'west'
        vals = ['north', 'east', 'west', 'south']
        slot = q['correct']
        if vals[slot] != want:
            other = vals[slot]
            vals[vals.index(want)], vals[slot] = other, want
        q['options'] = opts_from(vals, slot, AS_DIR)
        q['answer'] = {'en': want, 'as': AS_DIR[want]}
        changed.append(89)
    return changed


def net_text(x, y):
    parts = []
    if y:
        parts.append('%d km %s' % (abs(y), 'north' if y > 0 else 'south'))
    if x:
        parts.append('%d km %s' % (abs(x), 'east' if x > 0 else 'west'))
    return ' and '.join(parts) if parts else 'nothing at all'


def net_text_as(x, y):
    parts = []
    if y:
        parts.append('%d কিমি %s' % (abs(y), 'উত্তৰ' if y > 0 else 'দক্ষিণ'))
    if x:
        parts.append('%d কিমি %s' % (abs(x), 'পূব' if x > 0 else 'পশ্চিম'))
    return ' আৰু '.join(parts) if parts else 'কিছুই নহয়'


def legs_en(legs_):
    return ', '.join('%d km %s' % (d, s) for d, s in legs_)


def legs_as(legs_):
    return ', '.join('%d কিমি %s' % (d, AS_DIR[s]) for d, s in legs_)


def en(q, fam, want, x):
    key = q['options'][q['correct']]['en']
    if fam == 'distance':
        legs_ = x['legs']
        nx, ny = x['x'], x['y']
        r = math.hypot(nx, ny)
        if len(legs_) == 4:
            return ('Take each leg as a step on a grid: %s. The north and south legs cancel against each other and so do '
                    'the east and west legs, leaving %s. The straight distance from the start is the square root of '
                    '%d² + %d² = %s, that is %s, the answer. Check: "he ends %s from the start".'
                    % (legs_en(legs_), net_text(nx, ny), abs(nx), abs(ny), '%g' % (nx * nx + ny * ny), key,
                       net_text(nx, ny)))
        xs = [d for d, s in legs_ if s in ('east', 'west')]
        if len(xs) == 1:
            return ('The two legs are at right angles, so they cannot be added or subtracted; they form the two shorter '
                    'sides of a right triangle. The distance from the start is the hypotenuse, the square root of '
                    '%d² + %d² = %s, that is %s. Check: "he is %s from the start".'
                    % (abs(nx), abs(ny), '%g' % (nx * nx + ny * ny), key, key))
        same = len({s for d, s in legs_}) == 1
        if same:
            body = ('Both legs point the same way, so the distances add: %s = %s. Nothing turns back, so the distance '
                    'is the whole walk, %s.' % (' + '.join(str(d) for d, s in legs_), net_text(nx, ny), key))
        else:
            body = ('The legs point opposite ways, so the shorter is taken away from the longer: %s leaves %s, and the '
                    'distance is %s.' % (legs_en(legs_), net_text(nx, ny), key))
        return '%s Check: "he is %s from the start".' % (body, key)
    if fam == 'net_direction':
        legs_ = x['legs']
        return ('Walk the legs on a grid: %s. The opposite legs cancel, and the net displacement that is left is %s. The '
                'direction of that displacement is the answer, %s. Check: "he is %s of the starting point".'
                % (legs_en(legs_), net_text(x['x'], x['y']), key, key))
    if fam == 'turn_walk':
        facing, way = x['facing'], x['way']
        return ('Turning %s is a quarter turn %s. Standing with %s in front, a quarter turn %s puts %s in front, so he '
                'is now walking %s, the answer. Check: "after turning %s from %s he walks %s".'
                % (way, 'clockwise' if way == 'right' else 'anticlockwise', facing,
                   'clockwise' if way == 'right' else 'anticlockwise', key, key, way, facing, key))
    if fam == 'apart':
        legs_ = x['legs']
        nx, ny = x['x'], x['y']
        return ('One man walks %s and the other walks %s from the same point, so their positions are at right angles to '
                'each other. The gap between them is the hypotenuse, the square root of %d² + %d² = %s, that is %s, the '
                'answer. Check: "the two men are %s apart".'
                % (legs_en(legs_[:1]), legs_en(legs_[1:2]), abs(nx), abs(ny),
                   '%g' % (nx * nx + ny * ny), key, key))
    if fam == 'shadow':
        when = 'sunrise' if 'sunrise' in x['low'] else 'sunset'
        sun = 'east' if when == 'sunrise' else 'west'
        return ('At %s the sun is low in the %s, and a shadow always falls on the side away from the sun. With the sun in '
                'front, the shadow is thrown behind him, towards the %s, which is the answer. His facing direction does '
                'not change this. Check: "at %s the shadow falls to the %s".'
                % (when, sun, key, when, key))
    if fam == 'turns':
        facing = x['facing']
        path = ['start facing %s' % facing]
        cur = facing
        for deg, way in x['turns']:
            cur = ds.turn(cur, int(deg), way.lower())
            path.append('%s° %s leaves him facing %s' % (deg, way.lower(), cur))
        return ('Follow the turns one by one: %s. Clockwise turns go north → east → south → west, anticlockwise the '
                'other way, and 180° reverses the direction. The last position is %s, the answer. Check: "%s".'
                % ('; '.join(path), key, key))
    return None


def as_(q, fam, want, x):
    key = q['options'][q['correct']]['as']
    if fam == 'distance':
        legs_ = x['legs']
        nx, ny = x['x'], x['y']
        if len(legs_) == 4:
            return ('প্ৰতিটো খোজক জালিকাৰে ভাবি লওক: %s। উত্তৰ-দক্ষিণৰ খোজবোৰে এটাই আনটোক কাটি দিয়ে, পূব-পশ্চিমৰো। '
                    'বাকী থাকে %s। আৰম্ভণিৰ পৰা পোনপটীয়া দূৰত্ব %d² + %d² = %s ৰ বৰ্গমূল, অৰ্থাৎ %s, সেয়ােই উত্তৰ। '
                    'পৰীক্ষা: "তেওঁ আৰম্ভণিৰ পৰা %s আঁতৰত"।'
                    % (legs_as(legs_), net_text_as(nx, ny), abs(nx), abs(ny), '%g' % (nx * nx + ny * ny), key,
                       net_text_as(nx, ny)))
        xs = [d for d, s in legs_ if s in ('east', 'west')]
        if len(xs) == 1:
            return ('দুয়ো খোজ সমকোণত, সেয়ে যোগ বা বিয়োগ কৰিব নোৱাৰি; ইহঁত সমকোণী ত্ৰিভুজৰ দুই চুটি বাহু। আৰম্ভণিৰ পৰা '
                    'দূৰত্ব কৰ্ণ, অৰ্থাৎ %d² + %d² = %s ৰ বৰ্গমূল = %s। পৰীক্ষা: "তেওঁ আৰম্ভণিৰ পৰা %s আঁতৰত"।'
                    % (abs(nx), abs(ny), '%g' % (nx * nx + ny * ny), key, key))
        same = len({s for d, s in legs_}) == 1
        if same:
            body = ('দুয়ো খোজ একেই ফালে, সেয়ে দূৰত্ববোৰ যোগ হয়: %s = %s। ঘূৰি অহা নাই, সেয়ে দূৰত্ব সম্পূৰ্ণ খোজটোৱেই, '
                    '%s।' % (' + '.join(str(d) for d, s in legs_), net_text_as(nx, ny), key))
        else:
            body = ('খোজবোৰ বিপৰীত ফালে, সেয়ে সৰুটো ডাঙৰটোৰ পৰা বিয়োগ হয়: %s ৰ পৰা %s থাকে, আৰু দূৰত্ব %s।'
                    % (legs_as(legs_), net_text_as(nx, ny), key))
        return '%s পৰীক্ষা: "তেওঁ আৰম্ভণিৰ পৰা %s আঁতৰত"।' % (body, key)
    if fam == 'net_direction':
        return ('খোজবোৰ জালিকাত ভাবি লওক: %s। বিপৰীত খোজবোৰে এটাই আনটোক কাটি দিয়ে, বাকী থকা সৰণ %s। সেয়ােই দিশ, '
                'অৰ্থাৎ উত্তৰ %s। পৰীক্ষা: "তেওঁ আৰম্ভণিৰ %s দিশত"।'
                % (legs_as(x['legs']), net_text_as(x['x'], x['y']), key, key))
    if fam == 'turn_walk':
        facing, way = x['facing'], x['way']
        return ('%s ঘূৰাটো %s দিশত চতুৰ্থাংশ ঘূৰণ। %s সন্মুখত লৈ থিয় হৈ %s দিশত চতুৰ্থাংশ ঘূৰিলে %s সন্মুখত পৰে, '
                'সেয়ে তেওঁ এতিয়া %s লৈ গৈ আছে। পৰীক্ষা: "%s ৰ পৰা %s ঘূৰি তেওঁ %s লৈ যায়"।'
                % ('সোঁ' if way == 'right' else 'বাওঁ', 'ঘড়ীৰ কাঁ‌‌টাৰ' if way == 'right' else 'ঘড়ীৰ বিপৰীত',
                   AS_DIR[facing], 'ঘড়ীৰ কাঁ‌‌টাৰ' if way == 'right' else 'ঘড়ীৰ বিপৰীত', AS_DIR[x['want']],
                   AS_DIR[x['want']], AS_DIR[facing], 'সোঁ' if way == 'right' else 'বাওঁ', AS_DIR[x['want']]))
    if fam == 'apart':
        nx, ny = x['x'], x['y']
        return ('এজনে %s আৰু আনজনে %s খোজ কাঢ়ে একেই বিন্দুৰ পৰা, সেয়ে তেওঁলোকৰ অৱস্থান পৰস্পৰ সমকোণত। তেওঁলোকৰ '
                'মাজৰ দূৰত্ব কৰ্ণ, %d² + %d² = %s ৰ বৰ্গমূল = %s। পৰীক্ষা: "দুজনে %s আঁতৰত"।'
                % (legs_as(x['legs'][:1]), legs_as(x['legs'][1:2]), abs(nx), abs(ny),
                   '%g' % (nx * nx + ny * ny), key, key))
    if fam == 'shadow':
        when = 'সূৰ্যোদয়' if 'sunrise' in x['low'] else 'সূৰ্যাস্ত'
        sun = 'পূব' if when == 'সূৰ্যোদয়' else 'পশ্চিম'
        return ('%sৰ সময়ত সূৰ্য %s ফালে থাকে, আৰু ছাঁ সদায় সূৰ্যৰ বিপৰীত ফালে পৰে। সূৰ্য সন্মুখত থাকিলে ছাঁ পিছফালে '
                'পৰে, অৰ্থাৎ %s ফালে — সেয়ােই উত্তৰ। মানুহজনে কোন ফালে মুখ কৰি আছে তাৰ পৰা ই সলনি নহয়। পৰীক্ষা: '
                '"%sত ছাঁ %s ফালে পৰে"।' % (when, sun, key, when, key))
    if fam == 'turns':
        path = ['প্ৰথমে %s লৈ মুখ' % AS_DIR[x['facing']]]
        cur = x['facing']
        for deg, way in x['turns']:
            cur = ds.turn(cur, int(deg), way.lower())
            path.append('%s° %s ঘূৰিলে %s লৈ মুখ' % (deg, 'ঘড়ীৰ কাঁ‌‌টাৰ' if way.lower() == 'clockwise'
                                                   else 'ঘড়ীৰ বিপৰীত', AS_DIR[cur]))
        return ('ঘূৰণবোৰ এটা এটাকৈ অনুসৰণ কৰক: %s। ঘড়ীৰ কাঁ‌‌টাৰ দিশত উত্তৰ → পূব → দক্ষিণ → পশ্চিম, বিপৰীতে '
                'উলটাকৈ, আৰু 180° এ দিশ ওলটি যায়। শেষৰ অৱস্থান %s, সেয়ােই উত্তৰ। পৰীক্ষা: "%s"।'
                % ('; '.join(path), key, key))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    changed = repair(qs)
    for i, q in enumerate(qs):
        fam, want, hits, x = ds.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'], q['q']['en'])
        e, a = en(q, fam, want, x), as_(q, fam, want, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if ds.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'repaired', changed, 'unconfirmed', bad)


if __name__ == '__main__':
    main()

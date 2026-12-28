"""Batch 1141: write the walk in both languages and rebuild the nine stems that printed their answer."""
import json
import math
import re
import sys

sys.path.insert(0, 'audit')
import dir1141 as D  # noqa: E402
import render  # noqa: E402

F = D.F
ORDER = D.ORDER
DIR_AS = {'north': 'উত্তৰ', 'south': 'দক্ষিণ', 'east': 'পূব', 'west': 'পশ্চিম',
          'north-east': 'উত্তৰ-পূব', 'north-west': 'উত্তৰ-পশ্চিম',
          'south-east': 'দক্ষিণ-পূব', 'south-west': 'দক্ষিণ-পশ্চিম'}
UNIT_AS = {'km': 'কিমি', 'm': 'মিটাৰ'}

STEM_FIX = {
    5: ('A man walks 12 m north, then 16 m east, then 6 m west and then 12 m south. How far and in which direction '
        'is he from the starting point?',
        'এজন মানুহে 12 মিটাৰ উত্তৰ, তাৰ পিছত 16 মিটাৰ পূব, তাৰ পিছত 6 মিটাৰ পশ্চিম আৰু তাৰ পিছত 12 মিটাৰ দক্ষিণ দিশে '
        'খোজ কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত আৰু কোন দিশত?'),
    6: ('A man walks 3 km north, then 7 km west, then 3 km east and then 3 km south. How far is he from the '
        'starting point?',
        'এজন মানুহে 3 কিমি উত্তৰ, তাৰ পিছত 7 কিমি পশ্চিম, তাৰ পিছত 3 কিমি পূব আৰু তাৰ পিছত 3 কিমি দক্ষিণ দিশে খোজ '
        'কাঢ়ে। তেওঁ আৰম্ভণি স্থানৰ পৰা কিমান দূৰত?'),
    12: ('A man walks 3 km east, then 5 km north, then 3 km west and then 3 km south. Where is he now with respect '
         'to the starting point?',
         "এজন মানুহে 3 কিমি পূব, তাৰ পিছত 5 কিমি উত্তৰ, তাৰ পিছত 3 কিমি পশ্চিম আৰু তাৰ পিছত 3 কিমি দক্ষিণ দিশে খোজ "
         "কাঢ়ে। এতিয়া তেওঁ আৰম্ভণি স্থানৰ সাপেক্ষে ক'ত আছে?"),
    15: ('A man walks 4 km north, then 8 km east, then 5 km west and then 4 km south. Where is he now with respect '
         'to the starting point?',
         "এজন মানুহে 4 কিমি উত্তৰ, তাৰ পিছত 8 কিমি পূব, তাৰ পিছত 5 কিমি পশ্চিম আৰু তাৰ পিছত 4 কিমি দক্ষিণ দিশে খোজ "
         "কাঢ়ে। এতিয়া তেওঁ আৰম্ভণি স্থানৰ সাপেক্ষে ক'ত আছে?"),
    19: ('A man walks 3 km east, then 7 km south, then 3 km west and then 3 km north. Where is he now with respect '
         'to the starting point?',
         "এজন মানুহে 3 কিমি পূব, তাৰ পিছত 7 কিমি দক্ষিণ, তাৰ পিছত 3 কিমি পশ্চিম আৰু তাৰ পিছত 3 কিমি উত্তৰ দিশে খোজ "
         "কাঢ়ে। এতিয়া তেওঁ আৰম্ভণি স্থানৰ সাপেক্ষে ক'ত আছে?"),
    30: ('A man goes 5 km north from his home, then 9 km east, then 6 km west and then 5 km south. How far is he '
         'from his home?',
         'এজন মানুহ ঘৰৰ পৰা 5 কিমি উত্তৰ, তাৰ পিছত 9 কিমি পূব, তাৰ পিছত 6 কিমি পশ্চিম আৰু তাৰ পিছত 5 কিমি দক্ষিণ '
         'দিশে যায়। তেওঁ ঘৰৰ পৰা কিমান দূৰত?'),
    36: ('A man is facing east. He turns right and walks 5 km, then turns right again and walks 5 km. Which '
         'direction is he facing now?',
         'এজন মানুহ পূবলৈ মুখ কৰি আছে। তেওঁ সোঁফালে ঘূৰি 5 কিমি খোজ কাঢ়ে, তাৰ পিছত পুনৰ সোঁফালে ঘূৰি 5 কিমি খোজ কাঢ়ে। '
         'এতিয়া তেওঁ কোন দিশলৈ মুখ কৰি আছে?'),
    46: ('A man walks 8 km south, then 10 km east, then 4 km west and then 8 km north. Where is he now with respect '
         'to the starting point?',
         "এজন মানুহে 8 কিমি দক্ষিণ, তাৰ পিছত 10 কিমি পূব, তাৰ পিছত 4 কিমি পশ্চিম আৰু তাৰ পিছত 8 কিমি উত্তৰ দিশে খোজ "
         "কাঢ়ে। এতিয়া তেওঁ আৰম্ভণি স্থানৰ সাপেক্ষে ক'ত আছে?"),
    53: ('A man walks 5 km south, then 20 km east, then 8 km west and then 5 km north. Where is he now with respect '
         'to the starting point?',
         "এজন মানুহে 5 কিমি দক্ষিণ, তাৰ পিছত 20 কিমি পূব, তাৰ পিছত 8 কিমি পশ্চিম আৰু তাৰ পিছত 5 কিমি উত্তৰ দিশে খোজ "
         "কাঢ়ে। এতিয়া তেওঁ আৰম্ভণি স্থানৰ সাপেক্ষে ক'ত আছে?"),
}


def legs_en(legs, unit):
    return ', '.join('%d %s %s' % (n, unit, d) for n, d in legs)


def legs_as(legs, unit):
    return ', '.join('%d %s %s' % (n, UNIT_AS[unit], DIR_AS[d]) for n, d in legs)


def off_en(x, y, unit):
    if x and y:
        return '%d %s east and %d %s north' % (abs(x), unit, abs(y), unit)
    if x:
        return '%d %s %s' % (abs(x), unit, 'east' if x > 0 else 'west')
    return '%d %s %s' % (abs(y), unit, 'north' if y > 0 else 'south')


def off_as(x, y, unit):
    u = UNIT_AS[unit]
    if x and y:
        return '%d %s পূব আৰু %d %s উত্তৰত' % (abs(x), u, abs(y), u)
    if x:
        return '%d %s %s' % (abs(x), u, 'পূব' if x > 0 else 'পশ্চিম')
    return '%d %s %s' % (abs(y), u, 'উত্তৰ' if y > 0 else 'দক্ষিণ')


def work(kind, n, key):
    unit = n.get('unit', 'km')
    if kind == 'distance':
        x, y = n['x'], n['y']
        k = n['k']
        d = int(math.isqrt(k))
        sq = '(%d² + %d²) = √%d = %s' % (abs(x), abs(y), k, key)
        return ('The walk %s leaves him %s of the start, so the straight-line distance is √%s'
                % (legs_en(n['legs'], unit), off_en(x, y, unit), sq),
                'খোজবোৰ %s ৰ পিছত তেওঁ আৰম্ভণিৰ পৰা %s থাকে, সেয়ে পোনপটীয়া দূৰত্ব √%s'
                % (legs_as(n['legs'], unit), off_as(x, y, unit), sq))
    if kind == 'where':
        x, y = n['x'], n['y']
        if x == 0 and y == 0:
            return ('The walk %s cancels itself, because every leg is answered by one of the same length in the '
                    'opposite direction' % legs_en(n['legs'], unit),
                    'খোজবোৰ %s এটাই আনটোৰ বিপৰীত দিশত একে জোখেৰে হোৱাৰ বাবে নিজেই কাটি যায়'
                    % legs_as(n['legs'], unit))
        return ('The walk %s leaves him %s of the start, so he stands %s'
                % (legs_en(n['legs'], unit), off_en(x, y, unit), key),
                'খোজবোৰ %s ৰ পিছত তেওঁ আৰম্ভণিৰ পৰা %s থাকে, সেয়ে তেওঁ %s ত থাকে'
                % (legs_as(n['legs'], unit), off_as(x, y, unit), key))
    if kind == 'facing':
        path = n.get('path') or [d for _, d in n['legs']]
        return ('Every turn is a quarter circle, so the heading runs %s and the last one is %s'
                % (' -> '.join(path), key),
                'প্ৰতিটো ঘূৰণ চাৰিভাগৰ এভাগ, সেয়ে মুখ %s ক্ৰমে সলনি হৈ শেষত %s হয়'
                % (' -> '.join(DIR_AS[d] for d in path), DIR_AS[n['facing']]))
    if kind == 'degree':
        return ('The man starts facing %s and the turns add up to %d quarter steps, and %d steps from %s is %s'
                % (n['start'], n['steps'], n['steps'], n['start'], key),
                'মানুহজনে %s লৈ মুখ কৰি থাকে আৰু ঘূৰণবোৰ যোগ হৈ %d চুক হয়, %s ৰ পৰা %d চুক %s'
                % (DIR_AS[n['start']], n['steps'], DIR_AS[n['start']], n['steps'], DIR_AS[n['res']]))
    if kind == 'relative':
        return ('Taking the last named place as the origin, the first relation puts one place one step away and the '
                'second puts the other one step away, and together they give %s' % key,
                'শেষৰ ঠাইক কেন্দ্ৰ ধৰি প্ৰথম সম্পৰ্কই এটা ঠাইক এখোজ আৰু দ্বিতীয়টোৱে আনটো ঠাইক এখোজ আঁতৰাই ৰাখে, '
                'দুয়ো মিলি %s দিয়ে' % DIR_AS[n['res']])
    if kind == 'shadow':
        when = {'morning': 'In the morning the sun stands in the east, and a shadow always falls on the side away from '
                            'the sun, so it falls to the west',
                'sunset': 'At sunset the sun stands in the west, and a shadow always falls on the side away from the '
                          'sun, so it falls to the east',
                'noon': 'At noon the sun stands due south over India, and a shadow always falls on the side away from '
                        'the sun, so it falls to the north'}[n['when']]
        return (when, {'morning': 'ৰাতিপুৱা সূৰ্য পূব দিশত থাকে, আৰু ছাঁ সদায় সূৰ্যৰ বিপৰীত ফালে পৰে, সেয়ে ছাঁ পশ্চিম '
                                  'দিশত পৰিব',
                       'sunset': 'সূৰ্যাস্তৰ সময়ত সূৰ্য পশ্চিম দিশত থাকে, আৰু ছাঁ সদায় সূৰ্যৰ বিপৰীত ফালে পৰে, সেয়ে ছাঁ '
                                 'পূব দিশত পৰিব',
                       'noon': 'দুপৰীয়া ভাৰতৰ ওপৰত সূৰ্য দক্ষিণ দিশত থাকে, আৰু ছাঁ সদায় সূৰ্যৰ বিপৰীত ফালে পৰে, সেয়ে ছাঁ '
                               'উত্তৰ দিশত পৰিব'}[n['when']])
    if kind == 'sunrise':
        return ('The sun rises in the east, so a man facing the rising sun looks east and his right hand points south',
                'সূৰ্য পূবত উদয় হয়, সেয়ে উদয় সূৰ্যলৈ চোৱা মানুহৰ মুখ পূবলৈ আৰু সোঁহাত দক্ষিণলৈ থাকে')
    if kind == 'village':
        return ('A is %d km north of B and C is %d km east of B, so A and C stand %d km apart on each axis and the gap '
                'is √(%d + %d) = %s' % (n['n1'], n['n2'], n['n1'], n['n1'] ** 2, n['n2'] ** 2, key),
                'A, B ৰ পৰা %d কিমি উত্তৰত আৰু C, B ৰ পৰা %d কিমি পূবত, সেয়ে দুয়ো অক্ষত %d কিমি আঁতৰত আৰু ব্যৱধান '
                '√(%d + %d) = %s' % (n['n1'], n['n2'], n['n1'], n['n1'] ** 2, n['n2'] ** 2, key))
    return ('The rule gives %s' % key, 'নিয়ম অনুসৰি %s' % key)


def reject(kind, key, wrong, n):
    en, as_ = [], []
    unit = n.get('unit', 'km')
    if kind == 'distance':
        legs = [l for l, _ in n['legs']]
        s, prod = sum(legs), 1
        for l in legs:
            prod *= l
        diff = abs(abs(n['x']) - abs(n['y']))
        for o in wrong:
            t = o['en']
            num = re.match(r'(\d+)', t)
            v = int(num.group(1)) if num else None
            if v == s:
                en.append('%s adds the legs instead of squaring them' % t)
                as_.append('%s এ খোজবোৰ যোগ কৰিছে, বৰ্গ কৰি যোগ কৰা নাই' % o['as'])
            elif v == diff:
                en.append('%s subtracts one side from the other' % t)
                as_.append('%s এ এটা বাহু আনটোৰ পৰা বাদ দিছে' % o['as'])
            elif v == prod:
                en.append('%s multiplies the legs' % t)
                as_.append('%s এ খোজবোৰ পূৰণ কৰিছে' % o['as'])
            else:
                en.append('%s is not the distance between the end and the start' % t)
                as_.append('%s শেষ বিন্দু আৰু আৰম্ভণিৰ মাজৰ দূৰত্ব নহয়' % o['as'])
        return '; '.join(en), ', '.join(as_)
    if kind == 'where':
        x, y = n['x'], n['y']
        for o in wrong:
            t = o['en']
            m = re.search(r'(north|south|east|west)', t)
            if 'At' in t:
                en.append('%s would need the legs to cancel, and they do not' % t)
                as_.append('%s ৰ বাবে খোজবোৰ কটাকটি যাব লাগে, কিন্তু নাযায়' % o['as'])
            elif m:
                d = m.group(1)
                ok = (d == 'east' and x > 0 and y == 0) or (d == 'west' and x < 0 and y == 0) or \
                     (d == 'north' and y > 0 and x == 0) or (d == 'south' and y < 0 and x == 0)
                if not ok:
                    axis_wrong = (d in ('east', 'west') and x == 0) or (d in ('north', 'south') and y == 0)
                    if axis_wrong:
                        en.append('%s names the wrong axis, because the walk leaves him on the %s axis'
                                  % (t, 'north-south' if y else 'east-west'))
                        as_.append('%s এ ভুল অক্ষ কৈছে, কাৰণ শেষ বিন্দু %s অক্ষত আছে'
                                   % (o['as'], 'উত্তৰ-দক্ষিণ' if y else 'পূব-পশ্চিম'))
                    elif (d in ('east', 'west')) and y != 0:
                        en.append('%s names the wrong axis, because the end is %d %s north as well' % (t, abs(y), unit))
                        as_.append('%s এ ভুল অক্ষ কৈছে, কাৰণ শেষ বিন্দু %d %s উত্তৰতো আছে' % (o['as'], abs(y), UNIT_AS[unit]))
                    else:
                        en.append('%s puts him on the wrong side of the start' % t)
                        as_.append('%s এ তেওঁক আৰম্ভণিৰ ভুল ফালে ৰাখিছে' % o['as'])
            else:
                en.append('%s is not where the legs end' % t)
                as_.append('%s খোজবোৰে শেষ কৰা ঠাই নহয়' % o['as'])
        return '; '.join(en), ', '.join(as_)
    if kind in ('facing', 'degree', 'relative'):
        res = (n.get('facing') or n.get('res'))
        for o in wrong:
            t = o['en']
            d = t.lower().replace('-', '-')
            if d in ORDER:
                delta = (ORDER.index(d) - ORDER.index(res)) % 8
                en.append('%s is %d quarter turns away from the answer' % (t, min(delta, 8 - delta)))
                as_.append('%s উত্তৰৰ পৰা %d চুক আঁতৰত' % (o['as'], min(delta, 8 - delta)))
            else:
                en.append('%s is not a compass direction here' % t)
                as_.append('%s ইয়াত দিশ নহয়' % o['as'])
        return '; '.join(en), ', '.join(as_)
    if kind in ('shadow', 'sunrise'):
        return ('; '.join('%s is not the direction opposite the sun' % o['en'] for o in wrong),
                ', '.join('%s সূৰ্যৰ বিপৰীত দিশ নহয়' % o['as'] for o in wrong))
    if kind == 'village':
        return ('; '.join('%s is not the diagonal between the two villages' % o['en'] for o in wrong),
                ', '.join('%s দুয়ো গাঁৱৰ মাজৰ কৰ্ণ নহয়' % o['as'] for o in wrong))
    return ('; '.join('%s does not follow' % o['en'] for o in wrong),
            ', '.join('%s নিমিলে' % o['as'] for o in wrong))


def main():
    qs = json.load(open(F, encoding='utf8'))
    old = json.load(open('/tmp/b1141.json', encoding='utf8'))
    for i, (en, as_) in STEM_FIX.items():
        qs[i]['q']['en'] = en
        qs[i]['q']['as'] = as_
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = D.solve(i, old[i]['q']['en'], q['options'], q['options'][key]['en'])
        if i in STEM_FIX:                        # the rebuilt stem must give the same answer
            again = D.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
            assert again and again[0] == q['options'][key]['en'], (i, again)
            got, kind, n = again
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(kind, k_en, wrong, n)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, en_r),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for i, x in enumerate(texts):
            idx[x].append(i)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()

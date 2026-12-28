"""Batch 1139: write the clock and calendar working in both languages."""
import json
import sys

sys.path.insert(0, 'audit')
import clock1139 as C  # noqa: E402
import render  # noqa: E402

F = C.F

# rows whose stem allowed a second true answer, rebuilt so only one option can stand
STEM_FIX = {
    45: ('How many times in a day are the hands of a clock in a straight line with the two hands pointing in '
         'opposite directions?',
         'এদিনত কিমানবাৰ ঘড়ীৰ দুয়ো কাঁটা পোন ৰেখাত কিন্তু পৰস্পৰ বিপৰীত দিশত থাকে?'),
    90: ('If the first day of an ordinary year is a Friday, what day is the first day of the next year?',
         'এটা সাধাৰণ বছৰৰ প্ৰথম দিনটো শুক্ৰবাৰ হ\'লে তাৰ পিছৰ বছৰৰ প্ৰথম দিনটো কি বাৰ হয়?'),
}

AS_DAY = {'Monday': 'সোমবাৰ', 'Tuesday': 'মঙলবাৰ', 'Wednesday': 'বুধবাৰ', 'Thursday': 'বৃহস্পতিবাৰ',
          'Friday': 'শুক্ৰবাৰ', 'Saturday': 'শনিবাৰ', 'Sunday': 'দেওবাৰ'}
AS_MONTH = {'January': 'জানুৱাৰী', 'February': 'ফেব্ৰুৱাৰী', 'March': 'মাৰ্চ', 'April': 'এপ্ৰিল',
            'May': 'মে', 'June': 'জুন', 'July': 'জুলাই', 'August': 'আগষ্ট', 'September': 'ছেপ্তেম্বৰ',
            'October': 'অক্টোবৰ', 'November': 'নৱেম্বৰ', 'December': 'ডিচেম্বৰ'}


def en_working(kind, n, key, opts, wrong):
    """the sentence that shows the working, in English"""
    if kind == 'angle':
        if n['mi']:
            return ('The hour hand stands at 30 x %d + 0.5 x %d = %g degrees and the minute hand at 6 x %d = %g degrees, '
                    'so the gap is %g degrees, which is already under 180'
                    % (n['h'] % 12, n['mi'], n['ha'], n['mi'], n['ma'], abs(n['ha'] - n['ma'])))
        return ('At %d o\'clock the hour hand stands at 30 x %d = %g degrees and the minute hand at 0 degrees, so the '
                'gap is %g degrees' % (n['h'], n['h'] % 12, n['ha'], n['a']))
    if kind == 'together':
        return ('The minute hand gains 5.5 degrees a minute on the hour hand, and at %d o\'clock it is 30 x %d = %d '
                'degrees behind, so it catches up after %d / 5.5 = %d/%d = %d minutes and %d/11 of a minute'
                % (n['h'], n['h'], 30 * n['h'], 30 * n['h'], 60 * n['h'], 11, n['whole'], n['frac']))
    if kind == 'coincide_day':
        return ('The minute hand laps the hour hand 11 times in 12 hours, so in 24 hours it laps it 2 x 11 times')
    if kind == 'coincide_12':
        return ('The minute hand starts level with the hour hand and laps it 11 times before the two are level again '
                'at 12 o\'clock, so the count is 11')
    if kind == 'straight_day':
        return 'The hands point opposite ways 11 times in 12 hours, so in 24 hours the count is 2 x 11 = 22'
    if kind == 'right_day':
        return ('The hands are at right angles twice in each of the 11 laps the minute hand makes in 12 hours, so 22 in '
                '12 hours and 44 in a day')
    if kind == 'mirror':
        return ('A mirror turns the dial about the 12-6 line, so the mirror time is 11:60 minus the given time, and '
                '11:60 - %d:%02d = %d:%02d' % (n['h'], n['mi'], n['mh'], n['mm']))
    if kind == 'gain_show':
        return ('The clock gains %d minutes in each hour, so in %d hours it gains %d x %d = %d minutes, and it reads '
                '%d:%02d instead of %d:00' % (n['g'], n['hrs'], n['g'], n['hrs'], n['gain'], n['h'], n['mi'], n['hrs']))
    if kind == 'lose_show':
        return ('The clock loses %d minutes in each hour, so in %d hours it loses %d x %d = %d minutes, and it reads '
                '%d:%02d instead of %d:00' % (n['g'], n['hrs'], n['g'], n['hrs'], n['loss'], n['h'], n['mi'], n['hrs']))
    if kind == 'gain_day':
        return ('The clock gains %d seconds every hour, so in 24 hours it gains %d x 24 = %d seconds, and 60 seconds '
                'make a minute' % (n['g'], n['g'], n['secs']))
    if kind == 'lose_days':
        return ('The clock loses %d minutes a day, so to lose 60 minutes it needs 60 / %d = %d days'
                % (n['g'], n['g'], n['days']))
    if kind == 'days_year':
        return ('A leap year has February with 29 days, so 31 + 29 + 31 + 30 + 31 + 30 + 31 + 31 + 30 + 31 + 30 + 31 '
                'adds to 366')
    if kind == 'leap_count':
        return ('From %d to %d the leap years are the ones divisible by 4, with 2000 counted because it divides by 400, '
                'and there are %d of them' % (n['a'], n['b'], n['n']))
    if kind == 'leap_pick':
        return ('A year is a leap year when it divides by 4, and a century year only when it divides by 400, so the '
                'only one that qualifies is %s' % key)
    if kind == 'odd_years':
        return ('%d years hold %d ordinary and %d leap years, and %d + 2 x %d = %d days leave %d odd days'
                % (n['n'], n['n'] - n['n'] // 4, n['n'] // 4, n['n'] - n['n'] // 4, n['n'] // 4,
                   (n['n'] - n['n'] // 4) + 2 * (n['n'] // 4), n['od']))
    if kind == 'odd_year_plain':
        return ('365 days are 52 weeks and 1 day, so an ordinary year leaves 1 odd day')
    if kind == 'odd_year_leap':
        return ('366 days are 52 weeks and 2 days, so a leap year leaves 2 odd days')
    if kind == 'date_day':
        return ('Counting back from 1 January 2000, a Saturday, the date is %d days earlier, and %d days leave %d odd '
                'days, which walks the week back to %s' % (-n['gap'], -n['gap'], n['od'], n['day'])
                if n['gap'] < 0 else
                'Counting from 1 January 2000, a Saturday, the date is %d days later, and %d days leave %d odd days, '
                'which walks the week on to %s' % (n['gap'], n['gap'], n['od'], n['day']))
    if kind == 'shift':
        return ('%d days are %d weeks and %d odd days, so the week moves %s %d places'
                % (n['n'], n['n'] // 7, n['step'], 'back' if n['back'] else 'on', n['step']))
    if kind == 'repeat':
        return ('A year\'s calendar comes back when the same number of odd days has piled up and the leap rule agrees, '
                'and the first year that satisfies both is %d' % n['r'])
    if kind == 'leap_repeat':
        return ('A leap year shifts the week by two days, and the four-step leap cycle brings the same weekday and the '
                'same leap type back after 28 years')
    if kind == 'first_last':
        return ('366 days are 52 weeks and 2 days, so the year starts on one day and ends two weekdays later')
    if kind == 'two_dates':
        return ('From %d-%02d-%02d to %d-%02d-%02d there are %d days, that is %d odd days, so %s moves on to %s'
                % (n['y1'], n['m1'], n['d1'], n['y2'], n['m2'], n['d2'], n['gap'], n['step'], n['wd'], n['res']))
    if kind == 'generic_last':
        return ('An ordinary year has 365 days, that is 52 weeks and 1 day, so the year ends on the same weekday it '
                'started and the next year opens one day later')
    if kind == 'month_day':
        return ('From the 1st to the %dth there are %d days, that is %d odd days, so the weekday moves %d places'
                % (n['target'], n['gap'], n['step'], n['step']))
    return 'The rule gives %s' % key


def as_working(kind, n, key, key_as, opts, wrong):
    if kind == 'angle':
        return ('ঘণ্টাৰ কাঁটা %g ডিগ্ৰীত আৰু মিনিটৰ কাঁটা %g ডিগ্ৰীত থাকে, সেয়ে দুয়োৰে মাজৰ ব্যৱধান %g ডিগ্ৰী'
                % (n['ha'], n['ma'], abs(n['ha'] - n['ma'])))
    if kind == 'together':
        return ('মিনিটৰ কাঁটাই ঘণ্টাৰ কাঁটাতকৈ মিনিটত 5.5 ডিগ্ৰী আগবাঢ়ে, আৰু %d বজাত সি %d ডিগ্ৰী পিছত থাকে, '
                'সেয়ে %d/5.5 = %d/%d মিনিটত লগ ধৰে' % (n['h'], 30 * n['h'], 30 * n['h'], 60 * n['h'], 11))
    if kind == 'coincide_day':
        return '১২ ঘণ্টাত মিনিটৰ কাঁটাই ঘণ্টাৰ কাঁটাক ১১ বাৰ অতিক্ৰম কৰে, সেয়ে ২৪ ঘণ্টাত ২২ বাৰ'
    if kind == 'coincide_12':
        return 'মিনিটৰ কাঁটাই ১২ ঘণ্টাত ঘণ্টাৰ কাঁটাক ১১ বাৰ অতিক্ৰম কৰে'
    if kind == 'straight_day':
        return '১২ ঘণ্টাত কাঁটা দুটা ১১ বাৰ বিপৰীত দিশত থাকে, সেয়ে ২৪ ঘণ্টাত ২২ বাৰ'
    if kind == 'right_day':
        return '১২ ঘণ্টাত ২২ বাৰ সৰলকোণ হয়, সেয়ে এদিনত ৪৪ বাৰ'
    if kind == 'gain_show':
        return ('ঘড়ীটোৱে প্ৰতি ঘণ্টাত %d মিনিট বেছি যায়, সেয়ে %d ঘণ্টাত %d মিনিট বেছি গৈ %d:%02d দেখুৱায়'
                % (n['g'], n['hrs'], n['gain'], n['h'], n['mi']))
    if kind == 'lose_show':
        return ('ঘড়ীটোৱে প্ৰতি ঘণ্টাত %d মিনিট কম যায়, সেয়ে %d ঘণ্টাত %d মিনিট কম গৈ %d:%02d দেখুৱায়'
                % (n['g'], n['hrs'], n['loss'], n['h'], n['mi']))
    if kind == 'gain_day':
        return ('ঘড়ীটোৱে ঘণ্টাত %d ছেকেণ্ড বেছি যায়, সেয়ে ২৪ ঘণ্টাত %d ছেকেণ্ড, অৰ্থাৎ %d মিনিট'
                % (n['g'], n['secs'], n['mins']))
    if kind == 'lose_days':
        return ('ঘড়ীটোৱে দিনত %d মিনিট কম যায়, সেয়ে ৬০ মিনিট কম যাবলৈ 60 / %d = %d দিন লাগে'
                % (n['g'], n['g'], n['days']))
    if kind == 'days_year':
        return 'অধিবৰ্ষৰ ফেব্ৰুৱাৰীত ২৯ দিন থাকে, সেয়ে মুঠ ৩৬৬ দিন'
    if kind == 'leap_count':
        return ('%d ৰ পৰা %d লৈ ৪ ৰে বিভাজ্য বছৰবোৰ অধিবৰ্ষ, ২০০০ও ধৰা হয় কাৰণ সি ৪০০ ৰে বিভাজ্য, সেয়ে %d টা'
                % (n['a'], n['b'], n['n']))
    if kind == 'leap_pick':
        return '৪ ৰে বিভাজ্য বছৰ অধিবৰ্ষ, আৰু শতিকাৰ বছৰ কেৱল ৪০০ ৰে বিভাজ্য হ\'লে, সেয়ে কেৱল %s' % key_as
    if kind == 'odd_years':
        return ('%d বছৰত %d সাধাৰণ আৰু %d অধিবৰ্ষ বছৰ থাকে, সেয়ে %d দিনৰ পৰা %d অতিৰিক্ত দিন'
                % (n['n'], n['n'] - n['n'] // 4, n['n'] // 4,
                   (n['n'] - n['n'] // 4) + 2 * (n['n'] // 4), n['od']))
    if kind == 'odd_year_plain':
        return '৩৬৫ দিনত ৫২ সপ্তাহ আৰু ১ দিন, সেয়ে সাধাৰণ বছৰত ১ অতিৰিক্ত দিন'
    if kind == 'odd_year_leap':
        return '৩৬৬ দিনত ৫২ সপ্তাহ আৰু ২ দিন, সেয়ে অধিবৰ্ষত ২ অতিৰিক্ত দিন'
    if kind == 'date_day':
        if n['gap'] < 0:
            return ('১ জানুৱাৰী ২০০০, এটা শনিবাৰ, ৰ পৰা %d দিন আগত সেই তাৰিখ পৰে, আৰু %d দিনে %d অতিৰিক্ত দিন দিয়ে, '
                    'সেয়ে বাৰ %s হয়' % (-n['gap'], -n['gap'], n['od'], AS_DAY[n['day']]))
        return ('১ জানুৱাৰী ২০০০, এটা শনিবাৰ, ৰ পৰা %d দিন পিছত সেই তাৰিখ পৰে, আৰু %d দিনে %d অতিৰিক্ত দিন দিয়ে, '
                'সেয়ে বাৰ %s হয়' % (n['gap'], n['gap'], n['od'], AS_DAY[n['day']]))
    if kind == 'shift':
        return ('%d দিনত %d সপ্তাহ আৰু %d অতিৰিক্ত দিন, সেয়ে বাৰ %d ঘৰ %s যায়'
                % (n['n'], n['n'] // 7, n['step'], n['step'], 'পিছলৈ' if n['back'] else 'আগলৈ'))
    if kind == 'repeat':
        return 'একে সংখ্যক অতিৰিক্ত দিন আৰু একে অধিবৰ্ষ নিয়ম হলে বছৰৰ পাঁজি ঘূৰি আহে, আৰু প্ৰথম এনে বছৰ %d' % n['r']
    if kind == 'leap_repeat':
        return 'অধিবৰ্ষই বাৰ দুঘৰ আগবঢ়ায়, আৰু চাৰি বছৰৰ চক্ৰই ২৮ বছৰত একে বাৰ আৰু একে অধিবৰ্ষ ৰূপ ঘূৰাই আনে'
    if kind == 'first_last':
        return '৩৬৬ দিনত ৫২ সপ্তাহ আৰু ২ দিন, সেয়ে বছৰে এটা বাৰত আৰম্ভ হৈ দুঘৰ পিছৰ বাৰত শেষ হয়'
    if kind == 'two_dates':
        return ('%d-%02d-%02d ৰ পৰা %d-%02d-%02d লৈ %d দিন, অৰ্থাৎ %d অতিৰিক্ত দিন, সেয়ে %s ৰ পৰা %s হয়'
                % (n['y1'], n['m1'], n['d1'], n['y2'], n['m2'], n['d2'], n['gap'], n['step'],
                   AS_DAY[n['wd']], AS_DAY[n['res']]))
    if kind == 'generic_last':
        return 'সাধাৰণ বছৰত ৩৬৫ দিন, অৰ্থাৎ ৫২ সপ্তাহ আৰু ১ দিন, সেয়ে বছৰটো যি বাৰত আৰম্ভ হয় সেই বাৰতেই শেষ হয় আৰু পিছৰ বছৰ এঘৰ আগবাঢ়ি আৰম্ভ হয়'
    if kind == 'month_day':
        return '১ তাৰিখৰ পৰা %d তাৰিখলৈ %d দিন, অৰ্থাৎ %d অতিৰিক্ত দিন, সেয়ে বাৰ %d ঘৰ আগবাঢ়ে' % (
            n['target'], n['gap'], n['step'], n['step'])
    return 'নিয়ম অনুসৰি %s' % key_as


AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def plain(s):
    return s.translate(AS_DIGITS)


def main():
    qs = json.load(open(F, encoding='utf8'))
    old = json.load(open('/tmp/b1139.json', encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = C.solve(i, old[i]['q']['en'], q['options'], q['options'][key]['en'])
        if i in STEM_FIX:
            q['q']['en'], q['q']['as'] = STEM_FIX[i]
            q['q']['as'] = plain(q['q']['as'])
        if i == 90:
            q['correct'] = [o['en'] for o in q['options']].index('Saturday')
            key = q['correct']
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        clock_kind = kind in ('angle', 'together', 'coincide_day', 'coincide_12', 'straight_day',
                              'right_day', 'mirror', 'gain_show', 'lose_show', 'gain_day', 'lose_days')
        why_en = ('would need a different position of the two hands' if clock_kind
                  else 'would need a different count of days')
        why_as = ('ৰ বাবে কাঁটা দুটাৰ আন অৱস্থান লাগিব' if clock_kind else 'ৰ বাবে আন দিনৰ গণনা লাগিব')
        rej_en = 'The other three values do not follow: %s' % ', '.join('%s %s' % (o['en'], why_en) for o in wrong)
        rej_as = 'আন তিনিটা মান নিমিলে: %s' % ', '.join('%s %s' % (o['as'], why_as) for o in wrong)
        if kind == 'mirror':
            en_w = ('A mirror turns the dial about the 12-6 line, so the mirror time is 11:60 minus the given time, and '
                    '11:60 - %d:%02d = %d:%02d' % (n['h'], n['mi'], n['mh'], n['mm']))
            as_w = ('দাপোণে ডায়েলখন ১২-৬ ৰেখাৰে ওলোটা কৰে, সেয়ে দাপোণৰ সময় 11:60 ৰ পৰা দিয়া সময় বাদ দিলে পোৱা যায়, '
                    'আৰু 11:60 - %d:%02d = %d:%02d' % (n['h'], n['mi'], n['mh'], n['mm']))
        else:
            en_w = en_working(kind, n, k_en, q['options'], wrong)
            as_w = as_working(kind, n, k_en, k_as, q['options'], wrong)
        en = '%s. So the answer is %s. %s.' % (en_w, k_en.rstrip('.'), rej_en)
        as_ = plain('%s। সেয়ে উত্তৰ %s। %s।' % (as_w, k_as.rstrip('।'), rej_as))
        q['explanation'] = {'en': en, 'as': as_}
        texts.append(en)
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

"""Rebuild the pipes-and-cisterns explanations from each row's own arithmetic.

Every row is solved from its stem (rates in tank per hour, combined, inverted),
the answer is checked against the key, and the text names the rule, the actual
fractions, what each wrong option is a misreading of, and a Check line.

    python3 audit/gen_pipes.py <file.json> [--write]
"""
import json
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    return str(fr.numerator) if fr.denominator == 1 else '%d/%d' % (fr.numerator, fr.denominator)


def solve(stem):
    s = stem.lower()
    n = [int(x) for x in re.findall(r'\d+', stem)]
    if 'litres per hour' in s:
        return 'cap', (Fr(n[0]), Fr(n[1]))
    if 'alternately' in s:
        return 'alt', (Fr(n[0]), Fr(n[1]))
    if 'three pipes' in s:
        return 'three', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'leak' in s:
        return 'leak', (Fr(n[0]), Fr(n[1]))
    if 'with an outlet open' in s:
        return 'outlet', (Fr(n[0]), Fr(n[1]))
    if 'while an outlet pipe' in s:
        return 'two_out', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'opened first for' in s:
        return 'first', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'together fill a tank in' in s:
        return 'alone', (Fr(n[0]), Fr(n[1]))
    if 'is closed after' in s:
        return 'closed', (Fr(n[0]), Fr(n[1]), Fr(n[2]))
    if 'can empty it in' in s or 'empties it in' in s:
        return 'fill_empty', (Fr(n[0]), Fr(n[1]))
    return 'two', (Fr(n[0]), Fr(n[1]))


def answer(kind, a):
    if kind == 'cap':
        r, t = a
        return r * t
    if kind == 'three':
        return 1 / sum(1 / x for x in a)
    if kind in ('leak', 'fill_empty', 'outlet'):
        x, y = a
        return 1 / (1 / x - 1 / y)
    if kind == 'two_out':
        x, y, z = a
        return 1 / (1 / x + 1 / y - 1 / z)
    if kind == 'first':
        x, y, k = a
        return (1 - k / x) * y
    if kind == 'alone':
        t, x = a
        return 1 / (1 / t - 1 / x)
    if kind == 'closed':
        x, y, k = a
        return k + (1 - k * (1 / x + 1 / y)) * y
    if kind == 'alt':
        x, y = a
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        left = 1 - whole * cyc
        if left == 0:
            return Fr(whole * 2)
        if left <= 1 / x:
            return Fr(whole * 2) + left * x
        return Fr(whole * 2 + 1) + (left - 1 / x) * y
    x, y = a
    return 1 / (1 / x + 1 / y)


def hours_text(fr):
    fr = Fr(fr)
    whole = int(fr)
    rest = fr - whole
    if rest == 0:
        return '%d hours' % whole
    mins = rest * 60
    if mins.denominator == 1:
        return '%d hours %d minutes' % (whole, int(mins))
    return '%d hours %s minutes' % (whole, f(mins))


def hours_text_as(fr):
    fr = Fr(fr)
    whole = int(fr)
    rest = fr - whole
    if rest == 0:
        return '%d ঘণ্টা' % whole
    mins = rest * 60
    if mins.denominator == 1:
        return '%d ঘণ্টা %d মিনিট' % (whole, int(mins))
    return '%d ঘণ্টা %s মিনিট' % (whole, f(mins))


def errors(kind, a):
    x, y = a[0], a[1]
    out = []
    if kind in ('two', 'fill_empty', 'leak', 'outlet', 'alone', 'closed'):
        out = [('sum of the two times', x + y), ('difference of the two times', abs(x - y)),
               ('average of the two times', (x + y) / 2), ('product of the two times', x * y),
               ('rate added the wrong way round', 1 / (1 / x + 1 / y)),
               ('rate subtracted the wrong way round', 1 / abs(1 / x - 1 / y))]
    elif kind == 'three':
        t = list(a)
        out = [('sum of the three times', sum(t)), ('average of the three times', sum(t) / 3),
               ('smallest of the three times', min(t)), ('largest of the three times', max(t)),
               ('product of the three times', t[0] * t[1] * t[2])]
    elif kind == 'cap':
        r, t = a
        out = [('sum of rate and time', r + t), ('difference of rate and time', abs(r - t)),
               ('twice the capacity', 2 * r * t), ('half the capacity', r * t / 2)]
    elif kind == 'first':
        x2, y2, k = a
        out = [('the part A filled, taken as the answer', k / x2),
               ('B working from the start', 1 / (1 / x2 + 1 / y2)),
               ('A time plus B time', x2 + y2)]
    elif kind == 'two_out':
        out = [('outlet added instead of subtracted', 1 / (1 / x + 1 / y + 1 / a[2])),
               ('sum of the three times', x + y + a[2])]
    elif kind == 'alt':
        out = [('sum of the two times', x + y), ('two hours per cycle counted once', (x + y) / 2)]
    return out


ERR_EN = {
    'sum of the two times': 'adding the two times, which fills the tank twice over',
    'difference of the two times': 'subtracting the two times, which has no rate behind it',
    'average of the two times': 'averaging the two times, which ignores the rates',
    'product of the two times': 'multiplying the two times, which is not a time at all',
    'rate added the wrong way round': 'adding the emptying pipe rate instead of subtracting it',
    'rate subtracted the wrong way round': 'flipping the difference of the two rates',
    'sum of the three times': 'adding the three times together',
    'average of the three times': 'averaging the three times instead of adding their rates',
    'smallest of the three times': 'taking the fastest pipe alone and ignoring the other two',
    'largest of the three times': 'taking the slowest pipe alone and ignoring the other two',
    'product of the three times': 'multiplying the three times together',
    'sum of rate and time': 'adding the rate to the time',
    'difference of rate and time': 'subtracting the time from the rate',
    'twice the capacity': 'doubling the capacity',
    'half the capacity': 'halving the capacity',
    'the part A filled, taken as the answer': 'reporting the part A filled instead of the time B needs',
    'B working from the start': 'letting both pipes work from the start',
    'A time plus B time': 'adding A time and B time',
    'outlet added instead of subtracted': 'adding the outlet rate instead of subtracting it',
    'two hours per cycle counted once': 'counting each two-hour cycle as one hour',
    'stops at the last complete cycle': 'stopping at the last complete cycle, before the leftover part is filled',
    'rounds up to the next whole hour': 'rounding the exact time up to the next whole hour',
    'drops the leftover part': 'ignoring the part filled inside the last hour',
}
ERR_AS = {
    'sum of the two times': 'দুটা সময় যোগ কৰি, অৰ্থাৎ টেংকি দুবাৰ ভৰোৱা যেন ধৰি',
    'difference of the two times': 'দুটা সময় বিয়োগ কৰি, যাৰ পিছত কোনো হাৰ নাই',
    'average of the two times': 'দুটা সময়ৰ গড় লৈ, হাৰলৈ নাচাই',
    'product of the two times': 'দুটা সময় পূৰণ কৰি, যি সময়েই নহয়',
    'rate added the wrong way round': 'খালী কৰা পাইপৰ হাৰ বিয়োগ নকৰি যোগ কৰি',
    'rate subtracted the wrong way round': 'হাৰৰ পাৰ্থক্য ওলোটা কৰি',
    'sum of the three times': 'তিনিটা সময় যোগ কৰি',
    'average of the three times': 'তিনিটা সময়ৰ গড় লৈ, হাৰৰ যোগফল নলৈ',
    'smallest of the three times': 'আটাইতকৈ কম সময়ৰ পাইপটো অকলে ধৰি',
    'largest of the three times': 'আটাইতকৈ বেছি সময়ৰ পাইপটো অকলে ধৰি',
    'product of the three times': 'তিনিটা সময় পূৰণ কৰি',
    'sum of rate and time': 'হাৰৰ লগত সময় যোগ কৰি',
    'difference of rate and time': 'হাৰৰ পৰা সময় বিয়োগ কৰি',
    'twice the capacity': 'ধাৰণক্ষমতা দুগুণ কৰি',
    'half the capacity': 'ধাৰণক্ষমতা আধা কৰি',
    'the part A filled, taken as the answer': 'A এ ভৰোৱা অংশকে উত্তৰ ধৰি, B ৰ সময় নধৰি',
    'B working from the start': 'দুয়ো পাইপ আৰম্ভণিৰে পৰা খোলা বুলি ধৰি',
    'A time plus B time': 'A ৰ সময়ৰ লগত B ৰ সময় যোগ কৰি',
    'outlet added instead of subtracted': 'আউটলেটৰ হাৰ বিয়োগ নকৰি যোগ কৰি',
    'two hours per cycle counted once': 'দুই ঘণ্টাৰ চক্ৰক এঘণ্টা ধৰি',
    'stops at the last complete cycle': 'শেষ সম্পূৰ্ণ চক্ৰতে ৰৈ যাই, বাকী অংশ নধৰি',
    'rounds up to the next whole hour': 'সঠিক সময়ক পৰৱৰ্তী পূৰ্ণ ঘণ্টালৈ ঘূৰাই',
    'drops the leftover part': 'শেষ ঘণ্টাত ভৰা অংশ এৰি দি',
}


def wrongs(kind, a, opts, key, ans=None, rate=None):
    """One clause per wrong option, naming the slip when the value matches one."""
    cands = list(errors(kind, a))
    if kind == 'alt' and ans is not None:
        x, y = a
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        cands += [('stops at the last complete cycle', Fr(whole * 2)),
                  ('rounds up to the next whole hour', Fr(-(-ans.numerator // ans.denominator)))]
    bits, bits_as = [], []
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        name = None
        for nm, v in cands:
            if o['_val'] is not None and Fr(v) == Fr(o['_val']):
                name = nm
                break
        if name:
            bits.append('%s comes from %s' % (o['en'], ERR_EN[name]))
            bits_as.append('%s %s পোৱা যায়' % (o['as'], ERR_AS[name]))
        elif kind == 'first' and o['_val']:
            left = 1 - a[2] / a[0]
            bits.append('%s would have B fill %s of the tank, but only %s is left for it'
                        % (o['en'], f(o['_val'] / a[1]), f(left)))
            bits_as.append('%s ঘণ্টাত B এ %s অংশ ভৰালেহেঁতেন, কিন্তু বাকী আছে মাত্ৰ %s অংশ'
                           % (o['as'], f(o['_val'] / a[1]), f(left)))
        elif rate is not None and kind != 'cap' and o['_val']:
            bits.append('%s would need a rate of %s of the tank an hour, but the pipes give %s'
                        % (o['en'], f(1 / o['_val']), f(rate)))
            bits_as.append('%s ৰ বাবে ঘণ্টাত %s অংশ হাৰ লাগিলহেঁতেন, কিন্তু পাইপে %s অংশ দিয়ে'
                           % (o['as'], f(1 / o['_val']), f(rate)))
        elif rate is not None and kind == 'cap' and o['_val']:
            bits.append('%s litres would need %s litres an hour, but the rate is %s'
                        % (o['en'], f(o['_val'] / a[1]), f(a[0])))
            bits_as.append('%s লিটাৰৰ বাবে ঘণ্টাত %s লিটাৰ লাগিলহেঁতেন, কিন্তু হাৰ %s'
                           % (o['as'], f(o['_val'] / a[1]), f(a[0])))
        else:
            bits.append('%s is a value these rates never give' % o['en'])
            bits_as.append('%s এই হাৰে কেতিয়াও নিদিয়ে' % o['as'])
    return '; '.join(bits), '; '.join(bits_as)


def unit_of(kind):
    return 'litres' if kind == 'cap' else 'hours'


def explain(i, kind, a, ans, opts, key):
    x, y = a[0], a[1]
    u = unit_of(kind)
    if kind == 'cap':
        r, t = a
        en = ("The capacity is the rate multiplied by the time the pipe runs, because the rate is the number of "
              "litres delivered in one hour. Here the pipe gives %d litres every hour and runs for %d hours, so the "
              "capacity is %d x %d = %d litres. Nothing else enters the sum: there is no outlet and no second pipe "
              "in this row, so the tank is exactly as big as the water delivered. ") % (r, t, r, t, r * t)
        as_ = ("ধাৰণক্ষমতা = প্ৰতি ঘণ্টাৰ হাৰ x মুঠ সময়, কাৰণ হাৰ মানে এঘণ্টাত পৰা লিটাৰ। ইয়াত পাইপে প্ৰতি ঘণ্টাত "
               "%d লিটাৰ দিয়ে আৰু %d ঘণ্টা চলে, গতিকে ধাৰণক্ষমতা %d x %d = %d লিটাৰ। এই শাৰীত কোনো আউটলেট বা "
               "দ্বিতীয় পাইপ নাই, গতিকে টেংকি ঠিক সিমানেই ডাঙৰ। ") % (r, t, r, t, r * t)
    elif kind == 'three':
        p, q, r = a
        lcm = 1
        for v in a:
            g = Fr(lcm).denominator
            lcm = lcm * int(v) // __import__('math').gcd(lcm, int(v))
        en = ("Work in tank per hour. Pipe A fills 1/%s, pipe B 1/%s and pipe C 1/%s of the tank each hour. Over "
              "%d hours A alone would fill %d tanks, B %d and C %d, so the three together fill %d tanks in %d hours. "
              "So the joint rate is %s of a tank an hour, and the tank fills in %s hours. ") % (
            p, q, r, lcm, lcm // int(p), lcm // int(q), lcm // int(r),
            lcm // int(p) + lcm // int(q) + lcm // int(r), lcm,
            f(1 / p + 1 / q + 1 / r), f(ans))
        as_ = ("প্ৰতি ঘণ্টাৰ হাৰেৰে ভাবো। পাইপ A এ 1/%s, B এ 1/%s আৰু C এ 1/%s অংশ ভৰায়। %d ঘণ্টাত A অকলেই %d "
               "টেংকি, B এ %d আৰু C এ %d টেংকি ভৰালেহেঁতেন, গতিকে তিনিও লগ হৈ %d ঘণ্টাত %d টেংকি ভৰায়। অৰ্থাৎ "
               "মুঠ হাৰ %s প্ৰতি ঘণ্টাত, আৰু টেংকি %s ঘণ্টাত ভৰে। ") % (
            p, q, r, lcm, lcm // int(p), lcm // int(q), lcm // int(r),
            lcm, lcm // int(p) + lcm // int(q) + lcm // int(r),
            f(1 / p + 1 / q + 1 / r), f(ans))
    elif kind in ('fill_empty', 'leak', 'outlet'):
        what = {'fill_empty': 'the emptying pipe', 'leak': 'the leak', 'outlet': 'the outlet'}[kind]
        en = ("The filler adds 1/%s of the tank every hour and %s takes away 1/%s, so the net gain is 1/%s - 1/%s = "
              "%s of the tank per hour. Inverting that net rate gives %s hours. The two rates are subtracted because "
              "they work in opposite directions; adding them would say the tank fills faster with the outlet open, "
              "which the numbers rule out. ") % (x, what, y, x, y, f(1 / x - 1 / y), f(ans))
        as_ = ("ভৰোৱা পাইপে প্ৰতি ঘণ্টাত 1/%s অংশ ভৰায় আৰু %s এ 1/%s অংশ আঁতৰায়, গতিকে মুঠ লাভ 1/%s - 1/%s = %s "
               "অংশ প্ৰতি ঘণ্টাত। এই হাৰ ওলোটা কৰিলে %s ঘণ্টা পোৱা যায়। দুয়ো হাৰ বিয়োগ কৰা হৈছে কাৰণ দুয়ো "
               "বিপৰীত দিশত কাম কৰে; যোগ কৰিলে আউটলেট খোলা অৱস্থাত টেংকি সোনকালে ভৰা যেন হয়, যি সম্ভৱ নহয়। ") % (
            x, {'leak': 'জলপ্লাৱনে', 'outlet': 'আউটলেটে', 'fill_empty': 'খালী কৰা পাইপে'}[kind], y, x, y, f(1 / x - 1 / y), f(ans))
    elif kind == 'two_out':
        z = a[2]
        en = ("Three rates act at once: two inlets give 1/%s and 1/%s of the tank per hour, and the outlet takes "
              "away 1/%s. The net rate is 1/%s + 1/%s - 1/%s = %s per hour, so the tank fills in %s hours. The "
              "outlet is subtracted, not added, because it works against the two inlets. ") % (
            x, y, z, x, y, z, f(1 / x + 1 / y - 1 / z), f(ans))
        as_ = ("একেলগে তিনিটা হাৰ কাম কৰে: দুটা ইনলেটে প্ৰতি ঘণ্টাত 1/%s আৰু 1/%s অংশ দিয়ে, আউটলেটে 1/%s অংশ "
               "আঁতৰায়। মুঠ হাৰ 1/%s + 1/%s - 1/%s = %s প্ৰতি ঘণ্টাত, গতিকে টেংকি %s ঘণ্টাত ভৰে। আউটলেটৰ হাৰ "
               "বিয়োগ কৰা হৈছে, কাৰণ ই দুয়ো ইনলেটৰ বিপৰীতে কাম কৰে। ") % (
            x, y, z, x, y, z, f(1 / x + 1 / y - 1 / z), f(ans))
    elif kind == 'alone':
        t, solo = a
        en = ("Together the two pipes fill 1/%s of the tank in an hour, and A alone accounts for 1/%s of that, so B "
              "alone must give 1/%s - 1/%s = %s of the tank each hour. Inverting gives %s hours for B. Subtracting "
              "the known rate from the combined rate is the only step; the times themselves are never subtracted. ") % (
            t, solo, t, solo, f(1 / t - 1 / solo), f(ans))
        as_ = ("দুয়ো পাইপে লগ হৈ এঘণ্টাত 1/%s অংশ ভৰায়, ইয়াৰে A অকলেই 1/%s অংশ দিয়ে, গতিকে B অকলেই প্ৰতি ঘণ্টাত "
               "1/%s - 1/%s = %s অংশ দিব লাগিব। ওলোটা কৰিলে B ৰ বাবে %s ঘণ্টা পোৱা যায়। মাত্ৰ মিশ্ৰিত হাৰৰ পৰা "
               "জনা হাৰ বিয়োগ কৰিব লাগে; সময়বোৰ কেতিয়াও বিয়োগ নহয়। ") % (
            t, solo, t, solo, f(1 / t - 1 / solo), f(ans))
    elif kind == 'first':
        k = a[2]
        en = ("A runs alone for %s hours at 1/%s of the tank per hour, so it fills %s of the tank and leaves %s. B "
              "then works at 1/%s per hour, so the remaining %s needs %s x %s = %s hours. The hours A worked are "
              "part of the filling but not part of B's time, which is why they are not counted in the answer. ") % (
            k, x, f(k / x), f(1 - k / x), y, f(1 - k / x), f(1 - k / x), y, f(ans))
        as_ = ("A এ %s ঘণ্টা অকলে 1/%s হাৰেৰে কাম কৰে, গতিকে %s অংশ ভৰায় আৰু %s অংশ বাকী থাকে। তাৰ পিছত B এ "
               "1/%s হাৰেৰে কাম কৰে, গতিকে বাকী %s অংশৰ বাবে %s x %s = %s ঘণ্টা লাগে। A এ কৰা ঘণ্টাবোৰ ভৰণৰ "
               "অংশ, কিন্তু B ৰ সময়ৰ ভিতৰত নপৰে, সেয়ে উত্তৰত সেইবোৰ নাই। ") % (
            k, x, f(k / x), f(1 - k / x), y, f(1 - k / x), f(1 - k / x), y, f(ans))
    elif kind == 'closed':
        k = a[2]
        both = 1 / x + 1 / y
        en = ("While both pipes are open the tank gains 1/%s + 1/%s = %s every hour, so in the first %s minutes it "
              "gains %s x %s = %s. That leaves %s, and from then on B alone works at 1/%s per hour, which needs %s "
              "minutes. The total is %s + %s = %s minutes. ") % (
            x, y, f(both), k, k, f(both), f(k * both), f(1 - k * both), y, f((1 - k * both) * y), k,
            f((1 - k * both) * y), f(ans))
        as_ = ("দুয়ো পাইপ খোলা থাকোতে টেংকিয়ে প্ৰতি ঘণ্টাত 1/%s + 1/%s = %s লাভ কৰে, গতিকে প্ৰথম %s মিনিটত %s x "
               "%s = %s হয়। তেতিয়া %s বাকী থাকে, আৰু তাৰ পিছত B অকলে 1/%s হাৰেৰে কাম কৰে, যাৰ বাবে %s মিনিট "
               "লাগে। মুঠ %s + %s = %s মিনিট। ") % (
            x, y, f(both), k, k, f(both), f(k * both), f(1 - k * both), y, f((1 - k * both) * y), k,
            f((1 - k * both) * y), f(ans))
    elif kind == 'alt':
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        left = 1 - whole * cyc
        en = ("One two-hour cycle gives 1/%s + 1/%s = %s of the tank. After %d complete cycles, that is %d hours, "
              "the tank holds %s, so %s is left. A opens next and adds 1/%s in an hour, so the answer is %s. "
              "The cycle is two hours long, and the leftover part is filled inside the next hour rather than at its "
              "end. ") % (
            x, y, f(cyc), whole, whole * 2, f(whole * cyc), f(left), x, hours_text(ans))
        as_ = ("এটা দুই ঘণ্টাৰ চক্ৰত 1/%s + 1/%s = %s অংশ ভৰে। %d টা সম্পূৰ্ণ চক্ৰ, অৰ্থাৎ %d ঘণ্টাত, টেংকিত %s "
               "অংশ হয়, গতিকে %s বাকী থাকে। ইয়াৰ পিছত A খোলে আৰু এঘণ্টাত 1/%s যোগ কৰে, গতিকে উত্তৰ %s। চক্ৰ "
               "দুই ঘণ্টাৰ, আৰু বাকী অংশ পৰৱৰ্তী ঘণ্টাৰ ভিতৰতে ভৰে, ঘণ্টাটোৰ শেষত নহয়। ") % (
            x, y, f(cyc), whole, whole * 2, f(whole * cyc), f(left), x, hours_text_as(ans))
    else:
        en = ("Both pipes together give 1/%s + 1/%s = %s of the tank every hour, and the tank fills when that total "
              "reaches one whole tank, so the time is 1 divided by %s, which is %s hours. The rates are added and "
              "then inverted; adding the two times would give a longer time than either pipe alone. ") % (
            x, y, f(1 / x + 1 / y), f(1 / x + 1 / y), f(ans))
        as_ = ("দুয়ো পাইপে লগ হৈ প্ৰতি ঘণ্টাত 1/%s + 1/%s = %s অংশ ভৰায়, আৰু টেংকি তেতিয়া ভৰে যেতিয়া মুঠ এক "
               "সম্পূৰ্ণ টেংকি হয়, গতিকে সময় = 1 ÷ %s = %s ঘণ্টা। হাৰবোৰ যোগ কৰি পিছত ওলোটা কৰা হয়; দুয়ো সময় "
               "যোগ কৰিলে যিকোনো এটা পাইপতকৈ বেছি সময় পোৱা যাব। ") % (
            x, y, f(1 / x + 1 / y), f(1 / x + 1 / y), f(ans))
    rate = None
    if kind == 'three':
        rate = sum(1 / v for v in a)
    elif kind == 'two_out':
        rate = 1 / a[0] + 1 / a[1] - 1 / a[2]
    elif kind in ('fill_empty', 'leak', 'outlet'):
        rate = 1 / a[0] - 1 / a[1]
    elif kind == 'two':
        rate = 1 / a[0] + 1 / a[1]
    elif kind == 'cap':
        rate = a[0]
    if kind == 'cap':
        check_en = 'Check: %s litres an hour for %s hours is %s litres.' % (f(a[0]), f(a[1]), f(ans))
        check_as = 'পৰীক্ষা: ঘণ্টাত %s লিটাৰ %s ঘণ্টালৈকে %s লিটাৰ।' % (f(a[0]), f(a[1]), f(ans))
    elif kind == 'three':
        rate = sum(1 / v for v in a)
    elif kind == 'two_out':
        rate = 1 / a[0] + 1 / a[1] - 1 / a[2]
    elif kind in ('fill_empty', 'leak', 'outlet'):
        rate = 1 / a[0] - 1 / a[1]
    elif kind == 'two':
        rate = 1 / a[0] + 1 / a[1]
    elif kind == 'alone':
        check_en = ('Check: %s of the tank an hour from A plus %s from B gives the combined %s an hour, and that is '
                    'the rate the stem states.') % (f(1 / a[1]), f(1 / ans), f(1 / a[0]))
        check_as = ('পৰীক্ষা: A ৰ পৰা ঘণ্টাত %s অংশ আৰু B ৰ পৰা %s অংশ যোগ দিলে মিশ্ৰিত %s অংশ হয়, যিটো প্ৰশ্নত '
                    'দিয়া হাৰ।') % (f(1 / a[1]), f(1 / ans), f(1 / a[0]))
    elif kind == 'first':
        check_en = ('Check: A fills %s in its %s hours and B fills %s in %s hours, and the two parts add to one '
                    'tank.') % (f(a[2] / a[0]), f(a[2]), f(ans / a[1]), f(ans))
        check_as = ('পৰীক্ষা: A এ %s ঘণ্টাত %s অংশ আৰু B এ %s ঘণ্টাত %s অংশ ভৰায়, দুয়ো অংশ যোগ দিলে এটা '
                    'সম্পূৰ্ণ টেংকি।') % (f(a[2]), f(a[2] / a[0]), f(ans), f(ans / a[1]))
    elif kind == 'closed':
        check_en = ('Check: %s minutes at the joint rate plus %s minutes at B rate fill exactly one tank.'
                    % (f(a[2]), f(ans - a[2])))
        check_as = ('পৰীক্ষা: মিশ্ৰিত হাৰেৰে %s মিনিট আৰু B ৰ হাৰেৰে %s মিনিট যোগ দিলে ঠিক এটা টেংকি হয়।'
                    % (f(a[2]), f(ans - a[2])))
    elif kind == 'alt':
        x, y = a
        cyc = 1 / x + 1 / y
        whole = int(1 // cyc)
        check_en = ('Check: %d complete cycles give %s of the tank, and the leftover %s is filled in the time the '
                    'answer adds on top of the %d hours.') % (whole, f(whole * cyc), f(1 - whole * cyc), whole * 2)
        check_as = ('পৰীক্ষা: %d টা সম্পূৰ্ণ চক্ৰত %s অংশ হয়, আৰু বাকী %s অংশ উত্তৰে %d ঘণ্টাৰ ওপৰত যি সময় যোগ '
                    'কৰে তাৰ ভিতৰত ভৰে।') % (whole, f(whole * cyc), f(1 - whole * cyc), whole * 2)
    if rate is not None and kind != 'cap':
        check_en = 'Check: %s of the tank an hour for %s hours is exactly one full tank.' % (f(rate), f(ans))
        check_as = 'পৰীক্ষা: ঘণ্টাত %s অংশ হাৰেৰে %s ঘণ্টাত ঠিক এটা সম্পূৰ্ণ টেংকি হয়।' % (f(rate), f(ans))
    w_en, w_as = wrongs(kind, a, opts, key, ans, rate)
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def parse_option(txt):
    t = txt.strip()
    m = re.match(r'(\d+)\s*hours?\s*(\d+)?\s*minutes?', t)
    if m:
        return Fr(int(m.group(1))) + (Fr(int(m.group(2)), 60) if m.group(2) else 0)
    m = re.match(r'(\d+)\s*ঘণ্টা\s*(\d+)?\s*মিনিট', t)
    if m:
        return Fr(int(m.group(1))) + (Fr(int(m.group(2)), 60) if m.group(2) else 0)
    tok = t.split()[0].replace(',', '')
    try:
        return Fr(tok)
    except Exception:
        return None


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = parse_option(o['en'])
        vals = [o['_val'] for o in q['options']]
        if Fr(ans) not in [v for v in vals if v is not None]:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        key = vals.index(Fr(ans))
        if key != q['correct']:
            bad.append((i, 'key position', str(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(i, kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)

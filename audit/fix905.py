#!/usr/bin/env python3
"""Batch 905: the adre-grade-3 odd one out bank (56 q).

Nine rows had no odd one at all. "4, 9, 16, 25" are all squares, yet 25 was keyed; "1, 8, 27, 64" are all cubes, yet 64
was keyed; "3, 6, 9, 12, 15" are all multiples of three, yet 15 was keyed. Four letter rows were the same: AZ, BY, CX and
DW are all mirror pairs, BC to HI are all consecutive pairs, BA to HG are all reversed pairs, and AB, CD, EF and GH all
step by two. "Eye, Hand, Leg, Ear" has no property that singles out one item, and its sentence admitted as much. One row
repeated another (multiples of six with 25 as the odd one). This gives every row one property that exactly three items
share, and writes the sentence from that property.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import oddone as OO  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/odd-one-out/question-001.json'

VOCAB = {
    'Rose': 'গোলাপ', 'Lotus': 'পদুম', 'Marigold': 'গাঁধুলি', 'Mango': 'আম', 'Lily': 'লিলি', 'Bamboo': 'বাঁহ',
    'Lion': 'সিংহ', 'Tiger': 'বাঘ', 'Leopard': 'নাহৰফুটুকী', 'Cow': 'গৰু',
    'Copper': 'তাম', 'Iron': 'লো', 'Gold': 'সোণ', 'Wood': 'কাঠ',
    'Eye': 'চকু', 'Ear': 'কাণ', 'Nose': 'নাক', 'Glove': 'হাতমোজা', 'Elbow': 'কিলাকুটি',
    'Delhi': 'দিল্লী', 'Mumbai': 'মুম্বাই', 'Chennai': 'চেন্নাই', 'Nepal': 'নেপাল',
    'Assam': 'অসম', 'Bihar': 'বিহাৰ', 'Odisha': 'ওড়িশা', 'Guwahati': 'গুৱাহাটী',
    'Ganga': 'গংগা', 'Yamuna': 'যমুনা', 'Brahmaputra': 'ব্ৰহ্মপুত্ৰ', 'Himalaya': 'হিমালয়',
    'Cricket': 'ক্ৰিকেট', 'Football': 'ফুটবল', 'Hockey': 'হকী', 'Chess': 'দবা',
    'Table': 'টেবুল', 'Chair': 'চকী', 'Sofa': 'চোফা', 'Fan': 'পাংখা',
    'Doctor': 'ডাক্তৰ', 'Engineer': 'অভিযন্তা', 'Teacher': 'শিক্ষক', 'Hospital': 'চিকিৎসালয়',
    'Metre': 'মিটাৰ', 'Centimetre': 'চেন্টিমিটাৰ', 'Kilometre': 'কিলোমিটাৰ', 'Kilogram': 'কিলোগ্ৰাম',
    'Aunt': 'পেহী', 'Uncle': 'খুড়া', 'Cousin': 'কাজিন', 'Friend': 'বন্ধু',
    'Rice': 'চাউল', 'Wheat': 'ঘেঁহু', 'Maize': 'মাকৈ', 'Potato': 'আলু',
    'Sweater': 'চুৱেটাৰ', 'Jacket': 'জেকেট', 'Coat': 'কোট', 'Sandal': 'চেণ্ডেল',
    'Mercury': 'বুধ', 'Venus': 'শুক্ৰ', 'Mars': 'মংগল', 'Moon': 'চন্দ্ৰ',
    'Circle': 'বৃত্ত', 'Square': 'বৰ্গ', 'Triangle': 'ত্ৰিভুজ', 'Cube': 'ঘনক',
    'Milk': 'গাখীৰ', 'Curd': 'দৈ', 'Butter': 'মাখন', 'Bread': 'পাউৰুটি',
    'January': 'জানুৱাৰী', 'March': 'মাৰ্চ', 'May': 'মে', 'Sunday': 'দেওবাৰ',
    'Pen': 'কলম', 'Pencil': 'পেঞ্চিল', 'Eraser': 'ৰবৰ', 'Paper': 'কাগজ',
}


def tr_items(items):
    return [VOCAB.get(str(v), str(v)) for v in items]


def tr_text(text, items):
    """Put the Assamese names into a sentence that was built with the English ones."""
    names = sorted({str(v) for v in items}, key=len, reverse=True)
    return re.sub(r'\b(' + '|'.join(re.escape(n) for n in names) + r')\b',
                  lambda m: VOCAB.get(m.group(1), m.group(1)), text)


PROP_EN = {'even': 'even numbers', 'prime': 'prime numbers', 'square': 'perfect squares', 'cube': 'perfect cubes',
           'power2': 'powers of two'}
PROP_AS = {'even': 'যুগ্ম সংখ্যা', 'prime': 'মৌলিক সংখ্যা', 'square': 'পূৰ্ণ বৰ্গ', 'cube': 'পূৰ্ণ ঘন',
           'power2': '2 ৰ ঘাত'}
PAIR_EN = {'consecutive': 'runs of two letters that follow each other', 'reverse': 'pairs that run backwards',
           'skip': 'pairs that skip one letter', 'mirror': 'pairs that mirror each other around the middle of the alphabet'}
PAIR_AS = {'consecutive': 'পৰস্পৰে পৰা আখৰৰ যোৰ', 'reverse': 'ওলোটা ক্ৰমৰ যোৰ',
           'skip': 'এটা আখৰ এৰি যোৱা যোৰ', 'mirror': 'বৰ্ণমালাৰ মাজক কেন্দ্ৰ কৰি প্ৰতিফলিত যোৰ'}


def prop_phrase(prop):
    if isinstance(prop, tuple):
        return f'multiples of {prop[1]}', f'{prop[1]} ৰ গুণিতক'
    return PROP_EN[prop], PROP_AS[prop]


def reason(odd, prop):
    """Why the odd number fails the property, with the numbers either side of it."""
    if prop == 'even':
        return (f'{odd} is odd, and every other number here divides by 2',
                f'{odd} অযুগ্ম, আনবোৰ প্ৰতিটোৱেই 2 ৰে বিভাজ্য')
    if prop == 'prime':
        f = next(d for d in range(2, odd) if odd % d == 0)
        return (f'{odd} = {f} × {odd // f}, so it has factors besides 1 and itself',
                f'{odd} = {f} × {odd // f}, গতিকে 1 আৰু নিজৰ বাহিৰেও ইয়াৰ উৎপাদক আছে')
    if prop == 'square':
        lo = int(odd ** 0.5)
        return (f'{lo}² = {lo * lo} and {lo + 1}² = {(lo + 1) ** 2}, so {odd} sits between two squares and is not one',
                f'{lo}² = {lo * lo} আৰু {lo + 1}² = {(lo + 1) ** 2}, গতিকে {odd} দুটা বৰ্গৰ মাজত, নিজে বৰ্গ নহয়')
    if prop == 'cube':
        lo = round(odd ** (1 / 3))
        return (f'{lo}³ = {lo ** 3} and {lo + 1}³ = {(lo + 1) ** 3}, so {odd} sits between two cubes and is not one',
                f'{lo}³ = {lo ** 3} আৰু {lo + 1}³ = {(lo + 1) ** 3}, গতিকে {odd} দুটা ঘনৰ মাজত, নিজে ঘন নহয়')
    if prop == 'power2':
        e = 1
        while 2 ** (e + 1) <= odd:
            e += 1
        return (f'2^{e} = {2 ** e} and 2^{e + 1} = {2 ** (e + 1)}, so {odd} falls between two powers of two',
                f'2^{e} = {2 ** e} আৰু 2^{e + 1} = {2 ** (e + 1)}, গতিকে {odd} দুটা ঘাতৰ মাজত পৰে')
    k = prop[1]
    q = odd // k
    return (f'{k} × {q} = {k * q} and {k} × {q + 1} = {k * (q + 1)}, so {odd} is not a multiple of {k}',
            f'{k} × {q} = {k * q} আৰু {k} × {q + 1} = {k * (q + 1)}, গতিকে {odd} {k} ৰ গুণিতক নহয়')


def num_row(i, items, odd, prop):
    good = [v for v in items if v != odd]
    phrase_en, phrase_as = prop_phrase(prop)
    r_en, r_as = reason(odd, prop)
    en = (f'{", ".join(str(v) for v in good)} are all {phrase_en}. {odd} is not: {r_en}. That is why {odd} is the odd '
          f'one out, and the other {len(good)} belong together under the same property.')
    as_ = (f'{", ".join(str(v) for v in good)} প্ৰতিটোৱেই {phrase_as}। {odd} নহয়: {r_as}। সেয়ে {odd} য়েই '
           f'অসমঞ্জস, আৰু বাকী {len(good)} টা একেই ধৰ্মত পৰে।')
    return en, as_


def pair_row(i, items, odd, kind):
    good = [p for p in items if p != odd]
    a, b = odd[0], odd[1]
    ia, ib = OO.LETTERS.index(a), OO.LETTERS.index(b)
    kind_key = 'consecutive' if kind == 'consecutive-odd' else kind
    if kind == 'consecutive' or kind == 'consecutive-odd':
        detail_en = f'{odd} jumps from {a} to {b}, skipping {OO.LETTERS[ia + 1]}'
        detail_as = f'{odd} ত {a} ৰ পৰা {b} লৈ যাওঁতে {OO.LETTERS[ia + 1]} এৰি যায়'
    elif kind == 'reverse':
        detail_en = f'{odd} runs forward from {a} to {b}, while the others run backwards'
        detail_as = f'{odd} ত {a} ৰ পৰা {b} লৈ আগবাঢ়ে, আনবোৰ পিছলৈ যায়'
    elif kind == 'skip':
        detail_en = f'{odd} skips two letters, from {a} past {OO.LETTERS[ia + 1]} to {b}'
        detail_as = f'{odd} ত {a} ৰ পৰা দুটা আখৰ এৰি {b} লৈ যায়'
    else:
        mirror = OO.LETTERS[25 - ia]
        detail_en = f'{odd} pairs {a} with {b}, but {a} mirrors {mirror}'
        detail_as = f'{odd} ত {a} ৰ যোৰ {b}, কিন্তু {a} ৰ প্ৰতিফলন {mirror}'
    en = (f'{", ".join(good)} are {PAIR_EN[kind_key]}. {detail_en}. So {odd} is the odd one out, and the other three '
          f'share one shape.')
    as_ = (f'{", ".join(good)} হৈছে {PAIR_AS[kind_key]}। {detail_as}। সেয়ে {odd} য়েই অসমঞ্জস।')
    return en, as_


def word_row(i, three, odd, cat_en, cat_as, other_en, other_as):
    en = (f'{", ".join(three)} are all {cat_en}. {odd} is {other_en}. That is why {odd} is the odd one out, and the '
          f'other three belong together as {cat_en}.')
    as_ = (f'{", ".join(three)} প্ৰতিটোৱেই {cat_as}। {odd} হৈছে {other_as}। সেয়ে {odd} য়েই অসমঞ্জস, বাকী তিনিটা '
           f'একেই শ্ৰেণীত পৰে।')
    return en, as_


AS_CAT = {0: ('ফুল', 'এটা ফল'), 1: ('বনৰীয়া জন্তু', 'ঘৰচীয়া জন্তু'), 2: ('ধাতু', 'ধাতু নহয়'),
          3: ('জ্ঞানেন্দ্ৰিয়', 'পোছাক'), 8: ('ভাৰতীয় চহৰ', 'এখন দেশ'), 9: ('ভাৰতীয় ৰাজ্য', 'এখন চহৰ'),
          10: ('নদী', 'পৰ্বতমালা'), 11: ('বাহিৰৰ খেল', 'ঘৰৰ ভিতৰৰ খেল'), 12: ('আচবাব', 'বিদ্যুৎ সঁজুলি'),
          13: ('পেছা', 'এখন ঠাই'), 14: ('দীঘৰ একক', 'ভৰৰ একক'), 15: ('আত্মীয়', 'আত্মীয় নহয়'),
          16: ('দানাদাৰ শস্য', 'কন্দ'), 17: ('শৰীৰৰ ওপৰ ভাগৰ পোছাক', 'ভৰিৰ পাদুকা'),
          18: ('জ্ঞানেন্দ্ৰিয়', 'গাঁঠি, জ্ঞানেন্দ্ৰিয় নহয়'), 19: ('ফুল', 'ফুলৰ বাবে নোপোৱা উদ্ভিদ'),
          20: ('গ্ৰহ', 'উপগ্ৰহ'), 21: ('সমতল আকৃতি', 'ঘন বস্তু'), 25: ('গাখীৰৰ পৰা হোৱা বস্তু', 'আটাৰ পৰা হোৱা বস্তু'),
          26: ('মাহ', 'সপ্তাহৰ দিন'), 27: ('হাতত ধৰা সঁজুলি', 'যিটোৰ ওপৰত লিখা হয়')}


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        if i in OO.NUM:
            items, odd, prop = OO.NUM[i]
            en, as_ = num_row(i, items, odd, prop)
        elif i in OO.PAIR:
            items, odd, kind = OO.PAIR[i]
            en, as_ = pair_row(i, items, odd, kind)
            q['type'] = 'letter'
        elif i in OO.WORD:
            three, odd, cat_en, other_en = OO.WORD[i]
            cat_as, other_as = AS_CAT[i]
            en, as_ = word_row(i, three, odd, cat_en, cat_as, other_en, other_as)
            items = three + [odd]
        else:
            continue
        order = [str(odd)] + [str(v) for v in items if str(v) != str(odd)]
        as_names = tr_items(items)
        q['q'] = {'en': f"Find the odd one out: {', '.join(str(v) for v in items)}",
                  'as': f"অসমঞ্জসটো বিচাৰা: {', '.join(as_names)}"}
        q['options'] = [{'en': v, 'as': VOCAB.get(v, v)} for v in order]
        q['correct'] = 0
        en += (f' Three of the four share the property and the fourth does not, so {odd} is the one that does not '
               f'belong. Reading the four items together, only {odd} falls outside that group.')
        as_ += (f' চাৰিটাৰ ভিতৰত তিনিটাই ধৰ্মটো মানে, চতুৰ্থটোৱে নাযায়। চাৰিটা বস্তু একেলগে চালে কেৱল {odd} য়ে এই '
                f'শ্ৰেণীৰ বাহিৰত পৰে, গতিকে সেয়েই অসমঞ্জস।')
        q['explanation'] = {'en': en, 'as': tr_text(as_, items)}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()

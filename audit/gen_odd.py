"""Repair and explain the odd-one-out bank: every row must have exactly three members of the named class."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/classification-odd-one-out/question-001.json'
LETTER = 'ABCD'
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def square(n):
    r = int(n ** 0.5)
    return r * r == n


def cube(n):
    r = round(n ** (1 / 3))
    return r ** 3 == n


def prime(n):
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))


def gap_pair(p):
    return ord(p[1]) - ord(p[0]) - 1


def klass(stem):
    s = stem.lower()
    if 'perfect squares' in s:
        return 'square'
    if 'perfect cubes' in s:
        return 'cube'
    if 'prime numbers' in s:
        return 'prime'
    m = re.search(r'multiples of (\d+)', s)
    if m:
        return 'multiple:%s' % m.group(1)
    if 'even numbers' in s:
        return 'even'
    if 'gap of exactly one letter' in s:
        return 'gap1'
    return None


def member(k, v):
    if k == 'gap1':
        return len(v) == 2 and gap_pair(v) == 1
    n = int(v)
    if k == 'square':
        return square(n)
    if k == 'cube':
        return cube(n)
    if k == 'prime':
        return prime(n)
    if k == 'even':
        return n % 2 == 0
    return n % int(k.split(':')[1]) == 0


def pool_for(k, odd):
    if k == 'square':
        return [n * n for n in range(2, 40)]
    if k == 'cube':
        return [n ** 3 for n in range(2, 20)]
    if k == 'prime':
        return [n for n in range(2, 400) if prime(n)]
    if k == 'even':
        return [n for n in range(2, 400, 2)]
    m = int(k.split(':')[1])
    return [m * n for n in range(1, 60)]


def fix_numeric(q, k, key):
    """Give the three non-key options membership of the named class, nearest the odd value first."""
    vals = [o['en'] for o in q['options']]
    if sum(1 for j, v in enumerate(vals) if j != key and member(k, v)) == 3:
        return False
    odd = int(vals[key])
    keep = [v for j, v in enumerate(vals) if j != key and member(k, v)]
    taken = {int(v) for v in keep}
    pool = sorted((c for c in pool_for(k, odd) if c != odd and c not in taken), key=lambda c: (abs(c - odd), c))
    fill = []
    for c in pool:
        if c not in taken:
            fill.append(c)
            taken.add(c)
        if len(fill) == 3 - len(keep):
            break
    it = iter(fill)
    for j, v in enumerate(vals):
        if j == key or member(k, v):
            continue
        c = next(it)
        q['options'][j]['en'] = str(c)
        q['options'][j]['as'] = str(c)
    return True


def fix_gap(q, key, row):
    """Three pairs with one letter between, filled without repeating a pair already in the row."""
    vals = [o['en'] for o in q['options']]
    pool = [LETTERS[i] + LETTERS[i + 2] for i in range(len(LETTERS) - 2)]
    keep = [v for j, v in enumerate(vals) if j != key and member('gap1', v)]
    taken = set(keep) | {vals[key]}
    off = (row * 7) % len(pool)
    fill = []
    for n in range(len(pool)):
        c = pool[(off + n) % len(pool)]
        if c in taken:
            continue
        fill.append(c)
        taken.add(c)
        if len(fill) == 3 - len(keep):
            break
    it = iter(fill)
    for j, v in enumerate(vals):
        if j == key or member('gap1', v):
            continue
        c = next(it)
        q['options'][j]['en'] = c
        q['options'][j]['as'] = c
    return True


HAND = {
 0: ("16, 25, 36 and 49 are the squares of 4, 5, 6 and 7, while 48 lies between 36 and 49 and has no whole-number square "
     "root, so 48 is the odd one, option A.",
     "16, 25, 36 আৰু 49 ক্ৰমে 4, 5, 6 আৰু 7 ৰ বৰ্গ, কিন্তু 48 ৱে 36 আৰু 49 ৰ মাজত আছে আৰু তাৰ পূৰ্ণ সংখ্যাৰ বৰ্গমূল নাই, "
     "গতিকে 48 বেলেগ, বিকল্প A।"),
 1: ("A car, a bus and a train all run on land, along a road or a rail line, while an aeroplane flies through the air, so "
     "the aeroplane is the odd one, option B.",
     "গাড়ী, বাছ আৰু ৰেলগাড়ী তিনিও স্থলত, পথ বা ৰেলপথেৰে চলে, কিন্তু বিমান বতাহত উৰে, গতিকে বিমান বেলেগ, বিকল্প B।"),
 2: ("A violin, a guitar and a piano all make their sound from strings, while a flute is a wind instrument played by "
     "blowing across a hole, so the flute is the odd one, option C.",
     "বেহেলা, গীটাৰ আৰু পিয়ানো তিনিও তাৰৰ কম্পনেৰে শব্দ কৰে, কিন্তু বাঁহী এটা ফু দি বজোৱা বতাহৰ বাদ্য, গতিকে বাঁহী বেলেগ, "
     "বিকল্প C।"),
 3: ("Wheat, rice and barley are all cereals grown for their grain, while mustard is grown for its oil-bearing seed, so "
     "mustard is the odd one, option D.",
     "ঘেঁহু, ধান আৰু বাৰ্লি তিনিও শস্যৰ বাবে খেতি কৰা দানা শস্য, কিন্তু সৰিয়হ তেলৰ বাবে খেতি কৰা হয়, গতিকে সৰিয়হ বেলেগ, "
     "বিকল্প D।"),
 4: ("A dog, a cat and a goat are all mammals with hair on the body, while a crow is a bird with feathers and a beak, so "
     "the crow is the odd one, option A.",
     "কুকুৰ, মেকুৰী আৰু ছাগলী তিনিও শৰীৰত নোম থকা স্তন্যপায়ী, কিন্তু কাউৰী পাখি আৰু ঠোঁট থকা চৰাই, গতিকে কাউৰী বেলেগ, "
     "বিকল্প A।"),
 5: ("2, 3, 5, 7 and 11 are prime, and 9 is the only number in the row that splits as 3 × 3, so 9 is the odd one, option A.",
     "2, 3, 5, 7 আৰু 11 মৌলিক, আৰু শাৰীটোত 9 এয়েই একমাত্ৰ সংখ্যা যি 3 × 3 হিচাপে ভাগ হয়, গতিকে 9 বেলেগ, বিকল্প A।"),
 6: ("Hockey, cricket and football are all played on an open field, while chess is played sitting at a board indoors, so "
     "chess is the odd one, option B.",
     "হকী, ক্ৰিকেট আৰু ফুটবল তিনিও খোলা পথাৰত খেলা হয়, কিন্তু দবা ঘৰৰ ভিতৰত ফলিৰ ওপৰত বহি খেলা হয়, গতিকে দবা বেলেগ, "
     "বিকল্প B।"),
 7: ("Hot and cold, day and night, and tall and short are pairs of opposites, while black and dark mean much the same "
     "thing, so black-dark is the odd pair, option C.",
     "গৰম আৰু ঠাণ্ডা, দিন আৰু ৰাতি, ওখ আৰু চুটি — এইবোৰ বিপৰীত যোৰ, কিন্তু ক'লা আৰু আন্ধাৰৰ অৰ্থ প্ৰায় একেই, গতিকে "
     "ক'লা-আন্ধাৰ বেলেগ যোৰ, বিকল্প C।"),
 8: ("Oxygen, hydrogen and nitrogen are elements, each made of one kind of atom, while water is a compound of hydrogen and "
     "oxygen, so water is the odd one, option D.",
     "অক্সিজেন, হাইড্ৰ'জেন আৰু নাইট্ৰ'জেন মৌল, প্ৰতিটো এহে ধৰণৰ পৰমাণুৰে গঠিত, কিন্তু পানী হাইড্ৰ'জেন আৰু অক্সিজেনৰ যৌগ, "
     "গতিকে পানী বেলেগ, বিকল্প D।"),
 9: ("A table, a chair and a bed are all made by people for use in a house, while a tree grows on its own, so the tree is "
     "the odd one, option A.",
     "মেজ, চকী আৰু বিছনা — তিনিও মানুহে ঘৰত ব্যৱহাৰৰ বাবে বনোৱা, কিন্তু গছ নিজে গজি উঠে, গতিকে গছ বেলেগ, বিকল্প A।"),
 10: ("121, 144, 169 and 196 are the squares of 11, 12, 13 and 14, while 180 sits between 169 and 196 with no whole-number "
      "square root, so 180 is the odd one, option A.",
      "121, 144, 169 আৰু 196 ক্ৰমে 11, 12, 13 আৰু 14 ৰ বৰ্গ, কিন্তু 180 ৱে 169 আৰু 196 ৰ মাজত, তাৰ পূৰ্ণ সংখ্যাৰ বৰ্গমূল "
      "নাই, গতিকে 180 বেলেগ, বিকল্প A।"),
 11: ("Gold, silver and bronze are all metals, while cotton is a plant fibre spun into cloth, so cotton is the odd one, "
      "option B.",
      "সোণ, ৰূপ আৰু ব্ৰঞ্জ — তিনিও ধাতু, কিন্তু কপাহ গছৰ পৰা পোৱা আঁহ যি কাপোৰত বনা হয়, গতিকে কপাহ বেলেগ, বিকল্প B।"),
 12: ("Delhi is the capital of India, Dispur of Assam and Patna of Bihar, while Mumbai is not the capital of Punjab, whose "
      "capital is Chandigarh, so Punjab-Mumbai is the odd pair, option C.",
      "দিল্লী ভাৰতৰ ৰাজধানী, দিছপুৰ অসমৰ আৰু পাটনা বিহাৰৰ, কিন্তু মুম্বাই পঞ্জাৱৰ ৰাজধানী নহয়, পঞ্জাৱৰ ৰাজধানী "
      "চণ্ডীগড়, গতিকে পঞ্জাৱ-মুম্বাই বেলেগ যোৰ, বিকল্প C।"),
 13: ("A circle, a sphere and a cylinder all have a curved surface, while a square is drawn with four straight edges and "
      "no curve at all, so the square is the odd one, option D.",
      "বৃত্ত, গোলক আৰু চিলিণ্ডাৰ — তিনিওৰে বক্ৰ পৃষ্ঠ আছে, কিন্তু বৰ্গ চাৰিটা পোন ধাৰেৰে আঁকা আৰু তাৰ একো বক্ৰতা নাই, "
      "গতিকে বৰ্গ বেলেগ, বিকল্প D।"),
 14: ("4, 9, 16 and 25 are the squares of 2, 3, 4 and 5, while 30 falls between 25 and 36 with no whole-number square "
      "root, so 30 is the odd one, option A.",
      "4, 9, 16 আৰু 25 ক্ৰমে 2, 3, 4 আৰু 5 ৰ বৰ্গ, কিন্তু 30 ৱে 25 আৰু 36 ৰ মাজত, তাৰ পূৰ্ণ সংখ্যাৰ বৰ্গমূল নাই, গতিকে "
      "30 বেলেগ, বিকল্প A।"),
 15: ("A dog, a cat and a goat are domestic animals kept at home, while a lion lives wild in the forest, so the lion is the "
      "odd one, option D.",
      "কুকুৰ, মেকুৰী আৰু ছাগলী ঘৰত পোহা পোহনীয়া জন্তু, কিন্তু সিংহ হাবিত বনৰীয়াকৈ থাকে, গতিকে সিংহ বেলেগ, বিকল্প D।"),
}

CATEGORY = {
 96: ('fruits', 'Potato', 'it grows underground and is a vegetable'),
 97: ('animals', 'Chair', 'it is a piece of furniture'),
 98: ('colours', 'Table', 'it is furniture, not a colour'),
 99: ('months', 'Sunday', 'it is a day of the week, not a month'),
 100: ('planets', 'Moon', 'it is a satellite of the Earth, not a planet'),
 101: ('vehicles', 'Tree', 'it is a plant, not a vehicle'),
 102: ('birds', 'Bat', 'it is a mammal that flies'),
 103: ('metals', 'Wood', 'it comes from a tree, not from ore'),
 104: ('furniture', 'Pen', 'it is stationery'),
 105: ('flowers', 'Mango', 'it is a fruit'),
 106: ('days', 'June', 'it is a month, not a day'),
 107: ('body parts', 'Shirt', 'it is clothing'),
}
CAT_AS = {
 96: ('ফল', 'আলু মাটিৰ তলত গজে আৰু শাক-পাচলি'),
 97: ('জন্তু', 'চকী আছবাব'),
 98: ('ৰং', 'মেজ আছবাব, ৰং নহয়'),
 99: ('মাহ', 'দেওবাৰ সপ্তাহৰ দিন, মাহ নহয়'),
 100: ('গ্ৰহ', 'চন্দ্ৰ পৃথিৱীৰ উপগ্ৰহ, গ্ৰহ নহয়'),
 101: ('যান', 'গছ এবিধ উদ্ভিদ, যান নহয়'),
 102: ('চৰাই', 'বাদুলি উৰি ফুৰা স্তন্যপায়ী'),
 103: ('ধাতু', 'কাঠ গছৰ পৰা পোৱা, ধাতু নহয়'),
 104: ('আছবাব', 'কলম লিখা সামগ্ৰী'),
 105: ('ফুল', 'আম ফল'),
 106: ('দিন', 'জুন মাহ, দিন নহয়'),
 107: ('শৰীৰৰ অংগ', 'চোলা পোছাক'),
}


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    fixed = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        k = klass(stem)
        key = q['correct']
        if k == 'gap1':
            if fix_gap(q, key, i):
                fixed.append(i)
        elif k:
            if fix_numeric(q, k, key):
                fixed.append(i)
    # prose
    for i, q in enumerate(qs):
        stem = q['q']['en']
        k = klass(stem)
        key = q['correct']
        K = LETTER[key]
        vals = [o['en'] for o in q['options']]
        if i in HAND:
            q['explanation'] = {'en': HAND[i][0], 'as': HAND[i][1]}
            continue
        if i in CATEGORY:
            cat, word, why = CATEGORY[i]
            others = [vals[j] for j in range(4) if j != key]
            a, b = CAT_AS[i]
            q['explanation'] = {
                'en': ('%s is the odd one, option %s: %s. The other three, %s, %s and %s, are all %s, which is the class '
                       'the stem names.' % (word, K, why, others[0], others[1], others[2], cat)),
                'as': ('%s বেলেগ, বিকল্প %s: %s। বাকী তিনিটা — %s, %s আৰু %s — তিনিও %s, যি stem এ কোৱা শ্ৰেণী।'
                       % (word, K, b, others[0], others[1], others[2], a)),
            }
            continue
        members = [vals[j] for j in range(4) if j != key]
        odd = vals[key]
        if k == 'gap1':
            en = ('%s, %s and %s each have exactly one letter between their two letters, while %s has two letters between '
                  'them (%s and %s), so %s is the odd pair, option %s.'
                  % (members[0], members[1], members[2], odd,
                     LETTERS[LETTERS.index(odd[0]) + 1], LETTERS[LETTERS.index(odd[0]) + 2], odd, K))
            as_ = ('%s, %s আৰু %s ৰ দুই আখৰৰ মাজত এটাকৈ আখৰ আছে, কিন্তু %s ৰ মাজত দুটা আখৰ (%s আৰু %s), গতিকে %s '
                   'বেলেগ যোৰ, বিকল্প %s.'
                   % (members[0], members[1], members[2], odd,
                      LETTERS[LETTERS.index(odd[0]) + 1], LETTERS[LETTERS.index(odd[0]) + 2], odd, K))
        elif k == 'square':
            roots = ', '.join('%d (%d²)' % (int(m), int(int(m) ** 0.5)) for m in members)
            en = ('%s are all perfect squares, while %s lies between %d and %d and has no whole-number '
                  'square root, so %s is the odd one, option %s.'
                  % (roots, odd, int(int(odd) ** 0.5) ** 2, (int(int(odd) ** 0.5) + 1) ** 2, odd, K))
            as_ = ('%s ক্ৰমিক সংখ্যাৰ বৰ্গ, কিন্তু %s ৱে %d আৰু %d ৰ মাজত, তাৰ পূৰ্ণ সংখ্যাৰ বৰ্গমূল নাই, গতিকে %s বেলেগ, '
                   'বিকল্প %s.' % (roots, odd, int(int(odd) ** 0.5) ** 2, (int(int(odd) ** 0.5) + 1) ** 2, odd, K))
        elif k == 'cube':
            roots = ', '.join('%d (%d³)' % (int(m), round(int(m) ** (1 / 3))) for m in members)
            en = ('%s are all perfect cubes, while %s is not a cube of any whole number, so %s is the odd '
                  'one, option %s.' % (roots, odd, odd, K))
            as_ = ('%s ক্ৰমিক সংখ্যাৰ ঘন, কিন্তু %s কোনো পূৰ্ণ সংখ্যাৰ ঘন নহয়, গতিকে %s বেলেগ, বিকল্প %s.'
                   % (roots, odd, odd, K))
        elif k == 'prime':
            en = ('%s, %s and %s have no factor except one and themselves, while %s splits as %s, so %s is the odd one, '
                  'option %s.' % (members[0], members[1], members[2], odd, factor_text(int(odd)), odd, K))
            as_ = ('%s, %s আৰু %s ক এক আৰু নিজৰ বাহিৰে কোনো উৎপাদক নাই, অৰ্থাৎ তিনিও মৌলিক সংখ্যা, কিন্তু %s = %s, '
                   'গতিকে %s যৌগিক আৰু সেয়াই বেলেগ, বিকল্প %s.'
                   % (members[0], members[1], members[2], odd, factor_text(int(odd)), odd, K))
        elif k.startswith('multiple'):
            m = k.split(':')[1]
            en = ('%s, %s and %s are all multiples of %s, while %s leaves a remainder when divided by %s, so %s is the odd '
                  'one, option %s.'
                  % (members[0], members[1], members[2], m, odd, m, odd, K))
            as_ = ('%s, %s আৰু %s ক %s ৰে হৰণ কৰিলে ভাগশেষ নাথাকে, অৰ্থাৎ তিনিও %s ৰ গুণিতক, কিন্তু %s ক %s ৰে হৰণ '
                   'কৰিলে ভাগশেষ থাকে, গতিকে %s এয়েই বেলেগ, বিকল্প %s.'
                   % (members[0], members[1], members[2], m, m, odd, m, odd, K))
        else:
            en = ('%s, %s and %s all leave no remainder when divided by two, while %s leaves one over, so %s is the only '
                  'odd number in the row and is the odd one, option %s.'
                  % (members[0], members[1], members[2], odd, odd, K))
            as_ = ('%s, %s আৰু %s ক দুইৰে হৰণ কৰিলে ভাগশেষ নাথাকে, কিন্তু %s ৰ এটা বেছি থাকে, গতিকে %s এয়েই শাৰীটোৰ '
                   'একমাত্ৰ অযুগ্ম সংখ্যা আৰু সেয়াই বেলেগ, বিকল্প %s.'
                   % (members[0], members[1], members[2], odd, odd, K))
        q['explanation'] = {'en': en, 'as': as_}
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs), 'repaired', len(fixed), fixed)


def factor_text(n):
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return '%d × %d' % (d, n // d)
    return 'itself'


if __name__ == '__main__':
    main('--write' in sys.argv)

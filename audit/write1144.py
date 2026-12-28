"""Batch 1144: state the shared property in both languages, and repair the rows with two readings."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import odd1144 as O  # noqa: E402
import render  # noqa: E402

F = O.F

# option text swaps that kill a second reading; the key of every one of these rows is unchanged
OPT_FIX = {
    1: [('16', '25')], 3: [('64', '125')], 6: [('10', '12')], 8: [('2', '19'), ('3', '23'), ('5', '29')],
    14: [('7', '28')], 15: [('225', '361')], 16: [('2', '17')], 17: [('24', '42')], 21: [('C', 'H')],
    23: [('T', 'K')], 24: [('O', 'B')], 26: [('C', 'K')], 28: [('U', 'I')],
}

PROP_EN = {'prime': 'prime numbers', 'square': 'perfect squares', 'cube': 'perfect cubes', 'even': 'even numbers',
           'odd': 'odd numbers', 'single digit': 'single-digit numbers', 'multiple of 3': 'multiples of 3',
           'multiple of 4': 'multiples of 4', 'multiple of 5': 'multiples of 5', 'multiple of 6': 'multiples of 6',
           'multiple of 7': 'multiples of 7', 'multiple of 8': 'multiples of 8', 'multiple of 9': 'multiples of 9',
           'multiple of 10': 'multiples of 10', 'multiple of 11': 'multiples of 11'}
PROP_EN_SING = {'prime': 'a prime number', 'square': 'a perfect square', 'cube': 'a perfect cube',
                'even': 'an even number', 'odd': 'an odd number', 'single digit': 'a single-digit number',
                'multiple of 3': 'a multiple of 3', 'multiple of 4': 'a multiple of 4', 'multiple of 5': 'a multiple of 5',
                'multiple of 6': 'a multiple of 6', 'multiple of 7': 'a multiple of 7', 'multiple of 8': 'a multiple of 8',
                'multiple of 9': 'a multiple of 9', 'multiple of 10': 'a multiple of 10', 'multiple of 11': 'a multiple of 11'}
PROP_AS_SING = {'prime': 'মৌলিক সংখ্যা', 'square': 'পূৰ্ণবৰ্গ', 'cube': 'পূৰ্ণঘন', 'even': 'যুগ্ম সংখ্যা',
                'odd': 'অযুগ্ম সংখ্যা', 'single digit': 'এক অংকৰ সংখ্যা', 'multiple of 3': '3 ৰ গুণিতক',
                'multiple of 4': '4 ৰ গুণিতক', 'multiple of 5': '5 ৰ গুণিতক', 'multiple of 6': '6 ৰ গুণিতক',
                'multiple of 7': '7 ৰ গুণিতক', 'multiple of 8': '8 ৰ গুণিতক', 'multiple of 9': '9 ৰ গুণিতক',
                'multiple of 10': '10 ৰ গুণিতক', 'multiple of 11': '11 ৰ গুণিতক'}
PROP_AS = {'prime': 'মৌলিক সংখ্যা', 'square': 'পূৰ্ণবৰ্গ', 'cube': 'পূৰ্ণঘন', 'even': 'যুগ্ম সংখ্যা',
           'odd': 'অযুগ্ম সংখ্যা', 'single digit': 'এক অংকৰ সংখ্যা', 'multiple of 3': '3 ৰ গুণিতক',
           'multiple of 4': '4 ৰ গুণিতক', 'multiple of 5': '5 ৰ গুণিতক', 'multiple of 6': '6 ৰ গুণিতক',
           'multiple of 7': '7 ৰ গুণিতক', 'multiple of 8': '8 ৰ গুণিতক', 'multiple of 9': '9 ৰ গুণিতক',
           'multiple of 10': '10 ৰ গুণিতক', 'multiple of 11': '11 ৰ গুণিতক'}
LPROP_EN = {'vowel': 'vowels', 'consonant': 'consonants', 'even position': 'placed at even numbers in the alphabet',
            'odd position': 'placed at odd numbers in the alphabet', 'prime position': 'placed at prime numbers',
            'straight lines only': 'written with straight lines only', 'curved': 'written with a curve',
            'first half of the alphabet': 'taken from the first half of the alphabet'}
LPROP_AS = {'vowel': 'স্বৰবৰ্ণ', 'consonant': 'ব্যঞ্জনবৰ্ণ', 'even position': 'বৰ্ণমালাৰ যুগ্ম স্থানত',
            'odd position': 'বৰ্ণমালাৰ অযুগ্ম স্থানত', 'prime position': 'মৌলিক স্থানত',
            'straight lines only': 'কেৱল সৰলৰেখাৰে লিখা', 'curved': 'বক্ৰৰেখাৰে লিখা',
            'first half of the alphabet': 'বৰ্ণমালাৰ প্ৰথম ভাগৰ'}

WORDS = {
    30: ('Apple, Banana and Mango are fruits', 'Carrot is a vegetable',
         'আপেল, কল আৰু আম ফল', 'গাজৰ শাক-পাচলি'),
    31: ('Potato, Tomato and Onion are vegetables', 'Apple is a fruit',
         'আলু, বিলাহী আৰু পিয়াঁজ শাক-পাচলি', 'আপেল ফল'),
    32: ('Grape, Orange and Papaya are fruits', 'Brinjal is a vegetable',
         'আঙুৰ, কমলা আৰু অমিতা ফল', 'বেঙেনা শাক-পাচলি'),
    33: ('Cabbage, Cauliflower and Radish are vegetables', 'Banana is a fruit',
         'বন্ধাকবি, ফুলকবি আৰু মূলা শাক-পাচলি', 'কল ফল'),
    34: ('Mango, Apple and Guava are fruits', 'Rose is a flower',
         'আম, আপেল আৰু মধুৰিআম ফল', 'গোলাপ ফুল'),
    35: ('Rose, Lotus and Marigold are flowers', 'Mango is a fruit',
         'গোলাপ, পদুম আৰু গাঁধূলি ফুল', 'আম ফল'),
    36: ('Lily, Jasmine and Sunflower are flowers', 'Neem is a tree',
         'কুমুদ, যুই আৰু সূৰ্যমুখী ফুল', 'নিম গছ'),
    37: ('Dog, Cat and Cow are domestic animals', 'Lion is a wild animal',
         'কুকুৰ, মেকুৰী আৰু গৰু ঘৰচীয়া জন্তু', 'সিংহ বনৰীয়া জন্তু'),
    38: ('Tiger, Lion and Leopard eat flesh', 'Deer eats plants',
         'বাঘ, সিংহ আৰু নাহৰফুটুকী মাংসভোজী', 'হৰিণ তৃণভোজী'),
    39: ('Cow, Goat and Horse are domestic animals', 'Wolf is a wild animal',
         'গৰু, ছাগলী আৰু ঘোঁৰা ঘৰচীয়া জন্তু', 'কুকুৰনেছীয়া বাঘ বনৰীয়া জন্তু'),
    40: ('Snake, Lizard and Crocodile are reptiles', 'Frog is an amphibian',
         'সাপ, জেঠী আৰু ঘঁৰিয়াল সৰীসৃপ', 'ভেকুলী উভচৰ'),
    41: ('Cow, Dog and Goat live on land', 'Whale lives in water',
         'গৰু, কুকুৰ আৰু ছাগলী স্থলচৰ', 'তিমি জলচৰ'),
    42: ('Crow, Sparrow and Pigeon are birds', 'Bat is a mammal',
         'কাউৰী, চৰাই আৰু পাৰ চৰাই', 'বাগৰী স্তন্যপায়ী'),
    43: ('Penguin, Ostrich and Kiwi cannot fly', 'Eagle flies',
         'পেঙ্গুইন, উটপক্ষী আৰু কিৱি উৰিব নোৱাৰে', 'ঈগল উৰিব পাৰে'),
    44: ('Cow, Buffalo and Sheep are domestic animals', 'Lion is a wild animal',
         'গৰু, ম’হ আৰু ভেৰা ঘৰচীয়া জন্তু', 'সিংহ বনৰীয়া জন্তু'),
    45: ('Eye, Ear and Nose are sense organs', 'Finger is not a sense organ',
         'চকু, কাণ আৰু নাক ইন্দ্ৰিয়', 'আঙুলি ইন্দ্ৰিয় নহয়'),
    46: ('Ear, Eye and Nose are sense organs', 'Hand is not a sense organ',
         'কাণ, চকু আৰু নাক ইন্দ্ৰিয়', 'হাত ইন্দ্ৰিয় নহয়'),
    47: ('Red, Blue and Green are colours', 'Sweet is a taste',
         'ৰঙা, নীলা আৰু সেউজীয়া ৰং', 'মিঠা সোৱাদ'),
    48: ('Red, Yellow and Blue are primary colours', 'Black is not a primary colour',
         'ৰঙা, হালধীয়া আৰু নীলা মূল ৰং', 'ক’লা মূল ৰং নহয়'),
    49: ('Doctor, Engineer and Teacher are professions', 'Hospital is a place',
         'ডাক্তৰ, অভিযন্তা আৰু শিক্ষক বৃত্তি', 'চিকিৎসালয় ঠাই'),
    50: ('Pen, Pencil and Eraser are stationery', 'Table is furniture',
         'কলম, পেঞ্চিল আৰু ৰবৰ লিখা-পঢ়াৰ সামগ্ৰী', 'মেজ আচবাব'),
    51: ('Chair, Table and Sofa are furniture', 'Plate is a utensil',
         'চকী, মেজ আৰু চোফা আচবাব', 'থালী বাচন'),
    52: ('Bus, Car and Train run on land', 'Aeroplane flies',
         'বাছ, গাড়ী আৰু ৰে’ল স্থলপথেৰে চলে', 'বিমান উৰে'),
    53: ('Knife, Sword and Axe are blades', 'Gun is a firearm',
         'ছুৰী, তৰোৱাল আৰু কুঠাৰ ধাৰযুক্ত অস্ত্ৰ', 'বন্ধুক আগ্নেয়াস্ত্ৰ'),
    54: ('Clock, Watch and Calendar tell time', 'Mirror does not tell time',
         'ঘড়ী, হাতঘড়ী আৰু দিনপঞ্জীয়ে সময় কয়', 'দাপোনে সময় নকয়'),
    55: ('Gold, Silver and Iron are metals', 'Water is not a metal',
         'সোণ, ৰূপ আৰু লো ধাতু', 'পানী ধাতু নহয়'),
    56: ('Sun, Moon and Star are heavenly bodies', 'Cloud is not a heavenly body',
         'সূৰ্য, চন্দ্ৰ আৰু তৰা জ্যোতিৰ্বিজ্ঞানৰ বস্তু', 'ডাৱৰ জ্যোতিৰ্বিজ্ঞানৰ বস্তু নহয়'),
    57: ('River, Lake and Pond are water bodies', 'Mountain is not a water body',
         'নদী, হ্ৰদ আৰু পুখুৰী জলাশয়', 'পৰ্বত জলাশয় নহয়'),
    58: ('Monday, Tuesday and Friday are days', 'March is a month',
         'সোমবাৰ, মঙ্গলবাৰ আৰু শুক্ৰবাৰ দিন', 'মাৰ্চ মাহ'),
    59: ('January, June and July are months', 'Monday is a day',
         'জানুৱাৰী, জুন আৰু জুলাই মাহ', 'সোমবাৰ দিন'),
}


def replace_item(stem, old, new):
    head, _, tail = stem.partition(': ')
    items = [x.strip() for x in tail.split(',')]
    items = [new if x == old else x for x in items]
    return head + ': ' + ', '.join(items)


def best_property(parts, kind):
    if kind == 'number':
        props = {p: O.num_props(int(p)) for p in parts}
    else:
        props = {p: O.letter_props(p) for p in parts}
    iso = O.isolating(parts, props)
    return iso, props


def main():
    qs = json.load(open('/tmp/b1144.json', encoding='utf8'))   # always start from the committed copy
    for i, pairs in OPT_FIX.items():
        for a, b in pairs:
            for o in qs[i]['options']:
                if o['en'] == a:
                    o['en'] = b
                    o['as'] = b
            qs[i]['q']['en'] = replace_item(qs[i]['q']['en'], a, b)
            qs[i]['q']['as'] = replace_item(qs[i]['q']['as'], a, b)
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        parts = O.parse(q['q']['en'])
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        if all(re.fullmatch(r'\d+', p) for p in parts):
            iso, props = best_property(parts, 'number')
            name, odd = [(n, o) for n, o in iso if o == k_en][0]
            mates = [p for p in parts if p != k_en]
            others = [n for n, o in iso if o != k_en]
            assert not others, (i, iso)
            en = ('Three of the four numbers, %s, are all %s, while %s is not'
                  % (', '.join(mates), PROP_EN[name], k_en))
            as_ = ('চাৰিটা সংখ্যাৰ ভিতৰত %s তিনিৱো %s, কিন্তু %s নহয়; এইদৰে তিনিওটা এটা দলত পৰে আৰু %s সেই দলৰ '
                   'বাহিৰত' % (', '.join(mates), PROP_AS[name], k_en, k_en))
            en_r = '; '.join('%s is %s like the other two, so it belongs with them'
                             % (o['en'], PROP_EN_SING[name]) for o in wrong)
            as_r = ', '.join('%s আন দুটাৰ দৰেই %s, সেয়ে ই সিহঁতৰ লগত' % (o['as'], PROP_AS_SING[name]) for o in wrong)
        elif all(re.fullmatch(r'[A-Z]', p) for p in parts):
            iso, props = best_property(parts, 'letter')
            cand = [(n, o) for n, o in iso if o == k_en]
            name = cand[0][0]
            mates = [p for p in parts if p != k_en]
            pos = ', '.join('%s = %d' % (p, O.A.index(p) + 1) for p in parts)
            en = ('Three of the four letters, %s, are %s, while %s is not; the places are %s'
                  % (', '.join(mates), LPROP_EN[name], k_en, pos))
            as_ = ('চাৰিটা আখৰৰ ভিতৰত %s তিনিৱো %s, কিন্তু %s নহয়; স্থানবোৰ %s, সেয়ে তিনিওটা এটা দলত পৰে আৰু %s '
                   'সেই দলৰ বাহিৰত' % (', '.join(mates), LPROP_AS[name], k_en, pos, k_en))
            en_r = '; '.join('%s is %s like the other two, so it belongs with them' % (o['en'], LPROP_EN[name]) for o in wrong)
            as_r = ', '.join('%s আন দুটাৰ দৰেই %s, সেয়ে ই সিহঁতৰ লগত' % (o['as'], LPROP_AS[name]) for o in wrong)
        else:
            good, bad, good_as, bad_as = WORDS[i]
            en = '%s, while %s' % (good, bad)
            as_ = '%s, কিন্তু %s; এইদৰে তিনিওটা একে শ্ৰেণীৰ আৰু %s আন শ্ৰেণীৰ' % (good_as, bad_as, k_as)
            en_r = '; '.join('%s belongs with the other two' % o['en'] for o in wrong)
            as_r = ', '.join('%s আন দুটাৰ লগত মিলে' % o['as'] for o in wrong)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en, k_en, en_r),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 982: odd one out. Every row here needs the class named, so each entry below was written after
reading that row's four items; nothing is derived by a formula."""
import json

import render

F = ('data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/odd-one-out/question-001.json')

FACTS = {
 0: ('animals', 'জন্তু', 'a flower', 'এখন ফুল'),
 1: ('fruits', 'ফল', 'a vegetable', 'এখন পাচলি'),
 2: ('birds', 'চৰাই', 'a wild animal', 'এটা বনৰীয়া জন্তু'),
 3: ('wild animals', 'বনৰীয়া জন্তু', 'a domestic animal', 'এটা ঘৰচীয়া জন্তু'),
 4: ('plants', 'উদ্ভিদ', 'not a plant at all', 'উদ্ভিদই নহয়'),
 5: ('colours', 'ৰং', 'an article of furniture', 'আচবাব'),
 6: ('vowels', 'স্বৰবৰ্ণ', 'a consonant', 'এটা ব্যঞ্জনবৰ্ণ'),
 7: ('even numbers', 'যুগ্ম সংখ্যা', 'odd', 'অযুগ্ম'),
 8: ('prime numbers', 'মৌলিক সংখ্যা', 'not prime, since 9 is 3 times 3', 'মৌলিক নহয়, কাৰণ 9 = 3 × 3'),
 9: ('days of the week', 'সপ্তাহৰ দিন', 'a month', 'এটা মাহ'),
 10: ('months of the year', 'বছৰৰ মাহ', 'a day of the week', 'সপ্তাহৰ এটা দিন'),
 11: ('quadrilaterals', 'চতুৰ্ভুজ', 'a shape with no straight side', 'সৰল বাহু নথকা আকৃতি'),
 12: ('sense organs', 'জ্ঞানেন্দ্ৰিয়', 'an item of clothing', 'পিন্ধা কাপোৰ'),
 13: ('vehicles', 'বাহন', 'a plant', 'এটা গছ'),
 14: ('furniture', 'আচবাব', 'a kitchen tool', 'ৰান্ধনীঘৰৰ সঁজুলি'),
 15: ('musical instruments', 'বাদ্যযন্ত্ৰ', 'a writing tool', 'লিখাৰ সঁজুলি'),
 16: ('outdoor games', 'বাহিৰত খেলা খেল', 'an indoor game', 'ঘৰৰ ভিতৰত খেলা খেল'),
 17: ('seasons', 'ঋতু', 'a day of the week', 'সপ্তাহৰ এটা দিন'),
 18: ('insects', 'পোক-পতংগ', 'a mammal', 'এটা স্তন্যপায়ী'),
 19: ('water animals', 'জলজ জন্তু', 'a land animal', 'স্থলচৰ জন্তু'),
 20: ('mammals', 'স্তন্যপায়ী', 'a bird', 'এটা চৰাই'),
 21: ('vegetables', 'পাচলি', 'a fruit', 'এটা ফল'),
 22: ('tools', 'সঁজুলি', 'an eating utensil', 'খোৱাৰ সঁজুলি'),
 23: ('professions', 'বৃত্তি', 'an object, not a job', 'বস্তু, বৃত্তি নহয়'),
 24: ('metals', 'ধাতু', 'not a metal', 'ধাতু নহয়'),
 25: ('cities', 'নগৰ', 'a state', 'এখন ৰাজ্য'),
 26: ('arithmetic operations', 'গণিতৰ ক্ৰিয়া', 'a geometric shape', 'জ্যামিতিক আকৃতি'),
 27: ('heavenly bodies', 'আকাশী বস্তু', 'a plant', 'এটা গছ'),
 28: ('stationery', 'লিখন সামগ্ৰী', 'a kitchen item', 'ৰান্ধনীঘৰৰ বস্তু'),
 29: ('clothing', 'পোছাক', 'a book, not clothing', 'কিতাপ, পোছাক নহয়'),
 30: ('senses', 'ইন্দ্ৰিয়', 'a movement of the body', 'শৰীৰৰ গতি'),
 31: ('planets', 'গ্ৰহ', 'a satellite of the earth', 'পৃথিৱীৰ উপগ্ৰহ'),
 32: ('directions', 'দিশ', 'a day of the week', 'সপ্তাহৰ এটা দিন'),
 33: ('tastes', 'সোৱাদ', 'a sound, not a taste', 'শব্দ, সোৱাদ নহয়'),
 34: ('rivers', 'নদী', 'a mountain range', 'পৰ্বতশ্ৰেণী'),
 35: ('even numbers', 'যুগ্ম সংখ্যা', 'odd', 'অযুগ্ম'),
 36: ('pronouns', 'সৰ্বনাম', 'a noun, a thing', 'বিশেষ্য, এটা বস্তু'),
 37: ('units of measurement', 'জোখৰ একক', 'an object, not a unit', 'বস্তু, একক নহয়'),
 38: ('flowers', 'ফুল', 'a fruit', 'এটা ফল'),
 39: ('kitchen utensils', 'ৰান্ধনীঘৰৰ সঁজুলি', 'furniture', 'আচবাব'),
 40: ('trees', 'গছ', 'an animal', 'এটা জন্তু'),
 41: ('ordinal numbers', 'ক্ৰমবাচক সংখ্যা', 'a cardinal number', 'সংখ্যাবাচক সংখ্যা'),
 42: ('sciences', 'বিজ্ঞান', 'a game', 'এখন খেল'),
 43: ('places', 'ঠাই', 'a person', 'এজন মানুহ'),
 44: ('organs of the body', 'শৰীৰৰ অংগ', 'an item of footwear', 'জোতা'),
 45: ('fruits', 'ফল', 'a vegetable', 'এখন পাচলি'),
 46: ('water bodies', 'জলাশয়', 'a landform', 'ভূমিৰূপ'),
 47: ('water animals', 'জলজ জন্তু', 'a desert animal', 'মৰুভূমিৰ জন্তু'),
 48: ('consecutive letters', 'ক্ৰমিক বৰ্ণ', 'outside the run K, L, M', 'K, L, M ৰ ক্ৰমৰ বাহিৰত'),
 49: ('currencies', 'মুদ্ৰা', 'a city', 'এখন নগৰ'),
 50: ('natural phenomena', 'প্ৰাকৃতিক পৰিঘটনা', 'a machine made by people', 'মানুহে বনোৱা যন্ত্ৰ'),
 51: ('flightless birds', 'উৰিব নোৱৰা চৰাই', 'able to fly', 'উৰিব পৰা'),
 52: ('large animals', 'ডাঙৰ জন্তু', 'a tiny insect', 'অতি সৰু পোক'),
 53: ('multiples of three', 'তিনিৰ গুণিতক', 'not a multiple of three', 'তিনিৰ গুণিতক নহয়'),
 54: ('odd numbers', 'অযুগ্ম সংখ্যা', 'even', 'যুগ্ম'),
 55: ('things found in a classroom', 'শ্ৰেণীকোঠাৰ বস্তু', 'a household appliance', 'ঘৰুৱা বৈদ্যুতিক সঁজুলি'),
 56: ('sense organs', 'জ্ঞানেন্দ্ৰিয়', 'a limb, not a sense organ', 'অংগ, জ্ঞানেন্দ্ৰিয় নহয়'),
 57: ('natural resources', 'প্ৰাকৃতিক সম্পদ', 'made by people', 'মানুহে বনোৱা'),
 58: ('members of a family', 'পৰিয়ালৰ সদস্য', 'not a family relation', 'পৰিয়ালৰ সম্পৰ্ক নহয়'),
 59: ('parts of the body', 'শৰীৰৰ অংগ', 'an electrical appliance', 'বৈদ্যুতিক সঁজুলি'),
}


def build(q, fact):
    cls_en, cls_as, why_en, why_as = fact
    key = q['options'][q['correct']]['en']
    others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    a, b, c = others[0], others[1], others[2]
    en = ('Three of these four belong to one class and the fourth does not: %s, %s and %s are %s, while '
          '%s is %s. Naming the class first is what keeps the choice safe, because the item that merely '
          'looks unusual is not always the outsider. Check: "%s" so the answer is %s.'
          % (a, b, c, cls_en, key, why_en, q['q']['en'].rstrip('?'), key))
    asm = ('%s, %s আৰু %s — এই তিনিও %s। কিন্তু %s %s, গতিকে সি এই শ্ৰেণীত নপৰে আৰু ইয়াৰ বাবেই %s '
           'অসমসাহসিক (odd one out) হয়। আগতে শ্ৰেণীটোৰ নাম লোৱা উচিত, কেৱল আপাত অস্বাভাৱ দেখি বাছনি '
           'কৰা অনুচিত। পৰীক্ষা: "%s" — উত্তৰ %s।'
           % (a, b, c, cls_as, key, why_as, key, q['q'].get('as', '').rstrip('?।'), key))
    return {'en': en, 'as': asm}


def main():
    qs = json.load(open(F, encoding='utf8'))
    missing = [i for i in range(len(qs)) if i not in FACTS]
    if missing:
        print('rows without a written class:', missing)
        return
    for i, q in enumerate(qs):
        q['explanation'] = build(q, FACTS[i])
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

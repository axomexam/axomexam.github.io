#!/usr/bin/env python3
"""Batch 1265, RRB NTPC logical sequence of words: recompute every key, then explain it.

Every row is decidable: an alphabetical row is sorted, a numeric row is sorted by value, a semantic row follows a
stated ranking and an odd-one-out row has a category. The script recomputes the answer for all 72 rows and refuses to
write one whose key disagrees.

Repairs made here:
  rows 5 and 10 said only "meaningful order", which both directions satisfy, so the direction is now stated;
  row 22 carried the word Brick twice, which makes the sort ambiguous, so the second one is Bridge;
  row 58 keyed Publish before Print, and a book is printed before it is published;
  rows 58-64 listed the steps in the answer order inside the stem, so the list is now shuffled and the stem no
  longer names the order.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/logical-sequence-words/question-001.json'

# the order each semantic row asks for, written out
ORDER = {
    0: ['Seed', 'Plant', 'Flower', 'Fruit'],
    1: ['Nest', 'Egg', 'Chick', 'Hen'],
    2: ['Infant', 'Child', 'Adolescent', 'Adult'],
    3: ['Letter', 'Word', 'Sentence', 'Paragraph'],
    4: ['Cotton', 'Yarn', 'Cloth', 'Shirt'],
    5: ['Kilometre', 'Metre', 'Centimetre', 'Millimetre'],
    6: ['Tree', 'Log', 'Wood', 'Furniture'],
    7: ['Patient', 'Doctor', 'Diagnosis', 'Treatment'],
    8: ['Cart', 'Order', 'Payment', 'Delivery'],
    9: ['Nursery', 'Primary', 'School', 'College'],
    10: ['Grandfather', 'Father', 'Son', 'Grandson'],
    11: ['Foetus', 'Baby', 'Toddler', 'Schoolchild'],
    36: ['Ant', 'Cat', 'Horse', 'Elephant'],
    37: ['Snail', 'Tortoise', 'Rabbit', 'Cheetah'],
    38: ['Pond', 'River', 'Lake', 'Ocean'],
    39: ['Ice', 'Water', 'Steam', 'Fire'],
    40: ['Baby', 'Child', 'Youth', 'Elder'],
    41: ['Pencil', 'Book', 'Cycle', 'Car'],
    42: ['Snake', 'Bird', 'Dog', 'Spider'],
    58: ['Write', 'Print', 'Publish', 'Sell', 'Read'],
    59: ['Sow', 'Water', 'Grow', 'Harvest', 'Store'],
    60: ['Write', 'Address', 'Stamp', 'Post', 'Deliver'],
    61: ['Plan', 'Dig', 'Build', 'Plaster', 'Paint'],
    62: ['Buy', 'Wash', 'Cut', 'Cook', 'Serve'],
    63: ['Script', 'Shoot', 'Edit', 'Release', 'Watch'],
    64: ['Measure', 'Cut', 'Stitch', 'Press', 'Wear'],
}

REASON = {
    0: ('A seed is sown, the plant grows from it, the plant flowers and the flower turns into fruit.',
        'বীজ সিঁচা হয়, তাৰ পৰা গছ হয়, গছত ফুল ফুলে আৰু ফুলৰ পৰা ফল হয়।'),
    1: ('A hen lays an egg in a nest, the egg hatches into a chick and the chick grows into a hen.',
        'কুকুৰাই বাহত কণী পাৰে, কণীৰ পৰা পোৱালি হয় আৰু পোৱালি ডাঙৰ হৈ কুকুৰা হয়।'),
    2: ('A person grows from infancy to childhood, then to adolescence and then to adulthood.',
        'মানুহ শিশু অৱস্থাৰ পৰা শৈশৱ, তাৰ পিছত কিশোৰ আৰু শেষত প্ৰাপ্তবয়স্ক হয়।'),
    3: ('Letters join into words, words into sentences and sentences into a paragraph.',
        'আখৰ লগ হৈ শব্দ, শব্দ লগ হৈ বাক্য আৰু বাক্য লগ হৈ অনুচ্ছেদ হয়।'),
    4: ('Cotton is spun into yarn, yarn is woven into cloth and cloth is stitched into a shirt.',
        'তুলাৰ পৰা সূতা কটা হয়, সূতাৰ পৰা কাপোৰ বোৱা হয় আৰু কাপোৰৰ পৰা চোলা চিলাই হয়।'),
    5: ('A kilometre is a thousand metres, a metre a hundred centimetres and a centimetre ten millimetres.',
        'এক কিলোমিটাৰ হাজাৰ মিটাৰ, এক মিটাৰ এশ চেন্টিমিটাৰ আৰু এক চেন্টিমিটাৰ দহ মিলিমিটাৰ।'),
    6: ('A tree is felled into a log, the log is sawn into wood and the wood is made into furniture.',
        'গছ কাটি গুৰি কৰা হয়, গুৰিৰ পৰা কাঠ হয় আৰু কাঠেৰে আচবাব বনোৱা হয়।'),
    7: ('The patient reaches the doctor first, the doctor gives a diagnosis and then the treatment follows.',
        'ৰোগীয়ে প্ৰথমে চিকিৎসকৰ ওচৰ পায়, চিকিৎসকে ৰোগ নিৰ্ণয় কৰে আৰু তাৰ পিছত চিকিৎসা হয়।'),
    8: ('Goods are put in the cart, the order is placed, payment is made and then the delivery comes.',
        'সামগ্ৰী কাৰ্টত ভৰোৱা হয়, অৰ্ডাৰ দিয়া হয়, পইচা দিয়া হয় আৰু তাৰ পিছত ডেলিভাৰী হয়।'),
    9: ('A child goes to nursery, then primary, then school and finally college.',
        'শিশুৱে নাৰ্চাৰী, তাৰ পিছত প্ৰাথমিক, তাৰ পিছত স্কুল আৰু শেষত কলেজলৈ যায়।'),
    10: ('The grandfather is the eldest, then the father, then the son and then the grandson.',
         'ককা আটাইতকৈ বয়সীয়াল, তাৰ পিছত দেউতাক, তাৰ পিছত পুত্ৰ আৰু শেষত নাতি।'),
    11: ('The foetus develops in the womb, is born as a baby, becomes a toddler and then a schoolchild.',
         'ভ্ৰূণ গৰ্ভত গঢ় লয়, শিশু হৈ জন্মে, তাৰ পিছত টহলিয়া আৰু শেষত স্কুলীয়া ল\'ৰা হয়।'),
    36: ('An ant is smaller than a cat, a cat than a horse and a horse than an elephant.',
         'পিঁপৰা বিৰালিতকৈ সৰু, বিৰালি ঘোঁৰাতকৈ সৰু আৰু ঘোঁৰা হাতীতকৈ সৰু।'),
    37: ('A snail is slower than a tortoise, a tortoise than a rabbit and a rabbit than a cheetah.',
         'শামুক কাছতকৈ লেহেম, কাছ শহাপহুতকৈ লেহেম আৰু শহাপহু চিতাতকৈ লেহেম।'),
    38: ('A pond holds less water than a river, a river less than a lake and a lake less than an ocean.',
         'পুখুৰীত নদীতকৈ কম পানী, নদীত হ্ৰদতকৈ কম আৰু হ্ৰদত সাগৰতকৈ কম পানী থাকে।'),
    39: ('Ice is frozen water, water turns into steam when heated and steam is cooler than a flame.',
         'বৰফ জমা পানী, পানী গৰম হলে ভাপ হয় আৰু ভাপ জুইতকৈ চেঁচা।'),
    40: ('A baby is younger than a child, a child than a youth and a youth than an elder.',
         'কেঁচুৱা ল\'ৰাতকৈ সৰু, ল\'ৰা ডেকাতকৈ সৰু আৰু ডেকা বৃদ্ধতকৈ সৰু।'),
    41: ('A pencil costs less than a book, a book less than a cycle and a cycle less than a car.',
         'পেঞ্চিল কিতাপতকৈ কম দামী, কিতাপ চাইকেলতকৈ কম আৰু চাইকেল গাড়ীতকৈ কম দামী।'),
    42: ('A snake has no legs, a bird has two, a dog four and a spider eight.',
         'সাপৰ ভৰি নাই, চৰাইৰ দুই, কুকুৰৰ চাৰি আৰু মকৰাৰ আঠ।'),
    58: ('A book is written, then printed, then published, then sold and only then read.',
         'কিতাপ প্ৰথমে লিখা হয়, তাৰ পিছত ছপা, তাৰ পিছত প্ৰকাশ, তাৰ পিছত বিক্ৰী আৰু শেষত পঢ়া হয়।'),
    59: ('A crop is sown, watered, grown, harvested and then stored.',
         'শস্য সিঁচা হয়, পানী দিয়া হয়, ডাঙৰ হয়, চপোৱা হয় আৰু শেষত ভৰাই ৰখা হয়।'),
    60: ('A letter is written, addressed, stamped, posted and finally delivered.',
         'চিঠি লিখা হয়, ঠিকনা লিখা হয়, ষ্টাম্প লগোৱা হয়, ডাকত দিয়া হয় আৰু শেষত পোৱা যায়।'),
    61: ('A building is planned, dug for, built, plastered and painted.',
         'ঘৰ প্ৰথমে পৰিকল্পনা কৰা হয়, তাৰ পিছত খান্দি, বনাই, লিপা আৰু ৰঙ কৰা হয়।'),
    62: ('A meal is bought, washed, cut, cooked and served.',
         'খাদ্য কিনা হয়, ধুই, কাটি, ৰান্ধি আৰু শেষত পৰিৱেশন কৰা হয়।'),
    63: ('A film is scripted, shot, edited, released and watched.',
         'চিনেমা প্ৰথমে লিখা হয়, তাৰ পিছত চিত্ৰগ্ৰহণ, সম্পাদনা, মুক্তি আৰু শেষত চোৱা হয়।'),
    64: ('A shirt is measured, cut, stitched, pressed and worn.',
         'চোলা জোখ লৈ কটা হয়, চিলাই হয়, ইস্ত্ৰি কৰা হয় আৰু শেষত পিন্ধা হয়।'),
}

ODD = {
    50: ('Rose, Lotus and Lily are flowers, and Mango is a fruit.',
         'গোলাপ, পদুম আৰু লিলি ফুল, কিন্তু আম এটা ফল।', 'flowers', 'ফুল'),
    51: ('Copper, Iron and Zinc are metals, and Oxygen is a gas.',
         'তাম, লো আৰু জিংক ধাতু, কিন্তু অক্সিজেন এটা গেছ।', 'metals', 'ধাতু'),
    52: ('Kilometre, Metre and Centimetre measure length, and Kilogram measures mass.',
         'কিলোমিটাৰ, মিটাৰ আৰু চেন্টিমিটাৰ দৈৰ্ঘ্য জোখে, কিন্তু কিলোগ্ৰামে ভৰ জোখে।', 'units of length',
         'দৈৰ্ঘ্যৰ একক'),
    53: ('Chair, Table and Sofa are furniture, and Fan is an appliance.',
         'চকী, মেজ আৰু চোফা আচবাব, কিন্তু ফেন এটা বৈদ্যুতিক সঁজুলি।', 'furniture', 'আচবাব'),
    54: ('Dog, Cat and Cow are domestic animals, and Crow is a bird.',
         'কুকুৰ, বিৰালি আৰু গৰু ঘৰচীয়া জন্তু, কিন্তু কাউৰী এটা চৰাই।', 'domestic animals', 'ঘৰচীয়া জন্তু'),
    55: ('January, March and May are months, and Monday is a day of the week.',
         'জানুৱাৰী, মাৰ্চ আৰু মে\' মাহ, কিন্তু সোমবাৰ সপ্তাহৰ এটা দিন।', 'months', 'মাহ'),
    56: ('Square, Circle and Triangle are flat shapes, and Cube is a solid.',
         'বৰ্গ, বৃত্ত আৰু ত্ৰিভুজ সমতল আকৃতি, কিন্তু ঘনক এটা ঘন বস্তু।', 'flat shapes', 'সমতল আকৃতি'),
    57: ('Eye, Ear and Nose are parts of the body, and Glove is worn on the hand.',
         'চকু, কাণ আৰু নাক শৰীৰৰ অংগ, কিন্তু জোতা হাতত পিন্ধা হয়।', 'parts of the body', 'শৰীৰৰ অংগ'),
}

WORD_AS = {
    'Ant': 'পিঁপৰা', 'Apple': 'আপেল', 'Baby': 'কেঁচুৱা', 'Ball': 'বল', 'Banana': 'কল', 'Beige': 'বেইজ',
    'Bird': 'চৰাই', 'Black': 'ক\'লা', 'Blue': 'নীলা', 'Book': 'কিতাপ', 'Branch': 'ডাল', 'Breeze': 'বতাহ',
    'Brick': 'ইটা', 'Bridge': 'দলং', 'Brown': 'বাদামী', 'Car': 'গাড়ী', 'Cat': 'বিৰালি', 'Chair': 'চকী',
    'Cheetah': 'চিতা', 'Cherry': 'চেৰি', 'Circle': 'বৃত্ত', 'Coal': 'কয়লা', 'Coast': 'উপকূল', 'Coat': 'কোট',
    'Coach': 'প্ৰশিক্ষক', 'Cow': 'গৰু', 'Crow': 'কাউৰী', 'Cube': 'ঘনক', 'Cycle': 'চাইকেল', 'Daisy': 'ডেইজি',
    'Dog': 'কুকুৰ', 'Ear': 'কাণ', 'East': 'পূৱ', 'Elder': 'বৃদ্ধ', 'Elephant': 'হাতী', 'Eye': 'চকু', 'Fan': 'ফেন',
    'Fire': 'জুই', 'Glove': 'জোতা', 'Gold': 'সোণ', 'Horse': 'ঘোঁৰা', 'Ice': 'বৰফ', 'Iron': 'লো',
    'January': 'জানুৱাৰী', 'Kilogram': 'কিলোগ্ৰাম', 'Kilometre': 'কিলোমিটাৰ', 'Lake': 'হ্ৰদ', 'Lead': 'সীহ',
    'Lily': 'লিলি', 'Lotus': 'পদুম', 'Mango': 'আম', 'Marble': 'মাৰ্বল', 'March': 'মাৰ্চ', 'Mark': 'চিন',
    'Market': 'বজাৰ', 'May': 'মে\'', 'Monday': 'সোমবাৰ', 'North': 'উত্তৰ', 'Nose': 'নাক', 'Ocean': 'সাগৰ',
    'Owl': 'ফেঁচা', 'Oxygen': 'অক্সিজেন', 'Page': 'পৃষ্ঠা', 'Paper': 'কাগজ', 'Pass': 'পাছ', 'Pasta': 'পাস্তা',
    'Paste': 'পেষ্ট', 'Past': 'অতীত', 'Pen': 'কলম', 'Pencil': 'পেঞ্চিল', 'Pond': 'পুখুৰী', 'Rabbit': 'শহাপহু',
    'Rail': 'ৰেল', 'River': 'নদী', 'Road': 'পথ', 'Rock': 'শিল', 'Rose': 'গোলাপ', 'Sand': 'বালি',
    'Since': 'ৰে পৰা', 'Sing': 'গোৱা', 'Single': 'অকলশৰীয়া', 'Sink': 'ডুবা', 'Sky': 'আকাশ', 'Snail': 'শামুক',
    'Snake': 'সাপ', 'Sofa': 'চোফা', 'South': 'দক্ষিণ', 'Spider': 'মকৰা', 'Square': 'বৰ্গ', 'Star': 'তৰা',
    'Stare': 'চোৱা', 'Stark': 'কঠোৰ', 'Start': 'আৰম্ভ', 'Steam': 'ভাপ', 'Sun': 'সূৰ্য', 'Table': 'মেজ',
    'Tortoise': 'কাছ', 'Trace': 'চিন', 'Train': 'ৰেলগাড়ী', 'Trait': 'বৈশিষ্ট্য', 'Tray': 'ট্ৰে',
    'Triangle': 'ত্ৰিভুজ', 'Tulip': 'টিউলিপ', 'Water': 'পানী', 'West': 'পশ্চিম', 'Wind': 'বতাহ',
    'Window': 'খিৰিকী', 'Wing': 'ডেউকা', 'Winner': 'বিজয়ী', 'Youth': 'ডেকা', 'Zinc': 'জিংক',
    'Bee': 'মৌমাছি', 'Copper': 'তাম',
    'Centimetre': 'চেন্টিমিটাৰ', 'Metre': 'মিটাৰ', 'Millimetre': 'মিলিমিটাৰ', 'Child': 'ল\'ৰা',
    'Write': 'লিখা', 'Print': 'ছপা', 'Publish': 'প্ৰকাশ', 'Sell': 'বিক্ৰী', 'Read': 'পঢ়া',
    'Sow': 'সিঁচা', 'Water': 'পানী দিয়া', 'Grow': 'ডাঙৰ হোৱা', 'Harvest': 'চপোৱা', 'Store': 'ভৰাই ৰখা',
    'Address': 'ঠিকনা', 'Stamp': 'ষ্টাম্প', 'Post': 'ডাকত দিয়া', 'Deliver': 'যোগান ধৰা', 'Plan': 'পৰিকল্পনা',
    'Dig': 'খন্দা', 'Build': 'বনোৱা', 'Plaster': 'লিপা', 'Paint': 'ৰঙ কৰা', 'Buy': 'কিনা', 'Wash': 'ধোৱা',
    'Cut': 'কটা', 'Cook': 'ৰন্ধা', 'Serve': 'পৰিৱেশন', 'Script': 'চিত্ৰনাট্য', 'Shoot': 'চিত্ৰগ্ৰহণ',
    'Edit': 'সম্পাদনা', 'Release': 'মুক্তি', 'Watch': 'চোৱা', 'Measure': 'জোখ লোৱা', 'Stitch': 'চিলাই',
    'Press': 'ইস্ত্ৰি', 'Wear': 'পিন্ধা',
}

NEW_STEM = {
    5: ('Arrange in a meaningful order, from the largest unit to the smallest: 1. Kilometre 2. Metre '
        '3. Centimetre 4. Millimetre',
        'অৰ্থপূৰ্ণ ক্ৰমত সজোৱা, আটাইতকৈ ডাঙৰ এককৰ পৰা আটাইতকৈ সৰুলৈ: 1. Kilometre 2. Metre 3. Centimetre '
        '4. Millimetre'),
    10: ('Arrange in a meaningful order, from the eldest to the youngest: 1. Grandfather 2. Father 3. Son '
         '4. Grandson',
         'অৰ্থপূৰ্ণ ক্ৰমত সজোৱা, আটাইতকৈ বয়সীয়ালৰ পৰা সৰুলৈ: 1. Grandfather 2. Father 3. Son 4. Grandson'),
    22: ('Arrange in dictionary order: Brick, Bridge, Branch, Breeze.',
         'অভিধানৰ ক্ৰমত সজোৱা: Brick, Bridge, Branch, Breeze।'),
    58: ('Arrange these steps of a book in the order in which they happen: Read, Sell, Write, Print, Publish.',
         'কিতাপৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Read, Sell, Write, Print, Publish।'),
    59: ('Arrange these steps of a crop in the order in which they happen: Grow, Harvest, Store, Sow, Water.',
         'শস্যৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Grow, Harvest, Store, Sow, Water।'),
    60: ('Arrange these steps of a letter in the order in which they happen: Post, Write, Address, Stamp, '
         'Deliver.',
         'চিঠিৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Post, Write, Address, Stamp, Deliver।'),
    61: ('Arrange these steps of a building in the order in which they happen: Dig, Build, Plan, Paint, Plaster.',
         'ঘৰ সজাৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Dig, Build, Plan, Paint, Plaster।'),
    62: ('Arrange these steps of a meal in the order in which they happen: Serve, Cut, Buy, Cook, Wash.',
         'ভোজনৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Serve, Cut, Buy, Cook, Wash।'),
    63: ('Arrange these steps of a film in the order in which they happen: Edit, Script, Release, Shoot, Watch.',
         'চিনেমাৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Edit, Script, Release, Shoot, Watch।'),
    64: ('Arrange these steps of a shirt in the order in which they happen: Wear, Press, Cut, Measure, Stitch.',
         'চোলাৰ এই পদক্ষেপবোৰ যি ক্ৰমত ঘটি সেই ক্ৰমত সজোৱা: Wear, Press, Cut, Measure, Stitch।'),
}

NEW_OPTION = {
    (22, 0): 'Branch, Breeze, Brick, Bridge',
    (22, 1): 'Brick, Breeze, Branch, Bridge',
    (22, 2): 'Brick, Bridge, Branch, Breeze',
    (22, 3): 'Breeze, Branch, Brick, Bridge',
    (58, 0): 'Write, Print, Publish, Sell, Read',
    # row 24 keyed Past last, but a word that is the start of another comes first: Pass, Past, Pasta, Paste
    (24, 1): 'Pass, Past, Pasta, Paste',
}


# rows whose stem listed the words already in the answer order: the words stay, their order in the stem is mixed
SHUFFLE = {
    17: ('Gold, Iron, Lead, Zinc', 'Lead, Zinc, Gold, Iron'),
    18: ('Ant, Bee, Cow, Owl', 'Cow, Owl, Ant, Bee'),
    36: ('Ant, Cat, Horse, Elephant', 'Horse, Elephant, Ant, Cat'),
    39: ('Ice, Water, Steam, Fire', 'Steam, Fire, Ice, Water'),
    40: ('Baby, Child, Youth, Elder', 'Youth, Elder, Baby, Child'),
    41: ('Pencil, Book, Cycle, Car', 'Cycle, Car, Pencil, Book'),
    42: ('Snake, Bird, Dog, Spider', 'Dog, Spider, Snake, Bird'),
}


def gloss(en):
    t = ' '.join(en.split())
    m = re.fullmatch(r'Position (\d)', t)
    if m:
        return 'স্থান ' + m.group(1)
    if t in WORD_AS:
        return f'{WORD_AS[t]} ({t})'
    parts = [p.strip() for p in t.split(',')]
    if len(parts) > 1 and all(p in WORD_AS for p in parts):
        return ', '.join(f'{WORD_AS[p]} ({p})' for p in parts)
    return t


def words_of(text):
    return [w.strip().rstrip('.?') for w in text.split(',')]


def letter_reason(first, second):
    """Why `first` comes before `second` in the dictionary, letter by letter."""
    for i, (x, y) in enumerate(zip(first, second)):
        if x != y:
            return (f'the two words part at letter {i + 1}, where {x} comes before {y}',
                    f'দুয়ো শব্দ {i + 1} নম্বৰ আখৰত পৃথক হয়, তাত {x} {y} তকৈ আগত')
    return (f'{first} is a part of {second} and a shorter word comes first',
            f'{first} {second} ৰ এভাগ, আৰু চুটি শব্দ আগত আহে')


def inversion(seq, better):
    """The first place where an option puts a later item before an earlier one."""
    for i in range(len(seq) - 1):
        if better(seq[i + 1], seq[i]):
            return seq[i], seq[i + 1]
    return None


def main():
    base = '/tmp/b1265.json' if os.path.exists('/tmp/b1265.json') else P
    qs = json.load(open(base, encoding='utf8'))

    for (row, idx), text in NEW_OPTION.items():
        qs[row]['options'][idx]['en'] = text
    for row, (en, as_) in NEW_STEM.items():
        qs[row]['q'] = {'en': en, 'as': as_}
    for row, (old, new) in SHUFFLE.items():
        for lang in ('en', 'as'):
            qs[row]['q'][lang] = qs[row]['q'][lang].replace(old, new)

    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = ' '.join(q['options'][q['correct']]['en'].split())
        opts = [' '.join(o['en'].split()) for o in q['options']]
        wrong = [o for o in opts if o != key]

        if i in ODD:
            group = [w for w in words_of(stem.split('group: ')[1]) if w != key]
            if sorted(group) != sorted([o for o in opts if o != key]):
                raise SystemExit(f'row {i}: the three group words do not match the options')
            if key in group:
                raise SystemExit(f'row {i}: the key sits inside the group')
            rule_en = f'{ODD[i][0]} That is why {key} is the one that does not belong.'
            rule_as = f'{ODD[i][1]} সেয়ে {gloss(key)} এই দলত নাখাটে।'

            def why(o, i=i, key=key):
                return (f'{o} belongs with the other three, which are all {ODD[i][2]}',
                        f'{gloss(o)} বাকী তিনিটাৰ লগত যায়, কাৰণ সেইবোৰ {ODD[i][3]}')

            check_en = f'Check: three of the four are {ODD[i][2]} and {key} is not.'
            check_as = f'পৰীক্ষা: চাৰিটাৰ তিনিটা {ODD[i][3]}, {gloss(key)} নহয়।'
        elif i in ORDER and re.fullmatch(r'\d(, \d)*', key):
            # rows 0-11 answer with the position numbers of the words, not with the words
            rank = {w: k for k, w in enumerate(ORDER[i])}
            # the stem numbers the words, so the numbers have to be read off the stem, not off ORDER
            num2word = {int(n): w for n, w in re.findall(r'(\d)\. (\w+)', stem)}
            nums = [int(x) for x in re.findall(r'\d', key)]
            seq = [num2word[n] for n in nums]
            if seq != ORDER[i] or sorted(num2word.values()) != sorted(ORDER[i]):
                raise SystemExit(f'row {i}: the key {key!r} reads {seq}, not {ORDER[i]}')
            rule_en = f'{REASON[i][0]} Numbering the words as they stand, that order is {key}.'
            rule_as = f'{REASON[i][1]} শব্দবোৰৰ নম্বৰ অনুসৰি ক্ৰমটো {key}।'

            def why(o, rank=rank, i=i, num2word=num2word):
                pair = inversion([num2word[int(n)] for n in re.findall(r'\d', o)],
                                 lambda a, b: rank[a] < rank[b])
                if not pair:
                    return ('that order is the same as the correct one', 'সেই ক্ৰম শুদ্ধ ক্ৰমৰ দৰেই')
                a, b = pair
                return (f'it puts {a} before {b}, and {b} has to come first: {REASON[i][0].rstrip(".")}',
                        f'ই {a} ক {b} ৰ আগত ৰাখে, কিন্তু {b} আগত হ\'ব লাগে: {REASON[i][1].rstrip("।")}')

            check_en = f'Check: {key} reads {", ".join(ORDER[i])}.'
            check_as = f'পৰীক্ষা: {key} ৰ অৰ্থ {", ".join(ORDER[i])}।'
        elif i in ORDER:
            rank = {w: k for k, w in enumerate(ORDER[i])}
            seq = words_of(key)
            if sorted(seq, key=lambda w: rank[w]) != seq:
                raise SystemExit(f'row {i}: the key {key!r} is not the order {ORDER[i]}')
            if len(seq) != len(ORDER[i]) or set(seq) != set(ORDER[i]):
                raise SystemExit(f'row {i}: the key is not made of the row words')
            rule_en = f'{REASON[i][0]} So the order is {", ".join(ORDER[i])}.'
            rule_as = f'{REASON[i][1]} গতিকে ক্ৰমটো {", ".join(ORDER[i])}।'

            def why(o, rank=rank, i=i):
                pair = inversion(words_of(o), lambda a, b: rank[a] < rank[b])
                if not pair:
                    return ('that order is the same as the correct one', 'সেই ক্ৰম শুদ্ধ ক্ৰমৰ দৰেই')
                a, b = pair
                return (f'it puts {a} before {b}, and {b} has to come first: {REASON[i][0].rstrip(".")}',
                        f'ই {a} ক {b} ৰ আগত ৰাখে, কিন্তু {b} আগত হ\'ব লাগে: {REASON[i][1].rstrip("।")}')

            check_en = f'Check: {", ".join(ORDER[i])}.'
            check_as = f'পৰীক্ষা: {", ".join(ORDER[i])}।'
        elif 30 <= i <= 35:
            nums = [int(x) for x in re.findall(r'\d+', stem.split('order: ')[1])]
            desc = 'descending' in stem
            right = sorted(nums, reverse=desc)
            if [int(x) for x in re.findall(r'\d+', key)] != right:
                raise SystemExit(f'row {i}: key is not the sorted list {right}')
            word = 'largest to smallest' if desc else 'smallest to largest'
            rule_en = (f'Sorting {"from " + word if True else ""} puts the values in order of size: '
                       f'{", ".join(str(x) for x in right)}.')
            rule_as = (f'মান অনুসৰি সজালে {", ".join(str(x) for x in right)} হয়।')

            def why(o, right=right, desc=desc):
                pair = inversion([int(x) for x in re.findall(r'\d+', o)],
                                 (lambda a, b: a > b) if desc else (lambda a, b: a < b))
                if not pair:
                    return ('that order is already correct', 'সেই ক্ৰম ইতিমধ্যে শুদ্ধ')
                a, b = pair
                return (f'it puts {a} before {b}, and {b} is the {"larger" if desc else "smaller"} number',
                        f'ই {a} ক {b} ৰ আগত ৰাখে, কিন্তু {b} {"ডাঙৰ" if desc else "সৰু"} সংখ্যা')

            check_en = f'Check: {", ".join(str(x) for x in right)}.'
            check_as = f'পৰীক্ষা: {", ".join(str(x) for x in right)}।'
        elif 43 <= i <= 49:
            m = re.search(r'words (.+?) are arranged', stem)
            words = words_of(m.group(1))
            pos = int(re.search(r'position (\d)', stem).group(1))
            ordered = sorted(words)
            if ordered[pos - 1] != key:
                raise SystemExit(f'row {i}: position {pos} of {ordered} is not {key}')
            rule_en = (f'Dictionary order of {", ".join(words)} is {", ".join(ordered)}, and counting from the '
                       f'left the word at position {pos} is {key}.')
            rule_as = (f'{", ".join(words)} ৰ অভিধান ক্ৰম {", ".join(ordered)}, আৰু বাওঁফালৰ পৰা {pos} নম্বৰ '
                       f'স্থানত {gloss(key)}।')

            def why(o, ordered=ordered, pos=pos, key=key):
                if o not in ordered:
                    return ('that word is not in the list', 'সেই শব্দ তালিকাত নাই')
                return (f'{o} stands at position {ordered.index(o) + 1}, not {pos}',
                        f'{gloss(o)} {ordered.index(o) + 1} নম্বৰ স্থানত, {pos} নহয়')

            check_en = f'Check: {", ".join(ordered)}.'
            check_as = f'পৰীক্ষা: {", ".join(ordered)}।'
        elif 65 <= i <= 71:
            m = re.search(r'words (.+?) are arranged', stem)
            words = words_of(m.group(1))
            target = re.search(r"word '([^']+)'", stem).group(1)
            ordered = sorted(words)
            if f'Position {ordered.index(target) + 1}' != key:
                raise SystemExit(f'row {i}: {target} is at {ordered.index(target) + 1} of {ordered}')
            rule_en = (f'Dictionary order of {", ".join(words)} is {", ".join(ordered)}, so {target} is the '
                       f'{["first", "second", "third", "fourth", "fifth"][ordered.index(target)]} word from the left.')
            rule_as = (f'{", ".join(words)} ৰ অভিধান ক্ৰম {", ".join(ordered)}, গতিকে {gloss(target)} বাওঁফালৰ '
                       f'পৰা {ordered.index(target) + 1} নম্বৰ শব্দ।')

            def why(o, ordered=ordered, target=target):
                n = int(re.search(r'\d', o).group(0))
                if n <= len(ordered):
                    return (f'position {n} holds {ordered[n - 1]}, not {target}',
                            f'{n} নম্বৰ স্থানত {gloss(ordered[n - 1])}, {gloss(target)} নহয়')
                return ('the list has only four words', 'তালিকাত চাৰিটাহে শব্দ আছে')

            check_en = f'Check: {", ".join(ordered)}.'
            check_as = f'পৰীক্ষা: {", ".join(ordered)}।'
        else:
            # rows 12-29: put the words of the stem in dictionary order
            words = words_of(stem.split('order: ')[1])
            ordered = sorted(words)
            if key != ', '.join(ordered):
                raise SystemExit(f'row {i}: key {key!r} is not {", ".join(ordered)}')
            rule_en = (f'Dictionary order compares the words letter by letter from the left, so '
                       f'{", ".join(words)} reads {", ".join(ordered)}.')
            rule_as = (f'অভিধান ক্ৰমে শব্দবোৰ বাওঁফালৰ পৰা আখৰে আখৰে মিলায়, গতিকে {", ".join(words)} ৰ ক্ৰম '
                       f'{", ".join(ordered)}।')

            def why(o, ordered=ordered):
                seq = words_of(o)
                if seq == ordered:
                    return ('that is the same order as the correct one', 'সেই ক্ৰম শুদ্ধ ক্ৰমৰ দৰেই')
                pair = inversion(seq, lambda a, b: a.lower() < b.lower())
                if not pair:
                    return ('that order is not alphabetical', 'সেই ক্ৰম অভিধান অনুসৰি নহয়')
                a, b = pair
                if a.lower() == b.lower():
                    return (f'{a} and {b} are the same word here, which the row should not repeat',
                            f'{a} আৰু {b} একে শব্দ, তেনে পুনৰাবৃত্তি নাথাকিব')
                r = letter_reason(b, a)
                return (f'it puts {a} before {b}, but {b} comes first: {r[0]}',
                        f'ই {gloss(a)} ক {gloss(b)} ৰ আগত ৰাখে, কিন্তু {gloss(b)} আগত: {r[1]}')

            check_en = f'Check: {", ".join(ordered)}.'
            check_as = f'পৰীক্ষা: {", ".join(ordered)}।'

        en = [rule_en] + [f"'{o}' is not the answer: {why(o)[0]}." for o in wrong] + [check_en]
        as_ = [rule_as] + [f"'{gloss(o)}' উত্তৰ নহয়: {why(o)[1]}।" for o in wrong] + [check_as]
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
        for opt in q['options']:
            opt['as'] = gloss(opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Classification (odd one out) items for the Assam Police Combo bank."""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from combo_verbal_bank import add, as_num, num_opt, word_opt


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def add_num_class(rows, nums, odd, exp_en, exp_as, kind, **args):
    add(
        rows,
        f"Find the odd one out: {', '.join(map(str, nums))}",
        f"অমিলটো বিচাৰি উলিওৱা: {', '.join(as_num(n) for n in nums)}",
        num_opt(odd),
        [num_opt(n) for n in nums if n != odd],
        exp_en,
        exp_as,
        (kind, {"nums": nums, "odd": odd, **args}),
    )


def add_word_class(rows, options, odd_en, q_en, q_as, exp_en, exp_as, kind):
    correct = next(o for o in options if o[0] == odd_en)
    wrongs = [o for o in options if o[0] != odd_en]
    add(
        rows,
        q_en,
        q_as,
        word_opt(*correct),
        [word_opt(*w) for w in wrongs],
        exp_en,
        exp_as,
        (kind, {"options": [o[0] for o in options], "odd": odd_en}),
    )


def gen_classification():
    rows = []

    primes = [
        [3, 5, 7, 9], [5, 7, 11, 15], [7, 11, 13, 21], [11, 13, 17, 25],
        [13, 17, 19, 27], [17, 19, 23, 33], [19, 23, 29, 35],
        [23, 29, 31, 39], [29, 31, 37, 49], [31, 37, 41, 51],
    ]
    for nums in primes:
        odd = [n for n in nums if not is_prime(n)][0]
        add_num_class(
            rows, nums, odd,
            f"{odd} is composite; {', '.join(str(n) for n in nums if n != odd)} are prime numbers.",
            f"{as_num(odd)} যৌগিক; {', '.join(as_num(n) for n in nums if n != odd)} মৌলিক সংখ্যা।",
            "class_prime",
        )

    squares = [
        [9, 16, 25, 32], [9, 16, 25, 30], [16, 25, 36, 42], [25, 36, 49, 56],
        [36, 49, 64, 72], [49, 64, 81, 90], [64, 81, 100, 110],
        [81, 100, 121, 132], [100, 121, 144, 156], [121, 144, 169, 182],
    ]
    for nums in squares:
        odd = [n for n in nums if int(n ** 0.5) ** 2 != n][0]
        add_num_class(
            rows, nums, odd,
            f"{odd} is not a perfect square; {', '.join(str(n) for n in nums if n != odd)} are perfect squares.",
            f"{as_num(odd)} পূৰ্ণবৰ্গ নহয়; {', '.join(as_num(n) for n in nums if n != odd)} পূৰ্ণবৰ্গ।",
            "class_square",
        )

    cubes = [
        [8, 27, 64, 120], [27, 64, 125, 150], [64, 125, 216, 250],
        [125, 216, 343, 400], [216, 343, 512, 600], [343, 512, 729, 800],
        [512, 729, 1000, 1100], [729, 1000, 1331, 1400],
        [1000, 1331, 1728, 1800], [1331, 1728, 2197, 2300],
    ]
    for nums in cubes:
        odd = [n for n in nums if round(n ** (1 / 3)) ** 3 != n][0]
        add_num_class(
            rows, nums, odd,
            f"{odd} is not a perfect cube; {', '.join(str(n) for n in nums if n != odd)} are perfect cubes.",
            f"{as_num(odd)} পূৰ্ণঘন নহয়; {', '.join(as_num(n) for n in nums if n != odd)} পূৰ্ণঘন।",
            "class_cube",
        )

    multiples = [
        ([6, 9, 12, 14], 3), ([8, 12, 16, 18], 4), ([10, 15, 20, 24], 5),
        ([12, 18, 24, 28], 6), ([14, 21, 28, 32], 7), ([16, 24, 32, 36], 8),
        ([18, 27, 36, 40], 9), ([20, 30, 40, 45], 10),
        ([21, 28, 35, 40], 7), ([24, 32, 40, 45], 8),
    ]
    for nums, k in multiples:
        odd = [n for n in nums if n % k != 0][0]
        add_num_class(
            rows, nums, odd,
            f"{odd} is not a multiple of {k}; {', '.join(str(n) for n in nums if n != odd)} are multiples of {k}.",
            f"{as_num(odd)} {as_num(k)} ৰ গুণিতক নহয়; {', '.join(as_num(n) for n in nums if n != odd)} {as_num(k)} ৰ গুণিতক।",
            "class_multiple", k=k,
        )

    evens = [
        [4, 6, 8, 11], [8, 10, 12, 15], [14, 16, 18, 21], [20, 22, 24, 27],
        [26, 28, 30, 33], [32, 34, 36, 39], [38, 40, 42, 45],
        [44, 46, 48, 51], [50, 52, 54, 57], [56, 58, 60, 63],
    ]
    for nums in evens:
        odd = [n for n in nums if n % 2][0]
        add_num_class(
            rows, nums, odd,
            f"{odd} is odd; {', '.join(str(n) for n in nums if n != odd)} are even numbers.",
            f"{as_num(odd)} অযুগ্ম; {', '.join(as_num(n) for n in nums if n != odd)} যুগ্ম সংখ্যা।",
            "class_even",
        )

    words = [
        (["apple", "mango", "banana", "carrot"], "carrot",
         "apple, mango and banana are fruits; carrot is a vegetable.",
         "আপেল, আম আৰু কল ফল; গাজৰ শাক-পাচলি।"),
        (["rose", "lotus", "lily", "neem"], "neem",
         "rose, lotus and lily are flowers; neem is a tree.",
         "গোলাপ, পদুম আৰু লিলি ফুল; নিম এজোপা গছ।"),
        (["sparrow", "crow", "parrot", "tiger"], "tiger",
         "sparrow, crow and parrot are birds; tiger is an animal.",
         "ঘৰচিৰা, কাউৰী আৰু ভাটৌ চৰাই; বাঘ এটা প্ৰাণী।"),
        (["tiger", "lion", "elephant", "rose"], "rose",
         "tiger, lion and elephant are animals; rose is a flower.",
         "বাঘ, সিংহ আৰু হাতী প্ৰাণী; গোলাপ এটা ফুল।"),
        (["red", "blue", "green", "circle"], "circle",
         "red, blue and green are colours; circle is a shape.",
         "ৰঙা, নীলা আৰু সেউজীয়া ৰং; বৃত্ত এটা আকৃতি।"),
        (["circle", "square", "triangle", "red"], "red",
         "circle, square and triangle are shapes; red is a colour.",
         "বৃত্ত, বৰ্গ আৰু ত্ৰিভুজ আকৃতি; ৰঙা এটা ৰং।"),
        (["doctor", "teacher", "engineer", "hospital"], "hospital",
         "doctor, teacher and engineer are professions; hospital is a place.",
         "চিকিৎসক, শিক্ষক আৰু ইঞ্জিনিয়াৰ পেছা; চিকিৎসালয় এটা স্থান।"),
        (["chair", "table", "bed", "spoon"], "spoon",
         "chair, table and bed are furniture; spoon is a utensil.",
         "চকী, মেজ আৰু শয্যা আচবাব; চামুচ এটা বাচন।"),
        (["car", "bus", "train", "kite"], "kite",
         "car, bus and train are vehicles; kite is a toy.",
         "গাড়ী, বাছ আৰু ৰে'ল যানবাহন; চিলা এটা খেলনা।"),
        (["pen", "pencil", "eraser", "apple"], "apple",
         "pen, pencil and eraser are stationery; apple is a fruit.",
         "কলম, পেঞ্চিল আৰু ৰবৰ লিখন সামগ্ৰী; আপেল এটা ফল।"),
    ]
    word_as = {
        "apple": "আপেল", "mango": "আম", "banana": "কল", "carrot": "গাজৰ",
        "rose": "গোলাপ", "lotus": "পদুম", "lily": "লিলি", "neem": "নিম",
        "sparrow": "ঘৰচিৰা", "crow": "কাউৰী", "parrot": "ভাটৌ", "tiger": "বাঘ",
        "lion": "সিংহ", "elephant": "হাতী", "red": "ৰঙা", "blue": "নীলা",
        "green": "সেউজীয়া", "circle": "বৃত্ত", "square": "বৰ্গ", "triangle": "ত্ৰিভুজ",
        "doctor": "চিকিৎসক", "teacher": "শিক্ষক", "engineer": "ইঞ্জিনিয়াৰ",
        "hospital": "চিকিৎসালয়", "chair": "চকী", "table": "মেজ", "bed": "শয্যা",
        "spoon": "চামুচ", "car": "গাড়ী", "bus": "বাছ", "train": "ৰে'ল", "kite": "চিলা",
        "pen": "কলম", "pencil": "পেঞ্চিল", "eraser": "ৰবৰ",
    }
    for opts, odd, exp_en, exp_as in words:
        options = [(w, word_as[w]) for w in opts]
        add_word_class(
            rows, options, odd,
            f"Which word does not belong to the group: {', '.join(opts)}?",
            f"কোনটো শব্দই দলটোত নপৰে: {', '.join(word_as[w] for w in opts)}?",
            exp_en, exp_as, "class_word",
        )

    letter_sets = [
        ["A", "E", "I", "B"], ["O", "U", "A", "D"], ["B", "C", "D", "E"],
        ["F", "G", "H", "I"], ["J", "K", "L", "O"], ["M", "N", "P", "U"],
        ["Q", "R", "S", "A"], ["T", "V", "W", "E"], ["X", "Y", "Z", "I"],
        ["B", "D", "F", "O"],
    ]
    vowels = set("AEIOU")
    for opts in letter_sets:
        if sum(1 for x in opts if x in vowels) == 1:
            odd = [x for x in opts if x in vowels][0]
            exp_en = f"{odd} is a vowel; the other three are consonants."
            exp_as = f"{odd} স্বৰবৰ্ণ; বাকী তিনিটা ব্যঞ্জনবৰ্ণ।"
        else:
            odd = [x for x in opts if x not in vowels][0]
            exp_en = f"{odd} is a consonant; the other three are vowels."
            exp_as = f"{odd} ব্যঞ্জনবৰ্ণ; বাকী তিনিটা স্বৰবৰ্ণ।"
        add_word_class(
            rows, [(x, x) for x in opts], odd,
            f"Which letter is different: {', '.join(opts)}?",
            f"কোনটো আখৰ পৃথক: {', '.join(opts)}?",
            exp_en, exp_as, "class_letter",
        )

    units = [
        (["metre", "centimetre", "kilometre", "kilogram"], "kilogram",
         "kilogram measures mass; the others measure length.", "কিলোগ্ৰামে ভৰ মাপে; বাকীবোৰে দৈৰ্ঘ্য মাপে।"),
        (["litre", "millilitre", "gallon", "metre"], "metre",
         "metre measures length; the others measure volume.", "মিটাৰে দৈৰ্ঘ্য মাপে; বাকীবোৰে আয়তন মাপে।"),
        (["gram", "kilogram", "tonne", "litre"], "litre",
         "litre measures volume; the others measure mass.", "লিটাৰে আয়তন মাপে; বাকীবোৰে ভৰ মাপে।"),
        (["second", "minute", "hour", "metre"], "metre",
         "metre measures length; the others measure time.", "মিটাৰে দৈৰ্ঘ্য মাপে; বাকীবোৰে সময় মাপে।"),
        (["rupee", "paisa", "dollar", "metre"], "metre",
         "metre measures length; the others are units of money.", "মিটাৰে দৈৰ্ঘ্য মাপে; বাকীবোৰ টকা-পইচাৰ একক।"),
        (["degree", "radian", "gradian", "kilogram"], "kilogram",
         "kilogram measures mass; the others measure angles.", "কিলোগ্ৰামে ভৰ মাপে; বাকীবোৰে কোণ মাপে।"),
        (["watt", "kilowatt", "horsepower", "litre"], "litre",
         "litre measures volume; the others measure power.", "লিটাৰে আয়তন মাপে; বাকীবোৰে ক্ষমতা মাপে।"),
        (["byte", "kilobyte", "megabyte", "second"], "second",
         "second measures time; the others measure digital data.", "ছেকেণ্ডে সময় মাপে; বাকীবোৰে ডিজিটেল তথ্য মাপে।"),
        (["newton", "dyne", "pound-force", "litre"], "litre",
         "litre measures volume; the others measure force.", "লিটাৰে আয়তন মাপে; বাকীবোৰে বল মাপে।"),
        (["joule", "calorie", "kilowatt-hour", "metre"], "metre",
         "metre measures length; the others measure energy.", "মিটাৰে দৈৰ্ঘ্য মাপে; বাকীবোৰে শক্তি মাপে।"),
    ]
    unit_as = {
        "metre": "মিটাৰ", "centimetre": "ছেণ্টিমিটাৰ", "kilometre": "কিলোমিটাৰ",
        "kilogram": "কিলোগ্ৰাম", "litre": "লিটাৰ", "millilitre": "মিলিলিটাৰ",
        "gallon": "গেলন", "gram": "গ্ৰাম", "tonne": "টন", "second": "ছেকেণ্ড",
        "minute": "মিনিট", "hour": "ঘণ্টা", "rupee": "ৰুপী", "paisa": "পইচা",
        "dollar": "ডলাৰ", "degree": "ডিগ্ৰী", "radian": "ৰেডিয়ান", "gradian": "গ্ৰেডিয়ান",
        "watt": "ৱাট", "kilowatt": "কিলোৱাট", "horsepower": "হৰ্ছপাৱাৰ",
        "byte": "বাইট", "kilobyte": "কিলোবাইট", "megabyte": "মেগাবাইট",
        "newton": "নিউটন", "dyne": "ডাইন", "pound-force": "পাউণ্ড-বল",
        "joule": "জুল", "calorie": "কেলৰি", "kilowatt-hour": "কিলোৱাট-ঘণ্টা",
    }
    for opts, odd, exp_en, exp_as in units:
        options = [(w, unit_as[w]) for w in opts]
        add_word_class(
            rows, options, odd,
            f"Which unit does not measure the same quantity: {', '.join(opts)}?",
            f"কোনটো এককএ একে পৰিমাণ নমাপে: {', '.join(unit_as[w] for w in opts)}?",
            exp_en, exp_as, "class_unit",
        )

    professions = [
        (["dentist", "pharmacist", "surgeon", "clinic"], "clinic",
         "clinic is a place; the others are professions.", "ক্লিনিক এটা স্থান; বাকীবোৰ পেছা।"),
        (["school", "hospital", "bank", "teacher"], "teacher",
         "teacher is a profession; the others are places.", "শিক্ষক এটা পেছা; বাকীবোৰ স্থান।"),
        (["carpenter", "tailor", "farmer", "workshop"], "workshop",
         "workshop is a place; the others are professions.", "কৰ্মশালা এটা স্থান; বাকীবোৰ পেছা।"),
        (["kitchen", "office", "factory", "chef"], "chef",
         "chef is a profession; the others are places.", "ৰান্ধনি এটা পেছা; বাকীবোৰ স্থান।"),
        (["pilot", "sailor", "driver", "airport"], "airport",
         "airport is a place; the others are professions.", "বিমানবন্দৰ এটা স্থান; বাকীবোৰ পেছা।"),
        (["court", "hospital", "school", "judge"], "judge",
         "judge is a profession; the others are places.", "বিচাৰক এটা পেছা; বাকীবোৰ স্থান।"),
        (["police station", "post office", "bank", "lawyer"], "lawyer",
         "lawyer is a profession; the others are places.", "অধিবক্তা এটা পেছা; বাকীবোৰ স্থান।"),
        (["nurse", "engineer", "architect", "hospital"], "hospital",
         "hospital is a place; the others are professions.", "চিকিৎসালয় এটা স্থান; বাকীবোৰ পেছা।"),
        (["library", "laboratory", "studio", "scientist"], "scientist",
         "scientist is a profession; the others are places.", "বিজ্ঞানী এটা পেছা; বাকীবোৰ স্থান।"),
        (["shop", "market", "mall", "shopkeeper"], "shopkeeper",
         "shopkeeper is a profession; the others are places.", "দোকানদাৰ এটা পেছা; বাকীবোৰ স্থান।"),
    ]
    prof_as = {
        "doctor": "চিকিৎসক", "teacher": "শিক্ষক", "engineer": "ইঞ্জিনিয়াৰ",
        "hospital": "চিকিৎসালয়", "school": "বিদ্যালয়", "bank": "বেংক",
        "carpenter": "কাঠমিস্ত্ৰী", "tailor": "দৰ্জী", "farmer": "কৃষক",
        "workshop": "কৰ্মশালা", "kitchen": "ৰান্ধনীঘৰ", "office": "কাৰ্যালয়",
        "factory": "কাৰখানা", "chef": "ৰান্ধনি", "pilot": "পাইলট", "sailor": "নাবিক",
        "driver": "চালক", "airport": "বিমানবন্দৰ", "court": "আদালত", "judge": "বিচাৰক",
        "police station": "আৰক্ষী থানা", "post office": "ডাকঘৰ", "lawyer": "অধিবক্তা",
        "nurse": "নাৰ্ছ", "architect": "স্থপতিবিদ", "library": "পুথিভঁৰাল",
        "laboratory": "পৰীক্ষাগাৰ", "studio": "ষ্টুডিঅ'", "scientist": "বিজ্ঞানী",
        "shop": "দোকান", "market": "বজাৰ", "mall": "মল", "shopkeeper": "দোকানদাৰ",
        "dentist": "দন্ত চিকিৎসক", "pharmacist": "ফাৰ্মাচিষ্ট", "surgeon": "শল্য চিকিৎসক",
        "clinic": "ক্লিনিক",
    }
    for opts, odd, exp_en, exp_as in professions:
        options = [(w, prof_as[w]) for w in opts]
        add_word_class(
            rows, options, odd,
            f"Which one is not a profession: {', '.join(opts)}?",
            f"কোনটো পেছা নহয়: {', '.join(prof_as[w] for w in opts)}?",
            exp_en, exp_as, "class_profession",
        )

    relations = [
        ([12, 18, 24, 31], 2, "even"),
        ([15, 25, 35, 42], 5, "multiple"),
        ([11, 13, 17, 20], "prime", "prime"),
        ([21, 28, 35, 43], 7, "multiple"),
        ([14, 21, 28, 34], 7, "multiple"),
        ([16, 24, 32, 39], 8, "multiple"),
        ([18, 27, 36, 44], 9, "multiple"),
        ([45, 54, 63, 70], 9, "multiple"),
        ([10, 20, 30, 36], 10, "multiple"),
        ([22, 33, 44, 50], 11, "multiple"),
    ]
    for nums, k, kind in relations:
        if kind == "even":
            odd = [n for n in nums if n % 2][0]
            exp_en = f"{odd} is odd; the other three are even."
            exp_as = f"{as_num(odd)} অযুগ্ম; বাকী তিনিটা যুগ্ম।"
        elif kind == "prime":
            odd = [n for n in nums if not is_prime(n)][0]
            exp_en = f"{odd} is not prime; the other three are prime."
            exp_as = f"{as_num(odd)} মৌলিক নহয়; বাকী তিনিটা মৌলিক।"
        else:
            odd = [n for n in nums if n % k != 0][0]
            exp_en = f"{odd} is not a multiple of {k}; the other three are multiples of {k}."
            exp_as = f"{as_num(odd)} {as_num(k)} ৰ গুণিতক নহয়; বাকী তিনিটা {as_num(k)} ৰ গুণিতক।"
        add_num_class(rows, nums, odd, exp_en, exp_as, "class_relation", k=k, prop=kind)

    return rows

#!/usr/bin/env python3
"""Explanations for the general verbal reasoning rows: seven reasoning rows and the word pairs."""
import json

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/general-verbal-reasoning/question-001.json'
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'

# what each option word actually means, so a wrong choice can be named for what it says
MEAN = {
    'Ancient': ('very old, from long ago', 'বহু পুৰণি'),
    'Angry': ('feeling strong displeasure', 'খঙাল'),
    'Assist': ('to give help', 'সহায় কৰা'),
    'Beautiful': ('pleasing to look at', 'ধুনীয়া'),
    'Begin': ('to start something', 'আৰম্ভ কৰা'),
    'Big': ('large in size', 'ডাঙৰ'),
    'Brave': ('showing courage', 'নিৰ্ভীক'),
    'Buy': ('to get something by paying', 'কিনা'),
    'Calm': ('free from disturbance', 'শান্ত'),
    'Clean': ('free from dirt', 'পৰিষ্কাৰ'),
    'Clever': ('quick to understand', 'বুদ্ধিমান'),
    'Closed': ('not open, shut', 'বন্ধ'),
    'Cold': ('at a low temperature', 'চেঁচা'),
    'Courageous': ('full of courage', 'সাহসী'),
    'Cowardly': ('easily frightened, without courage', 'ভীতু'),
    'Dark': ('with little or no light', 'আন্ধাৰ'),
    'Day': ('the hours of daylight', 'দিন'),
    'Defeat': ('a loss in a contest', 'পৰাজয়'),
    'Difficult': ('hard to do or understand', 'কঠিন'),
    'Dirty': ('covered with dirt', 'লেতেৰা'),
    'Down': ('towards a lower place', 'তললৈ'),
    'Dry': ('free from water', 'শুকান'),
    'Empty': ('holding nothing inside', 'খালী'),
    'End': ('the last part, the finish', 'শেষ'),
    'Enormous': ('extremely large', 'বিশাল'),
    'False': ('not true', 'মিছা'),
    'Fast': ('moving at high speed', 'দ্ৰুত'),
    'Finish': ('to bring to an end', 'শেষ কৰা'),
    'Full': ('holding as much as it can', 'ভৰ্তি'),
    'Furious': ('extremely angry', 'অতি খঙাল'),
    'Happy': ('feeling pleased', 'সুখী'),
    'Hard': ('firm to touch, or difficult', 'কঠিন'),
    'Hate': ('strong dislike', 'ঘৃণা'),
    'Help': ('to make things easier for someone', 'সহায়'),
    'High': ('far above the ground', 'ওখ'),
    'Honest': ('telling the truth', 'সৎ'),
    'Hot': ('at a high temperature', 'গৰম'),
    'Joyful': ('full of joy, very pleased', 'আনন্দময়'),
    'Large': ('great in size', 'ডাঙৰ'),
    'Light': ('not heavy, or brightness', 'পোহৰ'),
    'Love': ('deep affection', 'প্ৰেম'),
    'Low': ('near the ground', 'চাপৰ'),
    'Modern': ('of the present time', 'আধুনিক'),
    'Night': ('the hours of darkness', 'ৰাতি'),
    'Old': ('having lived or existed long', 'পুৰণি'),
    'Open': ('not shut, allowing entry', 'খোলা'),
    'Peaceful': ('calm and free from trouble', 'শান্তিপূৰ্ণ'),
    'Poor': ('having little money', 'দুখীয়া'),
    'Powerful': ('having great strength', 'শক্তিশালী'),
    'Present': ('a gift given to someone', 'উপহাৰ'),
    'Pretty': ('attractive to look at', 'ধুনীয়া'),
    'Purchase': ('to buy something', 'ক্ৰয় কৰা'),
    'Quick': ('done in a short time', 'দ্ৰুত'),
    'Quiet': ('making little or no sound', 'নীৰৱ'),
    'Rich': ('having much money', 'ধনী'),
    'Silent': ('making no sound at all', 'মৌন'),
    'Slow': ('moving without speed', 'লেহেমীয়া'),
    'Small': ('little in size', 'সৰু'),
    'Smart': ('clever and quick thinking', 'চোকা'),
    'Soft': ('easy to press, not firm', 'কোমল'),
    'Speak': ('to say words', 'কোৱা'),
    'Start': ('to begin', 'আৰম্ভ কৰা'),
    'Strong': ('having great power', 'শক্তিশালী'),
    'Talk': ('to speak with someone', 'কথা পতা'),
    'Tiny': ('very small', 'অতি সৰু'),
    'Trip': ('a journey to a place', 'ভ্ৰমণ'),
    'True': ('in line with the facts', 'সঁচা'),
    'Truthful': ('saying only what is true', 'সততাৱান'),
    'Unhappy': ('feeling sad', 'দুখীয়া মনৰ'),
    'Up': ('towards a higher place', 'ওপৰলৈ'),
    'Victory': ('a win in a contest', 'বিজয়'),
    'Weak': ('lacking strength', 'দুৰ্বল'),
    'Wealthy': ('having a lot of money', 'ধনী'),
    'Weary': ('very tired', 'ক্লান্ত'),
    'Wet': ('covered or soaked in water', 'তিতা'),
    'Yell': ('to shout loudly', 'চিৎকাৰ কৰা'),
    'Young': ('having lived only a short time', 'ডেকা'),
    'Sad': ('feeling sorrow', 'দুখীয়া'),
    'Huge': ('very great in size', 'বিশাল'),
    'Tired': ('needing rest, worn out', 'ক্লান্ত'),
    'Shout': ('to call out loudly', 'চিৎকাৰ কৰা'),
    'Gift': ('something given to please someone', 'উপহাৰ'),
    'Journey': ('travel from one place to another', 'যাত্ৰা'),
}

OUT = {}

# rows 0-6: the seven reasoning items, each written from its own numbers
REASON = {
    0: ('Squaring 3 gives 9 and the row writes 10, squaring 4 gives 16 and the row writes 17, so every square is '
        'raised by 1. The missing value is therefore 5 squared plus 1, that is 25 + 1 = 26. Option A, 25, is the '
        'plain square with nothing added; option B, 24, is one below the plain square; option D, 27, adds 2 '
        'instead of 1. Check: 9 + 1 = 10 and 16 + 1 = 17 both follow the same +1 step, so 25 + 1 = 26 must follow it too.',
        '3 ৰ বৰ্গ 9, শাৰীত 10 লিখা আছে; 4 ৰ বৰ্গ 16, শাৰীত 17। গতিকে প্ৰতিটো বৰ্গত 1 যোগ হয়। অনুপস্থিত মান 5 ৰ বৰ্গ + 1, '
        'অৰ্থাৎ 25 + 1 = 26। বিকল্প A (25) সাধাৰণ বৰ্গ, একো যোগ নাই; বিকল্প B (24) বৰ্গতকৈ এটা কম; বিকল্প D (27) ত 1 ৰ '
        'সলনি 2 যোগ কৰা হৈছে। পৰীক্ষা: 9 + 1 = 10 আৰু 16 + 1 = 17, সেই একেই +1 নিয়মে 25 + 1 = 26 হয়।'),
    1: ('The two ranks count the same girl twice, once from each end, so the class size is the left rank plus the '
        'right rank minus one: 8 + 12 = 20, and 20 - 1 = 19. Option A, 20, forgets to remove the double count; '
        'option B, 18, removes two instead of one; option D, 21, adds one instead of removing it. Check: with 19 '
        'students, Sita is 8th from the left and 19 - 8 + 1 = 12th from the right, exactly as the row says.',
        'দুয়োটা স্থানে এজনী ছাত্ৰীক দুবাৰ গণনা কৰে, গতিকে শ্ৰেণীৰ সংখ্যা = বাওঁ স্থান + সোঁ স্থান − 1 = 8 + 12 − 1 = 19। '
        'বিকল্প A (20) ত দুবাৰ গণনা বাদ নিদিয়া হৈছে; বিকল্প B (18) ত এটাৰ সলনি দুটা বাদ; বিকল্প D (21) ত বাদ দিয়াৰ '
        'সলনি যোগ কৰা হৈছে। পৰীক্ষা: 19 জনীত সীতা বাওঁফালৰ পৰা 8ম আৰু সোঁফালৰ পৰা 19 − 8 + 1 = 12শ, ঠিক শাৰীত কোৱাৰ দৰে।'),
    2: ('The series is written as 4, 14, 24, 34, 44, and the question asks only about the digit 4 that has a 3 just '
        'before it. Reading the list in order, the 4 in 4 has nothing before it, the 4 in 14 follows 1, the 4 in 24 '
        'follows 2, the 4 in 34 follows 3, and the 4 in 44 follows another 4, so exactly one such 4 exists. Option '
        'A, two, would need a second 34-type number; option B, three, would need two more; option C, none, would be '
        'right only if 34 were absent. Check: scanning the written series left to right gives the single hit 34.',
        'শাৰীটো 4, 14, 24, 34, 44 হিচাপে লিখা, আৰু প্ৰশ্নই কেৱল সেই 4 বিচাৰে যাৰ আগত 3 আছে। ক্ৰমে চালে: 4 ৰ আগত একো '
        'নাই, 14 ৰ 4 ৰ আগত 1, 24 ৰ 4 ৰ আগত 2, 34 ৰ 4 ৰ আগত 3, 44 ৰ 4 ৰ আগত 4 — গতিকে এনে 4 মাত্ৰ এটাই আছে। বিকল্প A '
        '(দুটা) ৰ বাবে আৰু এটা 34 ধৰণৰ সংখ্যা লাগিব; বিকল্প B (তিনিটা) ৰ বাবে আৰু দুটা; বিকল্প C (একো নাই) ত 34 নাথাকিলে '
        'হে শুদ্ধ হ\'লহেঁতেন। পৰীক্ষা: শাৰীটো বাওঁৰ পৰা সোঁলৈ চালে মাত্ৰ 34 পোৱা যায়।'),
    3: ('Turning North-East into North is a quarter turn, that is 45 degrees, towards the left. The same 45 degree '
        'left turn takes South-East to East, because East sits one compass point anticlockwise of South-East. Option '
        'A, South, is the point 90 degrees away; option B, West, is the direct opposite of East; option C, North, is '
        'the result for the first pair, not the second. Check: North-East - 45 degrees = North and South-East - 45 '
        'degrees = East, so the same rule holds on both sides.',
        'উত্তৰ-পূবক উত্তৰ কৰাটো এচুক ঘূৰ্ণন, অৰ্থাৎ বাওঁফালে 45 ডিগ্ৰী। একেই 45 ডিগ্ৰী বাওঁ ঘূৰ্ণনে দক্ষিণ-পূবক পূব কৰে, '
        'কাৰণ পূব দক্ষিণ-পূবৰ পৰা এঘৰ ঘড়ীৰ বিপৰীতে আছে। বিকল্প A (দক্ষিণ) 90 ডিগ্ৰী আঁতৰত; বিকল্প B (পশ্চিম) পূবৰ '
        'ঠিক বিপৰীত; বিকল্প C (উত্তৰ) প্ৰথম যোৰৰ ফল, দ্বিতীয়ৰ নহয়। পৰীক্ষা: উত্তৰ-পূব − 45° = উত্তৰ আৰু দক্ষিণ-পূব − '
        '45° = পূব, দুয়োফালে একেই নিয়ম।'),
    4: ('The days of a month follow one another in order, so the day after 26 January is 27 January and the weekday '
        'steps forward by one, from Friday to Saturday. Option A, Thursday, steps backwards; option C, Sunday, jumps '
        'two days ahead; option D, Monday, jumps three. Check: 26 January Friday, then 27 January Saturday, then 28 '
        'January Sunday, which keeps the calendar unbroken.',
        'মাহৰ দিনবোৰ ক্ৰমে আহে, গতিকে 26 জানুৱাৰীৰ পিছদিনা 27 জানুৱাৰী আৰু বাৰ এঘৰ আগলৈ যায়, শুক্ৰবাৰৰ পৰা শনিবাৰ। '
        'বিকল্প A (বৃহস্পতিবাৰ) পিছলৈ যায়; বিকল্প C (দেওবাৰ) দুদিন জঁপিয়ায়; বিকল্প D (সোমবাৰ) তিনিদিন জঁপিয়ায়। '
        'পৰীক্ষা: 26 জানুৱাৰী শুক্ৰবাৰ, 27 জানুৱাৰী শনিবাৰ, 28 জানুৱাৰী দেওবাৰ — কেলেণ্ডাৰ অটুট থাকে।'),
    5: ('The line holds 25 people, and Rani is 9th from the left, so 8 people stand before her and 25 - 9 = 16 stand '
        'after her. Counting Rani herself gives 16 + 1 = 17 places from the right. Option A, 16th, leaves Rani out '
        'of the count; option B, 18th, counts her twice; option D, 9th, just repeats the left rank. Check: 9 + 17 - 1 '
        '= 25, which is the size of the line.',
        'শাৰীত 25 জন, ৰাণী বাওঁফালৰ পৰা 9ম, গতিকে তাইৰ আগত 8 জন আৰু পিছত 25 − 9 = 16 জন। ৰাণীক ধৰি সোঁফালৰ পৰা '
        '16 + 1 = 17শ। বিকল্প A (16শ) ত ৰাণী বাদ পৰে; বিকল্প B (18শ) ত দুবাৰ গণনা; বিকল্প D (9শ) মাত্ৰ বাওঁ স্থানৰ '
        'পুনৰুক্তি। পৰীক্ষা: 9 + 17 − 1 = 25, যি শাৰীৰ মুঠ সংখ্যা।'),
    6: ('Facing west and turning 180 degrees means turning to face the exactly opposite direction, and the opposite '
        'of west is east. Option A, north, is only a quarter turn to the right; option B, south, is a quarter turn to '
        'the left; option C, west, is no turn at all. Check: west and east lie on the same line with the person in '
        'the middle, so a half turn swaps them.',
        'পশ্চিমমুখী হৈ 180 ডিগ্ৰী ঘূৰিলে ঠিক বিপৰীত দিশলৈ চোৱা হয়, আৰু পশ্চিমৰ বিপৰীত পূব। বিকল্প A (উত্তৰ) সোঁফালে '
        'মাত্ৰ এচুক; বিকল্প B (দক্ষিণ) বাওঁফালে এচুক; বিকল্প C (পশ্চিম) একো ঘূৰ্ণন নহয়। পৰীক্ষা: পশ্চিম আৰু পূব একেই '
        'ৰেখাত, মাজত মানুহজন, গতিকে আধা ঘূৰ্ণনে সলনি কৰে।'),
}

for i, q in enumerate(qs):
    key = q['options'][q['correct']]['en']
    if i in REASON:
        OUT[str(i)] = REASON[i]
        continue
    others = [q['options'][j]['en'] for j in range(4) if j != q['correct']]
    stem = q['q']['en']
    word = stem.split('of ')[-1].rstrip('.?') if ' of ' in stem else stem.split('to ')[-1].rstrip('.?')
    same = 'similar' in stem
    km, ka = MEAN[word]
    if same:
        en = (f'{word} carries the sense "{km}", and {key} is the only option that means the same thing. '
              + '; '.join(f'{w} means {MEAN[w][0]}' for w in others)
              + f', so none of them can stand in for {word}. Check: a sentence that says a person is {word.lower()} '
                f'keeps its meaning when {key.lower()} is put in its place, while the other three words change the '
                f'subject entirely.')
        as_ = (f'{word} ৰ অৰ্থ "{ka}", আৰু {key} য়েৱেই একেই অৰ্থ দিয়া একমাত্ৰ বাছনি। '
               + '; '.join(f'{w} ৰ অৰ্থ {MEAN[w][1]}' for w in others)
               + f', গতিকে সিহঁতৰ কোনো এটাওৱে {word} ৰ ঠাই ল\'ব নোৱাৰে। পৰীক্ষা: {word} ৰ লগত বাক্যত {key} বহুৱালে '
                 f'অৰ্থ একেই থাকে, বাকী তিনিটা শব্দই বিষয়টো সলনি কৰি দিয়ে।')
    else:
        en = (f'{word} means "{km}", so its opposite must name the other end of the same scale, and {key} does '
              f'exactly that. '
              + '; '.join(f'{w} means {MEAN[w][0]}' for w in others)
              + f', which is a different idea rather than the opposite of {word}. Check: {word.lower()} and '
                f'{key.lower()} sit at the two ends of one scale, and every other option belongs to another scale.')
        as_ = (f'{word} ৰ অৰ্থ "{ka}", গতিকে ইয়াৰ বিপৰীত শব্দই একেই মাপৰ আন মূৰটো ক\'ব লাগে, আৰু {key} য়ে ঠিক '
               f'সেইটো কৰে। '
               + '; '.join(f'{w} ৰ অৰ্থ {MEAN[w][1]}' for w in others)
               + f', যি {word} ৰ বিপৰীত নহয়, বেলেগ ধাৰণা। পৰীক্ষা: {word} আৰু {key} একেই মাপৰ দুয়ো মূৰত, বাকী '
                 f'বাছনিবোৰ আন মাপৰ।')
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-gvr-1366.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), 'as', len({v[1] for v in OUT.values()}))
for i in (0, 1, 2, 7, 47, 66):
    print(i, '|', OUT[str(i)][0][:260])
    print('   AS:', OUT[str(i)][1][:160])

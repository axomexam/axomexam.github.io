#!/usr/bin/env python3
"""Batch 976: analogy bank. Every key is settled by naming the relation the first pair carries and
checking that only one option carries the same relation to the third word."""
import json

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/analogy/question-001.json'

CODES = ('T T T T W W W W P P P P P Y Y Y Y Y S S S S S S H H H H H F F F F K '
         'Q Q Q Q V C C C N N N N A A A A A G G G G M M M I I I U U U U E E R R R '
         'D D O O O J J J B B B B X Z').split()

RULE = {
 'T': ('the first word names the tool and the second the work it is made for',
       'প্ৰথম শব্দই সঁজুলি আৰু দ্বিতীয়টোৱে তাৰে কৰা কাম'),
 'W': ('the first word names the worker and the second the tool of that trade',
       'প্ৰথম শব্দই কাৰিকৰ আৰু দ্বিতীয়টোৱে তাৰ সঁজুলি'),
 'P': ('the first word names the worker and the second the place where that work is done',
       'প্ৰথম শব্দই কাম কৰাজন আৰু দ্বিতীয়টোৱে কামৰ ঠাই'),
 'Y': ('the first word names the grown animal and the second its young',
       'প্ৰথম শব্দই পূৰ্ণবয়স্ক জন্তু আৰু দ্বিতীয়টোৱে তাৰ পোৱালি'),
 'S': ('the first word names the animal and the second the sound it makes',
       'প্ৰথম শব্দই জন্তু আৰু দ্বিতীয়টোৱে তাৰ মাত'),
 'H': ('the first word names the animal and the second the place it lives in',
       'প্ৰথম শব্দই জন্তু আৰু দ্বিতীয়টোৱে তাৰ বাসস্থান'),
 'F': ('the first word names the male and the second the female of the same animal',
       'প্ৰথম শব্দই মতা আৰু দ্বিতীয়টোৱে একে জন্তুৰ মাইকী'),
 'K': ('both pairs run from the male word to the female word of one family relation',
       'দুয়ো যোৰে পৰিয়ালৰ মতা শব্দৰপৰা মাইকী শব্দলৈ যায়'),
 'Q': ('the first word names a part and the second the whole that part belongs to',
       'প্ৰথম শব্দই অংশ আৰু দ্বিতীয়টোৱে সেই অংশ থকা গোট'),
 'V': ('the first word names the whole and the second a part of it',
       'প্ৰথম শব্দই গোট আৰু দ্বিতীয়টোৱে তাৰ অংশ'),
 'C': ('the first word names a class and the second one member of that class',
       'প্ৰথম শব্দই শ্ৰেণী আৰু দ্বিতীয়টোৱে তাৰ এটা সদস্য'),
 'N': ('the two words carry the same meaning',
       'দুয়োটা শব্দৰ অৰ্থ একেই'),
 'A': ('the two words carry opposite meanings',
       'দুয়োটা শব্দৰ অৰ্থ বিপৰীত'),
 'G': ('the first word names a country and the second its capital city',
       'প্ৰথম শব্দই দেশ আৰু দ্বিতীয়টোৱে তাৰ ৰাজধানী'),
 'M': ('the first word names a country and the second its currency',
       'প্ৰথম শব্দই দেশ আৰু দ্বিতীয়টোৱে তাৰ মুদ্ৰা'),
 'I': ('the first word names an instrument and the second the quantity it measures',
       'প্ৰথম শব্দই যন্ত্ৰ আৰু দ্বিতীয়টোৱে তাৰে জোখা পৰিমাণ'),
 'U': ('the first word names a branch of study and the second what it studies',
       'প্ৰথম শব্দই বিদ্যাৰ শাখা আৰু দ্বিতীয়টোৱে তাৰ বিষয়'),
 'E': ('the first word names a cause and the second the result it brings',
       'প্ৰথম শব্দই কাৰণ আৰু দ্বিতীয়টোৱে তাৰ ফল'),
 'R': ('the first word names a finished product and the second the raw material it comes from',
       'প্ৰথম শব্দই সামগ্ৰী আৰু দ্বিতীয়টোৱে তাৰ কেঁচা সামগ্ৰী'),
 'D': ('the second word is a stronger degree of the first',
       'দ্বিতীয় শব্দই প্ৰথমটোৰ বেছি তীব্ৰ ৰূপ'),
 'O': ('the first word names the maker and the second the work that maker produces',
       'প্ৰথম শব্দই স্ৰষ্টা আৰু দ্বিতীয়টোৱে তেওঁৰ সৃষ্টি'),
 'J': ('the second word names the quality the first word has',
       'দ্বিতীয় শব্দই প্ৰথমটোৰ গুণ'),
 'B': ('the second number is the first multiplied by itself, squared or cubed as the pair shows',
       'দ্বিতীয় সংখ্যাটো প্ৰথমটোৰে পূৰণ কৰি পোৱা বৰ্গ বা ঘন'),
 'X': ('the first word names the act and the second the thing that act produces',
       'প্ৰথম শব্দই ক্ৰিয়া আৰু দ্বিতীয়টোৱে তাৰ ফল'),
 'Z': ('the first word names the act and the second the person who does it',
       'প্ৰথম শব্দই ক্ৰিয়া আৰু দ্বিতীয়টোৱে কৰাজন'),
}

WHY = ('names something that sits near the pair but does not carry that relation',
       'যোৰটোৰ ওচৰৰ কিন্তু সম্পৰ্কটো বহন নকৰা শব্দ')


def build(i, q):
    a, b = [x.strip() for x in q['q']['en'].split('::')[0].split(':')]
    c = q['q']['en'].split('::')[1].replace('?', '').strip().rstrip(':').strip()
    key = q['options'][q['correct']]['en']
    wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    code = CODES[i]
    rule_en, rule_as = RULE[code]
    en = ("In the pair '%s : %s' %s, so '%s' has to take the word that stands in the same place: "
          "'%s'. %s, %s and %s each %s. Check: '%s : %s :: %s : %s'."
          % (a, b, rule_en, c, key, wrong[0], wrong[1], wrong[2], WHY[0], a, b, c, key))
    asm = ("'%s : %s' যোৰত %s, সেয়ে '%s' ৰ বাবে একেই স্থানৰ শব্দটো লব লাগে: '%s'। %s, %s আৰু %s — "
           "এইবোৰে %s। পৰীক্ষা: '%s : %s :: %s : %s'।"
           % (a, b, rule_as, c, key, wrong[0], wrong[1], wrong[2], WHY[1], a, b, c, key))
    return en, asm


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        en, asm = build(i, q)
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

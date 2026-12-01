#!/usr/bin/env python3
"""Build the hard 120-item articles bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

A = opt("a")
AN = opt("an")
THE = opt("the")
NO = opt("no article", "article নালাগে")
ALL = [A, AN, THE, NO]

DATA = {
    "art_vowel_sound": [
        ("He ate ___ apple.", "an", "apple"),
        ("She has ___ umbrella.", "an", "umbrella"),
        ("I saw ___ elephant.", "an", "elephant"),
        ("It is ___ orange.", "an", "orange"),
        ("He wore ___ old coat.", "an", "old"),
        ("She found ___ ant on the floor.", "an", "ant"),
    ],
    "art_consonant_sound": [
        ("He bought ___ book.", "a", "book"),
        ("She has ___ car.", "a", "car"),
        ("I saw ___ dog in the garden.", "a", "dog"),
        ("He is ___ university student.", "a", "university"),
        ("They visited ___ European city.", "a", "European"),
        ("She has ___ one-rupee coin.", "a", "one-rupee"),
    ],
    "art_silent_h": [
        ("He waited for ___ hour.", "an", "hour"),
        ("She is ___ honest woman.", "an", "honest"),
        ("He is ___ heir to the throne.", "an", "heir"),
        ("It is ___ honour to meet you.", "an", "honour"),
        ("She gave ___ honest answer.", "an", "honest"),
        ("He is ___ honourable man.", "an", "honourable"),
    ],
    "art_unique": [
        ("___ sun rises in the east.", "the", "sun"),
        ("___ moon looks bright tonight.", "the", "moon"),
        ("___ sky is clear today.", "the", "sky"),
        ("___ earth moves around the sun.", "the", "earth"),
        ("___ world is changing fast.", "the", "world"),
        ("___ universe is vast.", "the", "universe"),
    ],
    "art_superlative": [
        ("She is ___ best student in the class.", "the", "best"),
        ("He is ___ tallest boy in the team.", "the", "tallest"),
        ("This is ___ most interesting book I have read.", "the", "most interesting"),
        ("It was ___ worst storm of the year.", "the", "worst"),
        ("Mount Everest is ___ highest peak in the world.", "the", "highest"),
        ("This is ___ fastest train in India.", "the", "fastest"),
    ],
    "art_river": [
        ("___ Brahmaputra flows through Assam.", "the", "Brahmaputra"),
        ("___ Ganges is a sacred river.", "the", "Ganges"),
        ("___ Nile is the longest river in Africa.", "the", "Nile"),
        ("___ Amazon carries a huge volume of water.", "the", "Amazon"),
        ("___ Himalayas protect India from cold winds.", "the", "Himalayas"),
        ("___ Pacific is the largest ocean.", "the", "Pacific"),
    ],
    "art_zero_country": [
        ("___ India is a large country.", "no article", "India"),
        ("___ Assam is known for tea.", "no article", "Assam"),
        ("___ France is famous for wine.", "no article", "France"),
        ("___ Japan is an island nation.", "no article", "Japan"),
        ("___ Bhutan is a small kingdom.", "no article", "Bhutan"),
        ("___ Nepal has many mountains.", "no article", "Nepal"),
    ],
    "art_zero_meal": [
        ("We eat ___ breakfast at eight.", "no article", "breakfast"),
        ("She invited us for ___ dinner.", "no article", "dinner"),
        ("He takes ___ lunch at noon.", "no article", "lunch"),
        ("They had ___ tea in the evening.", "no article", "tea"),
        ("We had ___ supper at nine.", "no article", "supper"),
        ("We enjoyed ___ brunch on Sunday.", "no article", "brunch"),
    ],
    "art_zero_language": [
        ("She speaks ___ English fluently.", "no article", "English"),
        ("He is learning ___ Assamese.", "no article", "Assamese"),
        ("They teach ___ Hindi in school.", "no article", "Hindi"),
        ("I can read ___ Bengali.", "no article", "Bengali"),
        ("She studies ___ French at college.", "no article", "French"),
        ("He knows ___ Sanskrit well.", "no article", "Sanskrit"),
    ],
    "art_instrument": [
        ("She plays ___ guitar well.", "the", "guitar"),
        ("He learnt ___ violin at school.", "the", "violin"),
        ("They performed on ___ piano.", "the", "piano"),
        ("The boy plays ___ flute beautifully.", "the", "flute"),
        ("She can play ___ tabla.", "the", "tabla"),
        ("She plays ___ harmonium.", "the", "harmonium"),
    ],
    "art_profession": [
        ("He is ___ doctor.", "a", "doctor"),
        ("She is ___ engineer.", "an", "engineer"),
        ("My father is ___ teacher.", "a", "teacher"),
        ("She became ___ advocate.", "an", "advocate"),
        ("He works as ___ nurse.", "a", "nurse"),
        ("She is ___ artist.", "an", "artist"),
    ],
    "art_ordinal": [
        ("She stood ___ first in the class.", "the", "first"),
        ("He lives on ___ second floor.", "the", "second"),
        ("This is ___ third attempt.", "the", "third"),
        ("They sat in ___ fourth row.", "the", "fourth"),
        ("She won ___ fifth prize.", "the", "fifth"),
        ("He was ___ last person to leave.", "the", "last"),
    ],
    "art_exclamation": [
        ("What ___ beautiful garden!", "a", "beautiful"),
        ("What ___ honest boy!", "an", "honest"),
        ("What ___ lovely day!", "a", "lovely"),
        ("What ___ excellent idea!", "an", "excellent"),
        ("What ___ tall building!", "a", "tall"),
        ("What ___ amazing story!", "an", "amazing"),
    ],
    "art_abbreviation": [
        ("He is ___ MP.", "an", "MP"),
        ("She is ___ MLA.", "an", "MLA"),
        ("The police filed ___ FIR.", "an", "FIR"),
        ("He works for ___ UNESCO project.", "a", "UNESCO"),
        ("India is ___ UN member.", "a", "UN"),
        ("She sent ___ SMS.", "an", "SMS"),
    ],
    "art_fixed_phrase": [
        ("We meet in ___ morning.", "the", "morning"),
        ("He works at ___ night.", "no article", "night"),
        ("She sleeps in ___ afternoon.", "the", "afternoon"),
        ("They arrived at ___ noon.", "no article", "noon"),
        ("We walk in ___ evening.", "the", "evening"),
        ("He woke up at ___ midnight.", "no article", "midnight"),
    ],
    "art_the_adjective": [
        ("___ rich should help the poor.", "the", "rich"),
        ("We must care for ___ elderly.", "the", "elderly"),
        ("___ blind need assistance.", "the", "blind"),
        ("The government helps ___ poor.", "the", "poor"),
        ("___ deaf use sign language.", "the", "deaf"),
        ("We should support ___ needy.", "the", "needy"),
    ],
    "art_geographical": [
        ("___ Bay of Bengal is to the south of Assam.", "the", "Bay of Bengal"),
        ("___ Indian Ocean lies south of India.", "the", "Indian Ocean"),
        ("___ Sahara is a vast desert.", "the", "Sahara"),
        ("___ Andes run along South America.", "the", "Andes"),
        ("___ Gobi is a cold desert.", "the", "Gobi"),
        ("___ Arabian Sea borders India.", "the", "Arabian Sea"),
    ],
    "art_newspaper": [
        ("He reads ___ Assam Tribune daily.", "the", "Assam Tribune"),
        ("She works for ___ Hindu.", "the", "Hindu"),
        ("___ Times of India is widely read.", "the", "Times of India"),
        ("I bought ___ Sentinel today.", "the", "Sentinel"),
        ("He writes for ___ Telegraph.", "the", "Telegraph"),
        ("___ Guardian is a British newspaper.", "the", "Guardian"),
    ],
    "art_landmark": [
        ("We visited ___ Taj Mahal.", "the", "Taj Mahal"),
        ("___ Red Fort is in Delhi.", "the", "Red Fort"),
        ("They saw ___ Gateway of India.", "the", "Gateway of India"),
        ("___ Statue of Unity is very tall.", "the", "Statue of Unity"),
        ("We climbed ___ Eiffel Tower.", "the", "Eiffel Tower"),
        ("___ Great Wall of China is ancient.", "the", "Great Wall of China"),
    ],
    "art_zero_abstract": [
        ("___ honesty is the best policy.", "no article", "honesty"),
        ("___ courage helps us face danger.", "no article", "courage"),
        ("___ wisdom comes with experience.", "no article", "wisdom"),
        ("___ beauty is subjective.", "no article", "beauty"),
        ("___ patience is a virtue.", "no article", "patience"),
        ("___ kindness costs nothing.", "no article", "kindness"),
    ],
}

REASON = {
    "art_vowel_sound": ("begins with a vowel sound, so \"an\" is used",
                        "স্বৰধ্বনিৰে আৰম্ভ হয়, সেয়ে \"an\" ব্যৱহাৰ হয়"),
    "art_consonant_sound": ("begins with a consonant sound, so \"a\" is used",
                            "ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়, সেয়ে \"a\" ব্যৱহাৰ হয়"),
    "art_silent_h": ("begins with a silent h, so it starts with a vowel sound and takes \"an\"",
                     "নীৰৱ h ৰে আৰম্ভ হয়, সেয়ে স্বৰধ্বনিৰ দৰে \"an\" লয়"),
    "art_unique": ("is one of a kind, so the definite article \"the\" is used",
                   "একমাত্ৰ, সেয়ে নিৰ্দিষ্ট article \"the\" ব্যৱহাৰ হয়"),
    "art_superlative": ("is a superlative, so the definite article \"the\" is used",
                        "অতিশয়সূচক, সেয়ে নিৰ্দিষ্ট article \"the\" ব্যৱহাৰ হয়"),
    "art_river": ("is the name of a river, range or ocean, so \"the\" is used",
                  "নদী, পৰ্বতমালা বা মহাসাগৰৰ নাম, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_zero_country": ("is a country or state name, so no article is used",
                         "দেশ বা ৰাজ্যৰ নাম, সেয়ে কোনো article নালাগে"),
    "art_zero_meal": ("is a meal name used in a general sense, so no article is used",
                      "সাধাৰণ অৰ্থত আহাৰৰ নাম, সেয়ে কোনো article নালাগে"),
    "art_zero_language": ("is a language name, so no article is used",
                          "ভাষাৰ নাম, সেয়ে কোনো article নালাগে"),
    "art_instrument": ("is a musical instrument after \"play\", so \"the\" is used",
                       "\"play\" ৰ পিছত বাদ্যযন্ত্ৰ, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_profession": ("is a singular countable profession, so an article is needed",
                       "একবচন গণনাযোগ্য বৃত্তি, সেয়ে article লাগে"),
    "art_ordinal": ("is an ordinal number, so the definite article \"the\" is used",
                    "ক্ৰমবাচক সংখ্যা, সেয়ে নিৰ্দিষ্ট article \"the\" ব্যৱহাৰ হয়"),
    "art_exclamation": ("is a singular countable noun in an exclamation, so an article is needed",
                        "বিস্ময়সূচক বাক্যত একবচন গণনাযোগ্য বিশেষ্য, সেয়ে article লাগে"),
    "art_abbreviation": ("is read by its sound, so the article follows that sound",
                         "উচ্চাৰণ অনুসৰি article নিৰ্ণয় হয়"),
    "art_fixed_phrase": ("belongs to a fixed time expression with its own article rule",
                         "নিৰ্দিষ্ট সময়ৰ অভিব্যক্তি, ইয়াৰ নিজা article নিয়ম আছে"),
    "art_the_adjective": ("is an adjective used as a class of people, so \"the\" is used",
                          "শ্ৰেণী সূচোৱা বিশেষণ, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_geographical": ("is the name of a geographical feature, so \"the\" is used",
                         "ভৌগোলিক বৈশিষ্ট্যৰ নাম, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_newspaper": ("is a newspaper name, so \"the\" is used",
                      "বাতৰি কাকতৰ নাম, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_landmark": ("is a unique landmark, so \"the\" is used",
                     "অনন্য কীৰ্তিচিহ্ন, সেয়ে \"the\" ব্যৱহাৰ হয়"),
    "art_zero_abstract": ("is an abstract noun used in a general sense, so no article is used",
                          "সাধাৰণ অৰ্থত ভাৱবাচক বিশেষ্য, সেয়ে কোনো article নালাগে"),
}

rows = []
for kind, items in DATA.items():
    for sentence, answer, focus in items:
        correct = {"a": A, "an": AN, "the": THE, "no article": NO}[answer]
        wrongs = [x for x in ALL if x[0] != answer][:3]
        q_en = f'Choose the correct article for the blank: "{sentence}"'
        q_as = f'ৰিক্ত ঠাইৰ বাবে শুদ্ধ article বাছনি কৰা: "{sentence}"'
        reason_en, reason_as = REASON[kind]
        if kind in {"art_profession", "art_exclamation", "art_abbreviation"}:
            sound = "vowel" if answer == "an" else "consonant"
            exp_en = f'"{focus}" {reason_en}; it begins with a {sound} sound, so "{answer}" is correct.'
            exp_as = f'"{focus}" {reason_as}; ই {("স্বৰ" if answer == "an" else "ব্যঞ্জন")}ধ্বনিৰে আৰম্ভ হয়, সেয়ে "{answer}" শুদ্ধ।'
        else:
            exp_en = f'"{focus}" {reason_en}. The correct answer is "{answer}".'
            shown_as = 'article নালাগে' if answer == 'no article' else answer
            exp_as = f'"{focus}" {reason_as}। শুদ্ধ উত্তৰ "{shown_as}"।'
        add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, kind,
            {"focus": focus, "answer": answer})

write_bank("articles", rows)

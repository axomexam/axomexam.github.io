#!/usr/bin/env python3
"""Batch 1245, DHS/DME idioms and phrases: gloss every meaning option and rewrite all 219 explanations.

Each option is a meaning, so the Assamese field carries that meaning in Assamese. Four rows offered two
options with the same meaning (a second right answer); one of the two was replaced in place, four options
kept. Every explanation names the idiom, gives the meaning that decides it, names two other options with
their meanings, and closes with a Check line.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/idioms-phrases/question-001.json'

AS = {
    'A cause of quarrel': 'কাজিয়াৰ কাৰণ',
    'A sudden shock': 'আকস্মিক আঘাত',
    'Very happy': 'অতি সুখী',
    'A child like the parent': 'পিতৃ-মাতৃৰ দৰে সন্তান',
    'A constant source of annoyance': 'সদায় আমনি দিয়া কাৰণ',
    'A costly but useless possession': 'দামী কিন্তু অপকাৰী বস্তু',
    'A difficult problem': 'কঠিন সমস্যা',
    'A disreputable member': 'বদনাম থকা সদস্য',
    'A false discovery': 'মিছা আৱিষ্কাৰ',
    'A false show': 'মিছা ভাও',
    'A former lover': 'পূৰ্বৰ প্ৰেমিক বা প্ৰেমিকা',
    'A general view from above': 'ওপৰৰপৰা সৰ্বসাধাৰণ দৃশ্য',
    'A hidden enemy': 'লুকুৱা শত্ৰু',
    'A law no longer enforced': 'আৰু বলবৎ নোহোৱা আইন',
    'A learned person': 'পণ্ডিত ব্যক্তি',
    'A life of ease': 'সুখ-শান্তিৰ জীৱন',
    'A narrow escape': 'কোনোমতে ৰক্ষা পোৱা',
    'A person dearly loved': 'অতি প্ৰিয় ব্যক্তি',
    'A person in an uncomfortable situation': 'অস্বস্তিকৰ অৱস্থাত থকা ব্যক্তি',
    'A person used by another': 'আনৰ দ্বাৰা ব্যৱহৃত ব্যক্তি',
    'A person who can do many things': 'বহু কাম কৰিব পৰা ব্যক্তি',
    "A person who spoils others' fun": 'আনৰ আনন্দ নষ্ট কৰা ব্যক্তি',
    'A person with many talents': 'বহু প্ৰতিভাৰ অধিকাৰী',
    'A person without substance': 'অন্তঃসাৰশূন্য ব্যক্তি',
    'A sensitive matter': 'সংবেদনশীল বিষয়',
    'A short-lived sensation': 'ক্ষন্তেকীয়া চৰ্চা',
    'A subject of dispute': 'বিবাদৰ বিষয়',
    'A tie': 'সমান ফল',
    'A time of need': 'প্ৰয়োজনৰ সময়',
    'A troublesome situation': 'সমস্যাযুক্ত পৰিস্থিতি',
    'A useless search': 'নিষ্ফল সন্ধান',
    'A very easy task': 'অতি সহজ কাম',
    'A very small amount': 'অতি সামান্য পৰিমাণ',
    'A weak excuse': 'দুৰ্বল ওজৰ',
    'Achieve two aims at once': 'একে সময়তে দুটা লক্ষ্য সাধন কৰা',
    'Act firmly': 'দৃঢ়তাৰে কাৰ্য কৰা',
    'Agree': 'একমত হোৱা',
    'An achievement to be proud of': 'গৌৰৱৰ কৃতিত্ব',
    'An essential part': 'অতি প্ৰয়োজনীয় অংশ',
    'An exact double': 'হুবহু নকল',
    'An important day': 'গুৰুত্বপূৰ্ণ দিন',
    'An important issue under discussion': 'আলোচনাধীন গুৰুত্বপূৰ্ণ বিষয়',
    'An important person': 'গুৰুত্বপূৰ্ণ ব্যক্তি',
    'An ordinary person': 'সাধাৰণ মানুহ',
    'An unexpected winner': 'অপ্ৰত্যাশিত বিজয়ী',
    'Annoy': 'আমনি দিয়া',
    'Apologise humbly': 'নম্ৰভাৱে ক্ষমা খোজা',
    'At the last moment': 'শেষ মুহূৰ্তত',
    'Avoid': 'এৰাই চলা',
    "Be contrary to one's liking": 'নিজৰ ইচ্ছাৰ বিৰুদ্ধ হোৱা',
    'Be fair to an opponent': 'প্ৰতিদ্বন্দ্বীৰ প্ৰতি ন্যায়পৰায়ণ হোৱা',
    'Be involved in everything': 'সকলোতে জড়িত হোৱা',
    'Be satisfied with past success': 'পূৰ্বৰ সফলতাতে সন্তুষ্ট থকা',
    'Be too strange to describe': 'বৰ্ণনা কৰিব নোৱাৰাকৈ আচৰিত',
    'Be uncertain': 'অনিশ্চিত হোৱা',
    'Be valid': 'বৈধ হোৱা',
    'Bear the consequences': 'পৰিণাম ভোগ কৰা',
    'Become nervous': 'ঘাবৰি যোৱা',
    'Before long': 'অলপ সময়ৰ ভিতৰতে',
    'Between two equal dangers': 'দুটা সমান বিপদৰ মাজত',
    'By any means': 'যিকোনো উপায়ে',
    'Catch in the act': 'কৰি থকা অৱস্থাত ধৰা',
    'Cause trouble': 'গোলমাল কৰা',
    'Clumsy': 'এৰা-ধৰা নোহোৱা',
    'Come to nothing': 'একো নহোৱা',
    'Completely': 'সম্পূৰ্ণৰূপে',
    'Completely puzzled': 'সম্পূৰ্ণ হতবুদ্ধি',
    'Confess fully': 'সম্পূৰ্ণ স্বীকাৰ কৰা',
    'Considering everything': 'সকলো দিশ বিবেচনা কৰি',
    'Continuously': 'অবিৰতভাৱে',
    'Courage from alcohol': 'মদৰপৰা পোৱা সাহ',
    'Criticise': 'সমালোচনা কৰা',
    'Deceive someone': 'কাকো প্ৰতাৰণা কৰা',
    'Defame': 'বদনাম কৰা',
    'Deliberately and cruelly': 'ইচ্ছাকৃতভাৱে আৰু নিষ্ঠুৰভাৱে',
    'Deteriorate': 'অৱনতি ঘটা',
    'Die': 'মৃত্যুবৰণ কৰা',
    'Die while working': 'কাম কৰি থাকোঁতেই মৃত্যু হোৱা',
    'Discourage': 'নিৰুৎসাহিত কৰা',
    'Do everything possible': 'সম্ভৱ সকলো কৰা',
    'Do or say the right thing': 'শুদ্ধ কাম বা কথা কৰা',
    'Do the same': 'একেই কৰা',
    'Do things in the wrong order': 'ভুল ক্ৰমত কাম কৰা',
    'Doubt': 'সন্দেহ কৰা',
    'Encourage': 'উৎসাহ দিয়া',
    'Eventually': 'শেষত',
    'Excessive official rules': 'অতিমাত্ৰা চৰকাৰী নিয়ম',
    'Face a problem boldly': 'সমস্যাক সাহসেৰে সন্মুখীন হোৱা',
    'Fail or die': 'ব্যৰ্থ হোৱা বা মৰা',
    'Fail to impress': 'প্ৰভাৱ পেলাব নোৱাৰা',
    'False happiness': 'মিছা সুখ',
    'Find fault with a gift': 'উপহাৰত দোষ ধৰা',
    'Find out public opinion': 'জনমত জনা',
    'Free and not captured': 'মুক্ত আৰু ধৰা নপৰা',
    'Free from danger': 'বিপদৰপৰা মুক্ত',
    'From a bad situation to a worse one': 'বেয়াৰপৰা আৰু বেয়া অৱস্থালৈ',
    'Full details': 'সম্পূৰ্ণ বিৱৰণ',
    'Gain an advantage secretly': 'গোপনে সুবিধা লোৱা',
    'Give a grand welcome': 'জাকজমকীয়া আদৰণি দিয়া',
    'Give orders firmly': 'দৃঢ়তাৰে আদেশ দিয়া',
    'Great excitement over a small matter': 'সৰু কথাত বৰ হুলস্থূল',
    'Hear a rumour of': 'উৱাঁ-চুৱাঁ শুনা',
    'Hinder a plan': 'যোজনা বিফল কৰা',
    'Honest and just': 'সৎ আৰু ন্যায়পৰায়ণ',
    'Honest and open': 'সৎ আৰু মুকলি',
    'Hope for good luck': 'সৌভাগ্যৰ আশা কৰা',
    'Human nature': 'মানৱ প্ৰকৃতি',
    'Ignore': 'আওকাণ কৰা',
    'Ill feeling': 'বেয়া ভাৱ',
    'Imitate someone': 'কাকো অনুকৰণ কৰা',
    'Immediately': 'তৎক্ষণাত',
    'In a difficult situation': 'কঠিন পৰিস্থিতিত',
    'In a few words': 'অলপ কথাতে',
    'In a great hurry': 'অতিশয় খৰধৰকৈ',
    'In a state of fear': 'ভয়ৰ অৱস্থাত',
    'In close partnership': 'ঘনিষ্ঠ সহযোগিতাত',
    'In disagreement': 'মতবিৰোধত',
    'In disgrace': 'অসম্মানত',
    'In good health': 'সুস্বাস্থ্যত',
    'In spite of opposition': 'বিৰোধ সত্ত্বেও',
    'In trouble': 'সমস্যাত',
    'Invalid': 'অবৈধ',
    'Irregularly': 'অনিয়মিতভাৱে',
    'Jealousy': 'ঈৰ্ষা',
    'Just in time': 'ঠিক সময়ত',
    'Laugh secretly': 'গোপনে হাঁহা',
    'Learn by gossip': 'উৱাঁ-চুৱাঁৰপৰা জানা',
    'Listening attentively': 'মনোযোগেৰে শুনা',
    'Live with little money': 'অলপ ধনৰে জীৱন নিৰ্বাহ কৰা',
    "Live within one's means": 'আয়ৰ ভিতৰত চলা',
    'Lose energy': 'শক্তি হেৰুওৱা',
    'Make a poor impression': 'বেয়া প্ৰভাৱ পেলোৱা',
    'Make peace': 'মিলাপ্ৰীতি কৰা',
    'Make useless efforts': 'নিষ্ফল প্ৰচেষ্টা কৰা',
    'Most importantly': 'আটাইতকৈ গুৰুত্বপূৰ্ণভাৱে',
    'Mutual adjustment': 'পাৰস্পৰিক সমন্বয়',
    'Noble birth': 'অভিজাত জন্ম',
    'Offer good things to those who cannot value them':
        'মূল্য নজনা লোকক ভাল বস্তু আগবঢ়োৱা',
    'Openly oppose': 'মুকলিকৈ বিৰোধ কৰা',
    'Overcome with emotion': 'আৱেগত আত্মহাৰা হোৱা',
    'Panic': 'আতংকিত হোৱা',
    'Pay too much': 'অত্যধিক দাম দিয়া',
    'People do not change their nature': 'মানুহৰ স্বভাৱ সলনি নহয়',
    'Permanently': 'স্থায়ীভাৱে',
    'Poor consolation': 'দুৰ্বল সান্ত্বনা',
    'Praise oneself': 'নিজকে প্ৰশংসা কৰা',
    'Pretend to be what one is not': 'নোহোৱা ৰূপ ধাৰণ কৰা',
    'Produce results': 'ফল দিয়া',
    'Punish': 'শাস্তি দিয়া',
    'Put in a hopeless position': 'আশাহীন অৱস্থাত পেলোৱা',
    'Rain heavily': 'বৰকৈ বৰষুণ দিয়া',
    'Reach a crisis': 'সংকটত উপনীত হোৱা',
    'Refuse responsibility': "দায়িত্ব ল'বলৈ অস্বীকাৰ কৰা",
    'Regret what cannot be undone': 'যি ঘূৰাই নহয় তাৰ বাবে দুখ কৰা',
    'Reveal': 'প্ৰকাশ কৰা',
    'Reveal a secret': 'ৰহস্য প্ৰকাশ কৰা',
    "Reveal one's real character": 'নিজৰ প্ৰকৃত চৰিত্ৰ প্ৰকাশ কৰা',
    'Say plainly': 'স্পষ্টকৈ কোৱা',
    'Secretly': 'গোপনে',
    'Set a limit': 'সীমা নিৰ্ধাৰণ কৰা',
    'Show courage in trouble': 'বিপদত সাহস দেখুওৱা',
    'Small leftover items': 'সৰু-সুৰা অৱশিষ্ট বস্তু',
    'Solve a difficult problem boldly': 'কঠিন সমস্যা সাহসেৰে সমাধান কৰা',
    'Something good that seemed bad': 'বেয়া যেন লগা কিন্তু ভাল কিবা',
    'Something with both good and bad effects': 'ভাল-বেয়া দুয়োটা ফল দিয়া',
    'Speak plainly': 'স্পষ্টকৈ কোৱা',
    'Start a conversation': 'কথা-বতৰা আৰম্ভ কৰা',
    'Start an activity': 'কাম আৰম্ভ কৰা',
    'Stop at an early stage': 'আৰম্ভণিতে ৰখা',
    'Strict and fixed': 'কঠোৰ আৰু নিৰ্দিষ্ট',
    'Suddenly': 'হঠাতে',
    'Survive': 'জীয়াই থকা',
    'Suspect something wrong': 'কিবা ভুল আছে বুলি সন্দেহ কৰা',
    'Take a subordinate role': 'গৌণ ভূমিকা লোৱা',
    'Take advantage of trouble': 'সমস্যাৰ সুবিধা লোৱা',
    'Talk nonsense': 'অৰ্থহীন কথা কোৱা',
    'Talk without coming to the point': 'মূল কথালৈ নাহি কথা কোৱা',
    'The final burden that causes failure': 'বিফলতা আনিব পৰা শেষ বোজা',
    'The largest part': 'আটাইতকৈ ডাঙৰ অংশ',
    'The trouble begins': 'গোলমাল আৰম্ভ হয়',
    'Think hard': 'বৰকৈ ভবা',
    'Timely action that prevents trouble': 'সময়মতে লোৱা পদক্ষেপে সমস্যা ৰোধ কৰে',
    'Together': 'একেলগে',
    'Try every means': 'সকলো উপায় চেষ্টা কৰা',
    'Undecided': 'নিৰ্ণয়হীন',
    'Understand how a job is done': 'কাম কেনেকৈ হয় বুজা',
    'Use influence': 'প্ৰভাৱ ব্যৱহাৰ কৰা',
    'Very angry': 'অতি খঙাল',
    'Very calm': 'অতি শান্ত',
    'Very close together': 'অতি ওচৰা-ওচৰি',
    'Very hostile': 'অতি শত্ৰুভাৱাপন্ন',
    'Very rarely': 'বিৰলভাৱে',
    'Very tired': 'অতি ভাগৰুৱা',
    'Wait for a long time': 'বহু সময় অপেক্ষা কৰা',
    'Wholeheartedly': 'আন্তৰিকতাৰে',
    'Win': 'জয়ী হোৱা',
    'Win easily': 'সহজে জয় কৰা',
    "With all one's belongings": 'সকলো সামগ্ৰীসহ',
    'With barely enough money': 'কোনোমতে খৰচ চলোৱা ধনৰে',
    'With great success': 'মহা সফলতাৰে',
    'Without preparation': 'প্ৰস্তুতি নোহোৱাকৈ',
}

# rows that offered two options with the same meaning: the second of the pair is replaced in place
SWAP = {
    101: ('Fail to impress', 'Win easily'),
    136: ('Together', 'In a state of fear'),
    141: ('Wholeheartedly', 'Very tired'),
    146: ('In a difficult situation', 'A very easy task'),
}

SPECIAL = {
    15: {
        'en': ("The proverb is fixed in this form: a small repair made now saves nine stitches later, so the "
               "missing word is 'nine'. 'Seven', 'ten' and 'five' are not part of the proverb, and any of "
               "them would break the saying. Check: 'a stitch in time saves nine.'"),
        'as': ("প্ৰবাদটো এই ৰূপতে স্থিৰ: এতিয়া সৰু চিলাই কৰিলে পিছত নটা চিলাই সাৰে, সেয়ে নোহোৱা শব্দটো "
               "'nine'। 'seven', 'ten' আৰু 'five' প্ৰবাদটোৰ অংশ নহয়, সিহঁতৰ যিকোনো এটা দিলে কথাটো ভাঙি "
               "যায়। পৰীক্ষা: 'a stitch in time saves nine.'"),
    },
    16: {
        'en': ("'Terse' describes speech that is short and often blunt, so 'brief and abrupt' is the meaning "
               "here. 'Long and detailed' is its opposite, 'confusing' is unclear rather than short, and "
               "'polite and soft' describes tone, not length. Check: 'terse means brief and abrupt.'"),
        'as': ("'Terse' শব্দই চুটি আৰু প্ৰায়ে ৰুক্ষ ভাষা বুজায়, সেয়ে ইয়াৰ অৰ্থ 'brief and abrupt'। 'Long and "
               "detailed' ইয়াৰ ওলোটা, 'confusing' মানে অস্পষ্ট, আৰু 'polite and soft' সুৰৰ কথা কয়, দৈৰ্ঘ্যৰ "
               "নহয়। পৰীক্ষা: 'terse means brief and abrupt.'"),
    },
    17: {
        'en': ("The root 'bio' comes from Greek and means life, as in biology, the study of living things. "
               "'Time' belongs to 'chron', 'earth' to 'geo' and 'water' to 'hydro', so none of them fits the "
               "root. Check: 'bio means life.'"),
        'as': ("'bio' মূলটো গ্ৰীকৰপৰা আহিছে আৰু জীৱন বুজায়, যেনে biology, অৰ্থাৎ জীৱ সম্পৰ্কীয় অধ্যয়ন। "
               "'Time' ৰ মূল 'chron', 'earth' ৰ 'geo' আৰু 'water' ৰ 'hydro', সেয়ে সিহঁতৰ কোনো এটা এই মূলৰ "
               "সৈতে নিমিলে। পৰীক্ষা: 'bio means life.'"),
    },
}


# meanings that belong to no idiom in this file: each is described by what it literally is
EN_EXTRA = {
    'a bright light': 'the literal light of a flash', 'a clerk': 'a person who keeps office records',
    'a happy event': 'an occasion of joy', 'a hunting trip': 'an outing to hunt animals',
    'a journalist only': 'a newspaper writer and nobody else', 'a noisy quarrel': 'a loud argument',
    'a planned action': 'a step decided in advance', 'a postman': 'a person who delivers letters',
    'a quick success': 'a result reached fast', 'a very easy task': 'a job with no difficulty at all',
    'confusing': 'unclear and hard to follow', 'doubtful': 'not certain',
    'earth': "the sense of the root 'geo'", 'five': 'a number that is not in the proverb',
    'illegal': 'against the law', 'in a state of fear': 'frightened',
    'in colour': 'in hues rather than black and white', 'in darkness': 'the absence of light',
    'in order': 'arranged properly, the opposite of confusion', 'in secret': "what 'behind the scenes' means",
    'long and detailed': 'lengthy and full of detail', 'on friendly terms': 'on good terms with someone',
    'polite and soft': 'gentle in tone', 'seven': 'a number that is not in the proverb',
    'temporary': 'lasting only a short time', 'ten': 'a number that is not in the proverb',
    'time': "the sense of the root 'chron'", 'to bathe': 'to wash the body',
    'to be hungry': 'to need food', 'to buy a cat': 'to purchase an animal',
    'to catch fish in a river': 'to take fish from water', 'to clean the floor': 'to sweep the floor',
    'to cool something': 'to make an object cold', 'to dance': 'to move the body to music',
    'to dig the earth': 'to break up soil with a spade', 'to encourage': 'to give someone confidence',
    'to enjoy a concert': 'to take pleasure in music', 'to grow a plant': 'to make a plant bigger',
    'to help others': 'to assist other people', 'to listen to a song': 'to hear music',
    'to lose something': 'to be unable to find a thing', 'to make noise': 'to produce a loud sound',
    'to play an instrument': 'to perform on a musical instrument', 'to play cards': 'to take part in a card game',
    'to pluck flowers': 'to pick flowers', 'to remain calm': 'to stay peaceful',
    'to remain silent': 'to say nothing', 'to speak loudly': 'to talk in a loud voice',
    'to stand still': 'to stay on one spot', 'to tell a lie': 'to say something untrue',
    'to wait for a long time': 'to stay on for hours', 'to walk slowly': 'to move at a slow pace',
    'to waste milk': 'to spill milk for nothing', 'to write a letter': 'to put words on paper for someone',
    'very rich': 'having much money', 'very tired': 'needing rest', 'water': "the sense of the root 'hydro'",
    'win easily': 'to win without difficulty',
}


def idiom_of(stem):
    m = re.search(r"'([^']+)'", stem)
    return m.group(1) if m else None


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in SWAP.items():
        if any(o['en'].strip() == new for o in qs[i]['options']):
            continue  # already applied
        hit = [o for o in qs[i]['options'] if o['en'].strip() == old]
        if not hit:
            raise SystemExit(f'row {i}: option {old!r} not found')
        hit[0]['en'] = new

    # meanings already translated in the file are reused; the table above fills the rest
    eff = {}
    for q in qs:
        for o in q['options']:
            if o['as'].strip() and o['as'].strip() != o['en'].strip():
                eff.setdefault(o['en'].strip(), o['as'].strip())
    eff.update(AS)
    missing = []
    for q in qs:
        for o in q['options']:
            phrase = o['en'].strip()
            if phrase in eff:
                o['as'] = eff[phrase]
            else:
                missing.append(phrase)
    if missing:
        print('no Assamese meaning for:', sorted(set(missing))[:12])
        raise SystemExit(1)

    owner = {}
    for q in qs:
        owner.setdefault(q['options'][q['correct']]['en'].strip().lower(), idiom_of(q['q']['en']))

    for i, q in enumerate(qs):
        if i in SPECIAL:
            q['explanation'] = dict(SPECIAL[i])
            continue
        idiom = idiom_of(q['q']['en'])
        key = q['options'][q['correct']]['en'].strip()
        d = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en_parts, as_parts = [], []
        for w in d:
            k = w.lower()
            if k in owner and owner[k] != idiom:
                en_parts.append(f"'{w}' is the meaning of '{owner[k]}'")
                as_parts.append(f"'{w}' মানে '{owner[k]}'")
            else:
                en_parts.append(f"'{w}' means {EN_EXTRA[k]}")
                as_parts.append(f"'{w}' মানে {eff[w]}")
        en_join = ', '.join(en_parts[:-1]) + ' and ' + en_parts[-1]
        as_join = ', '.join(as_parts[:-1]) + ' আৰু ' + as_parts[-1]
        en = (f"The idiom '{idiom}' is figurative, and its settled meaning is '{key}'. The other three options "
              f"are other things: {en_join}. None of them is what the idiom says. "
              f"Check: '{idiom} means {key.lower()}.'")
        as_ = (f"'{idiom}' বাগধাৰাটো ৰূপক অৰ্থত ব্যৱহাৰ হয় আৰু ইয়াৰ স্থিৰ অৰ্থ '{eff[key]}'। বাকী তিনিওটা "
               f"বিকল্প বেলেগ অৰ্থৰ: {as_join}। সিহঁতৰ এটাওৱে বাগধাৰাটোৰ অৰ্থ নহয়। "
               f"পৰীক্ষা: '{idiom}' ৰ অৰ্থ {eff[key]}।")
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed and rewrote {len(qs)} rows, replaced {len(SWAP)} ambiguous options')


if __name__ == '__main__':
    main()

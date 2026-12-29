#!/usr/bin/env python3
"""Batch 1247, DHS/DME phrasal verbs: gloss every meaning and rewrite all 229 explanations.

Each option is a meaning, so the Assamese field carries that meaning in Assamese. Seven rows offered a
second option that also fits or repeated a meaning, and one option in each was replaced in place. Every
explanation names the phrasal verb, its meaning, and all three wrong options with the phrasal verb each of
them belongs to (the file itself pairs every meaning with one verb, so the pairing is checked, not guessed).
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/phrasal-verbs/question-001.json'

AS = {
    'abandon': 'পৰিত্যাগ কৰা', 'abolish': 'বিলুপ্ত কৰা',
    'accept responsibility': 'দায়িত্ব লোৱা', 'anticipate': 'আগতীয়াকৈ আশা কৰা',
    'appear': 'দেখা দিয়া', 'arise': 'উদ্ভৱ হোৱা', 'arrange': 'ব্যৱস্থা কৰা',
    'arrive at a station': 'ষ্টেচনত উপস্থিত হোৱা', 'arrive or increase': 'উপস্থিত হোৱা বা বাঢ়ি যোৱা',
    'arrive or progress': 'আগবাঢ়ি যোৱা', 'be accepted': 'গ্ৰহণযোগ্য হোৱা',
    'be capable of': 'কৰিব পৰা অৱস্থাত থকা', 'be careful': 'সাৱধান হোৱা',
    'be deceived': 'প্ৰতাৰিত হোৱা', 'be friendly': 'বন্ধুত্বপূৰ্ণ হোৱা',
    'be of the same opinion': 'একে মতৰ হোৱা', 'be owned by': 'মালিকানা থকা',
    'be relevant to': 'প্ৰাসংগিক হোৱা', 'be responsible for': 'দায়ী হোৱা',
    'become': 'পৰিণত হোৱা', 'become an adult': 'প্ৰাপ্তবয়স্ক হোৱা',
    'become exhausted': 'ভাগৰি পৰা', 'become extinct': 'বিলুপ্ত হোৱা',
    'become happy': 'সুখী হোৱা', 'become ill': 'অসুস্থ হোৱা',
    'become less strong': 'দুৰ্বল হোৱা', 'become quiet': 'শান্ত হোৱা',
    'begin a hobby': 'চখ আৰম্ভ কৰা', 'begin a journey': 'যাত্ৰা আৰম্ভ কৰা',
    'begin to deal with': 'কামত হাত দিয়া', 'board a vehicle': 'যানত উঠা',
    'boast': 'ডাঙৰাই কোৱা', 'break a promise': 'প্ৰতিশ্ৰুতি ভঙ্গ কৰা',
    'break into pieces': 'টুকুৰা-টুকুৰ হোৱা', 'cancel': 'বাতিল কৰা',
    'cancel a debt': 'ঋণ মাফ কৰা', 'cause': 'কাৰণ হোৱা',
    'choose or attack': 'বাছনি কৰা বা আক্ৰমণ কৰা', 'collapse': 'বাগৰি পৰা',
    'collapse or yield': 'ভাঙি পৰা বা হাৰ মানা', 'communicate': 'ভাব বিনিময় কৰা',
    'compensate': 'ক্ষতিপূৰণ দিয়া', 'complete a form': 'ফৰ্ম পূৰণ কৰা',
    'concentrate on': 'মনোযোগ দিয়া', 'confirm': 'নিশ্চিত কৰা', 'continue': 'অব্যাহত ৰখা',
    'deal with': 'মোকাবিলা কৰা', 'decrease': 'কমা', 'decrease or drop from': 'কমা বা পৰা',
    'decrease or sink': 'কমা বা ডুব যোৱা', 'delay or rob': 'পলম কৰা বা লুট কৰা',
    'demand or need': 'দাবী কৰা বা প্ৰয়োজন হোৱা', 'depend on': 'নিৰ্ভৰ কৰা',
    'descend': 'তললৈ নামা', 'despise': 'ঘৃণা কৰা', 'destroy by fire': 'জুইত ধ্বংস কৰা',
    'die': 'মৃত্যুবৰণ কৰা', 'dine in a restaurant': 'ৰেস্তোৰাঁত ভোজন কৰা',
    'disappoint': 'হতাশ কৰা', 'disconnect': 'সংযোগ বিচ্ছিন্ন কৰা', 'discover': 'আৱিষ্কাৰ কৰা',
    'dismiss workers': 'কৰ্মচাৰী বাদ দিয়া', 'distribute': 'বিতৰণ কৰা',
    'distribute or reveal': 'বিতৰণ কৰা বা প্ৰকাশ কৰা',
    'distribute or stop working': 'বিতৰণ কৰা বা কাম বন্ধ হোৱা',
    'divide into pieces': 'টুকুৰা কৰা', 'draw a line through': 'ওপৰত ৰেখা টনা',
    'draw attention to': 'মনোযোগ আকৰ্ষণ কৰা', 'emit': 'গোন্ধ বা পোহৰ ওলাই দিয়া',
    'end a phone call': 'ফোনৰ কথা শেষ কৰা', 'end a relationship': 'সম্পৰ্ক ভঙ্গ কৰা',
    'end suddenly': 'হঠাতে শেষ হোৱা', 'enter': 'সোমোৱা', 'enter by force': 'বলপূৰ্বক সোমোৱা',
    'enter illegally': 'অবৈধভাৱে সোমোৱা', 'escape': 'পলায়ন কৰা', 'establish': 'প্ৰতিষ্ঠা কৰা',
    'examine': 'পৰীক্ষা কৰা', 'excuse or release': 'ক্ষমা কৰা বা মুকলি কৰা',
    'experience or examine': 'অভিজ্ঞতা লোৱা বা পৰীক্ষা কৰা', 'explain': 'ব্যাখ্যা কৰা',
    'explode': 'বিস্ফোৰণ হোৱা', 'explode or ring': 'বিস্ফোৰণ হোৱা বা বাজি উঠা',
    'extinguish': 'নুমুওৱা', 'extinguish by blowing': 'ফুঁ মাৰি নুমুওৱা', 'fade': 'ম্লান হোৱা',
    'fail': 'বিফল হোৱা', 'faint': 'মূৰ্চ্ছা যোৱা',
    'fall asleep or deliver': 'টোপনি যোৱা বা যোগান ধৰা',
    'fasten or renovate': 'লগোৱা বা মেৰামতি কৰা', 'find by chance': 'আকস্মিকভাৱে পোৱা',
    'finish in a particular state': 'কোনো অৱস্থাত শেষ হোৱা', 'gain control': 'নিয়ন্ত্ৰণ লোৱা',
    'give control to': 'নিয়ন্ত্ৰণ দিয়া', 'handle': 'সামলোৱা', 'happen': 'ঘটা',
    'happen to': 'কাৰোবাৰ লগত ঘটা', 'have faith in': 'বিশ্বাস ৰখা',
    'have no more': 'আৰু নথকা হোৱা', 'hide or restrain': 'লুকুওৱা বা ৰখা',
    'hit repeatedly': 'বাৰে বাৰে মৰা', 'hit to the ground': 'মাটিত পেলাই মৰা',
    'increase': 'বঢ়া', 'increase gradually': 'ক্ৰমে বাঢ়ি যোৱা',
    "inquire about someone's health": 'কাৰোবাৰ স্বাস্থ্যৰ খবৰ লোৱা', 'interrupt': 'মাজত কথা কোৱা',
    'introduce': 'পৰিচয় কৰোৱা', 'invent or reconcile': 'বান্ধি কোৱা বা মিলোৱা',
    'investigate': 'তদন্ত কৰা', 'lag behind': 'পিছ পৰা',
    'laugh or cry suddenly': 'হঠাতে হঁহা বা কন্দা', 'leave': 'এৰি যোৱা',
    'leave a course': 'পাঠ্যক্ৰম এৰা', 'leave a vehicle': 'যানৰপৰা নামা',
    'leave or stop burning': 'এৰি যোৱা বা নুমুওৱা', 'lift or collect': 'দাঙা বা সংগ্ৰহ কৰা',
    'look after': 'চোৱা-চিতা কৰা', 'maintain': 'বজাই ৰখা', 'make full': 'ভৰ্তি কৰা',
    'make sense': 'অৰ্থপূৰ্ণ হোৱা', 'make unconscious': 'অচেতন কৰা',
    'manage without': 'নোহোৱাকৈ চলোৱা', 'meet': 'লগ পোৱা',
    'meet by chance': 'আকস্মিকভাৱে লগ পোৱা', 'obey a rule': 'নিয়ম মানি চলা',
    'obtain': 'পোৱা', 'omit': 'বাদ দিয়া',
    'pass a test or finish': 'পৰীক্ষাত উত্তীৰ্ণ হোৱা বা শেষ কৰা',
    'pass or follow': 'পাৰ হোৱা বা অনুসৰণ কৰা', 'perform': 'সম্পন্ন কৰা',
    'persuade': 'মনত পেলোৱা', 'postpone': 'পিছুৱাই দিয়া',
    'prepare a document': 'নথি প্ৰস্তুত কৰা', 'proceed': 'আগবাঢ়ি যোৱা', 'produce': 'উৎপন্ন কৰা',
    'produce an idea': 'ভাৱ উলিওৱা', 'prove to be': 'প্ৰমাণিত হোৱা',
    'publish or reveal': 'প্ৰকাশ কৰা', 'pursue': 'পিছ লোৱা', 'quarrel': 'কাজিয়া কৰা',
    'quit': 'এৰি দিয়া', 'raise a child': 'সন্তান ডাঙৰ কৰা',
    'reach a decision or place': 'সিদ্ধান্ত বা ঠাইত উপনীত হোৱা',
    'reach or imply': 'বুজাব বা সূচোৱা', 'reach the same level': 'একে স্তৰত উপনীত হোৱা',
    'recover consciousness': 'চেতনা ঘূৰি পোৱা', 'recover from': 'ৰোগৰপৰা উঠা',
    'reduce': 'কমোৱা', 'reduce or defeat': 'কমোৱা বা পৰাস্ত কৰা',
    'reduce or fell': 'কমোৱা বা কাটি পেলোৱা', 'regain consciousness': 'চেতনা ঘূৰি পোৱা',
    'reject or reduce': 'নাকচ কৰা বা কমোৱা', 'release or reveal': 'মুকলি কৰা বা প্ৰকাশ কৰা',
    'rely on': 'নিৰ্ভৰ কৰা', 'remove': 'আঁতৰোৱা',
    'remove or leave the ground': 'আঁতৰোৱা বা মাটিৰপৰা উঠা', 'reply rudely': 'ৰুক্ষভাৱে উত্তৰ দিয়া',
    'request': 'অনুৰোধ কৰা', 'request formally': 'আনুষ্ঠানিকভাৱে আবেদন কৰা',
    'resemble': 'দেখিবলৈ মিলা', 'resist': 'বাধা দিয়া', 'respect': 'সন্মান কৰা',
    'restrain': 'নিয়ন্ত্ৰণ কৰা', 'retreat': 'পিছুৱাই যোৱা', 'return': 'ঘূৰি অহা',
    'review': 'পুনৰ পৰীক্ষা কৰা', 'revise': 'পুনৰ পঢ়া', 'rise from bed': 'শয্যাৰপৰা উঠা',
    'say goodbye at a station': 'ষ্টেচনত বিদায় দিয়া', 'search': 'সন্ধান কৰা',
    'search for information': 'তথ্য সন্ধান কৰা', 'shout': 'চিঞৰা',
    'solve or become bright': 'সমাধান হোৱা বা ফৰকাল হোৱা',
    'solve or exercise': 'সমাধান কৰা বা ব্যায়াম কৰা', 'start suddenly': 'হঠাতে আৰম্ভ হোৱা',
    'stay away': 'আঁতৰত থকা', 'stop operating': 'কাম বন্ধ কৰা', 'stop work': 'কাম বন্ধ কৰা',
    'stop working': 'কাম নকৰা হোৱা', 'submit': 'জমা দিয়া', 'succeed': 'সফল হোৱা',
    'succeed in doing': 'কৰিবলৈ সফল হোৱা', 'suddenly start': 'হঠাতে আৰম্ভ হোৱা',
    'summon': 'মতাই অনা', 'support': 'সমৰ্থন কৰা', 'suppress': 'দমন কৰা',
    'surrender': 'হাৰ মানা', 'survive': 'জীয়াই থকা',
    'survive on': 'কাৰোবাৰ ওপৰত নিৰ্ভৰ কৰি জীয়াই থকা', 'switch off': 'বন্ধ কৰা',
    'switch on': 'অন কৰা', 'take action according to': 'অনুসৰি কাৰ্য কৰা',
    'take care of': 'যত্ন লোৱা', 'take into consideration': 'বিবেচনা কৰা',
    'take part in': 'অংশ লোৱা', 'telephone': 'ফোন কৰা', 'tolerate': 'সহ্য কৰা',
    'tolerate patiently': 'ধৈৰ্যৰে সহ্য কৰা', 'trade in': 'বেপাৰ কৰা',
    'try to achieve': 'হাসিল কৰিবলৈ চেষ্টা কৰা', 'understand': 'বুজা',
    'urge': 'উৎসাহ দিয়া', 'visit': 'চাবলৈ যোৱা', 'visit a person': 'কাকোবা চাবলৈ যোৱা',
    'visit a place': 'ঠাই চাবলৈ যোৱা', 'visit briefly': 'অলপ সময়লৈ যোৱা',
    'visit informally': 'অনানুষ্ঠানিকভাৱে যোৱা', 'volunteer': 'স্বেচ্ছাই আগবাঢ়ি অহা',
    'wait': 'অপেক্ষা কৰা', 'wait idly': 'অকৰ্মণ্য অপেক্ষা কৰা',
    'wait or hold tight': 'অপেক্ষা কৰা বা ধৰি ৰখা', 'wear': 'পিন্ধা',
    'wear formal clothes': 'আনুষ্ঠানিক সাজ পিন্ধা',
    'withdraw from a position': 'পদৰপৰা আঁতৰি যোৱা',
    'withdraw from an agreement': 'চুক্তিৰপৰা আঁতৰি যোৱা',
    # literal senses that belong to no phrasal verb in this file
    'build': 'কিবা সজা', 'dislike': 'অপছন্দ কৰা', 'forget': 'পাহৰি যোৱা',
    'give a gift': 'উপহাৰ দিয়া', 'invite': 'আমন্ত্ৰণ কৰা', 'lift something': 'কিবা দাঙা',
    'look back': 'পিছলৈ চোৱা', 'repair': 'মেৰামতি কৰা', 'run fast': 'দৌৰা',
}

EN_EXTRA = {
    'build': 'the literal act of building something',
    'dislike': 'the opposite of liking',
    'forget': 'to fail to remember',
    'give a gift': 'the literal sense of giving something to someone',
    'invite': 'to ask someone to come',
    'lift something': 'the literal sense of raising an object',
    'look back': 'the literal sense of turning the eyes behind',
    'repair': 'to mend something that is broken',
    'run fast': 'to move quickly on foot',
}

# rows where a second option also fits, or two options repeated one meaning
SWAP = {
    33: ('suddenly start', 'raise a child'),
    48: ('laugh or cry suddenly', 'become quiet'),
    87: ('reduce or fell', 'increase'),
    96: ('become less strong', 'arrive at a station'),
    105: ('visit informally', 'leave a course'),
    168: ('wait or hold tight', 'dismiss workers'),
    200: ('compensate', 'postpone'),
}


def norm(phrase):
    return re.sub(r'^to\s+', '', phrase.strip().lower())


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in SWAP.items():
        opts = qs[i]['options']
        if any(o['en'].strip().lower() == new for o in opts):
            continue  # already applied
        hit = [o for o in opts if o['en'].strip().lower() == old]
        if not hit:
            raise SystemExit(f'row {i}: option {old!r} not found')
        hit[0]['en'] = new

    missing = []
    for q in qs:
        for o in q['options']:
            n = norm(o['en'])
            if n in AS:
                o['as'] = AS[n]
            elif not o['as'].strip() or o['as'].strip() == o['en'].strip():
                missing.append(o['en'])
    if missing:
        print('no Assamese meaning for:', sorted(set(missing))[:12])
        raise SystemExit(1)

    eff, owner = {}, {}
    for q in qs:
        verb = re.search(r"'([^']+)'", q['q']['en']).group(1)
        for o in q['options']:
            n = norm(o['en'])
            eff.setdefault(n, o['as'].strip())
        owner.setdefault(norm(q['options'][q['correct']]['en']), verb)

    for q in qs:
        verb = re.search(r"'([^']+)'", q['q']['en']).group(1)
        key = q['options'][q['correct']]['en'].strip()
        kn = norm(key)
        d = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en_parts, as_parts = [], []
        for w in d:
            n = norm(w)
            if n in owner:
                en_parts.append(f"'{w}' is the meaning of '{owner[n]}'")
                as_parts.append(f"'{w}' মানে '{owner[n]}'")
            else:
                en_parts.append(f"'{w}' is {EN_EXTRA[n]}")
                as_parts.append(f"'{w}' মানে {eff[n]}")
        en_join = ', '.join(en_parts[:-1]) + ' and ' + en_parts[-1]
        as_join = ', '.join(as_parts[:-1]) + ' আৰু ' + as_parts[-1]
        en = (f"The phrasal verb '{verb}' means {key.lower()}. The other three options carry other meanings: "
              f"{en_join}. None of them is the sense of '{verb}'. Check: '{verb} means {key.lower()}.'")
        as_ = (f"'{verb}' বাক্যাংশৰ অৰ্থ {eff[kn]}। বাকী তিনিওটা বিকল্পই বেলেগ অৰ্থ দিয়ে: {as_join}। "
               f"সিহঁতৰ এটাওৱে '{verb}' ৰ অৰ্থ নহয়। পৰীক্ষা: '{verb}' ৰ অৰ্থ {eff[kn]}।")
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed and rewrote {len(qs)} rows, replaced {len(SWAP)} options')


if __name__ == '__main__':
    main()

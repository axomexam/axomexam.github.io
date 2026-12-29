#!/usr/bin/env python3
"""Batch 1244, DHS/DME homonyms and confusables: gloss every option and rewrite all 218 explanations.

Every option now reads "<word> - <Assamese meaning>", so the Assamese reader sees what each confusable
means instead of the bare English word. Each explanation names the meaning asked for, says why the key
carries it, names two of the other options with their own meanings, and closes with a Check line.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/homonyms-confusables/question-001.json'

AS = {
    'accept': 'গ্ৰহণ কৰা', 'access': 'প্ৰৱেশ', 'adapt': 'খাপ খুৱোৱা', 'addition': 'যোগ কৰা',
    'adopt': 'নিজৰ কৰি লোৱা', 'adverse': 'প্ৰতিকূল', 'advice': 'পৰামৰ্শ', 'advise': 'পৰামৰ্শ দিয়া',
    'affect': 'প্ৰভাৱ পেলোৱা', 'affected': 'প্ৰভাৱিত', 'alley': 'সৰু গলি', 'allowed': 'অনুমতি প্ৰাপ্ত',
    'allude': 'পৰোক্ষভাৱে উল্লেখ কৰা', 'ally': 'সমৰ্থক', 'aloud': 'শুনাকৈ', 'altar': 'উপাসনাস্থল',
    'alter': 'সলনি কৰা', 'annual': 'বছৰেকীয়া', 'annul': 'বাতিল কৰা', 'appraise': 'মূল্যাংকন কৰা',
    'apprise': 'অৱগত কৰোৱা', 'aural': 'কাণৰ', 'averse': 'বিৰোধী', 'bare': 'ঢাকনিহীন',
    'bazaar': 'বজাৰ', 'bear': 'সহ্য কৰা', 'beside': 'কাষত', 'besides': 'ইয়াৰ উপৰিও',
    'bizarre': 'অদ্ভুত', 'born': 'জন্মগ্ৰহণ কৰা', 'borne': 'বহন কৰা', 'brake': 'ৰখা যন্ত্ৰ (ব্ৰেক)',
    'break': 'ভাঙা', 'breath': 'উশাহ', 'breathe': 'উশাহ লোৱা', 'bridal': 'কইনাৰ',
    'bridle': 'ঘোঁৰাৰ লাগাম', 'canvas': 'মজবুত কাপোৰ', 'canvass': 'ভোট বিচৰা',
    'cereal': 'শস্যজাতীয় খাদ্য', 'chord': 'সুৰৰ গোট', 'cite': 'উদ্ধৃতি দিয়া', 'cloth': 'কাপোৰ',
    'clothe': 'পৰিধান কৰোৱা', 'coarse': 'খহটা', 'colonel': 'সেনাৰ পদ', 'complement': 'সম্পূৰ্ণ কৰা',
    'compliment': 'প্ৰশংসা', 'conscience': 'বিবেক', 'conscious': 'সচেতন', 'cord': 'সৰু ৰছী',
    'council': 'প্ৰশাসনিক পৰিষদ', 'counsel': 'পৰামৰ্শ', 'course': 'অধ্যয়নৰ পথ',
    'dairy': 'গাখীৰজাত দ্ৰব্য', 'decent': 'সন্মানজনক', 'descent': 'তললৈ নামা', 'desert': 'মৰুভূমি',
    'dessert': 'মিঠা খাদ্য', 'device': 'সঁজুলি', 'devise': 'যোজনা কৰা', 'diary': 'দিনলিপি',
    'die': 'মৃত্যুবৰণ কৰা', 'dual': 'দ্বৈত', 'duel': 'দ্বন্দ্বযুদ্ধ', 'dye': 'ৰং',
    'edition': 'গ্ৰন্থৰ সংস্কৰণ', 'effect': 'ফলাফল', 'effective': 'ফলপ্ৰসূ',
    'elicit': 'ওলাই আনিব', 'eligible': 'যোগ্য', 'elude': 'পলাই যোৱা', 'emigrate': 'দেশ এৰি যোৱা',
    'eminent': 'বিখ্যাত', 'envelop': 'আগুৰি ধৰা', 'envelope': 'কাগজৰ লেফাফা', 'except': 'বাদে',
    'excess': 'অতিৰিক্ত', 'fair': 'ন্যায়সংগত', 'fare': 'যাত্ৰাভাড়া', 'farther': 'অধিক দূৰত',
    'forth': 'আগলৈ', 'fourth': 'চতুৰ্থ', 'further': 'অতিৰিক্ত', 'gorilla': 'ডাঙৰ বান্দৰ',
    'guerrilla': 'অনিয়মিত সৈনিক', 'hanged': 'ফাঁচী দিয়া', 'hear': 'শুনা', 'heard': 'শুনিছিল',
    'herd': 'জন্তুৰ জাক', 'here': 'ইয়াত', 'heroin': 'মাদক দ্ৰব্য', 'heroine': 'নাৰী নায়ক',
    'hole': 'ফুটা', 'human': 'মানুহ', 'humane': 'দয়ালু', 'hung': 'ওলমি থকা',
    'illegible': 'অপাঠ্য', 'illicit': 'অবৈধ', 'immigrate': 'দেশত প্ৰৱেশ কৰা', 'imminent': 'আসন্ন',
    'it': 'ই (সৰ্বনাম)', "it's": 'it is (ই হয়)', 'its': 'ইয়াৰ (অধিকাৰসূচক)',
    "its'": 'its ৰ ভুল ৰূপ', 'kernel': 'গুটিৰ ভিতৰ', 'knot': 'গাঁঠি', 'know': 'জনা',
    'later': 'পিছত', 'latter': 'দুটাৰ দ্বিতীয়টো', 'lawyer': 'অধিবক্তা', 'lead': 'পথ দেখুওৱা',
    'led': 'পথ দেখুৱাইছিল', 'lessen': 'কমোৱা', 'lesson': 'পাঠ', 'liar': 'মিছলীয়া',
    'loose': 'ঢিলা', 'lose': 'হেৰুওৱা', 'made': 'তৈয়াৰ কৰিছিল', 'maid': 'গৃহসেৱিকা',
    'mail': 'ডাক', 'male': 'পুৰুষ', 'marry': 'বিবাহ কৰা', 'meat': 'মাংস', 'medal': 'পদক',
    'meddle': 'হস্তক্ষেপ কৰা', 'meet': 'লগ পোৱা', 'merry': 'আনন্দিত', 'miner': 'খনিশ্ৰমিক',
    'minor': 'সৰু বা কম', 'morning': 'পুৱা', 'mourning': 'শোক', 'naval': 'নৌসেনাৰ',
    'navel': 'নাভি', 'no': 'নহয়', 'not': 'নহয় (নঞৰ্থক)', 'oral': 'মুখৰ', 'pair': 'যোৰ',
    'passed': 'পাৰ হৈছিল', 'past': 'অতীত', 'patience': 'ধৈৰ্য', 'patients': 'ৰোগীসকল',
    'peace': 'শান্তি', 'pear': 'নাচপতি', 'piece': 'টুকুৰা', 'plain': 'সৰল', 'plane': 'বিমান',
    'pore': 'সূক্ষ্ম ৰন্ধ্ৰ', 'pour': 'ঢালা', 'practice': 'অভ্যাস (বিশেষ্য)',
    'practise': 'অভ্যাস কৰা (ক্ৰিয়া)', 'pray': 'প্ৰাৰ্থনা কৰা', 'prey': 'চিকাৰ',
    'principal': 'বিদ্যালয়ৰ অধ্যক্ষ', 'principle': 'নীতি', 'profit': 'লাভ',
    'prophet': 'ভৱিষ্যদ্বক্তা', 'quiet': 'নীৰৱ', 'quite': 'যথেষ্ট', 'rain': 'বৰষুণ',
    'read': 'পঢ়া (পঢ়িছিল)', 'reed': 'ওখ ঘাঁহ', 'reign': 'ৰাজত্ব', 'right': 'শুদ্ধ',
    'road': 'পথ', 'rode': 'চলিছিল (ride ৰ past)', 'role': 'ভূমিকা', 'roll': 'পাউৰুটী',
    'root': 'শিপা', 'route': 'পথ', 'sail': 'পানীত যাত্ৰা কৰা', 'sale': 'বিক্ৰী', 'scene': 'দৃশ্য',
    'sea': 'সাগৰ', 'see': 'দেখা', 'seen': 'দেখা হৈছে', 'serial': 'শৃংখলাবদ্ধ', 'sew': 'চিলাই কৰা',
    'sight': 'দৃষ্টি', 'site': 'স্থান', 'sole': 'একমাত্ৰ', 'some': 'কিছুমান', 'son': 'পুত্ৰ',
    'soul': 'আত্মা', 'sow': 'বীজ সিঁচা', 'stair': 'খটখটি', 'stare': 'একেঠৰে চোৱা',
    'stationary': 'স্থিৰ', 'stationery': 'লিখা-মেলা সামগ্ৰী', 'steal': 'চুৰি কৰা', 'steel': 'ইস্পাত',
    'storey': 'ঘৰৰ মহলা', 'story': 'কাহিনী', 'straight': 'পোন', 'strait': 'সাগৰৰ সৰু সন্ধি',
    'suit': 'সাজ', 'suite': 'কোঠাৰ গোট', 'sum': 'যোগফল', 'sun': 'সূৰ্য', 'tail': 'জন্তুৰ নেজ',
    'tale': 'কাহিনী', 'their': 'সিহঁতৰ', 'theirs': 'সিহঁতৰ (অধিকাৰসূচক সৰ্বনাম)', 'there': 'তাত',
    "they're": 'they are (সিহঁত হয়)', 'threw': 'পেলাইছিল', 'throne': 'ৰাজসিংহাসন',
    'through': 'এটা মূৰৰপৰা আনটোলৈ', 'thrown': 'পেলোৱা হৈছে', 'tide': 'সাগৰৰ জোৱাৰ-ভাটা',
    'tied': 'বন্ধা', 'vain': 'অহংকাৰী', 'vein': 'শিৰা', 'waist': 'কঁকাল', 'wait': 'অপেক্ষা কৰা',
    'waste': 'অপচয়', 'weak': 'দুৰ্বল', 'weather': 'বতৰ', 'week': 'সপ্তাহ',
    'weight': 'ওজন', 'whether': 'হয় নে নহয়', 'which': 'কোনটো', 'whole': 'সম্পূৰ্ণ',
    'witch': 'যাদুকৰী', 'write': 'লিখা',
}

EN_EXTRA = {
    'affected': 'influenced', 'effective': 'producing a result', 'it': 'the pronoun for a thing',
    "its'": 'a wrong form that does not exist', 'no': 'the negative answer', 'reign': 'the rule of a king',
    'their': 'belonging to them', 'theirs': 'the possessive pronoun of them',
    "they're": 'they are', 'thrown': 'past participle of throw',
}

GRAMMAR = {
    0: {
        'en': ("The blank comes before 'going', so it needs a subject and a verb together. 'They're' is the "
               "contraction of 'they are' and fills both places, while 'their' is a possessive and would "
               "leave the sentence without a verb, 'theirs' is the possessive pronoun standing alone, and "
               "'there' points to a place. Check: 'they are going to the market.'"),
        'as': ("খালী ঠাইত 'going' ৰ আগত কৰ্তা আৰু ক্ৰিয়া দুয়োটা লাগে। 'They're' হৈছে 'they are' ৰ "
               "সংক্ষিপ্ত ৰূপ, সেয়ে দুয়োটা ঠাই পূৰণ কৰে; 'their' অধিকাৰসূচক হোৱাৰ বাবে বাক্যই ক্ৰিয়া "
               "নাপায়, 'theirs' অকলশৰীয়া অধিকাৰসূচক সৰ্বনাম, আৰু 'there' এটা স্থান বুজায়। পৰীক্ষা: "
               "'they are going to the market.'"),
    },
    1: {
        'en': ("The blank follows 'can', so it has to be a verb in its plain form. 'Affect' is the verb that "
               "means to influence, which is what smoking does to health, while 'effect' is the noun for a "
               "result, 'effective' is an adjective and 'affected' is a past participle. Check: 'smoking can "
               "affect your health.'"),
        'as': ("খালী ঠাই 'can' ৰ পিছত, সেয়ে তাত ক্ৰিয়াৰ মূল ৰূপ লাগে। 'Affect' ক্ৰিয়াই প্ৰভাৱ পেলোৱা "
               "বুজায়, ধূমপানে স্বাস্থ্যত যি কৰে; 'effect' ফলাফলৰ বিশেষ্য, 'effective' বিশেষণ আৰু "
               "'affected' অতীত কালৰ কৃদন্ত। পৰীক্ষা: 'smoking can affect your health.'"),
    },
    2: {
        'en': ("The blank comes before the noun 'tail' and shows who owns it, so a possessive is needed. "
               "'Its' is the possessive of 'it', while 'it's' means 'it is', 'it' is the subject pronoun "
               "and 'its'' is not a word at all. Check: 'the dog wagged its tail.'"),
        'as': ("খালী ঠাই 'tail' বিশেষ্যৰ আগত আৰু মালিকীস্বত্ব দেখুৱায়, সেয়ে অধিকাৰসূচক ৰূপ লাগে। 'Its' "
               "হৈছে 'it' ৰ অধিকাৰসূচক, 'it's' ৰ অৰ্থ 'it is', 'it' কৰ্তৃসূচক সৰ্বনাম, আৰু 'its'' শব্দই "
               "নহয়। পৰীক্ষা: 'the dog wagged its tail.'"),
    },
}


def en_gloss(word, gloss_map):
    return gloss_map.get(word) or EN_EXTRA.get(word, 'a different word')


def main():
    qs = json.load(open(P, encoding='utf8'))
    gloss_map = {}
    for q in qs:
        m = re.match(r"(?:Which|Choose the) word(?: that)? means '(.+)'\?$", q['q']['en'])
        if m:
            gloss_map[q['options'][q['correct']]['en'].lower()] = m.group(1)

    # row 184 glossed tide as "sea level", which is loose; tide is the rise and fall of the sea
    qs[184]['q']['en'] = "Which word means 'rise and fall of the sea'?"
    qs[184]['q']['as'] = "কোন শব্দটোৰ অৰ্থ 'সাগৰৰ জোৱাৰ-ভাটা'?"
    # three stems printed their own answer: "past of read" held 'read', "bread roll" held 'roll', and the
    # question line "Which word ..." held 'which'. The glosses and one question line now avoid the word.
    qs[141]['q']['en'] = "Which word means 'the past tense of the verb that sounds like red'?"
    qs[141]['q']['as'] = "কোন শব্দটোৰ অৰ্থ 'পঢ়া ক্ৰিয়াৰ অতীত ৰূপ'?"
    qs[148]['q']['en'] = "Which word means 'a small round loaf'?"
    qs[148]['q']['as'] = "কোন শব্দটোৰ অৰ্থ 'সৰু ঘূৰণীয়া পাউৰুটী'?"
    qs[196]['q']['en'] = "Choose the word that means 'what one'?"
    qs[196]['q']['as'] = "কোন শব্দটোৰ অৰ্থ 'কোনটো'?"

    missing = []
    for i, q in enumerate(qs):
        for o in q['options']:
            w = o['en'].strip().lower()
            if w not in AS:
                missing.append((i, o['en']))
            o['as'] = f'{o["en"].strip()} — {AS.get(w, "")}'.strip()
    if missing:
        print('missing AS glosses:', missing[:10])
        raise SystemExit(1)

    for i, q in enumerate(qs):
        if i in GRAMMAR:
            q['explanation'] = dict(GRAMMAR[i])
            continue
        key = q['options'][q['correct']]['en'].strip()
        kw = key.lower()
        asked = gloss_map[kw]
        d = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en_parts = ', '.join(f"'{w}' means {en_gloss(w.lower(), gloss_map)}" for w in d[:-1])
        en_parts += f" and '{d[-1]}' means {en_gloss(d[-1].lower(), gloss_map)}"
        as_parts = ', '.join(f"'{w}' ৰ অৰ্থ {AS[w.lower()]}" for w in d[:-1])
        as_parts += f" আৰু '{d[-1]}' ৰ অৰ্থ {AS[d[-1].lower()]}"
        en = (f"The question asks for the word that means '{asked}'. '{key}' is that word: its meaning is "
              f"exactly '{asked}'. The other three options are its look-alikes and carry other meanings - "
              f"{en_parts} - so none of them can supply the meaning asked for. "
              f"Check: '{kw} means {asked}.'")
        as_ = (f"প্ৰশ্নটোৱে '{AS[kw]}' অৰ্থৰ শব্দ বিচাৰে। '{key}' শব্দটোৱে ঠিক সেই অৰ্থই দিয়ে। বাকী "
               f"তিনিওটা বিকল্প দেখিবলৈ মিলা কিন্তু বেলেগ অৰ্থৰ শব্দ - {as_parts} - সেয়ে সিহঁতৰ "
               f"এটাওৱে বিচৰা অৰ্থ নিদিয়ে। পৰীক্ষা: '{kw}' ৰ অৰ্থ {AS[kw]}।")
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed {len(qs)} rows and rewrote {len(qs)} explanations')


if __name__ == '__main__':
    main()

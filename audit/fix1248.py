#!/usr/bin/env python3
"""Batch 1248, DHS/DME spelling: Assamese meaning on every option and 349 explanations.

A spelling row cannot translate its options - the four choices are one word in rival spellings - so each
option carries the Assamese meaning of the word being spelt, the way the closed spelling-correction file
does. Every key was checked against a 160k-word English frequency list plus a 370k-word list: nine keys are
British forms the American list lacks (jewellery, neighbour, recognise, woollen, civilisation, emphasise,
endeavour, favourite, honourable) and every one is correct. Ten rows offered a second option that is also a
correct spelling - an American form beside the British one, or a valid variant - and one option in each was
replaced in place. Each explanation states the word, then what each wrong option does to the letters.
"""
import difflib
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/spelling/question-001.json'

MEANING = {
    'provide lodging': 'থকাৰ সুবিধা দিয়া', 'reach a goal': 'লক্ষ্যত উপনীত হোৱা',
    'make familiar': 'পৰিচিত কৰা', 'obtain': 'পোৱা', 'location': 'অৱস্থান',
    'hostile': 'শত্ৰুভাৱাপন্ন', 'clear': 'স্পষ্ট', 'look': 'চেহেৰা', 'dispute': 'বিতৰ্ক',
    'kill a leader': 'নেতাক হত্যা কৰা', 'evaluation': 'মূল্যায়ন', 'help': 'সহায়',
    'sportsperson': 'ক্ৰীড়াবিদ', 'presence': 'উপস্থিতি', 'supporting': 'সহায়ক',
    'unmarried man': 'অবিবাহিত পুৰুষ', 'uncivilised person': 'অসভ্য ব্যক্তি', 'lovely': 'সুন্দৰ',
    'start': 'আৰম্ভণি', 'accept as true': 'সঁচা বুলি মানি লোৱা', 'helpful': 'উপকাৰী',
    'office': 'কাৰ্যালয়', 'commerce': 'বাণিজ্য', 'date chart': 'তাৰিখৰ তালিকা',
    'disguise': 'ছদ্মবেশ', 'applicant': 'আবেদনকাৰী', 'class': 'শ্ৰেণী',
    'burial ground': 'সমাধিস্থল', 'variable': 'পৰিৱৰ্তনশীল', 'sweet food': 'মিঠা খাদ্য',
    'coworker': 'সহকৰ্মী', 'pillar': 'স্তম্ভ', 'honour the memory': 'স্মৃতি সন্মান কৰা',
    'dedicated': 'নিষ্ঠাবান', 'panel': 'সমিতি', 'relative': 'তুলনামূলক', 'capable': 'সক্ষম',
    'contest': 'প্ৰতিযোগিতা', 'imagine': 'কল্পনা কৰা', 'moral sense': 'নৈতিক বোধ',
    'careful and diligent': 'সাৱধান আৰু পৰিশ্ৰমী', 'aware': 'সচেতন',
    'general agreement': 'সৰ্বসন্মতি', 'ease': 'সুবিধা', 'letters': 'চিঠিপত্ৰ', 'polite': 'ভদ্ৰ',
    'inquisitiveness': 'জানিবৰ আগ্ৰহ', 'cheat': 'প্ৰতাৰণা কৰা', 'certain': 'নিশ্চিত',
    'intentional': 'ইচ্ছাকৃত', 'hopeless': 'আশাহীন', 'grow': 'বাঢ়ি যোৱা',
    'distinction': 'পাৰ্থক্য', 'difficult choice': 'কঠিন বাছনি', 'vanish': 'নোহোৱা হোৱা',
    'let down': 'হতাশ কৰা', 'training': 'প্ৰশিক্ষণ', 'unhappy': 'অসন্তুষ্ট',
    'effective': 'ফলপ্ৰসূ', 'number eight': 'সংখ্যা আঠ', 'make ashamed': 'লাজ দিয়া',
    'famous': 'বিখ্যাত', 'surroundings': 'পৰিৱেশ', 'apparatus': 'সঁজুলি',
    'particularly': 'বিশেষভাৱে', 'overstate': 'বঢ়াই কোৱা', 'very good': 'অতি উত্তম',
    'being': 'অস্তিত্ব', 'knowledge from practice': 'অভিজ্ঞতাৰ জ্ঞান',
    'clarification': 'স্পষ্টীকৰণ', 'well known': 'পৰিচিত', 'charm': 'মুগ্ধ কৰা',
    'second month': 'দ্বিতীয় মাহ', 'from another country': 'অন্য দেশৰ',
    'number forty': 'সংখ্যা চল্লিশ', 'number four': 'সংখ্যা চাৰি', 'companion': 'সংগী',
    'complete': 'সম্পূৰ্ণ কৰা', 'measure': 'জোখ লোৱা', 'ruling body': 'শাসকীয় সংস্থা',
    'rules of language': 'ভাষাৰ নিয়ম', 'promise': 'প্ৰতিশ্ৰুতি', 'bother': 'উৎপীড়ন কৰা',
    'tallness': 'উচ্চতা', 'funny': 'ধেমেলীয়া', 'cleanliness': 'পৰিচ্ছন্নতা',
    'at once': 'ততালিকে', 'free': 'স্বাধীন', 'essential': 'অত্যাৱশ্যকীয়',
    'powerful': 'প্ৰভাৱশালী', 'mental ability': 'মানসিক ক্ষমতা', 'break in': 'মাজত বাধা দিয়া',
    'impossible to resist': 'প্ৰতিৰোধ কৰিব নোৱাৰা', 'envious': 'ঈৰ্ষাপৰায়ণ',
    'ornaments': 'অলংকাৰ', 'decision': 'সিদ্ধান্ত', 'understanding': 'জ্ঞান',
    'research room': 'গৱেষণা কক্ষ', 'free time': 'অৱসৰ', 'book place': 'গ্ৰন্থাগাৰ',
    'written works': 'লিখিত ৰচনা', 'upkeep': 'ৰক্ষণাবেক্ষণ', 'controllable': 'নিয়ন্ত্ৰণযোগ্য',
    'wedlock': 'বিবাহ', 'drug': 'ঔষধ', 'thousand years': 'হাজাৰ বছৰ', 'small copy': 'সৰু নকল',
    'naughty': 'দুষ্টালি', 'spell wrongly': 'ভুল বানান লিখা', 'needed': 'প্ৰয়োজনীয়',
    'person nearby': 'ওচৰৰ মানুহ', 'visible': 'দেখা পোৱা', 'event': 'ঘটনা',
    'incident': 'ঘটনা', 'something left out': 'বাদ পৰা বস্তু', 'chance': 'সুযোগ',
    'side by side': 'কাষে কাষে', 'law-making body': 'বিধান সভা', 'specific': 'নিৰ্দিষ্ট',
    'hobby': 'চখ', 'notice': 'লক্ষ্য কৰা', 'lasting': 'স্থায়ী', 'persistence': 'অধ্যৱসায়',
    'staff': 'কৰ্মচাৰী', 'convince': 'বিশ্বাস কৰোৱা', 'observable fact': 'পৰ্যবেক্ষণযোগ্য তথ্য',
    'outdoor meal': 'বাহিৰত ভোজন', 'portion': 'অংশ', 'own': 'নিজৰ',
    'do repeatedly': 'বাৰে বাৰে কৰা', 'go before': 'আগতে যোৱা', 'choice': 'বাছনি',
    'bias': 'পক্ষপাত', 'special right': 'বিশেষ অধিকাৰ', 'method': 'পদ্ধতি',
    'occupation': 'বৃত্তি', 'university teacher': 'বিশ্ববিদ্যালয়ৰ শিক্ষক',
    'way of speaking': 'কথা কোৱাৰ ধৰণ', 'openly': 'মুকলিকৈ', 'follow': 'অনুসৰণ কৰা',
    'amount': 'পৰিমাণ', 'isolation': 'অকলশৰীয়া অৱস্থা', 'survey form': 'সমীক্ষাৰ ফৰ্ম',
    'get': 'পোৱা', 'identify': 'চিনাক্ত কৰা', 'advise': 'পৰামৰ্শ দিয়া',
    'mention': 'উল্লেখ কৰা', 'related': 'সম্পৰ্কিত', 'devout': 'ধৰ্মপৰায়ণ',
    'recall': 'মনত পেলোৱা', 'memory': 'স্মৃতি', 'give up': 'এৰি দিয়া',
    'repeating': 'পুনৰাবৃত্তি', 'delegate': 'প্ৰতিনিধি', 'opposition': 'বিৰোধিতা',
    'eating place': 'ভোজনৰ ঠাই', 'persuasive speech': 'প্ৰভাৱশালী ভাষণ',
    'matching sound': 'মিল থকা ধ্বনি', 'beat': 'প্ৰহাৰ কৰা', 'absurd': 'অযৌক্তিক',
    'security': 'নিৰাপত্তা', 'view': 'দৃশ্য', 'timetable': 'সময়সূচী',
    'office assistant': 'কাৰ্যালয় সহায়ক', 'divide': 'ভাগ কৰা',
    'police rank': 'আৰক্ষীৰ পদমৰ্যাদা', 'grab': 'জপিয়াই ধৰা', 'reasonable': 'যুক্তিসংগত',
    'group of words': 'শব্দৰ সমষ্টি', 'military blockade': 'সামৰিক অৱৰোধ',
    'signed name': 'স্বাক্ষৰ', 'alike': 'একে ধৰণৰ', 'genuinely': 'সঁচাকৈয়ে',
    'supreme ruler': 'সৰ্বোচ্চ শাসক', 'particular': 'বিশেষ', 'talk': 'কথা পতা',
    'not moving': 'গতি নকৰা', 'writing materials': 'লিখাৰ সামগ্ৰী', 'direct': 'পোনপটীয়া',
    'plan': 'পৰিকল্পনা', 'power': 'ক্ষমতা', 'legal summons': 'আইনী সমন', 'large': 'ডাঙৰ',
    'achieve': 'হাসিল কৰা', 'enough': 'পৰ্যাপ্ত', 'manager': 'পৰিচালক',
    'replace': 'সলনি কৰা', 'astonishment': 'বিস্ময়', 'watching': 'চাই থকা',
    'vulnerable': 'দুৰ্বল', 'nature': 'প্ৰকৃতি', 'inclination': 'প্ৰৱণতা',
    'entrance': 'প্ৰৱেশদ্বাৰ', 'next day': 'পৰদিনা', 'organ of speech': 'কথা কোৱাৰ অংগ',
    'vehicles': 'যানবাহন', 'move': 'গতি কৰা', 'huge': 'বিশাল', 'really': 'সঁচাকৈ',
    'number twelve': 'সংখ্যা বাৰ', 'oppression': 'অত্যাচাৰ', 'of one mind': 'একমত',
    'not needed': 'প্ৰয়োজন নোহোৱা', 'up to': 'পৰ্যন্ত', 'empty space': 'ৰিক্ত স্থান',
    'plant food': 'উদ্ভিদৰ খাদ্য', 'revenge': 'প্ৰতিশোধ', 'cruel': 'নিষ্ঠুৰ',
    'wrongdoer': 'অপৰাধী', 'seen': 'দেখা', 'atmospheric condition': 'বতৰৰ অৱস্থা',
    'day of week': 'সপ্তাহৰ দিন', 'strange': 'অদ্ভুত', 'well-being': 'কল্যাণ', 'if': 'যদি',
    'hold back': 'ৰখা', 'made of wool': 'ঊণেৰে বনোৱা', 'composition': 'ৰচনা',
    'produce': 'উৎপাদন কৰা', 'lodging': 'থকাৰ ঠাই', 'admit': 'স্বীকাৰ কৰা',
    'non-professional': 'অপেছাদাৰী', 'equipment': 'সঁজুলি', 'be grateful for': 'কৃতজ্ঞ হোৱা',
    'about': 'বিষয়ে', 'number study': 'সংখ্যাৰ অধ্যয়ন', 'connect': 'সংযোগ কৰা',
    'fall season': 'শৰৎকাল', 'army unit': 'সেনাৰ একক', 'border': 'সীমা',
    'very bright': 'অতি উজ্জ্বল', 'organised effort': 'সংগঠিত প্ৰচেষ্টা',
    'upper surface': 'ওপৰৰ পৃষ্ঠ', 'surely': 'নিশ্চয়', 'typical feature': 'বৈশিষ্ট্য',
    'condition': 'অৱস্থা', 'advanced society': 'উন্নত সমাজ', 'business-related': 'বাণিজ্যিক',
    'society': 'সমাজ', 'rival': 'প্ৰতিদ্বন্দ্বী', 'complete something': 'কিবা সম্পূৰ্ণ কৰা',
    'praise': 'মানে প্ৰশংসা', 'meeting': 'সভা', 'assured': 'আত্মবিশ্বাসী',
    'praise someone': 'কাকোবা প্ৰশংসা কৰা', 'victor': 'বিজয়ী', 'handy': 'সুবিধাজনক',
    'reporter': 'সংবাদদাতা', 'adviser': 'পৰামৰ্শদাতা', 'judgement': 'বিচাৰ',
    'course of study': 'পাঠ্যক্ৰম', 'lacking': 'অভাৱ থকা', 'certainly': 'নিশ্চিতভাৱে',
    'offspring': 'সন্তান', 'account': 'হিচাপ', 'word book': 'অভিধান', 'eating': 'ভোজন কৰা',
    'catastrophic': 'বিপৰ্যয়জনক', 'illness': 'অসুখ', 'intoxication': 'নিচা', 'house': 'ঘৰ',
    'odd': 'অদ্ভুত', 'thrifty': 'মিতব্যয়ী', 'graceful': 'লাৱণ্যপূৰ্ণ', 'crisis': 'সংকট',
    'stress': 'গুৰুত্ব দিয়া', 'try': 'চেষ্টা কৰা', 'eagerness': 'উৎসাহ',
    'business owner': 'ব্যৱসায়ৰ মালিক', 'ecological': 'পৰিৱেশ সম্পৰ্কীয়',
    'balance': 'ভাৰসাম্য', 'necessary': 'আৱশ্যকীয়', 'manners': 'শিষ্টাচাৰ',
    'overstatement': 'অতিশয়োক্তি', 'greatness': 'মহত্ত্ব', 'unusual': 'অস্বাভাৱিক',
    'very tired': 'অতি ভাগৰুৱা', 'journey': 'যাত্ৰা', 'cost': 'খৰচ',
    'remarkable': 'উল্লেখনীয়', 'amenities': 'সুবিধাসমূহ',
    'temperature scale': 'উষ্ণতাৰ মাপকাঠি', 'knowledge': 'জ্ঞান',
    'very interesting': 'অতি আমোদজনক', 'tiredness': 'ভাগৰ', 'preferred': 'পছন্দৰ',
    'fierce': 'উগ্ৰ', 'imaginary': 'কাল্পনিক', 'adaptable': 'খাপ খুওৱা', 'glowing': 'জিলিকা',
    'lose as penalty': 'জৰিমনা হিচাপে হেৰুওৱা', 'luckily': 'ভাগ্যক্ৰমে', 'piece': 'টুকুৰা',
    'often': 'সঘনাই', 'completion': 'সমাপ্তি', 'thankful': 'কৃতজ্ঞ', 'complaint': 'অভিযোগ',
    'irregular fighter': 'অনিয়মিত যোদ্ধা', 'cloth for nose': 'নাক মচা কাপোৰ',
    'torment': 'যন্ত্ৰণা', 'dangerous': 'বিপদজনক', 'inherited': 'উত্তৰাধিকাৰে পোৱা',
    'obstacle': 'বাধা', 'worthy': 'যোগ্য', 'dreadful': 'ভয়ানক',
    'number hundred': 'সংখ্যা এশ', 'false virtue': 'মিছা গুণ',
    'peculiar habit': 'অদ্ভুত অভ্যাস', 'unreadable': 'পঢ়িব নোৱাৰা',
    'unable to read': 'পঢ়িব নজনা', 'not real': 'অৱাস্তৱ',
    'about to happen': 'ঘটিৱলৈ ওলোৱা', 'not patient': 'অধৈৰ্য',
    'without preparation': 'প্ৰস্তুতি নোহোৱাকৈ', 'insufficient': 'অপৰ্যাপ্ত',
    'by the way': 'উপায়ত', 'unbelievable': 'অবিশ্বাস্য', 'owing': 'ঋণী',
    'formal charge': 'আনুষ্ঠানিক অভিযোগ', 'native': 'স্থানীয়', 'unavoidable': 'অপৰিহাৰ্য',
    'endless': 'অন্তহীন', 'swelling': 'ফুলা', 'flu': 'ইনফ্লুয়েঞ্জা', 'clever': 'চতুৰ',
    'component': 'উপাদান', 'legacy': 'উত্তৰাধিকাৰ', 'first step': 'প্ৰথম পদক্ষেপ',
    'blamelessness': 'নিৰ্দোষিতা', 'vaccination': 'টীকাকৰণ', 'demand': 'দাবী',
    'partial payment': 'আংশিক পৰিশোধ', 'thinker': 'চিন্তাবিদ', 'deliberate': 'ইচ্ছাকৃত',
    'mediate': 'মধ্যস্থতা কৰা', 'meddling': 'হস্তক্ষেপ', 'explanation': 'ব্যাখ্যা',
    'inquiry': 'সোধা-পোছা', 'not regular': 'নিয়মীয়া নহয়',
    'beyond repair': 'মেৰামতিৰ বাহিৰত', 'travel plan': 'ভ্ৰমণৰ পৰিকল্পনা',
    'joyful': 'আনন্দময়', 'court-related': 'আদালত সম্পৰ্কীয়',
    'defensible': 'সমৰ্থনযোগ্য', 'abductor': 'অপহৰণকাৰী', 'children': 'ল’ৰা-ছোৱালী',
    'laborious': 'পৰিশ্ৰমসাধ্য', 'lawful': 'আইনসঙ্গত', 'deputy': 'উপপ্ৰতিনিধি',
}

# rows whose distractor is a real word with another meaning, not a misspelling
NOTE = {
    (74, 'fort'): ('is a fortified building, not the number', 'মানে সংখ্যা নহয়, দুৰ্গ'),
    (75, 'forth'): ('means forward, not the number', 'মানে আগলৈ, সংখ্যা নহয়'),
    (80, 'gramma'): ('is a kind of grass', 'মানে এবিধ ঘাঁহ'),
    (82, 'haras'): ('is a stud farm', 'মানে ঘোঁৰাৰ চোতাল'),
    (174, 'spacial'): ('is a rare variant of spatial, about space', 'মানে স্থান সম্পৰ্কীয় spatial ৰ বিৰল ৰূপ'),
    (247, 'corespondent'): ('is a person named with the respondent in a divorce case',
                            'মানে বিবাহ বিচ্ছেদৰ গোচৰত উত্তৰদাতাৰ লগত নাম থকা ব্যক্তি'),
    (177, 'stationary'): ('means standing still', 'মানে স্থিৰ হৈ থকা'),
    (208, 'villein'): ('was a feudal serf', 'মানে দাস কৃষক'),
    (214, 'whither'): ('means to where', 'মানে ক’লৈ'),
    (240, 'compliment'): ('means praise', 'মানে প্ৰশংসা'),
    (241, 'complement'): ('means something that completes', 'মানে সম্পূৰ্ণ কৰা বস্তু'),
    (243, 'confidant'): ('means a person one trusts with secrets', 'মানে বিশ্বাসপাত্ৰ ব্যক্তি'),
}

# a second option that is also a correct spelling of the same word
SWAP = {
    110: ('neighbor', 'neighboor'),
    216: ('woolen', 'woolenn'),
    248: ('counselor', 'counselloor'),
    253: ('descendent', 'descendend'),
    266: ('endeavor', 'endeavorr'),
    285: ('favorite', 'favourit'),
    297: ('guerilla', 'guerila'),
    303: ('honorable', 'honorabble'),
    331: ('instalment', 'installement'),
    344: ('kidnaper', 'kidnappor'),
}


# stems whose meaning phrase printed the answer word itself
STEM_FIX = {
    74: ('the number after thirty-nine', 'ঊনচল্লিশৰ পিছৰ সংখ্যা'),
    346: ('needing much hard work', 'বহুত পৰিশ্ৰমৰ প্ৰয়োজনীয়'),
}


def describe(key, opt):
    """what this option does to the letters of the key"""
    k, o = key.lower(), opt.lower()
    if sorted(k) == sorted(o) and k != o:
        i = 0
        while i < len(k) and k[i] == o[i]:
            i += 1
        j = 0
        while j < len(k) - i and k[-1 - j] == o[-1 - j]:
            j += 1
        ks, os_ = key[i:len(k) - j], opt[i:len(o) - j]
        return (f"keeps the same letters but puts them in the wrong order ('{os_}' for '{ks}')",
                f"আখৰবোৰ একেই, কিন্তু ক্ৰম ভুল ('{ks}' ৰ সলনি '{os_}')")
    en, as_ = [], []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, k, o).get_opcodes():
        ks, os_ = key[i1:i2], opt[j1:j2]
        if tag == 'equal':
            continue
        if tag == 'delete':
            if len(ks) == 1:
                en.append(f"drops one '{ks}'")
                as_.append(f"'{ks}' এটা কম")
            else:
                en.append(f"leaves out '{ks}'")
                as_.append(f"'{ks}' বাদ দিছে")
        elif tag == 'insert':
            if len(os_) == 1:
                en.append(f"adds an extra '{os_}'")
                as_.append(f"অতিরিক্ত '{os_}' দিছে")
            else:
                en.append(f"adds an extra '{os_}'")
                as_.append(f"অতিরিক্ত '{os_}' দিছে")
        else:
            en.append(f"writes '{os_}' where the word has '{ks}'")
            as_.append(f"'{ks}' ৰ ঠাইত '{os_}' লিখিছে")
    if not en:
        return 'repeats the same letters in another order', 'আখৰবোৰ আন ক্ৰমত লিখিছে'
    return ' and '.join(en), ' আৰু '.join(as_)


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in SWAP.items():
        opts = qs[i]['options']
        if any(o['en'].strip() == new for o in opts):
            continue
        hit = [o for o in opts if o['en'].strip() == old]
        if not hit:
            raise SystemExit(f'row {i}: option {old!r} not found')
        hit[0]['en'] = new

    for i, q in enumerate(qs):
        meaning = re.search(r"meaning '([^']+)'", q['q']['en']).group(1)
        if i in STEM_FIX:
            new_en, new_as = STEM_FIX[i]
            q['q']['en'] = q['q']['en'].replace(f"'{meaning}'", f"'{new_en}'")
            q['q']['as'] = q['q']['as'].replace(f"'{meaning}'", f"'{new_as}'")
            meaning = new_en
        if i not in STEM_FIX and meaning not in MEANING:
            raise SystemExit(f'row {i}: no Assamese for {meaning!r}')
        as_meaning = STEM_FIX[i][1] if i in STEM_FIX else MEANING[meaning]
        for o in q['options']:
            o['as'] = as_meaning
        key = q['options'][q['correct']]['en'].strip()
        d = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en_parts, as_parts = [], []
        for w in d:
            if (i, w) in NOTE:
                en_parts.append(f"'{w}' {NOTE[(i, w)][0]}")
                as_parts.append(f"'{w}' {NOTE[(i, w)][1]}")
            else:
                de, da = describe(key, w)
                en_parts.append(f"'{w}' {de}")
                as_parts.append(f"'{w}' {da}")
        en_join = ', '.join(en_parts[:-1]) + ' and ' + en_parts[-1]
        as_join = ', '.join(as_parts[:-1]) + ' আৰু ' + as_parts[-1]
        en = (f"'{key}' is the correct spelling of the word for '{meaning}'. The other three options misspell "
              f"it: {en_join}. Only '{key}' carries every letter the word needs. "
              f"Check: '{key}' spells the word for '{meaning}'.")
        as_ = (f"'{key}' হৈছে '{as_meaning}' অৰ্থৰ শব্দটোৰ শুদ্ধ বানান। বাকী তিনিওটা বিকল্পই ভুল বানান: "
               f"{as_join}। কেৱল '{key}' তে শব্দটোৰ প্ৰতিটো আখৰ ঠিক আছে। পৰীক্ষা: '{as_meaning}' অৰ্থৰ "
               f"শব্দৰ শুদ্ধ বানান '{key}'।")
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed and rewrote {len(qs)} rows, replaced {len(SWAP)} options')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 1246, DHS/DME one-word substitution: gloss every option and rewrite all 220 explanations.

Each option is a single word, so the Assamese field carries that word's meaning in Assamese. Three rows
offered a second word that also fits the definition (bees colony/swarm, eats no meat vegan/vegetarian, money
kept safe vault/bank); one word in each was replaced in place, four options kept. Every explanation gives the
definition, the word that fits it, two options with the meanings they carry instead, and a Check line.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/one-word-substitution/question-001.json'

AS = {
    'acronym': 'আদ্যক্ষৰেৰে গঠিত শব্দ', 'acrophobia': 'ওখ ঠাইৰ ভয়',
    'aerophobia': 'উৰি যোৱাৰ ভয়', 'agoraphobia': 'মুকলি ঠাইৰ ভয়',
    'agriculture': 'শস্য খেতি কৰা', 'analgesic': 'বেদনা নাশক ঔষধ',
    'anatomist': 'মানৱ দেহ সম্পৰ্কে অধ্যয়ন কৰা ব্যক্তি', 'antonym': 'বিপৰীত অৰ্থৰ শব্দ',
    'apiary': 'মৌমাখিৰ চোৱানী', 'apiculture': 'মৌমাখি পালন',
    'aquarium': 'মাছ ৰখা ঠাই', 'arachnophobia': 'মকৰাশাৰ ভয়',
    'archaeologist': 'পুৰাতত্ত্ববিদ', 'archaeology': 'পুৰাতত্ত্ব',
    'archipelago': 'দ্বীপপুঞ্জ', 'arsenal': 'অস্ত্ৰাগাৰ',
    'astronomer': 'জ্যোতিৰ্বিদ', 'astronomy': 'জ্যোতিৰ্বিদ্যা', 'atheist': 'নাস্তিক',
    'atlas': 'মেপৰ পুথি', 'audience': 'দৰ্শকসকল', 'author': 'গ্ৰন্থকাৰ',
    'autobiography': 'আত্মজীৱনী', 'autocracy': 'স্বৈৰতন্ত্ৰ', 'aviary': 'পক্ষীশালা',
    'baker': 'পাউৰুটি প্ৰস্তুতকাৰী', 'bakery': 'পাউৰুটি তৈয়াৰ কৰা ঠাই', 'bank': 'বেংক',
    'barber': 'নাপিত', 'barracks': 'সৈন্যাবাস', 'bibliophile': 'গ্ৰন্থপ্ৰেমী',
    'biography': 'জীৱনী', 'bookseller': 'গ্ৰন্থ বিক্ৰেতা', 'botanist': 'উদ্ভিদ্বিদ',
    'botany': 'উদ্ভিদ্বিদ্যা', 'bouquet': 'পুষ্পগুচ্ছ', 'brewery': 'বীয়াৰ তৈয়াৰ কৰা ঠাই',
    'bureaucracy': 'আমলাতন্ত্ৰ', 'butcher': 'মাংস বিক্ৰেতা', 'cannibal': 'নৰভোজী',
    'cardiologist': 'হৃদৰোগ বিশেষজ্ঞ', 'carnivore': 'মাংসভোজী', 'carpenter': 'কাঠমিস্ত্ৰী',
    'cartographer': 'মেপ অঙ্কনকাৰী', 'chemist': 'ঔষধ বিক্ৰেতা', 'choir': 'গায়ক দল',
    'chronicle': 'বৰ্ষানুক্ৰমিক ইতিহাস', 'claustrophobia': 'আৱদ্ধ ঠাইৰ ভয়',
    'cobbler': 'জোতাকাৰ', 'colony': 'পিপিলিকা সমূহ', 'constellation': 'তাৰকাপুঞ্জ',
    'convent': 'সন্ন্যাসিনীৰ মঠ', 'cosmologist': 'ব্ৰহ্মাণ্ড বিশেষজ্ঞ',
    'democracy': 'গণতন্ত্ৰ', 'demographer': 'জনসংখ্যা বিশেষজ্ঞ', 'dentist': 'দন্ত চিকিৎসক',
    'dermatologist': 'চৰ্মৰোগ বিশেষজ্ঞ', 'dialogue': 'দুজনৰ মাজত কথা-বতৰা',
    'dictionary': 'অভিধান', 'dockyard': 'জাহাজ মেৰামতি কৰা ঠাই',
    'dystopia': 'কল্পিত দুঃশাসিত সমাজ', 'editor': 'সম্পাদক', 'electrician': 'বিদ্যুত মিস্ত্ৰী',
    'elegy': 'শোকগাথা', 'entomologist': 'পোক-পৰুৱা বিশেষজ্ঞ',
    'entomology': 'পোক-পৰুৱাৰ অধ্যয়ন', 'expedition': 'অভিযান',
    'extempore': 'পূৰ্ব প্ৰস্তুতি নোহোৱাকৈ দিয়া ভাষণ', 'fable': 'নীতিগাথা',
    'fastidious': 'সহজে সন্তুষ্ট নোহোৱা', 'fleet': 'জাহাজৰ বহৰ', 'flock': 'মেৰাৰ জাক',
    'floriculture': 'পুষ্প চাষ', 'florist': 'পুষ্প বিক্ৰেতা', 'gang': 'চোৰ-ডকাইতৰ দল',
    'garage': 'গাড়ী মেৰামতি কৰা ঠাই', 'garment factory': 'বস্ত্ৰ তৈয়াৰ কৰা কাৰখানা',
    'garrulous': 'অতিপ্ৰিয়ভাষী', 'geographer': 'ভূগোলবিদ', 'geologist': 'ভূতত্ত্ববিদ',
    'geology': 'ভূতত্ত্ব', 'germicide': 'কীটাণুনাশক', 'glutton': 'পেটুক',
    'greengrocer': 'পাচলি বিক্ৰেতা', 'gullible': 'সহজে প্ৰতাৰিত হোৱা',
    'hangar': 'বিমানাগাৰ', 'harbour': 'জাহাজ ৰখা বন্দৰ', 'hatchery': 'মৎস্য প্ৰজনন কেন্দ্ৰ',
    'herbicide': 'তৃণনাশক', 'herbivore': 'তৃণভোজী', 'herd': 'গৰুৰ জাক',
    'herpetologist': 'সৰীসৃপ বিশেষজ্ঞ', 'homograph': 'একে ৰূপে লিখা শব্দ',
    'homophone': 'একে ৰূপে উচ্চাৰিত শব্দ', 'hydrophobia': 'পানীৰ ভয়',
    'ichthyologist': 'মৎস্য বিশেষজ্ঞ', 'idiom': 'বাগধাৰা', 'illiterate': 'নিৰক্ষৰ',
    'insecticide': 'পোকনাশক', 'jargon': 'বৃত্তিগত পাৰিভাষিক শব্দ',
    'laundry': 'কাপোৰ ধোৱা ঠাই', 'legend': 'কিংৱদন্তী', 'lexicographer': 'অভিধানকাৰ',
    'library': 'পুথিভঁৰাল', 'locksmith': 'তলা মেৰামতি কৰা ব্যক্তি', 'mason': 'ৰাজমিস্ত্ৰী',
    'matriarchy': 'মাতৃশাসিত শাসন', 'meteorologist': 'বতৰ বিশেষজ্ঞ',
    'meteorology': 'বতৰবিদ্যা', 'mint': 'টকশাল', 'misanthrope': 'মনুষ্যদ্বেষী',
    'miser': 'কৃপণ', 'monarchy': 'ৰাজতন্ত্ৰ', 'monastery': 'বৌদ্ধ ভিক্ষুৰ বাসস্থান',
    'mortuary': 'মৃতদেহ ৰখা ঠাই', 'myth': 'পৌৰাণিক কথা', 'neurologist': 'স্নায়ুৰোগ বিশেষজ্ঞ',
    'nomad': 'যাযাবৰ', 'nurse': 'সেবিকা', 'nursery': 'পুলি ৰখা ঠাই',
    'nyctophobia': 'অন্ধকাৰৰ ভয়', 'obstetrician': 'প্ৰসূতি বিশেষজ্ঞ',
    'oculist': 'চক্ষু বিশেষজ্ঞ', 'ode': 'স্তুতিগাথা', 'oligarchy': 'অল্পসংখ্যকৰ শাসন',
    'omnipotent': 'সৰ্বশক্তিমান', 'omnipresent': 'সৰ্বব্যাপী', 'omniscient': 'সৰ্বজ্ঞ',
    'omnivore': 'সৰ্বভোজী', 'oncologist': 'কৰ্কটৰোগ বিশেষজ্ঞ',
    'ophidiophobia': 'সাপৰ ভয়', 'optician': 'চশ্মা নিৰ্মাতা', 'orchard': 'ফলৰ বাৰী',
    'orchestra': 'বাদ্যবাদক দল', 'ornithologist': 'পক্ষী বিশেষজ্ঞ',
    'ornithology': 'পক্ষীবিদ্যা', 'orphanage': 'অনাথাশ্ৰম',
    'orthopaedist': 'অস্থিৰোগ বিশেষজ্ঞ', 'pack': 'হুণ্ডাৰ জাক',
    'paediatrician': 'শিশুৰোগ বিশেষজ্ঞ', 'painter': 'ৰং কৰা কৰ্মী',
    'palaeontologist': 'জীৱাশ্ম বিশেষজ্ঞ', 'palindrome': 'দুইফালৰপৰা একে পঢ়া শব্দ',
    'panel': 'বিশেষজ্ঞৰ দল', 'patriarchy': 'পিতৃশাসিত শাসন', 'patriot': 'দেশপ্ৰেমী',
    'pedestrian': 'পদচাৰী', 'pharmacist': 'ঔষধ প্ৰস্তুতকাৰী',
    'philanthropist': 'মনুষ্যপ্ৰেমী', 'philologist': 'ভাষা বিশেষজ্ঞ',
    'philology': 'ভাষাবিদ্যা', 'pilgrim': 'তীৰ্থযাত্ৰী', 'pilot': 'বিমান চালক',
    'playwright': 'নাট্যকাৰ', 'plumber': 'নল মেৰামতি কৰা ব্যক্তি',
    'plutocracy': 'ধনিকশ্ৰেণীৰ শাসন', 'poet': 'কবি', 'polyglot': 'বহুভাষী',
    'potter': 'কুম্ভকাৰ', 'pride': 'সিংহৰ দল', 'procession': 'শোভাযাত্ৰা',
    'psychologist': 'মনোবিজ্ঞানী', 'psychology': 'মনোবিজ্ঞান', 'pyrophobia': 'অগ্নিৰ ভয়',
    'range': 'পৰ্বতশ্ৰেণী', 'recluse': 'নিৰ্জনবাসী', 'reporter': 'সংবাদদাতা',
    'rodenticide': 'ইন্দুৰনাশক', 'sailor': 'নাবিক', 'school': 'মাছৰ দল',
    'sedative': 'নিদ্ৰাকাৰী ঔষধ', 'seismologist': 'ভূমিকম্প বিশেষজ্ঞ',
    'sericulture': 'ৰেশমপোকা পালন', 'soldier': 'সৈনিক', 'soliloquy': 'আত্মগত ভাষণ',
    'sonnet': 'চৈৰ্দশ পদ্যৰ কবিতা', 'studio': 'চলচ্চিত্ৰ ষ্টুডিঅ',
    'surgeon': 'শল্যচিকিৎসক', 'swarm': 'মৌমাখিৰ জাক', 'synonym': 'সমাৰ্থক শব্দ',
    'tea factory': 'চাহ প্ৰস্তুত কৰা কাৰখানা', 'team': 'খেলুৱৈৰ দল',
    'theatre': 'নাট্যশালা', 'theist': 'আস্তিক', 'theocracy': 'ধৰ্মীয় নেতাৰ শাসন',
    'thesaurus': 'সমাৰ্থক শব্দকোষ', 'traitor': 'দেশদ্ৰোহী', 'troupe': 'নৰ্তক দল',
    'utopia': 'আদৰ্শ কল্পিত সমাজ', 'vault': 'সুৰক্ষিত কক্ষ', 'vegan': 'কেৱল উদ্ভিদজাত খাদ্য খোৱা',
    'vegetarian': 'আমিষ নোখোৱা', 'veterinarian': 'পশুচিকিৎসক', 'vineyard': 'দ্ৰাক্ষাবাৰী',
    'watchmaker': 'ঘড়ি মেৰামতি কৰা ব্যক্তি', 'winery': 'ৱাইন তৈয়াৰ কৰা ঠাই',
    'xenophobia': 'অপৰিচিত লোকৰ ভয়', 'zoo': 'চিৰিঘৰ', 'zoologist': 'জন্তু বিশেষজ্ঞ',
    'zoology': 'জন্তুবিদ্যা',
    # the words that appear only as distractors in the first twenty rows
    'altruist': 'পৰোপকাৰী', 'anarchy': 'অৰাজকতা', 'ancestor': 'পূৰ্বপুৰুষ',
    'anonymous': 'নামহীন', 'archive': 'অভিলেখাগাৰ', 'astrologer': 'জ্যোতিষী',
    'biologist': 'জীৱবিজ্ঞানী', 'broker': 'দালাল', 'casualty': 'দুৰ্ঘটনাগ্ৰস্ত',
    'creditor': 'ঋণদাতা', 'cynic': 'মানুহৰ সৎতাত সন্দেহ কৰা ব্যক্তি', 'debate': 'বিতৰ্ক',
    'diary': 'দিনপঞ্জী', 'edition': 'সংস্কৰণ', 'exile': 'নিৰ্বাসিত',
    'expert': 'বিশেষজ্ঞ', 'fanatic': 'উগ্ৰ সমৰ্থক', 'gallery': 'চিত্ৰশালা',
    'gourmet': 'খাদ্যৰসিক', 'history': 'ইতিহাস', 'humanitarian': 'মানৱতাবাদী',
    'invalid': 'অক্ষম', 'investor': 'বিনিয়োগকাৰী', 'lecture': 'বক্তৃতা',
    'manuscript': 'পাণ্ডুলিপি', 'master': 'ওস্তাদ', 'museum': 'সংগ্ৰহালয়',
    'oration': 'ভাষণ', 'patient': 'ৰোগী', 'pediatrician': 'শিশু চিকিৎসক',
    'predecessor': 'পূৰ্বৱৰ্তী', 'publisher': 'প্ৰকাশক', 'reader': 'পঢ়ুৱৈ',
    'republic': 'গণৰাজ্য', 'sermon': 'ধৰ্মীয় উপদেশ', 'stable': 'অশ্বশালা',
    'stoic': 'দুখ নীৰৱে সহ্য কৰা ব্যক্তি', 'successor': 'উত্তৰাধিকাৰী',
    'tourist': 'পৰ্যটক', 'veteran': 'অভিজ্ঞ পুৰণি কৰ্মী',
}

EN_EXTRA = {
    'altruist': 'one who lives for others', 'anarchy': 'absence of government',
    'ancestor': 'a person from whom one is descended', 'anonymous': 'a work with no known author',
    'archive': 'a place where records are kept', 'astrologer': 'one who foretells the future from the stars',
    'biologist': 'one who studies living things', 'broker': 'one who buys and sells for others',
    'casualty': 'a person hurt in an accident', 'creditor': 'one to whom money is owed',
    'cynic': 'one who doubts the sincerity of others', 'debate': 'a formal discussion of two sides',
    'diary': "a daily record of one's own days", 'edition': 'one printing of a book',
    'exile': 'a person forced to live away from home', 'expert': 'a person with special skill',
    'fanatic': 'a person with extreme zeal', 'gallery': 'a place where pictures are shown',
    'gourmet': 'a lover of good food', 'history': 'a record of past events',
    'humanitarian': 'one who works for human welfare', 'invalid': 'a person disabled by illness',
    'investor': 'one who puts money into a business', 'lecture': 'a talk given to teach',
    'manuscript': 'a book written by hand', 'master': 'a person of great skill',
    'museum': 'a place where old objects are kept', 'oration': 'a formal speech',
    'patient': 'a person under treatment', 'pediatrician': 'one who treats children',
    'predecessor': 'one who held the post before', 'publisher': 'one who prints and issues books',
    'reader': 'one who reads', 'republic': 'a state with an elected head',
    'sermon': 'a religious talk', 'stable': 'a place where horses are kept',
    'stoic': 'one who bears pain without complaint', 'successor': 'one who comes after in a post',
    'tourist': 'one who travels for pleasure', 'veteran': 'one who has long experience',
}

# rows where a second option also fits the definition
SWAP = {
    128: ('colony', 'fleet'),
    190: ('vegan', 'carnivore'),
    195: ('vault', 'orchard'),
}


def lower_first(text):
    return text[:1].lower() + text[1:] if text else text


def definition(stem):
    m = re.search(r'one word for: (.+?)\s*$', stem)
    text = m.group(1) if m else stem
    text = text.rstrip('.').rstrip(':')
    text = re.sub(r'\s+is an$|\s+is a$|\s+is called a$|\s+is called an$|\s+is$', '', text)
    return lower_first(text.strip())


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
            w = o['en'].strip().lower()
            if w in AS:
                o['as'] = AS[w]
            elif not o['as'].strip() or o['as'].strip() == o['en'].strip():
                missing.append(o['en'])
    if missing:
        print('no Assamese meaning for:', sorted(set(missing))[:12])
        raise SystemExit(1)

    # every option now carries its Assamese meaning, so the explanations read from the filled rows
    eff = {}
    for q in qs:
        for o in q['options']:
            eff.setdefault(o['en'].strip().lower(), o['as'].strip())

    gloss = {}
    for q in qs:
        k = q['options'][q['correct']]['en'].strip().lower()
        m = re.search(r'one word for: (.+?)\s*$', q['q']['en'])
        gloss[k] = (m.group(1).rstrip('.') if m else q['q']['en'].rstrip(':').strip())
    for k, v in EN_EXTRA.items():
        gloss.setdefault(k, v)

    for q in qs:
        defn = definition(q['q']['en'])
        key = q['options'][q['correct']]['en'].strip()
        kw = key.lower()
        d = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en_parts = ', '.join(f"'{w}' is {lower_first(gloss[w.lower()])}" for w in d[:-1])
        en_parts += f" and '{d[-1]}' is {lower_first(gloss[d[-1].lower()])}"
        as_parts = ', '.join(f"'{w}' মানে {eff[w.lower()]}" for w in d[:-1])
        as_parts += f" আৰু '{d[-1]}' মানে {eff[d[-1].lower()]}"
        en = (f"The definition asked for is {defn}, and '{key}' is the one word for it. The other three "
              f"options name something else: {en_parts}. None of them describes what the stem asks for. "
              f"Check: '{defn}' is {key.lower()}.")
        as_ = (f"বিচৰা অৰ্থটো হ'ল {eff[kw]}, যাৰ বাবে এটা শব্দ '{key}'। বাকী তিনিওটা বিকল্পই বেলেগ বস্তু "
               f"বুজায়: {as_parts}। সিহঁতৰ এটাওৱে প্ৰশ্নত বৰ্ণনা কৰা বস্তুটোৰ নাম নহয়। "
               f"পৰীক্ষা: {eff[kw]} -> {key}।")
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed and rewrote {len(qs)} rows, replaced {len(SWAP)} ambiguous options')


if __name__ == '__main__':
    main()

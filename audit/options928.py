#!/usr/bin/env python3
"""Batch 928 structural pass: gloss the Assamese side of every option, and repair the two stems the A rule flags."""
import json
import re

P = 'data/exams/adre-grade-4/general-english/grammar/parts-of-speech/question-001.json'
ASSAMESE = re.compile(r'[\u0980-\u09FF]')

GLOSS = {
    # parts of speech
    'Noun': 'বিশেষ্য', 'Adjective': 'বিশেষণ', 'Adverb': 'ক্ৰিয়া-বিশেষণ', 'Verb': 'ক্ৰিয়া',
    'Pronoun': 'সৰ্বনাম', 'Preposition': 'পদান্বয়ী অব্যয়', 'Conjunction': 'সংযোগী অব্যয়',
    'Interjection': 'আবেগসূচক অব্যয়',
    'Proper Noun': 'ব্যক্তিবাচক বিশেষ্য', 'Common Noun': 'জাতিবাচক বিশেষ্য',
    'Collective Noun': 'সমষ্টিবাচক বিশেষ্য', 'Abstract Noun': 'গুণবাচক বিশেষ্য',
    'Material Noun': 'বস্তুবাচক বিশেষ্য',
    'Personal Pronoun': 'ব্যক্তিবাচক সৰ্বনাম', 'Possessive Pronoun': 'অধিকাৰবাচক সৰ্বনাম',
    'Reflexive Pronoun': 'আত্মবাচক সৰ্বনাম', 'Demonstrative Pronoun': 'নিৰ্দেশক সৰ্বনাম',
    'Interrogative Pronoun': 'প্ৰশ্নবাচক সৰ্বনাম', 'Relative Pronoun': 'সম্বন্ধবাচক সৰ্বনাম',
    'Indefinite Pronoun': 'অনিৰ্দিষ্ট সৰ্বনাম',
    'Adjective of Quality': 'গুণবাচক বিশেষণ', 'Adjective of Quantity': 'পৰিমাণবাচক বিশেষণ',
    'Adjective of Number': 'সংখ্যাবাচক বিশেষণ', 'Demonstrative Adjective': 'নিৰ্দেশক বিশেষণ',
    'Possessive Adjective': 'অধিকাৰবাচক বিশেষণ', 'Interrogative Adjective': 'প্ৰশ্নবাচক বিশেষণ',
    'Adverb of Manner': 'ধৰণবাচক ক্ৰিয়া-বিশেষণ', 'Adverb of Time': 'সময়বাচক ক্ৰিয়া-বিশেষণ',
    'Adverb of Place': 'স্থানবাচক ক্ৰিয়া-বিশেষণ', 'Adverb of Frequency': 'পুনৰাবৃত্তিবাচক ক্ৰিয়া-বিশেষণ',
    'Adverb of Degree': 'মাত্ৰাবাচক ক্ৰিয়া-বিশেষণ',
    # single words used as options
    'and': 'আৰু', 'but': 'কিন্তু', 'because': 'কাৰণ', 'or': 'বা', 'so': 'সেয়ে', 'nor': 'নহয়',
    'Although': 'যদিও', 'though': 'যদিও', 'until': 'লৈকে', 'after': 'পিছত',
    'in': 'ভিতৰত', 'on': 'ওপৰত', 'at': 'ত', 'of': 'ৰ', 'for': 'বাবে', 'from': 'পৰা',
    'with': 'সৈতে', 'by': 'দ্বাৰা', 'about': 'বিষয়ে', 'beside': 'কাষত', 'to': 'লৈ',
    'a': 'এটা (ব্যঞ্জন ধ্বনিৰ আগত)', 'an': 'এটা (স্বৰধ্বনিৰ আগত)', 'the': 'নিৰ্দিষ্ট আৰ্টিকল',
    'no article': 'কোনো article নহয়',
    'mine': 'মোৰটো', 'my': 'মোৰ', 'me': 'মোক', 'I': 'মই', 'He': 'তেওঁ', 'Him': 'তেওঁক',
    'Himself': 'নিজে', 'His': 'তেওঁৰ', 'She': 'তাই', 'We': 'আমি', 'What': 'কি',
    'Neither': 'দুয়োটাৰ কোনো এটাও নহয়', 'None': 'একো নহয়', 'Hurrah': 'হুৰবে (আনন্দ)',
    'Oh': 'অ’হ (আচৰিত)', 'Rina': 'ৰিনা (ব্যক্তিৰ নাম)',
    'Give': 'দিয়া', 'book': 'কিতাপ', 'bought': 'কিনিছিল', 'boy': 'ল’ৰা', 'boys': 'ল’ৰাবোৰ',
    'brave': 'সাহসী', 'came': 'আহিছিল', 'cat': 'মেকুৰী', 'child': 'শিশু',
    'continued': 'অব্যাহত ৰাখিছিল', 'dog': 'কুকুৰ', 'dress': 'পোছাক', 'east': 'পূৱ',
    'match': 'খেল', 'neatly': 'পৰিপাটিকৈ', 'new': 'নতুন', 'pen': 'কলম', 'pity': 'কৰুণা',
    'present': 'উপস্থিত', 'put': 'ৰাখিছিল', 'rain': 'বৰষুণ', 'ran': 'দৌৰিছিল', 'red': 'ৰঙা',
    'rises': 'উদয় হয়', 'saved': 'ৰক্ষা কৰিছিল', 'stopped': 'বন্ধ হৈছিল', 'sun': 'সূৰ্য',
    'table': 'মেজ', 'tired': 'ভাগৰুৱা', 'waited': 'অপেক্ষা কৰিছিল', 'was': 'আছিল',
    'won': 'জিকিছিল', 'working': 'কাম কৰি', 'writes': 'লিখে', 'answers': 'উত্তৰবোৰ',
}


def main():
    rows = json.load(open(P, encoding='utf8'))
    glossed = 0
    for row in rows:
        for opt in row['options']:
            as_text = opt['as'].strip()
            if ASSAMESE.search(as_text):
                continue
            gloss = GLOSS.get(as_text) or GLOSS.get(opt['en'].strip())
            if gloss:
                opt['as'] = f'{as_text} — {gloss}'
                glossed += 1
    # A rule: row 132 needs every option to be a word of its own sentence, so the answer is a selection
    rows[132]['q']['en'] = ("Which word in the sentence 'She writes her answers neatly' is an adverb?")
    rows[132]['q']['as'] = ("‘She writes her answers neatly’ বাক্যটোত কোন শব্দটো ক্ৰিয়া-বিশেষণ?")
    for opt in rows[132]['options']:
        if opt['en'].strip() == 'None':
            opt['en'], opt['as'] = 'answers', 'answers — উত্তৰবোৰ'
    # A rule: the preposition template carried the answer word "with"
    rows[156]['q']['en'] = 'Choose the correct preposition: He is busy ___ his work.'
    rows[156]['q']['as'] = 'শুদ্ধ পদান্বয়ী অব্যয় বাছি লওক: He is busy ___ his work.'
    # "Hurry!" is an imperative verb as often as an interjection, so the row moves to an unambiguous one
    rows[30]['q']['en'] = ("Identify the part of speech of the word 'Ouch' in the sentence: Ouch! That hurts badly.")
    rows[30]['q']['as'] = ("‘Ouch’ শব্দটোৰ পদ নিৰ্ণয় কৰক: Ouch! That hurts badly.")
    for opt in rows[30]['options']:
        if opt['en'].strip() == 'Hurry':
            opt['en'], opt['as'] = 'Ouch', 'Ouch — আয় (বিষৰ অনুভৱ)'
    open(P, 'w', encoding='utf8').write(json.dumps(rows, indent=2, ensure_ascii=False) + '\n')
    print(f'{glossed} Assamese options glossed; rows 30, 132, 156 repaired')


if __name__ == '__main__':
    main()

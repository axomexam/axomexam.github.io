"""Batch 1166: the Assamese of each preposition, conjunction and verb form that appears as an option."""

PREP = {
 'about': 'বিষয়ে', 'above': 'ওপৰত (স্পৰ্শ নকৰাকৈ)', 'across': 'এফালৰ পৰা সেফাললৈ', 'against': 'বিৰুদ্ধে / খুন্দা খাই',
 'along': 'কাষেদি', 'among': 'অনেকৰ মাজত', 'around': 'চাৰিওফালে', 'at': 'নিৰ্দিষ্ট ঠাই বা সময়ত',
 'behind': 'পিছফালে', 'below': 'তলত', 'beside': 'কাষত', 'between': 'দুইৰ মাজত', 'by': 'কাষেদি / দ্বাৰা',
 'despite': 'সত্ত্বেও', 'down': 'তললৈ', 'during': 'সময়ত', 'except': 'বাহিৰে', 'for': 'বাবে / সময় ধৰি',
 'from': 'পৰা', 'in': 'ভিতৰত / ক্ষেত্ৰত', 'into': 'ভিতৰলৈ', 'near': 'ওচৰত', 'of': 'ৰ / সম্পৰ্কত',
 'off': 'পৰা (আঁতৰি)', 'on': 'ওপৰত / নিৰ্দিষ্ট দিনত', 'onto': 'ওপৰলৈ', 'out of': 'পৰা (বাহিৰলৈ)',
 'over': 'ওপৰেদি / গোটেই', 'since': 'পৰা (নিৰ্দিষ্ট সময়ৰ পৰা)', 'through': 'মাজেদি', 'to': 'লৈ / প্ৰতি',
 'towards': 'ফালে', 'under': 'তলত', 'until': 'নহালৈকে', 'up': 'ওপৰলৈ', 'with': 'সৈতে',
 'without': 'বিনা / নকৰাকৈ',
}

CONJ = {
 'and': 'আৰু (যোগ)', 'but': 'কিন্তু (বিৰোধ)', 'or': 'বা (বাছনি)', 'so': 'সেয়ে (ফল)',
 'although': 'যদিও (দন্দ্ব)', 'if': 'যদি (চৰ্ত)', 'unless': 'যদি নহয়', 'until': 'নহালৈকে',
}

ARTICLE = {'A': 'এটা (ব্যঞ্জনধ্বনিৰ আগত)', 'An': 'এটা (স্বৰধ্বনিৰ আগত)', 'The': 'নিৰ্দিষ্ট বস্তুৰ সৈতে',
           'No article': 'কোনো article নাই'}

VERB = {'are': 'আছে (বহুবচন বৰ্তমান)', 'were': 'আছিল (বহুবচন অতীত)',
        'has been': 'আছে (একবচন, since ৰ সৈতে)', 'have been': 'আছে (বহুবচন, since ৰ সৈতে)',
        'meet': 'লগ পাওঁ (বৰ্তমান)', 'met': 'লগ পাইছিলো (অতীত)',
        'will meet': 'লগ পাম (ভৱিষ্যৎ)', 'have met': 'লগ পাইছো (পূৰ্ণ বৰ্তমান)'}


def gloss(text):
    for table in (PREP, CONJ, ARTICLE, VERB):
        if text in table:
            return table[text]
    return None

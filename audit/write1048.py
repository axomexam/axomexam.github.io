"""Batch 1048: Assamese options and explanations for the articles bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-english/grammar/articles/question-001.json')
AS_OPT = {
 'a': 'a — এটা/এখন (ব্যঞ্জনধ্বনিৰ আগত)',
 'an': 'an — এটা/এখন (স্বৰধ্বনিৰ আগত)',
 'the': 'the — নিৰ্দিষ্ট',
 'no article': 'কোনো article নালাগে',
}
SPECIAL = {
 'university': ('the letter u sounds like "yu", a consonant', 'u ৰ উচ্চাৰণ "yu", অৰ্থাৎ ব্যঞ্জনধ্বনি'),
 'European': ('"Eu" sounds like "yu", a consonant', '"Eu" ৰ উচ্চাৰণ "yu", ব্যঞ্জনধ্বনি'),
 'one-rupee': ('"one" begins with the /w/ sound', '"one" ৰ আৰম্ভণি /w/ ধ্বনি'),
 'hour': ('the h in hour is silent, so the sound is a vowel', 'hour ত h নীৰৱ, ধ্বনি স্বৰ'),
 'honest': ('the h in honest is silent, so the sound is a vowel', 'honest ত h নীৰৱ, ধ্বনি স্বৰ'),
 'honest answer': ('the h in honest is silent, so the sound is a vowel', 'honest ত h নীৰৱ, ধ্বনি স্বৰ'),
 'heir': ('the h in heir is silent, so the sound is a vowel', 'heir ত h নীৰৱ, ধ্বনি স্বৰ'),
 'honour': ('the h in honour is silent, so the sound is a vowel', 'honour ত h নীৰৱ, ধ্বনি স্বৰ'),
 'honourable': ('the h in honourable is silent, so the sound is a vowel', 'honourable ত h নীৰৱ, ধ্বনি স্বৰ'),
 'MP': ('M is read "em", which starts with a vowel sound', 'M ৰ নাম "em", স্বৰধ্বনিৰে আৰম্ভ'),
 'MLA': ('M is read "em", which starts with a vowel sound', 'M ৰ নাম "em", স্বৰধ্বনিৰে আৰম্ভ'),
 'FIR': ('F is read "ef", which starts with a vowel sound', 'F ৰ নাম "ef", স্বৰধ্বনিৰে আৰম্ভ'),
 'SMS': ('S is read "es", which starts with a vowel sound', 'S ৰ নাম "es", স্বৰধ্বনিৰে আৰম্ভ'),
 'UNESCO': ('U is read "yu" here, a consonant sound', 'U ইয়াত "yu", ব্যঞ্জনধ্বনি'),
 'UN': ('U is read "yu" here, a consonant sound', 'U ইয়াত "yu", ব্যঞ্জনধ্বনি'),
}
KIND = {}
for r in list(range(0, 6)) + list(range(12, 18)) + [61, 63, 65, 73, 75, 77, 78, 79, 80, 83]:
    KIND[r] = 'an'
for r in list(range(6, 12)) + [60, 62, 64, 72, 74, 76, 81, 82]:
    KIND[r] = 'a'
for r in range(18, 24):
    KIND[r] = 'unique'
for r in list(range(24, 30)) + list(range(66, 72)):
    KIND[r] = 'super'
for r in list(range(30, 36)) + list(range(96, 102)):
    KIND[r] = 'geo'
for r in range(36, 42):
    KIND[r] = 'country'
for r in range(42, 48):
    KIND[r] = 'meal'
for r in range(48, 54):
    KIND[r] = 'lang'
for r in range(54, 60):
    KIND[r] = 'inst'
KIND[84] = KIND[86] = KIND[88] = 'part_of_day_the'
KIND[85] = KIND[87] = KIND[89] = 'part_of_day_zero'
for r in range(90, 96):
    KIND[r] = 'adjnoun'
for r in range(102, 108):
    KIND[r] = 'paper'
for r in range(108, 114):
    KIND[r] = 'monument'
for r in range(114, 120):
    KIND[r] = 'abstract'

REASON = {
 'an': ('a vowel sound opens the word, so the indefinite article takes its "an" form',
        'শব্দটো স্বৰধ্বনিৰে আৰম্ভ হয়, সেয়ে indefinite article ৰ "an" ৰূপ লাগে'),
 'a': ('a consonant sound opens the word, so the indefinite article keeps its "a" form',
       'শব্দটো ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়, সেয়ে indefinite article ৰ "a" ৰূপ থাকে'),
 'unique': ('the noun names something one of a kind, so it takes the definite article',
            'বিশেষ্যটো একমাত্ৰ, সেয়ে নিৰ্দিষ্ট article লাগে'),
 'super': ('the ordinal or superlative marks one definite item out of a set, which takes "the"',
           'ordinal বা superlative এ এটা নিৰ্দিষ্ট বস্তু দেখুৱায়, সেয়ে "the" লাগে'),
 'geo': ('names of rivers, ranges, seas and deserts take the definite article',
         'নদী, পৰ্বতমালা, সাগৰ আৰু মৰুভূমিৰ নামত নিৰ্দিষ্ট article লাগে'),
 'country': ('a plain country name carries no article',
             'দেশৰ সাধাৰণ নামত কোনো article নালাগে'),
 'meal': ('the name of a meal taken in the ordinary way carries no article',
          'সাধাৰণভাৱে খোৱা আহাৰৰ নামত কোনো article নালাগে'),
 'lang': ('the name of a language carries no article',
          'ভাষাৰ নামত কোনো article নালাগে'),
 'inst': ('the name of a musical instrument after "play" takes "the"',
          '"play" ৰ পিছত বাদ্যযন্ত্ৰৰ নামত "the" লাগে'),
 'part_of_day_the': ('the phrase "in the morning, afternoon, evening" keeps the definite article',
                     '"in the morning/afternoon/evening" ত নিৰ্দিষ্ট article থাকে'),
 'part_of_day_zero': ('the fixed phrases "at night, at noon, at midnight" carry no article',
                      '"at night, at noon, at midnight" ত কোনো article নালাগে'),
 'adjnoun': ('an adjective used as a plural noun for a group takes "the"',
             'গোট বুজোৱা plural noun হিচাপে ব্যৱহৃত adjective ৰ আগত "the" লাগে'),
 'paper': ('the name of a newspaper takes the definite article',
           'বাতৰি কাকতৰ নামত নিৰ্দিষ্ট article লাগে'),
 'monument': ('the name of a famous building or monument takes the definite article',
              'বিখ্যাত ভৱন বা স্মৃতিসৌধৰ নামত নিৰ্দিষ্ট article লাগে'),
 'abstract': ('an abstract quality used in a general sense carries no article',
              'সাধাৰণ অৰ্থত ব্যৱহৃত গুণবাচক বিশেষ্যই article নলয়'),
}
WRONG = {
 'an': ('"a" would break the vowel rule, "the" would claim a definite thing the sentence never set up, and '
        '"no article" leaves a singular count noun bare',
        '"a" স্বৰধ্বনিৰ নিয়ম ভাঙে, "the" নিৰ্দিষ্টতা দাবী কৰে যি বাক্যত নাই, "no article" ত একবচন বিশেষ্য খালি থাকে'),
 'a': ('"an" would break the consonant rule, "the" would claim a definite thing the sentence never set up, and '
       '"no article" leaves a singular count noun bare',
       '"an" ব্যঞ্জনধ্বনিৰ নিয়ম ভাঙে, "the" নিৰ্দিষ্টতা দাবী কৰে যি বাক্যত নাই, "no article" ত একবচন বিশেষ্য খালি থাকে'),
 'country': ('"a" or "an" would treat the country as one of many, and "the" is reserved for names like the '
             'United States or the Netherlands',
             '"a/an" ত দেশবোৰৰ এটা বুলি ধৰা হয়, "the" কেৱল the United States ধৰণৰ নামত'),
 'meal': ('"a" or "an" would count the meal as one item, and "the" would point to one particular meal',
          '"a/an" ত আহাৰ এটা বস্তু হিচাপে গণনা হয়, "the" এ এটা নিৰ্দিষ্ট আহাৰলৈ আঙুলিয়ায়'),
 'lang': ('"a" or "an" would make the language a countable item, and "the" would single out one variety',
          '"a/an" ত ভাষা গণনাযোগ্য হয়, "the" এ এটা নিৰ্দিষ্ট ৰূপলৈ আঙুলিয়ায়'),
 'part_of_day_zero': ('"the" would turn the fixed phrase into a definite one, and "a" or "an" would count the '
                      'time as an object',
                      '"the" এ স্থিৰ বাক্যাংশ নিৰ্দিষ্ট কৰি দিয়ে, "a/an" এ সময়ক বস্তু হিচাপে গণে'),
}
WRONG['abstract'] = ('"a" or "an" would count the quality as one object, and "the" would point to one '
                    'particular instance of it',
                    '"a/an" এ গুণটো এটা বস্তু হিচাপে গণে, "the" এ ইয়াৰ এটা নিৰ্দিষ্ট উদাহৰণলৈ আঙুলিয়ায়')
DEFAULT_WRONG = ('"a" or "an" would leave the reference indefinite, and "no article" would drop a definite '
                 'marker the sentence needs',
                 '"a/an" এ নিৰ্দিষ্টতা নাথাকে, "no article" এ বাক্যৰ প্ৰয়োজনীয় নিৰ্দিষ্ট চিহ্ন নোহোৱা হয়')


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        sent = re.search(r'"(.+)"', q['q']['en']).group(1)
        for o in q['options']:
            o['as'] = AS_OPT[o['en']]
        word = sent.split('___', 1)[1].strip().split()[0].strip('.,!?')
        filled = sent.replace('___', key if key != 'no article' else '').replace('  ', ' ')
        kind = KIND[i]
        if kind in ('an', 'a') and word in SPECIAL:
            en_r, as_r = SPECIAL[word]
        else:
            en_r, as_r = REASON[kind]
        w_en, w_as = WRONG.get(kind, DEFAULT_WRONG)
        q['explanation'] = {
            'en': ('In "%s" the noun "%s" decides it: %s, so %s. %s. Check: "%s"' %
                   (sent, word, en_r,
                    'no article is needed' if key == 'no article' else 'the blank takes "%s"' % key,
                    w_en, filled.strip()[:1].upper() + filled.strip()[1:])),
            'as': ('"%s" বাক্যটোত "%s" ৰ কাৰণেই সিদ্ধান্ত: %s, সেয়ে %s. %s. পৰীক্ষা: "%s"' %
                   (sent, word, as_r,
                    'কোনো article নালাগে' if key == 'no article' else '"%s" লাগে' % key,
                    w_as, filled.strip()[:1].upper() + filled.strip()[1:])),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()

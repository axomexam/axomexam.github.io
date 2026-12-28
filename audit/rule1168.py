"""Batch 1168: name the error in each sentence-correction row and the rule it breaks."""
import difflib
import re

PREPS = {'in', 'on', 'at', 'of', 'for', 'with', 'to', 'from', 'about', 'than', 'then', 'into', 'over', 'by',
         'between', 'among', 'at', 'during', 'without', 'despite'}
COMPARE = {'more', 'most', 'taller', 'tallest', 'better', 'best', 'elder', 'eldest', 'wiser', 'worse', 'worst',
           'faster', 'stronger', 'fewer', 'less', 'than', 'then', 'intelligent', 'beautiful', 'easy', 'easiest'}
NEGATIVE = {'nothing', 'anything', 'nobody', 'anybody', 'nowhere', 'anywhere', 'no', 'any'}
PRONOUN = {'him': 'he', 'her': 'she', 'us': 'we', 'them': 'they', 'my': 'mine', 'your': 'yours', 'their': 'theirs',
           'i': 'me', 'me': 'i'}
PARTICIPLE = {('went', 'gone'), ('saw', 'seen'), ('broke', 'broken'), ('took', 'taken'), ('leave', 'left'),
              ('finish', 'finished'), ('write', 'writing'), ('go', 'going'), ('plays', 'play'), ('play', 'plays')}
CORRELATIVE = ('neither', 'either', 'both', 'no sooner', 'hardly', 'scarcely', 'although', 'though', 'because')
ORDER = ('always', 'often', 'never', 'already', 'just', 'still', 'both')

T = {
 'article': ('the article depends on the sound that follows it — “an” before a vowel sound and “a” before a consonant '
             'sound, and “university” or “European” begin with a consonant sound even though they are written with a vowel',
             'article শব্দৰ ধ্বনিৰ ওপৰত নিৰ্ভৰ কৰে — স্বৰধ্বনিৰ আগত “an”, ব্যঞ্জনধ্বনিৰ আগত “a”; “university” আৰু “European” '
             'লিখোতে স্বৰবৰ্ণেৰে আৰম্ভ হ’লেও ধ্বনি ব্যঞ্জন, সেয়ে “a”'),
 'quantity': ('“many” and “fewer” go with things we can count, while “much” and “less” go with things we cannot count',
              '“many” আৰু “fewer” গণনাযোগ্য বস্তুৰ সৈতে, “much” আৰু “less” অগণনীয় বস্তুৰ সৈতে ব্যৱহাৰ হয়'),
 'compare': ('one comparison takes one marker only — “more” or “-er”, never both — and “than” is the word for comparison, '
             'while “then” belongs to time; of two things we use the comparative, and of more than two the superlative',
             'এটা তুলনাত এটা চিহ্নই লাগে — “more” বা “-er”, দুয়ো একেলগে নহয়; তুলনাত “than” আৰু সময়ত “then”; দুটাত '
             'তুলনাত্মক আৰু দুটাতকৈ বেছিত অতিশয়ত্মক ৰূপ হয়'),
 'negative': ('English allows only one negative in a clause, so after “not” or “never” the word becomes “anything”, '
              '“anybody” or “anywhere”',
              'ইংৰাজীত এটা উপবাক্যত এটাহে নঞৰ্থক শব্দ থাকিব পাৰে, সেয়ে “not” বা “never” ৰ পিছত “anything”, “anybody” '
              'বা “anywhere” হয়'),
 'pronoun': ('a pronoun that stands as the subject takes its subject form (he, she, we, they), and a possessive pronoun '
             'that stands alone takes mine, yours or theirs',
             'কৰ্তা হিচাপে থকা সৰ্বনামে কৰ্তৃ ৰূপ (he, she, we, they) লয়, আৰু অকলে থকা অধিকাৰসূচক সৰ্বনামে mine, '
             'yours, theirs লয়'),
 'verbform': ('after “has”, “have” or “had” the verb takes its past participle, after “is”, “am” or “are” it takes the '
              '-ing form, and after “did”, “do” or “does” it takes the base form, never the past form',
              '“has”, “have”, “had” ৰ পিছত পূৰ্ণ কৃদন্ত, “is”, “am”, “are” ৰ পিছত -ing ৰূপ, আৰু “did”, “do”, “does” ৰ পিছত '
              'মূল ৰূপ আহে, অতীত ৰূপ কেতিয়াও নহয়'),
 'agreement': ('the verb agrees with its subject — a singular subject takes the -s form and a plural subject the base '
               'form, and “each”, “neither … nor” and “either … or” follow their nearest subject',
               'ক্ৰিয়া কৰ্তাৰ সৈতে মিলে — একবচন কৰ্তাই -s ৰূপ আৰু বহুবচন কৰ্তাই মূল ৰূপ লয়; “each”, “neither … nor” আৰু '
               '“either … or” তেওঁলোকৰ নিকটৱৰ্তী কৰ্তাক অনুসৰণ কৰে'),
 'preposition': ('the adjective or verb of the sentence takes this fixed preposition and no other',
                 'বাক্যৰ বিশেষণ বা ক্ৰিয়াই এই নিৰ্দিষ্ট পদান্বয়ী অব্যয় লয়, আন নালাগে'),
 'order': ('an adverb of frequency or a focusing word sits after the auxiliary and before the main verb',
           'ঘনত্বসূচক ক্ৰিয়া-বিশেষণ বা গুৰুত্বসূচক শব্দই সহায়ক ক্ৰিয়াৰ পিছত আৰু মূল ক্ৰিয়াৰ আগত থাকে'),
 'correlative': ('the two halves of a correlative pair are fixed — although with a single clause, because with a single '
                 'clause, no sooner … than, hardly … when, scarcely … when',
                 'সংযোগী যোৰবোৰ স্থিৰ — although ৰ লগত এটাই উপবাক্য, because ৰ লগত এটাই উপবাক্য, no sooner … than, '
                 'hardly … when, scarcely … when'),
}


def words(s):
    return re.findall(r"[A-Za-z']+", s)


def diff_pairs(a, b):
    aa, bb = words(a), words(b)
    pairs = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, aa, bb).get_opcodes():
        if tag != 'equal':
            pairs.append((' '.join(aa[i1:i2]), ' '.join(bb[j1:j2])))
    return pairs


def category(src, key):
    pairs = diff_pairs(src, key) if src else []
    tokens = set()
    for a, b in pairs:
        tokens.update(a.lower().split())
        tokens.update(b.lower().split())
    low = (src + ' ' + key).lower()
    forms = {'went', 'gone', 'saw', 'seen', 'broke', 'broken', 'took', 'taken', 'leave', 'left', 'finish', 'finished',
             'write', 'writing', 'go', 'going', 'plays', 'play', 'goes', 'is', 'are', 'has', 'have', 'was', 'were'}
    if tokens & {'a', 'an'}:
        return 'article'
    if any(k in low for k in ('no sooner', 'hardly', 'scarcely', 'although', 'though', 'because', 'neither',
                              'either', 'both')):
        return 'correlative'
    if tokens & NEGATIVE and ('not' in low or 'never' in low or 'no ' in low):
        return 'negative'
    if tokens & set(PRONOUN):
        return 'pronoun'
    if tokens & {'much', 'many', 'less', 'fewer'}:
        return 'quantity'
    if tokens & COMPARE:
        return 'compare'
    if tokens and tokens <= set(ORDER) | {'is', 'are', 'has', 'have', 'was', 'were'}:
        return 'order'
    if tokens & forms and any(a in low for a in (' has ', ' have ', ' had ', ' is ', ' are ', ' was ', ' were ',
                                                 ' did ', ' do ', ' does ')):
        return 'verbform'
    if tokens & PREPS:
        return 'preposition'
    if tokens and tokens <= set(ORDER) | {'is', 'are', 'has', 'have'}:
        return 'order'
    return 'agreement'


def rule(src, key):
    cat = category(src, key)
    return cat

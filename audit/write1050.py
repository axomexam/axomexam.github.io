"""Batch 1050: explanations for the parts-of-speech bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/general-english/grammar/parts-of-speech/question-001.json'
WHY = {
 'noun': ('names a person, place or thing and can carry an article or a plural, so the slot is a noun',
          'ব্যক্তি, স্থান বা বস্তুৰ নাম দিয়ে আৰু article বা plural ল\u2019ব পাৰে, সেয়ে ই noun'),
 'pronoun': ('stands in place of a noun that the sentence has already named, so it is a pronoun',
             'বাক্যত উল্লিখিত noun ৰ ঠাই লোৱা শব্দ, সেয়ে ই pronoun'),
 'verb': ('states the action or the state of the subject and changes with tense, so it is a verb',
          'কৰ্তাৰ কাৰ্য বা অৱস্থা প্ৰকাশ কৰে আৰু tense সলনি হয়, সেয়ে ই verb'),
 'adjective': ('qualifies the noun that follows or is described, so it is an adjective',
               'পিছৰ বা বৰ্ণিত noun ক বিশেষিত কৰে, সেয়ে ই adjective'),
 'adverb': ('modifies the verb, an adjective or another adverb and answers how, when or where',
            'verb, adjective বা অন্য adverb ক বিশেষিত কৰে আৰু কেনেকৈ, কেতিয়া বা ক\u2019ত বোলে'),
 'preposition': ('links a noun or pronoun to another word and takes an object after it, so it is a preposition',
                 'noun বা pronoun ক অন্য শব্দৰ লগত সংযোগ কৰে আৰু পিছত object লয়, সেয়ে ই preposition'),
 'conjunction': ('joins two words or clauses of equal or unequal rank, so it is a conjunction',
                 'দুই শব্দ বা clause ক জোৰে, সেয়ে ই conjunction'),
 'interjection': ('expresses a sudden feeling on its own and stays outside the grammar of the sentence',
                  'আকস্মিক আৱেগ প্ৰকাশ কৰে আৰু বাক্যৰ ব্যাকৰণৰ বাহিৰত থাকে'),
}
TRAP = {
 'noun': ('"verb" would turn the name into an action, "adjective" into a describing word and "adverb" into a '
          'modifier of the verb',
          '"verb" নামক কাৰ্য, "adjective" বিশেষণ আৰু "adverb" verb ৰ বিশেষণ কৰি দিয়ে'),
 'pronoun': ('"noun" would repeat the name instead of standing for it, "adjective" would need a noun after it and '
             '"verb" would carry a tense',
             '"noun" নামটো পুনৰ কয়, "adjective" ৰ পিছত noun লাগে আৰু "verb" এ tense বহন কৰে'),
 'verb': ('"noun" would make it a thing, "adjective" a describing word and "adverb" a modifier, none of which takes '
          'the tense of this sentence',
          '"noun" ইয়াক বস্তু, "adjective" বিশেষণ আৰু "adverb" বিশেষণ কৰি দিয়ে, কোনেও এই tense লোৱা নাই'),
 'adjective': ('"adverb" would modify the verb instead of the noun, "noun" would name a thing and "verb" would state '
               'an action',
               '"adverb" verb ক বিশেষিত কৰে, "noun" বস্তুৰ নাম দিয়ে আৰু "verb" কাৰ্য প্ৰকাশ কৰে'),
 'adverb': ('"adjective" would have to sit before a noun, "preposition" would need an object after it and "noun" '
            'would name a thing',
            '"adjective" noun ৰ আগত বহিব লাগে, "preposition" ৰ পিছত object লাগে আৰু "noun" বস্তুৰ নাম দিয়ে'),
 'preposition': ('"adverb" would stand alone without an object, "conjunction" would join clauses and "verb" would '
                 'carry a tense',
                 '"adverb" object নোহোৱাকৈ অকলে থাকে, "conjunction" clause জোৰে আৰু "verb" এ tense বহন কৰে'),
 'conjunction': ('"preposition" would need a noun object after it, "adverb" would modify a verb and "pronoun" would '
                 'stand for a noun',
                 '"preposition" ৰ পিছত noun object লাগে, "adverb" verb ক বিশেষিত কৰে আৰু "pronoun" noun ৰ ঠাই লয়'),
 'interjection': ('"noun" or "adjective" would need a place inside the sentence, and "conjunction" would have to '
                  'join two parts',
                  '"noun"/"adjective" ৰ বাক্যত নিৰ্দিষ্ট স্থান লাগে, "conjunction" এ দুই অংশ জোৰে'),
}
SPECIAL = {
 60: ('"many" counts the students and sits before the noun, which is the work of an adjective of number',
      '"many" এ ছাত্ৰবোৰ গণে আৰু noun ৰ আগত বহে, যি সংখ্যাবাচক adjective ৰ কাম'),
 61: ('"few" limits the number of people before the noun, which is an adjective of number',
      '"few" এ noun ৰ আগত মানুহৰ সংখ্যা সীমিত কৰে, যি সংখ্যাবাচক adjective'),
 62: ('"several" gives an indefinite number before the noun, the work of an adjective of number',
      '"several" এ noun ৰ আগত অনিৰ্দিষ্ট সংখ্যা দিয়ে, যি সংখ্যাবাচক adjective'),
 63: ('"some" gives a quantity of an uncountable noun, the work of an adjective of quantity',
      '"some" এ অগণনীয় noun ৰ পৰিমাণ দিয়ে, যি পৰিমাণবাচক adjective'),
 64: ('"all" covers the whole group before the noun, the work of an adjective of quantity',
      '"all" এ noun ৰ আগত গোটেই বোৰ সামৰে, যি পৰিমাণবাচক adjective'),
 65: ('"three" gives a definite number before the noun, the work of an adjective of number',
      '"three" এ noun ৰ আগত নিৰ্দিষ্ট সংখ্যা দিয়ে, যি সংখ্যাবাচক adjective'),
 66: ('"this" points at one book and sits before the noun, so it is a demonstrative adjective',
      '"this" এ এটা কিতাপলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 67: ('"that" points at one house and sits before the noun, so it is a demonstrative adjective',
      '"that" এ এটা ঘৰলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 68: ('"these" points at the flowers and sits before the noun, so it is a demonstrative adjective',
      '"these" এ ফুলবোৰলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 69: ('"those" points at the birds and sits before the noun, so it is a demonstrative adjective',
      '"those" এ চৰাইবোৰলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 70: ('"this" points at one road and sits before the noun, so it is a demonstrative adjective',
      '"this" এ এটা পথলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 71: ('"those" points at the mangoes and sits before the noun, so it is a demonstrative adjective',
      '"those" এ আমবোৰলৈ আঙুলিয়াই noun ৰ আগত বহে, সেয়ে ই demonstrative adjective'),
 78: ('"yesterday" tells when we met, the work of an adverb of time',
      '"yesterday" এ কেতিয়া লগ পাইছিলোঁ কয়, যি কালবাচক adverb ৰ কাম'),
 79: ('"today" tells when she is busy, the work of an adverb of time',
      '"today" এ কেতিয়া ব্যস্ত কয়, যি কালবাচক adverb ৰ কাম'),
 80: ('"tomorrow" tells when he will return, the work of an adverb of time',
      '"tomorrow" এ কেতিয়া ঘূৰি আহিব কয়, যি কালবাচক adverb ৰ কাম'),
 81: ('"now" tells when they are playing, the work of an adverb of time',
      '"now" এ কেতিয়া খেলি আছে কয়, যি কালবাচক adverb ৰ কাম'),
 82: ('"soon" tells when the train will arrive, the work of an adverb of time',
      '"soon" এ কেতিয়া ৰেল আহিব কয়, যি কালবাচক adverb ৰ কাম'),
 83: ('"always" tells how often she helps, the work of an adverb of frequency',
      '"always" এ কিমান সঘনাই সহায় কৰে কয়, যি সঘনতাবাচক adverb ৰ কাম'),
 84: ('"here" tells where to sit, the work of an adverb of place',
      '"here" এ ক\u2019ত বহিব লাগে কয়, যি স্থানবাচক adverb ৰ কাম'),
 85: ('"there" tells where the keys are, the work of an adverb of place',
      '"there" এ চাবিবোৰ ক\u2019ত আছে কয়, যি স্থানবাচক adverb ৰ কাম'),
 86: ('"outside" tells where the children play, the work of an adverb of place',
      '"outside" এ ক\u2019ত খেলে কয়, যি স্থানবাচক adverb ৰ কাম'),
 87: ('"upstairs" tells where she went, the work of an adverb of place',
      '"upstairs" এ ক\u2019লৈ গৈছিল কয়, যি স্থানবাচক adverb ৰ কাম'),
 88: ('"everywhere" tells where they searched, the work of an adverb of place',
      '"everywhere" এ ক\u2019ত বিচাৰিছিল কয়, যি স্থানবাচক adverb ৰ কাম'),
 89: ('"nearby" tells where the shop is, the work of an adverb of place',
      '"nearby" এ দোকান ক\u2019ত কয়, যি স্থানবাচক adverb ৰ কাম'),
 95: ('"near" carries the object "the village" after it, which is what a preposition does',
      '"near" ৰ পিছত "the village" object আছে, যি preposition ৰ কাম'),
 99: ('"before" carries the object "dinner" after it, which is what a preposition does',
      '"before" ৰ পিছত "dinner" object আছে, যি preposition ৰ কাম'),
 100: ('"after" carries the object "lunch" after it, which is what a preposition does',
       '"after" ৰ পিছত "lunch" object আছে, যি preposition ৰ কাম'),
 106: ('"for" joins the second clause to the first as a reason, so it is a coordinating conjunction',
       '"for" এ কাৰণ হিচাপে দ্বিতীয় clause ক প্ৰথমৰ লগত জোৰে, সেয়ে ই coordinating conjunction'),
 107: ('"yet" joins two contrasting clauses, so it is a coordinating conjunction',
       '"yet" এ বিপৰীত দুটা clause জোৰে, সেয়ে ই coordinating conjunction'),
 111: ('"when" opens the time clause and joins it to the main clause, so it is a subordinating conjunction',
       '"when" এ সময়ৰ clause আৰম্ভ কৰি মূল clause ৰ লগত জোৰে, সেয়ে ই subordinating conjunction'),
}


def art(word):
    return ('an ' if word[0] in 'aeiou' else 'a ') + word


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        m = re.search(r'of "([^"]+)" in: "(.+)"', q['q']['en'])
        word, sent = m.group(1), m.group(2)
        why_en, why_as = SPECIAL.get(i, WHY[key])
        tr_en, tr_as = TRAP[key]
        q['explanation'] = {
            'en': ('In "%s" the word "%s" %s. So the answer is "%s", not the other three: %s. Check: "%s" in '
                   '"%s" is %s.' % (sent, word, why_en, key, tr_en, word, sent, art(key))),
            'as': ('"%s" বাক্যটোত "%s" শব্দটোৱে %s. সেয়ে উত্তৰ "%s", বাকী তিনিও নহয়: %s. পৰীক্ষা: "%s" '
                   '("%s") এটা %s.' % (sent, word, why_as, key, tr_as, word, sent, key)),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()

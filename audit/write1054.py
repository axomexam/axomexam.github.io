"""Batch 1054: Assamese options and explanations for the fill-in-the-blanks bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/fill-in-the-blanks/'
     'question-001.json')
GLOSS = {
 'a bus': 'এখন বাছ (অনিৰ্দিষ্ট)', 'a few': 'অলপ (গণনীয়)', 'a little': 'অলপ (অগণনীয়)',
 'advice': 'পৰামৰ্শ (noun)', 'advise': 'পৰামৰ্শ দিয়া (verb)', 'advised': 'পৰামৰ্শ দিছিল',
 'advising': 'পৰামৰ্শ দি থকা', 'affect': 'প্ৰভাৱ পেলোৱা (verb)', 'affects': 'প্ৰভাৱ পেলায়',
 'effect': 'প্ৰভাৱ (noun)', 'effecting': 'প্ৰভাৱ পেলোৱাৰ ৰূপ',
 'am': 'একবচনৰ বৰ্তমান (I ৰ সৈতে)', 'answering': 'উত্তৰ দিয়া (gerund)',
 'anybody': 'কোনোবা এজন', 'bark': 'ভুকুৱা (মূল ৰূপ)', 'barks': 'ভুকুৱায় (একবচন)',
 'be': 'হোৱা (মূল ৰূপ)', 'beautiful': 'ধুনীয়া (adjective)', 'beautify': 'ধুনীয়া কৰা (verb)',
 'beauty': 'সৌন্দৰ্য (noun)', 'best': 'আটাইতকৈ ভাল', 'better': 'আৰু ভাল (তুলনামূলক)',
 'big': 'ডাঙৰ', 'bigger': 'আৰু ডাঙৰ', 'biggest': 'আটাইতকৈ ডাঙৰ',
 'boy': 'ল\u2019ৰা', "boy's": 'এজন ল\u2019ৰাৰ (একবচন অধিকাৰ)', 'boys': 'ল\u2019ৰাবোৰ',
 "boys'": 'ল\u2019ৰাবোৰৰ (বহুবচন অধিকাৰ)', "boys's": 'ভুল অধিকাৰ ৰূপ',
 'bus': 'বাছ', 'called': 'কৈছিল/ফোন কৰিছিল', 'came': 'আহিছিল',
 'can hardly': 'কষ্টৰ সৈতে পাৰে', "can't hardly": 'ভুল দ্বৈত নঞৰ্থক',
 'cannot hardly': 'ভুল দ্বৈত নঞৰ্থক', "couldn't hardly": 'ভুল দ্বৈত নঞৰ্থক',
 'care': 'যতন (noun)', 'careful': 'সতৰ্ক (adjective)', 'carefulness': 'সতৰ্কতা (noun)',
 'carefully': 'সতৰ্কভাৱে (adverb)',
 'clean': 'পৰিষ্কাৰ (adjective)', 'cleaned': 'পৰিষ্কাৰ কৰা হৈছিল', 'cleaning': 'পৰিষ্কাৰ কৰি থকা',
 'cleans': 'পৰিষ্কাৰ কৰে', 'clever': 'চতুৰ', 'cleverer': 'আৰু চতুৰ', 'most clever': 'আটাইতকৈ চতুৰ (দুৰ্বল ৰূপ)',
 'dafinition': 'ভুল বানান (definition)', 'defenition': 'ভুল বানান (definition)',
 'definition': 'সংজ্ঞা', 'difinition': 'ভুল বানান (definition)',
 'did not came': 'ভুল ৰূপ (did not come)', 'did not come': 'অহা নাছিল',
 'did you meet': 'তুমি লগ পাইছিলানে (প্ৰশ্নৰ ক্ৰম)', 'does she': 'তাই নে (প্ৰশ্নৰ ক্ৰম)',
 'does this book cost': 'এই কিতাপখনৰ দাম কিমান (প্ৰশ্নৰ ক্ৰম)',
 'dog': 'কুকুৰ', "dog's": 'কুকুৰটোৰ', 'dogs': 'কুকুৰবোৰ', "dogs'": 'কুকুৰবোৰৰ',
 'east': 'পূব (article নোহোৱা)', 'the east': 'পূব দিশ (নিৰ্দিষ্ট)',
 'few': 'খুব কম (গণনীয়)', 'fewer': 'তাতোকৈ কম (গণনীয়)',
 'finish': 'শেষ কৰা (মূল ৰূপ)', 'finished': 'শেষ কৰিছিল',
 'freend': 'ভুল বানান (friend)', 'freind': 'ভুল বানান (friend)', 'friand': 'ভুল বানান (friend)',
 'friend': 'বান্ধৱী/বন্ধু', 'gave': 'দিছিল', 'get': 'পোৱা', 'gets': 'পায়',
 'girl': 'ছোৱালী', "girl's": 'ছোৱালীজনীৰ', 'girls': 'ছোৱালীবোৰ', "girls's": 'ভুল অধিকাৰ ৰূপ',
 'go': 'যোৱা (মূল ৰূপ)', 'goes': 'যায় (একবচন)', 'going': 'যোৱা (gerund)', 'gone': 'গৈছে (past participle)',
 'good': 'ভাল', 'got': 'পাইছিল', 'hard work': 'কঠোৰ পৰিশ্ৰম (noun)',
 'hard working': 'পৰিশ্ৰমী (adjective)', 'hard works': 'ভুল ৰূপ', 'hardly work': 'কমেই কাম নকৰা',
 'he is': 'সি হয় (ভুল ক্ৰম)', 'is he': 'সি নেকি (শুদ্ধ ক্ৰম)',
 'held': 'পালন কৰিছিল', 'highest': 'আটাইতকৈ ওখ', 'the highest': 'আটাইতকৈ ওখ (নিৰ্দিষ্ট)',
 'intalligent': 'ভুল বানান (intelligent)', 'inteligent': 'ভুল বানান (intelligent)',
 'entelligent': 'ভুল বানান (intelligent)', 'intelligent': 'বুধিয়ক',
 'is knowing': 'জনা (stative ৰ ভুল ঘটমান ৰূপ)', 'its': 'ইয়াৰ (অধিকাৰ)', 'Its': 'ইয়াৰ (অধিকাৰ)',
 "Its'": 'ভুল অধিকাৰ ৰূপ', 'knows': 'জানে',
 'laid': 'ৰখা (lay ৰ past)', 'lay': 'ৰখা (transitive)', 'lie': 'শোৱা (intransitive)',
 'latter': 'ভুল বানান (letter)', 'leter': 'ভুল বানান (letter)', 'lletter': 'ভুল বানান (letter)',
 'letter': 'চিঠি', 'lying': 'শুই থকা', 'looks': 'চোৱা/যত্ন লোৱা (looks after)',
 'made': 'বনাইছিল/কৰিছিল', 'many': 'বহুত (গণনীয়)', 'much': 'বহুত (অগণনীয়)',
 'meet': 'লগ পোৱা (মূল ৰূপ)', 'meeting': 'লগ পোৱা (gerund)', 'mine': 'মোৰ (অধিকাৰ)',
 'more': 'অধিক', 'more big': 'ভুল দ্বিগুণ তুলনা', 'more tall': 'ভুল দ্বিগুণ তুলনা',
 'more cleverest': 'ভুল দ্বিগুণ তুলনা', 'most': 'আটাইতকৈ অধিক', 'most best': 'ভুল দ্বিগুণ তুলনা',
 'nor': 'নহয় (neither ৰ যোৰ)', 'not came': 'ভুল ৰূপ (did not come)',
 'on going': 'যোৱাত (insisted on + gerund)', 'on to go': 'ভুল ৰূপ (on + gerund লাগে)',
 'one': 'এক (সংখ্যা)', 'paid': 'পৰিশোধ কৰিছিল', 'parent': 'পিতৃ-মাতৃ (একবচন)',
 "parents'": 'পিতৃ-মাতৃৰ (বহুবচন অধিকাৰ)', "parents's": 'ভুল অধিকাৰ ৰূপ', 'parents': 'পিতৃ-মাতৃ',
 'passed': 'উত্তীৰ্ণ হৈছিল', 'passes': 'উত্তীৰ্ণ হয়',
 'prescribe': 'ঔষধ লিখি দিয়া (verb)', 'prescribed': 'ঔষধ লিখি দিছিল',
 'prescribing': 'ঔষধ লিখি দিয়া (gerund)', 'prescription': 'ঔষধৰ চিঠি (noun)',
 'principal': 'প্ৰধান (adjective)', 'principally': 'প্ৰধানকৈ', 'principals': 'প্ৰধানসকল',
 'principle': 'নীতি (noun)', 'put': 'ৰখা', 'puts': 'ৰাখে',
 'quick': 'দ্ৰুত (adjective)', 'quicken': 'দ্ৰুত কৰা (verb)', 'quickness': 'দ্ৰুততা (noun)',
 'quickly': 'দ্ৰুতভাৱে (adverb)',
 'rained': 'বৰষিছিল', 'raining': 'বৰষি থকা', 'rains': 'বৰষে',
 'reading': 'পঢ়া (gerund)', 'repair': 'মেৰামতি কৰা (মূল ৰূপ)', 'repaired': 'মেৰামতি কৰা হৈছিল',
 'repairing': 'মেৰামতি কৰি থকা', 'repairs': 'মেৰামতি কৰে', 'said': 'কৈছিল',
 'set': 'স্থাপন কৰা', 'she does': 'তাই কৰে (ভুল ক্ৰম)', 'soft': 'কোমল (adjective)',
 'soften': 'কোমল কৰা (verb)', 'softness': 'কোমলতা (noun)', 'softly': 'কোমলভাৱে (adverb)',
 'speak': 'কোৱা (মূল ৰূপ)', 'speaking': 'কোৱা (gerund)', 'spoke': 'কৈছিল',
 'spoken': 'কোৱা হৈছিল (past participle)', 'studied': 'পঢ়িছিল', 'studies': 'পঢ়ে',
 'sweet': 'মিঠা (adjective)', 'sweeten': 'মিঠা কৰা (verb)', 'sweetness': 'মিঠা (noun)',
 'sweetly': 'মিঠাকৈ (adverb)',
 'take': 'লোৱা', 'takes': 'লয়', 'tall': 'ওখ', 'taller': 'আৰু ওখ', 'tallest': 'আটাইতকৈ ওখ',
 'the best': 'আটাইতকৈ ভাল (নিৰ্দিষ্ট)', 'themself': 'ভুল ৰূপ (themselves)',
 'themselves': 'তেওঁলোক নিজে', 'then': 'তেতিয়া (সময়)', 'than': 'তাতোকৈ (তুলনা)',
 'this book costs': 'এই কিতাপখনৰ দাম (ভুল ক্ৰম)',
 'to answer': 'উত্তৰ দিবলৈ', 'to go': 'যাবলৈ', 'to read': 'পঢ়িবলৈ',
 'told': 'কৈছিল (told + ব্যক্তি)', 'took': 'লৈছিল',
 'waather': 'ভুল বানান (weather)', 'weather': 'বতৰ (noun)', 'weether': 'ভুল বানান (weather)',
 'whether': 'হ\u2019ব নে নহয় (সংযোজক)',
 'walk': 'খোজ কঢ়া (মূল ৰূপ)', 'walking': 'খোজ কঢ়া (gerund)',
 'went': 'গৈছিল', 'will call': 'ফোন কৰিব', 'will pass': 'উত্তীৰ্ণ হ\u2019ব',
 'will rain': 'বৰষিব', 'will study': 'পঢ়িব', 'will work': 'কাম কৰিব',
 'will you': 'তুমি নেকি (শুদ্ধ ক্ৰম)', 'you are': 'তুমি আছা (ভুল ক্ৰম)',
 'you met': 'তুমি লগ পাইছিলা (ভুল ক্ৰম)', 'you will': 'তুমি কৰিবা (ভুল ক্ৰম)',
 "your's": 'ভুল ৰূপ (yours)', 'yours': 'তোমাৰ (অধিকাৰ)',
 'work': 'কাম কৰা (মূল ৰূপ)', 'worked': 'কাম কৰিছিল', 'working': 'কাম কৰি থকা',
 'would have passed': 'উত্তীৰ্ণ হ\u2019লহেঁতেন', 'would pass': 'উত্তীৰ্ণ হ\u2019লহেঁতেন (2nd)',
 'would study': 'পঢ়িলেহেঁতেন', 'write': 'লিখা (মূল ৰূপ)', 'writing': 'লিখা (gerund)',
 'written': 'লিখা হৈছিল (past participle)', 'wrote': 'লিখিছিল',
 'baautiful': 'ভুল বানান (beautiful)', 'beautifull': 'ভুল বানান (beautiful)',
 'beeutiful': 'ভুল বানান (beautiful)', 'beautifully': 'ধুনীয়াকৈ (adverb)',
 'anywhere': 'ক\u2019লৈও', 'nothing': 'কিছুই নহয়', 'nowhere': 'ক\u2019তোও নহয়',
 'anything': 'কিছুও', 'nobody': 'কোনো নহয়', 'not': 'নহয়', 'never': 'কেতিয়াও নহয়',
 'is': 'একবচনৰ বৰ্তমান', 'are': 'বহুবচনৰ বৰ্তমান', 'was': 'একবচনৰ অতীত', 'were': 'বহুবচনৰ অতীত',
 'has': 'একবচনৰ সৈতে', 'have': 'বহুবচনৰ সৈতে', 'do': 'সহায়ক verb', 'does': 'সহায়ক verb (একবচন)',
 'did': 'সহায়ক verb (অতীত)', 'will': 'ভৱিষ্যত', 'would': 'শৰ্তসাপেক্ষ', 'been': 'be ৰ past participle',
 'being': 'be ৰ -ing ৰূপ', 'born': 'জন্ম', 'a': 'এটা (অনিৰ্দিষ্ট)', 'an': 'এটা (স্বৰধ্বনিৰ আগত)',
 'the': 'নিৰ্দিষ্ট article', 'at': 'ঠাই/সময়ৰ পদান্বয়ী', 'in': 'ভিতৰ/মাহৰ পদান্বয়ী',
 'on': 'ওপৰত/তাৰিখৰ পদান্বয়ী', 'to': 'লৈ/দিশৰ পদান্বয়ী', 'of': 'ৰ (সম্পৰ্ক)',
 'with': 'সৈতে', 'from': 'পৰা', 'for': 'বাবে', 'I': 'মই', 'me': 'মোক', 'my': 'মোৰ',
 'mine': 'মোৰ (অধিকাৰ)', 'he': 'সি', 'she': 'তাই', 'they': 'তেওঁলোক', 'we': 'আমি',
 'you': 'তুমি', 'it': 'ই', 'and': 'আৰু', 'but': 'কিন্তু', 'or': 'বা', 'so': 'সেয়ে',
 'because': 'কাৰণে', 'yet': 'তথাপিও', 'although': 'যদিও', 'if': 'যদি', 'unless': 'যদি নহয়',
 'make': 'বনোৱা', 'took': 'লৈছিল', 'gave': 'দিছিল', 'holds': 'পালন কৰে',
 'It': 'ই', "It's": 'ই হয় / ইয়াৰ', "it's": 'ই হয় / ইয়াৰ', 'Me': 'মোক (ভুল case)',
 'Our': 'আমাৰ', 'We': 'আমি', "We're": 'আমি আছোঁ', 'Were': 'আছিল (ভুল ৰূপ)',
 'are you': 'তুমি আছা নেকি (প্ৰশ্নৰ ক্ৰম)', 'less': 'তাতোকৈ কম (অগণনীয়)',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], GLOSS.get(o['en'], 'বাক্যৰ অংশ'))
    render.save(F, qs)
    print('options done', len(qs))


if __name__ == '__main__':
    main()


CAT = (['agr'] * 6 + ['art'] * 6 + ['prep'] * 6 + ['tense'] * 6 + ['pron'] * 6 + ['gerund'] * 6 +
       ['narr'] * 6 + ['qorder'] * 6 + ['spell'] * 6 + ['phrasal'] * 6 + ['poss'] * 6 +
       ['quant'] * 6 + ['conf'] * 6 + ['pass'] * 6 + ['comp'] * 6 + ['dneg'] * 6 +
       ['cond'] * 6 + ['adjadv'] * 6 + ['colloc'] * 6 + ['conj'] * 6)
RULE = {
 'agr': ('the verb must agree with the subject in number and person',
         'verb এ কৰ্তাৰ সংখ্যা আৰু পুৰুষৰ লগত মিলিব লাগে'),
 'art': ('the article follows the sound of the next word or marks a definite noun',
         'article এ পিছৰ শব্দৰ ধ্বনি অনুসৰি নাইবা নিৰ্দিষ্টতা বুজাই লগে'),
 'prep': ('each verb and adjective keeps its own fixed preposition',
          'প্ৰতিটো verb আৰু adjective ৰ নিজা নিৰ্দিষ্ট preposition থাকে'),
 'tense': ('the tense must fit the time word in the sentence',
           'tense এ বাক্যৰ সময়বোধক শব্দৰ লগত মিলিব লাগে'),
 'pron': ('the pronoun needs the case the blank gives it',
           'pronoun এ খালি ঠাইৰ প্ৰয়োজনীয় case ল\u2019ব লাগে'),
 'gerund': ('this verb decides whether a gerund or an infinitive follows',
            'এই verb এ নিৰ্ধাৰণ কৰে পিছত gerund নে infinitive আহে'),
 'narr': ('a past reporting verb pulls the reported verb one step back',
          'অতীত reporting verb এ reported verb ক এখোজ পিছলৈ নিয়ে'),
 'qorder': ('a question puts the auxiliary before the subject',
            'প্ৰশ্নত auxiliary subject ৰ আগত বহে'),
 'spell': ('the blank needs the correctly spelt word',
           'খালি ঠাইত শুদ্ধ বানানৰ শব্দ লাগে'),
 'phrasal': ('the particle belongs to one fixed phrasal verb',
             'particle টো এটা নিৰ্দিষ্ট phrasal verb ৰ অংশ'),
 'poss': ('the possessive and the contraction must be told apart',
          'possessive আৰু contraction ৰ ৰূপ পৃথক কৰিব লাগে'),
 'quant': ('countable nouns take many and fewer, uncountable ones much and less',
           'গণনীয় noun ৰ লগত many/fewer, অগণনীয়ৰ লগত much/less'),
 'conf': ('the blank needs the word that fits this meaning, not its sound-alike',
          'খালি ঠাইত অৰ্থৰ লগত মিলা শব্দ লাগে, একে ধ্বনিৰ নহয়'),
 'pass': ('the passive needs be with the past participle',
          'passive ত be ৰ লগত past participle লাগে'),
 'comp': ('a comparative takes -er or more, never both, and "than" follows it',
          'comparative ত -er বা more ৰ এটাহে, আৰু পিছত "than"'),
 'dneg': ('one negative is enough in a sentence',
          'বাক্যত এটা নঞৰ্থকেই যথেষ্ট'),
 'cond': ('the if-clause and the result must belong to one conditional type',
          'if-clause আৰু ফল এটে একে চৰ্তত হ\u2019ব লাগে'),
 'adjadv': ('an adverb fills a blank that describes the verb, an adjective one that describes a noun',
            'verb ক বৰ্ণোৱা খালি ঠাইত adverb, noun ক বৰ্ণোৱাত adjective'),
 'colloc': ('this noun keeps one fixed verb in English',
            'এই noun ৰ লগত ইংৰাজীত এটা নিৰ্দিষ্ট verb যায়'),
 'conj': ('the pair of connectors must match the meaning',
          'সংযোজকৰ যোৰ অৰ্থৰ লগত মিলিব লাগে'),
}
TRAP = {
 'agr': ('"do" or "is" would leave the subject without its agreeing form',
         '"do" বা "is" এ কৰ্তাৰ লগত নিমিলা ৰূপ দিয়ে'),
 'art': ('"a" before a vowel sound, "the" where no noun is definite and "one" where an article is wanted all '
         'break the rule',
         'স্বৰধ্বনিৰ আগত "a", নিৰ্দিষ্টতাহীন "the", article ৰ ঠাইত "one" — তিনিও নিয়ম ভাঙে'),
 'prep': ('the other prepositions belong to other verbs and would change the meaning',
          'আন preposition বোৰ আন verb ৰ, সলনি কৰিলে অৰ্থ সলনি হয়'),
 'tense': ('the other forms put the action in a time the sentence does not give',
           'আন ৰূপে কাৰ্যক বাক্যত নথকা সময়ত ৰাখে'),
 'pron': ('the subject forms and the possessive forms cannot stand after a preposition or as a subject',
          'subject ৰ ৰূপ আৰু possessive ৰ ৰূপ preposition ৰ পিছত নাইবা subject হিচাপে নহয়'),
 'gerund': ('the other non-finite form is the one this verb forbids',
            'আন non-finite ৰূপটো এই verb এ নিষেধ কৰে'),
 'narr': ('the present forms keep the direct tense that the past reporting verb forbids',
          'বৰ্তমানৰ ৰূপে direct ৰ tense ৰাখে, যি অতীত reporting verb ত নহয়'),
 'qorder': ('the statement order in the other options would make the sentence a statement',
            'আন বিকল্পৰ statement ক্ৰমে বাক্যক প্ৰশ্ন নোহোৱা কৰি দিয়ে'),
 'spell': ('every other option is a misspelling of the same word',
           'আন বিকল্পবোৰ একে শব্দৰ ভুল বানান'),
 'phrasal': ('the other verbs make a different phrasal verb with this particle or none at all',
             'আন verb বোৰে এই particle ৰ লগত অন্য phrasal verb নাইবা একোৱেই নবনায়'),
 'poss': ('"its" and "it\'s", "boy\'s" and "boys" mean different things and cannot be swapped',
          '"its" আৰু "it\'s", "boy\'s" আৰু "boys" ৰ অৰ্থ বেলেগ, সলনি কৰিব নোৱাৰি'),
 'quant': ('the countable or uncountable choice of the other options contradicts the noun after the blank',
           'আন বিকল্পৰ গণনীয়/অগণনীয় বাছনি খালি ঠাইৰ পিছৰ noun ৰ বিৰোধী'),
 'conf': ('the sound-alike would change the meaning of the sentence',
          'একে ধ্বনিৰ শব্দই বাক্যৰ অৰ্থ সলনি কৰি দিয়ে'),
 'pass': ('the active forms would make the subject the doer',
           'active ৰূপে কৰ্তাক কৰোঁতা কৰি দিয়ে'),
 'comp': ('a double comparative or a superlative where two things are compared breaks the rule',
          'দুগুণ comparative নাইবা দুটা বস্তু তুলনা কৰোতে superlative লগালে নিয়ম ভাঙে'),
 'dneg': ('a second negative would turn the sentence back into a positive',
           'দ্বিতীয় নঞৰ্থক এ বাক্যক পুনৰ হঁয়নাত্মক কৰি দিয়ে'),
 'cond': ('the other verb forms belong to a different conditional type',
           'আন verb ৰূপ বেলেগ চৰ্তৰ'),
 'adjadv': ('the adjective form would describe the wrong word and the noun form would leave the verb unmodified',
            'adjective ৰূপে ভুল শব্দ বৰ্ণায়, noun ৰূপে verb ক বৰ্ণনাহীন ৰাখে'),
 'colloc': ('the other verbs do not go with this noun in English',
            'আন verb বোৰ ইংৰাজীত এই noun ৰ লগত নাযায়'),
 'conj': ('the other connectors would join the clauses with the wrong meaning',
           'আন সংযোজকে ভুল অৰ্থৰে clause জোৰে'),
}
HINT = {
 54: ('"put off" means to postpone', '"put off" মানে পিছলৈ ঠেলা'),
 55: ('"call off" means to cancel', '"call off" মানে বাতিল কৰা'),
 56: ('"take over" means to take control', '"take over" মানে দায়িত্ব লোৱা'),
 57: ('"pay back" means to return money', '"pay back" মানে ধন ঘূৰাই দিয়া'),
 58: ('"take off" means to remove', '"take off" মানে সোলোকাই পেলোৱা'),
 59: ('"look after" means to care for', '"look after" মানে যত্ন লোৱা'),
 72: ('"affect" is the verb and "effect" the noun', '"affect" verb, "effect" noun'),
 73: ('"lay" takes an object while "lie" does not', '"lay" ৰ object লাগে, "lie" ৰ নালাগে'),
 74: ('"principle" is a rule and "principal" a head or main thing',
      '"principle" নীতি, "principal" প্ৰধান ব্যক্তি নাইবা বস্তু'),
 75: ('"prescription" is the note, "prescribe" the act', '"prescription" ঔষধৰ চিঠি, "prescribe" লিখি দিয়া কাৰ্য'),
 76: ('"hard work" is the noun phrase', '"hard work" হৈছে noun phrase'),
 77: ('"advice" is the noun and "advise" the verb', '"advice" noun, "advise" verb'),
 108: ('"make a mistake" is the fixed phrase', '"make a mistake" স্থিৰ বাক্যাংশ'),
 109: ('"do homework" is the fixed phrase', '"do homework" স্থিৰ বাক্যাংশ'),
 110: ('"take a photograph" is the fixed phrase', '"take a photograph" স্থিৰ বাক্যাংশ'),
 111: ('"make a promise" is the fixed phrase', '"make a promise" স্থিৰ বাক্যাংশ'),
 112: ('"hold a party" is the fixed phrase', '"hold a party" স্থিৰ বাক্যাংশ'),
 113: ('"make progress" is the fixed phrase', '"make progress" স্থিৰ বাক্যাংশ'),
}


def explain():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        stem = q['q']['en'].split(': ', 1)[1]
        filled = stem.replace('___', key)
        rule_en, rule_as = RULE[CAT[i]]
        trap_en, trap_as = TRAP[CAT[i]]
        hint_en, hint_as = HINT.get(i, ('', ''))
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        q['explanation'] = {
            'en': ('The blank in "%s" belongs to "%s", since %s. %s"%s" would be wrong here because %s. '
                   'Check: "%s"' % (stem, key, rule_en, (hint_en + '. ') if hint_en else '',
                                    wrong[0], trap_en, filled)),
            'as': ('"%s" ৰ খালি ঠাইত "%s" লগে, কাৰণ %s. %s"%s" ইয়াত ভুল, কাৰণ %s. পৰীক্ষা: "%s"'
                   % (stem, key, rule_as, (hint_as + '. ') if hint_as else '',
                      wrong[0], trap_as, filled)),
        }
    render.save(F, qs)
    print('explanations done')


if __name__ == '__main__':
    if len(sys.argv) > 1 and sys.argv[1] == 'exp':
        explain()

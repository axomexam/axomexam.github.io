"""Batch 1051: Assamese options and explanations for the agreement bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-english/grammar/subject-verb-agreement/'
     'question-001.json')
FORMS = {
 'go': 'go — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'goes': 'goes — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'went': 'went — অতীত কাল', 'going': 'going — মাত্ৰ -ing ৰূপ, finite verb নহয়',
 'speak': 'speak — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'speaks': 'speaks — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'spoke': 'spoke — অতীত কাল', 'speaking': 'speaking — মাত্ৰ -ing ৰূপ',
 'bark': 'bark — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'barks': 'barks — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'barked': 'barked — অতীত কাল', 'barking': 'barking — মাত্ৰ -ing ৰূপ',
 'work': 'work — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'works': 'works — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'worked': 'worked — অতীত কাল', 'working': 'working — মাত্ৰ -ing ৰূপ',
 'leave': 'leave — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'leaves': 'leaves — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'left': 'left — অতীত কাল', 'leaving': 'leaving — মাত্ৰ -ing ৰূপ',
 'sing': 'sing — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'sings': 'sings — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'sang': 'sang — অতীত কাল', 'singing': 'singing — মাত্ৰ -ing ৰূপ',
 'know': 'know — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'knows': 'knows — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'knew': 'knew — অতীত কাল', 'knowing': 'knowing — মাত্ৰ -ing ৰূপ',
 'play': 'play — বহুবচন কৰ্তাৰ সৈতে বৰ্তমান', 'plays': 'plays — একবচন কৰ্তাৰ সৈতে বৰ্তমান',
 'played': 'played — অতীত কাল', 'playing': 'playing — মাত্ৰ -ing ৰূপ',
 'is': 'is — একবচন কৰ্তাৰ বৰ্তমান', 'are': 'are — বহুবচন কৰ্তাৰ বৰ্তমান',
 'was': 'was — একবচন কৰ্তাৰ অতীত', 'were': 'were — বহুবচন কৰ্তাৰ অতীত',
 'has': 'has — একবচন কৰ্তাৰ সৈতে', 'have': 'have — বহুবচন কৰ্তাৰ সৈতে',
}
CAT = {}
for r in range(0, 6):
    CAT[r] = 'sing'
for r in range(6, 12):
    CAT[r] = 'plur'
for r in range(12, 18):
    CAT[r] = 'and'
for r in (18, 20, 22, 19, 21, 23):
    CAT[r] = 'proximity'
for r in range(24, 30):
    CAT[r] = 'either_of'
for r in range(30, 36):
    CAT[r] = 'each'
for r in range(36, 42):
    CAT[r] = 'indef'
for r in range(42, 48):
    CAT[r] = 'collective'
for r in (48, 49, 50, 51, 52, 53):
    CAT[r] = 'looks_plural'
for r in range(54, 60):
    CAT[r] = 'plural_only'
for r in range(60, 66):
    CAT[r] = 'there'
for r in range(66, 72):
    CAT[r] = 'one_of'
for r in range(72, 78):
    CAT[r] = 'amount'
for r in range(78, 84):
    CAT[r] = 'relative'
for r in range(84, 90):
    CAT[r] = 'gerund'
for r in range(90, 96):
    CAT[r] = 'title'
for r in range(96, 108):
    CAT[r] = 'fraction'
for r in range(108, 114):
    CAT[r] = 'a_number'
for r in range(114, 120):
    CAT[r] = 'the_number'
RULE = {
 'sing': ('a single third-person subject takes the -s form of the verb in the simple present',
          'তৃতীয় পুৰুষ একবচন কৰ্তাই simple present ত -s ৰূপ লয়'),
 'plur': ('a plural subject takes the base form of the verb in the simple present',
          'বহুবচন কৰ্তাই simple present ত verb ৰ base ৰূপ লয়'),
 'and': ('two subjects joined by "and" make a plural subject, so the verb is plural',
         '"and" ৰে জোৰা দুটা কৰ্তাই বহুবচন কৰ্তা দিয়ে, সেয়ে verb বহুবচন'),
 'proximity': ('with either-or and neither-nor the verb agrees with the nearer subject',
               'either-or আৰু neither-nor ত verb ওচৰৰ কৰ্তাৰ লগত মিলে'),
 'either_of': ('"either of" and "neither of" take a singular verb',
               '"either of" আৰু "neither of" ৰ লগত একবচন verb'),
 'each': ('"each" and "every one of" take a singular verb however many follow',
          '"each" আৰু "every one of" ৰ লগত যিমানেই নাথাকক, একবচন verb'),
 'indef': ('the indefinite pronouns everyone, somebody, nobody, anyone, everything and nothing are singular',
           'everyone, somebody, nobody, anyone, everything, nothing আদি indefinite pronoun একবচন'),
 'collective': ('a collective noun taken as one body takes a singular verb',
                'গোট হিচাপে লোৱা collective noun ৰ লগত একবচন verb'),
 'looks_plural': ('news, mathematics, physics, measles, athletics and the United States look plural but are '
                  'singular',
                  'news, mathematics, physics, measles, athletics, United States চালে বহুবচন যেন লাগে, কিন্তু একবচন'),
 'plural_only': ('scissors, trousers, spectacles, pliers, shorts and jeans are always plural',
                 'scissors, trousers, spectacles, pliers, shorts, jeans সদায় বহুবচন'),
 'there': ('with "there" the verb agrees with the noun that follows it',
           '"there" ৰ লগত verb পিছৰ noun ৰ লগত মিলে'),
 'one_of': ('"one of" plus a plural noun still takes a singular verb',
            '"one of" ৰ পিছত বহুবচন noun থাকিলেও verb একবচন'),
 'amount': ('a distance, sum or weight taken as one unit takes a singular verb',
            'দূৰত্ব, ধন বা ওজন এটা একক হিচাপে ললে একবচন verb'),
 'relative': ('the verb in a relative clause agrees with the noun the relative pronoun refers to',
              'relative clause ৰ verb এ relative pronoun ৰ পূৰ্বৱৰ্তী noun ৰ লগত মিলে'),
 'gerund': ('a gerund as subject takes a singular verb',
            'subject হিচাপে থকা gerund ৰ লগত একবচন verb'),
 'title': ('the name of a book, epic, newspaper or organisation is singular',
           'কিতাপ, মহাকাব্য, বাতৰি কাকত বা সংস্থাৰ নাম একবচন'),
 'fraction': ('a fraction or "most of" agrees with the noun after "of": singular for an uncountable, plural for '
              'a countable',
              'fraction বা "most of" ৰ verb "of" ৰ পিছৰ noun ৰ ওপৰত নিৰ্ভৰ কৰে'),
 'a_number': ('"a number of" plus a plural noun takes a plural verb',
              '"a number of" ৰ পিছত বহুবচন noun ৰ লগত বহুবচন verb'),
 'the_number': ('"the number of" plus a plural noun takes a singular verb because the subject is "the number"',
                '"the number of" ৰ subject হৈছে "the number", সেয়ে একবচন verb'),
}
TRAP = {
 'sing': ('the base form "go" would leave a singular subject without its -s, "went" would move the sentence into '
          'the past and "going" cannot stand as a finite verb',
          'base ৰূপ "go" ত একবচন কৰ্তাৰ -s নোহোৱা হয়, "went" এ অতীতলৈ নিয়ে আৰু "going" finite verb নহয়'),
 'plur': ('the -s form would treat a plural subject as one person, "went" would change the tense and "going" is '
          'not a finite verb',
          '-s ৰূপে বহুবচন কৰ্তাক এজন বুলি ধৰে, "went" এ tense সলায় আৰু "going" finite verb নহয়'),
 'and': ('a singular verb would agree with only one of the two subjects, and the past forms would change the tense',
         'একবচন verb এ দুটাৰ এটাকে ধৰে, আৰু অতীত ৰূপে tense সলায়'),
 'proximity': ('the verb must follow the nearer noun, not the farther one, and the past forms would change the '
               'tense',
               'verb এ ওচৰৰ noun কেই ধৰিব, দুৰৰজনক নহয়; অতীত ৰূপে tense সলায়'),
 'either_of': ('a plural verb would count the pair instead of the one chosen, and the past forms would change the '
               'tense',
               'বহুবচন verb এ এটাক নহয় যোৰটোক গণে, আৰু অতীত ৰূপে tense সলায়'),
 'each': ('a plural verb would agree with the many that follow instead of the "each" that rules the sentence',
          'বহুবচন verb এ "each" ক নহয় পিছৰ বহুতক ধৰে'),
 'indef': ('a plural verb would treat these pronouns as many, and the past forms would change the tense',
           'বহুবচন verb এ এই pronoun বোৰক বহুত বুলি ধৰে, অতীত ৰূপে tense সলায়'),
 'collective': ('a plural verb would split the body into its members, which the sentence does not do',
                'বহুবচন verb এ গোটটো সদস্যত ভাঙি দিয়ে, যি বাক্যই নকৰে'),
 'looks_plural': ('the plural verb is misled by the -s at the end of the word, and the past forms would change '
                  'the tense',
                  'শব্দৰ শেষৰ -s দেখি বহুবচন verb ভুল কৰে, আৰু অতীত ৰূপে tense সলায়'),
 'plural_only': ('a singular verb would treat a pair of things as one, and the past forms would change the tense',
                 'একবচন verb এ যোৰ বস্তুক এটা বুলি ধৰে, অতীত ৰূপে tense সলায়'),
 'there': ('the verb must agree with the noun after "there", not with "there" itself',
           'verb এ "there" ৰ লগত নহয়, "there" ৰ পিছৰ noun ৰ লগত মিলিব লাগে'),
 'one_of': ('a plural verb would agree with the plural noun inside the phrase instead of "one"',
            'বহুবচন verb এ "one" ক নহয় ভিতৰৰ বহুবচন noun ক ধৰে'),
 'amount': ('a plural verb would count each kilometre, rupee or hour separately, which the sentence does not',
            'বহুবচন verb এ প্ৰতিটো কিলোমিটাৰ, টকা বা ঘণ্টা সুকীয়াকৈ গণে, যি বাক্যই নকৰে'),
 'relative': ('the verb must agree with the noun before the relative pronoun, not with the whole clause',
              'verb এ relative pronoun ৰ আগৰ noun ৰ লগত মিলিব লাগে'),
 'gerund': ('a plural verb would treat the -ing activity as many things, and the past forms would change the '
            'tense',
            'বহুবচন verb এ -ing কাৰ্যক বহু বস্তু বুলি ধৰে, অতীত ৰূপে tense সলায়'),
 'title': ('a plural verb is misled by the plural shape of the title, which names one work',
           'বহুবচন verb এ উপাধিৰ বহুবচন আকাৰ দেখি ভুল কৰে, যি এটা ৰচনাক বুজায়'),
 'fraction': ('the verb must follow the noun after "of", since the fraction only gives a part of it',
              'verb এ "of" ৰ পিছৰ noun ক অনুসৰণ কৰে, fraction এ তাৰ অংশহে দিয়ে'),
 'a_number': ('a singular verb would agree with the word "number" instead of the students it counts, which is the '
              'trap that "the number of" sets',
              'একবচন verb এ ছাত্ৰবোৰক নহয় "number" শব্দক ধৰে, যি "the number of" ৰ ফান্দ'),
 'the_number': ('a plural verb would agree with the plural noun after "of" instead of "the number"',
                'বহুবচন verb এ "the number" ক নহয় "of" ৰ পিছৰ বহুবচন noun ক ধৰে'),
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        sent = re.search(r'"(.+)"', q['q']['en']).group(1)
        subj = sent.split(' ___ ')[0].strip()
        for o in q['options']:
            o['as'] = FORMS[o['en']]
        rule_en, rule_as = RULE[CAT[i]]
        trap_en, trap_as = TRAP[CAT[i]]
        filled = sent.replace('___', key)
        q['explanation'] = {
            'en': ('In "%s" the subject is "%s", and %s. So the blank takes "%s". %s. Check: "%s"'
                   % (sent, subj, rule_en, key, trap_en[:1].upper() + trap_en[1:], filled)),
            'as': ('"%s" বাক্যটোত কৰ্তা "%s", আৰু %s. সেয়ে খালি ঠাইত "%s" লাগে. %s. পৰীক্ষা: "%s"'
                   % (sent, subj, rule_as, key, trap_as, filled)),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()

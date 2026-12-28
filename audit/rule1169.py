"""Batch 1169: which subject type decides the verb in each row."""

RANGES = {
 'pres': (set(range(3, 43)) | {49, 50, 57}, 'একবচন কৰ্তাই -s ৰূপ, বহুবচন কৰ্তাই মূল ৰূপ'),
 'nor': ({0}, 'neither … nor ৰ যোৰ'),
 'nearest': ({1, 47, 48, 51}, 'either … or / neither … nor ৰ নিকটৱৰ্তী কৰ্তা'),
 'each_of': ({2, 45, 52, 56, 60, 86, 98}, 'each of + বহুবচন বিশেষ্য'),
 'either_of': ({43, 44, 54, 55, 58, 59, 62, 63, 66, 67}, 'either/neither of + বহুবচন বিশেষ্য'),
 'every_one': ({46, 61, 65, 99}, 'every one / every + একবচন'),
 'indefinite': ({53, 83, 84, 85, 100, 101, 102}, 'everyone, nobody, someone, nothing, something, anybody'),
 'collective': (set(range(68, 77)) | set(range(79, 83)), 'সমূহবাচক বিশেষ্য (team, committee, family, jury, government)'),
 'plural_only': ({77, 78}, 'police আৰু cattle সদায় বহুবচন'),
 'partitive': (set(range(87, 97)), 'all/some/none/both/few/much/many of + বিশেষ্য'),
 'one_of': ({97} | set(range(103, 118)), 'one of + বহুবচন বিশেষ্য'),
 'a_number': ({118, 120, 122, 124, 126}, 'a number of + বহুবচন'),
 'the_number': ({119, 121, 123, 125, 127}, 'the number of + বহুবচন'),
 'amount': ({128, 129, 130, 144, 145}, 'অৰ্থ, দূৰত্ব বা সময়ৰ পৰিমাণ'),
 'singular_noun': (set(range(131, 138)) | {143}, 'news, mathematics, physics, economics, measles, United States, Arabian Nights'),
 'compound': ({138, 139, 140, 141, 142}, 'bread and butter, slow and steady, the poet and philosopher'),
 'pair': ({146, 147}, 'scissors আৰু trousers ৰ দৰে যোৰবাচক বিশেষ্য'),
 'there': (set(range(148, 163)), 'there is/are ৰ পিছৰ কৰ্তা'),
}

T = {
 'pres': ('a singular subject takes the -s form and a plural subject takes the base form, and the instruction fixes the tense as simple present',
          'একবচন কৰ্তাই -s ৰূপ আৰু বহুবচন কৰ্তাই মূল ৰূপ লয়, আৰু নিৰ্দেশে কালক simple present ৰূপে ধৰি লৈছে'),
 'nor': ('neither … nor is the fixed pair, so the blank takes nor',
         'neither … nor এটা স্থিৰ যোৰ, সেয়ে খালী ঠাইত nor আহে'),
 'nearest': ('with either … or and neither … nor the verb follows the subject nearest to it',
             'either … or আৰু neither … nor ত ক্ৰিয়া নিজৰ নিকটৱৰ্তী কৰ্তাক অনুসৰণ কৰে'),
 'each_of': ('each of takes a plural noun but a singular verb, because each works on one person at a time',
             'each of ৰ পিছত বহুবচন বিশেষ্য কিন্তু একবচন ক্ৰিয়া, কাৰণ each এ এজন এজনকৈ ধৰে'),
 'either_of': ('either of and neither of take a plural noun but a singular verb',
               'either of আৰু neither of ৰ পিছত বহুবচন বিশেষ্য কিন্তু একবচন ক্ৰিয়া আহে'),
 'every_one': ('every and every one take a singular verb',
               'every আৰু every one ৰ সৈতে একবচন ক্ৰিয়া আহে'),
 'indefinite': ('everyone, everybody, nobody, someone, something, nothing and anybody are singular',
                'everyone, everybody, nobody, someone, something, nothing, anybody — এইবোৰ একবচন'),
 'collective': ('a collective noun such as team, committee, family, jury or government names one body, so it takes a singular verb',
                'team, committee, family, jury, government ৰ দৰে সমূহবাচক বিশেষ্যই এটা গোট বুজায়, সেয়ে একবচন ক্ৰিয়া লয়'),
 'plural_only': ('the police and cattle are always plural in English',
                 'ইংৰাজীত police আৰু cattle সদায় বহুবচন'),
 'partitive': ('with all of, some of, none of, both of, few of, much of and many of the verb follows the noun after of',
               'all of, some of, none of, both of, few of, much of, many of ৰ পিছত of ৰ পিছৰ বিশেষ্যই ক্ৰিয়া নিৰ্ণয় কৰে'),
 'one_of': ('one of takes a plural noun but a singular verb, because the subject is one',
            'one of ৰ পিছত বহুবচন বিশেষ্য কিন্তু একবচন ক্ৰিয়া, কাৰণ কৰ্তা এটাই'),
 'a_number': ('a number of means many, so it takes a plural verb',
              'a number of ৰ অৰ্থ বহুত, সেয়ে বহুবচন ক্ৰিয়া লয়'),
 'the_number': ('the number of means the count itself, so it takes a singular verb',
                'the number of ৰ অৰ্থ সংখ্যাটোৱেই, সেয়ে একবচন ক্ৰিয়া লয়'),
 'amount': ('a sum of money, a distance or a stretch of time is treated as one amount, so it takes a singular verb',
            'টকা, দূৰত্ব বা সময়ৰ এটা পৰিমাণ এক единица হিচাপে ধৰা হয়, সেয়ে একবচন ক্ৰিয়া লয়'),
 'singular_noun': ('news, mathematics, physics, economics, measles and the names of single works or countries end in -s but are singular',
                   'news, mathematics, physics, economics, measles আৰু এখন গ্ৰন্থ বা এখন দেশৰ নাম -s ৰে শেষ হ’লেও একবচন'),
 'compound': ('two words that name one dish, one idea or one person take a singular verb, while two persons take a plural verb',
              'এখন খাদ্য, এটা ভাব বা এজন মানুহ বুজোৱা দুই শব্দই একবচন ক্ৰিয়া লয়, কিন্তু দুজন মানুহ হ’লে বহুবচন'),
 'pair': ('scissors, trousers and similar pair nouns are plural',
          'scissors, trousers ৰ দৰে যোৰবাচক বিশেষ্য বহুবচন'),
 'there': ('in a there is / there are sentence the verb follows the noun that comes after it',
           'there is / there are বাক্যত ক্ৰিয়া তাৰ পিছৰ বিশেষ্যক অনুসৰণ কৰে'),
}


def category(i):
    for name, (rows, _) in RANGES.items():
        if i in rows:
            return name
    return 'pres'

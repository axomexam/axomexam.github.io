"""Batch 1113: prove every agreement key by working out the subject and the verb form it demands.

The subject is read from the sentence before the blank, by these rules:

  each of, every one of, either of, neither of, one of      singular
  the news, mathematics, physics, a subject name            singular
  the police, cattle, trousers, scissors                    plural
  a sum of money, a distance, a length of time              singular (one amount)
  X and Y                                                   plural, unless the pair is one idea
                                                            (bread and butter, slow and steady)
  X, along with Y / as well as Y / together with Y          X decides
  neither ... nor, either ... or, not only ... but also     the nearer subject decides
  there is/are                                              the noun after the verb decides
  a number of                                              plural;  the number of   singular
  none of, some of, most of, all of                         the noun after of decides
  a gerund (swimming, reading books)                        singular
  the quality of, a bouquet of, the books on the shelf      the head noun decides
  the crowd, the team, my family, the government            singular
  everyone, somebody, nobody                                singular
  the wages of sin, the Arabian Nights, the United States   singular
  he and I, you and he                                      plural

Each option is then classed by the verb form it offers - 3rd singular (is, was, has, leads, knows, wins, has won),
1st singular (am), plural (are, were, have, lead, know, win, have won, are winning, were winning), or neutral
(leading, knowing, winning, having, be, had) - and a row passes only when exactly one option matches the subject.
"""
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/subject-verb-agreement/question-001.json'

SG3 = {'is', 'was', 'has', 'leads', 'knows', 'wins', 'has won', 'does'}
SG1 = {'am'}
PLURAL = {'are', 'were', 'have', 'lead', 'know', 'win', 'have won', 'are winning', 'were winning', 'have known',
          'have led', 'do'}
NEUTRAL = {'leading', 'knowing', 'winning', 'having', 'be', 'had', 'been'}
ONE_IDEA = {('bread', 'butter'), ('slow', 'steady')}
SINGULAR_HEADS = {'news', 'mathematics', 'physics', 'crowd', 'team', 'family', 'government', 'furniture'}
COLLECTIVE = {'crowd', 'team', 'family', 'government'}
PLURAL_HEADS = {'police', 'cattle', 'trousers', 'scissors'}
AMOUNT_WORDS = {'kilometres', 'kilometers', 'rupees', 'hours', 'years', 'miles', 'thousand', 'hundred'}
PROPER = {'the arabian nights', 'the united states', 'the wages of sin'}


def body(q):
    s = q['q']['en']
    return s.split(':', 1)[1].strip() if ':' in s else s


def subject_part(stem):
    return stem.split('___')[0].strip().rstrip(',').strip()


def decide(stem):
    """Return 'sg', 'sg1' or 'pl'."""
    sub = subject_part(stem).lower()
    if re.match(r'^there\b', sub):
        after = stem.split('___')[1].strip().split()
        first = after[0].lower().strip('.,')
        if first in ('many', 'few', 'several') and len(after) > 1:
            first = after[1].lower().strip('.,')
        elif first in ('a', 'an', 'the') and len(after) > 1:
            first = after[1].lower().strip('.,')
        return 'sg' if first in SINGULAR_HEADS or first.endswith('book') else 'pl'
    if any(p in sub for p in PROPER):
        return 'sg'
    if 'neither' in sub and 'nor' in sub:
        near = sub.split('nor')[-1].strip()
        return 'sg1' if near.startswith('i ') or near == 'i' else (
            'pl' if near.split()[0] in ('his', 'friends', 'they', 'boys') else 'sg')
    if 'either' in sub and ' or ' in sub:
        near = sub.split(' or ')[-1].strip()
        return 'pl' if near.split()[0] in ('his', 'friends') else 'sg'
    if 'not only' in sub and 'but also' in sub:
        near = sub.split('but also')[-1].strip()
        return 'pl' if near.split()[0] in ('students', 'friends', 'boys') else 'sg'
    if re.match(r'^a (number|lots?) of', sub) or re.match(r'^a lot of', sub):
        return 'sg' if re.search(r'\b(rice|milk|water|furniture|food|money)\b', sub) else 'pl'
    if re.match(r'^the number of', sub):
        return 'sg'
    if re.match(r'^(none|some|most|all) of', sub):
        rest = sub.split('of', 1)[1]
        return 'sg' if re.search(r'\b(food|milk|furniture|rice|water)\b', rest) else 'pl'
    if re.match(r'^(each of|every one of|either of|neither of|one of|each boy and each girl)', sub):
        return 'sg'
    if re.match(r'^(everyone|somebody|nobody|every student)\b', sub):
        return 'sg'
    if sub.startswith(('swimming', 'reading books', 'the quality of', 'a bouquet of')):
        return 'sg'
    if sub.startswith('the books on the shelf'):
        return 'pl'
    if ' as well as ' in sub or ', along with' in sub or ', together with' in sub:
        return 'sg'
    if ' and ' in sub:
        left, right = [x.strip() for x in sub.split(' and ', 1)]
        if (left.split()[-1], right.split()[0]) in ONE_IDEA:
            return 'sg'
        return 'pl'
    head = sub.split()[-1].strip('.,')
    if head in PLURAL_HEADS:
        return 'pl'
    if head in SINGULAR_HEADS:
        return 'sg'
    if any(w in sub.split() for w in AMOUNT_WORDS) and re.match(r'^(ten|fifty|two|one|twenty)\b', sub):
        return 'sg'
    return '?'


RULE = {
    'each of': ("'Each of' with a plural noun is a singular subject",
                "'Each of' ৰ পিছত বহুবচন বিশেষ্য থাকিলেও কৰ্তা একবচন"),
    'every one of': ("'Every one of' takes a singular verb", "'Every one of' একবচন ক্ৰিয়া লয়"),
    'either of': ("'Either of' takes a singular verb", "'Either of' একবচন ক্ৰিয়া লয়"),
    'neither of': ("'Neither of' takes a singular verb", "'Neither of' একবচন ক্ৰিয়া লয়"),
    'one of': ("'One of' takes a singular verb", "'One of' একবচন ক্ৰিয়া লয়"),
    'each and each': ("'Each ... and each ...' stays singular", "'Each ... and each ...' একবচনেই থাকে"),
    'every': ("'Every' with a singular noun takes a singular verb",
              "'Every' ৰ পিছৰ একবচন বিশেষ্যই একবচন ক্ৰিয়া লয়"),
    'indefinite': ("An indefinite pronoun such as everyone, somebody or nobody is singular",
                   "everyone, somebody, nobody ৰ দৰে অনিৰ্দিষ্ট সৰ্বনাম একবচন"),
    'news': ("'News' ends in -s but is singular", "'News' ৰ শেষত -s থাকিলেও একবচন"),
    'subject name': ("A subject name such as mathematics or physics is singular",
                     "mathematics বা physics ৰ দৰে বিষয়ৰ নাম একবচন"),
    'police': ("'Police' and 'cattle' are plural", "'Police' আৰু 'cattle' বহুবচন"),
    'pair noun': ("A pair noun such as trousers or scissors is plural",
                  "trousers বা scissors ৰ দৰে যোৰা বস্তু বহুবচন"),
    'amount': ("A sum of money, a distance or a length of time counts as one amount",
               "ধন, দুৰত্ব বা সময়ৰ এটা জোখ এটা হিচাপেই গণ্য"),
    'and': ("Two subjects joined by 'and' take a plural verb",
            "'and' ৰে যোগ হোৱা দুটা কৰ্তাই বহুবচন ক্ৰিয়া লয়"),
    'one idea': ("A pair that names one idea takes a singular verb",
                 "এটাই ভাৱনা বুজোৱা যোৰে একবচন ক্ৰিয়া লয়"),
    'addition': ("The phrase after 'along with' or 'as well as' does not change the subject",
                 "'along with' বা 'as well as' ৰ পিছৰ অংশই কৰ্তা সলনি নকৰে"),
    'nearer': ("With neither ... nor the verb agrees with the nearer subject",
               "'neither ... nor' ত ক্ৰিয়া ওচৰৰ কৰ্তাৰ সৈতে মিলে"),
    'there': ("After 'there' the verb agrees with the noun that follows",
              "'there' ৰ পিছত অহা বিশেষ্যই ক্ৰিয়া নিৰ্ণয় কৰে"),
    'a number of': ("'A number of' takes a plural verb while 'the number of' is singular",
                    "'A number of' বহুবচন ক্ৰিয়া লয়, 'the number of' একবচন"),
    'the number of': ("'The number of' names one number and takes a singular verb",
                      "'The number of' এটা সংখ্যা বুজায়, সেয়ে একবচন ক্ৰিয়া"),
    'partitive': ("'None of', 'some of' and 'most of' follow the noun after 'of'",
                  "'none of', 'some of', 'most of' ৰ ক্ৰিয়া 'of' ৰ পিছৰ বিশেষ্যই নিৰ্ণয় কৰে"),
    'gerund': ("A gerund used as subject is singular", "কৰ্তা হিচাপে অহা gerund একবচন"),
    'head noun': ("The head noun decides, not the phrase after 'of' or 'on'",
                  "'of' বা 'on' ৰ পিছৰ অংশই নহয়, মূল বিশেষ্যই নিৰ্ণয় কৰে"),
    'proverb': ("The proverb 'the wages of sin is death' keeps a singular verb",
                "'the wages of sin is death' প্রবাদত একবচন ক্ৰিয়া থাকে"),
    'title': ("A title or a country name that ends in -s is singular",
              "-s ৰে শেষ হোৱা গ্ৰন্থ বা দেশৰ নাম একবচন"),
    'collective': ("A collective noun is treated as one body and takes a singular verb",
                   "সমষ্টিবাচক বিশেষ্য এটা গোট হিচাপে লোৱা হয়, সেয়ে একবচন ক্ৰিয়া"),
}


def rule_of(stem):
    """Return (key, english, assamese) naming the rule that settles this subject."""
    sub = subject_part(stem).lower()
    for prefix, key in (('each of', 'each of'), ('every one of', 'every one of'), ('either of', 'either of'),
                        ('neither of', 'neither of'), ('one of', 'one of'),
                        ('each boy and each girl', 'each and each')):
        if sub.startswith(prefix):
            return (key,) + RULE[key]
    if re.match(r'^(everyone|somebody|nobody)\b', sub):
        return ('indefinite',) + RULE['indefinite']
    if sub.startswith('every '):
        return ('every',) + RULE['every']
    if sub.startswith('the news'):
        return ('news',) + RULE['news']
    if sub.split()[-1] in ('mathematics', 'physics'):
        return ('subject name',) + RULE['subject name']
    head = sub.split()[-1].strip('.,')
    if head in PLURAL_HEADS:
        key = 'police' if head in ('police', 'cattle') else 'pair noun'
        return (key,) + RULE[key]
    if any(p in sub for p in PROPER):
        return ('proverb' if 'wages' in sub else 'title',) + RULE['proverb' if 'wages' in sub else 'title']
    if 'neither' in sub and 'nor' in sub:
        return ('nearer',) + RULE['nearer']
    if 'either' in sub and ' or ' in sub:
        return ('nearer',) + RULE['nearer']
    if 'not only' in sub and 'but also' in sub:
        return ('nearer',) + RULE['nearer']
    if re.match(r'^the number of', sub):
        return ('the number of',) + RULE['the number of']
    if re.match(r'^a (number|lot) of', sub):
        return ('a number of',) + RULE['a number of']
    if re.match(r'^(none|some|most|all) of', sub):
        return ('partitive',) + RULE['partitive']
    if sub.startswith(('swimming', 'reading books')):
        return ('gerund',) + RULE['gerund']
    if sub.startswith(('the quality of', 'a bouquet of', 'the books on the shelf')):
        return ('head noun',) + RULE['head noun']
    if ' as well as ' in sub or ', along with' in sub or ', together with' in sub:
        return ('addition',) + RULE['addition']
    if re.match(r'^there\b', sub):
        return ('there',) + RULE['there']
    if ' and ' in sub:
        left, right = [x.strip() for x in sub.split(' and ', 1)]
        if (left.split()[-1], right.split()[0]) in ONE_IDEA:
            return ('one idea',) + RULE['one idea']
        return ('and',) + RULE['and']
    if sub.split()[-1] in SINGULAR_HEADS:
        return ('collective',) + RULE['collective']
    if any(w in sub.split() for w in AMOUNT_WORDS) and re.match(r'^(ten|fifty|two|one|twenty)\b', sub):
        return ('amount',) + RULE['amount']
    return ('?', 'The subject decides the verb', 'কৰ্তাই ক্ৰিয়া নিৰ্ণয় কৰে')


def form_class(opt):
    low = opt.lower()
    if low in SG3:
        return 'sg'
    if low in SG1:
        return 'sg1'
    if low in PLURAL:
        return 'pl'
    if low in NEUTRAL:
        return 'neutral'
    return '?'


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = body(q)
        key = q['options'][q['correct']]['en']
        want = decide(stem)
        if want == '?':
            print('row %2d subject not recognised: %r' % (i, subject_part(stem)))
            bad += 1
            continue
        hits = [o['en'] for o in q['options'] if form_class(o['en']) == want]
        if len(hits) != 1 or hits[0] != key:
            print('row %2d subject %r wants %s; options matching %r; key %r'
                  % (i, subject_part(stem), want, hits, key))
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())

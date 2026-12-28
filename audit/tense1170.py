"""Batch 1170: the time marker of each row fixes the tense, and the tense fixes the form."""

MARKERS = [
    ('at 8 a.m. tomorrow', 'future continuous', 'ভৱিষ্যৎ চলিত'),
    ('by 8 a.m. tomorrow', 'future perfect', 'পূৰ্ণ ভৱিষ্যৎ'),
    ('at 8 a.m. yesterday', 'past continuous', 'অতীত চলিত'),
    ('before it rained', 'past perfect', 'পূৰ্ণ অতীত'),
    ('for two hours', 'present perfect continuous', 'পূৰ্ণ বৰ্তমান চলিত'),
    ('every day', 'simple present', 'সৰল বৰ্তমান'),
    ('already', 'present perfect', 'পূৰ্ণ বৰ্তমান'),
    ('yesterday', 'simple past', 'সৰল অতীত'),
    ('tomorrow', 'simple future', 'সৰল ভৱিষ্যৎ'),
    ('now', 'present continuous', 'বৰ্তমান চলিত'),
]

RULES_EN = {
    'simple present': ('a habit marked by “every day” takes the simple present, and a third person singular subject '
                       'takes the -s form'),
    'present continuous': 'an action going on at this moment, marked by “now”, takes am/is/are + -ing',
    'present perfect': 'a finished action placed by “already” takes has/have + past participle',
    'present perfect continuous': ('an action running for a period, marked by “for two hours”, takes has/have been '
                                  '+ -ing'),
    'simple past': 'a finished action marked by “yesterday” takes the past form',
    'past continuous': ('an action in progress at a past moment, marked by “at 8 a.m. yesterday”, takes was/were '
                        '+ -ing'),
    'past perfect': ('the earlier of two past actions, marked by “before it rained”, takes had + past participle'),
    'simple future': 'a future action marked by “tomorrow” takes will + base form',
    'future continuous': ('an action in progress at a future moment, marked by “at 8 a.m. tomorrow”, takes will be '
                          '+ -ing'),
    'future perfect': ('an action finished by a future moment, marked by “by 8 a.m. tomorrow”, takes will have '
                       '+ past participle'),
}

RULES_AS = {
    'simple present': '“every day” ৰে বুজোৱা অভ্যাসত সৰল বৰ্তমান কাল লাগে, তৃতীয় পুৰুষ একবচন কৰ্তাই -s ৰূপ লয়',
    'present continuous': '“now” ৰে বুজোৱা চলি থকা কামত am/is/are + -ing লাগে',
    'present perfect': '“already” ৰে চিহ্নিত শেষ হোৱা কামত has/have + পূৰ্ণ কৃদন্ত লাগে',
    'present perfect continuous': '“for two hours” ৰে সময় ধৰি চলি থকা কামত has/have been + -ing লাগে',
    'simple past': '“yesterday” ৰে চিহ্নিত শেষ হোৱা কামত অতীত ৰূপ লাগে',
    'past continuous': '“at 8 a.m. yesterday” ৰে অতীতৰ এটা মুহূৰ্তত চলি থকা কামত was/were + -ing লাগে',
    'past perfect': '“before it rained” ৰে আগতে হোৱা কামত had + পূৰ্ণ কৃদন্ত লাগে',
    'simple future': '“tomorrow” ৰে ভৱিষ্যতৰ কামত will + মূল ৰূপ লাগে',
    'future continuous': '“at 8 a.m. tomorrow” ৰে ভৱিষ্যতৰ মুহূৰ্তত চলি থকা কামত will be + -ing লাগে',
    'future perfect': '“by 8 a.m. tomorrow” ৰে ভৱিষ্যতৰ এটা সময়লৈ শেষ হোৱা কামত will have + পূৰ্ণ কৃদন্ত লাগে',
}


def marker(sentence):
    for text, tense, _as in MARKERS:
        if text in sentence:
            return text, tense
    return None, None

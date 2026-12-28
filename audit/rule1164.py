"""Batch 1164: the narration rule each row rests on, built from the row's own two sentences."""
import re

import sent1164 as S

PAIRS_SPECIAL = [
 ('had been', 'was', 'was', 'had been'),
 ('had seen', 'saw', 'saw', 'had seen'),
 ('had eaten', 'ate', 'have eaten', 'had eaten'),
 ('had finished', 'finished', 'have finished', 'had finished'),
 ('had a pen', 'have a pen', 'have', 'had'),
 ('had to', 'must', 'must', 'had to'),
 ('would', 'shall', 'shall', 'would'),
 ('would', 'will', 'will', 'would'),
 ('might', 'may', 'may', 'might'),
 ('could', 'can', 'can', 'could'),
]

PLAIN = [
 ('was', 'am'), ('was', 'is'), ('were', 'are'), ('did', 'does'), ('did', 'do'),
 ('had', 'has'), ('had', 'have'), ('liked', 'likes'), ('wanted', 'wants'), ('needed', 'needs'),
 ('sang', 'sings'), ('ran', 'runs'), ('rose', 'rises'), ('boiled', 'boils'),
 ('revolved', 'revolves'), ('made', 'make'), ('shone', 'shines'), ('flew', 'fly'),
 ('melted', 'melts'), ('had called', 'did call'), ('had passed', 'did pass'),
]

GROUP = {
 'statement': ('the reporting verb is in the past, so the tense steps back and “that” joins the two clauses',
               'ৰিপৰ্টিং ক্ৰিয়া অতীতত, সেয়ে কাল এখোজ পিছুৱায় আৰু “that” ৰে দুয়ো উপবাক্য জোড়া লাগে'),
 'wh_question': ('the reported question drops its question order and takes “asked” with the wh-word first',
                 'প্ৰশ্নটোৰ প্ৰশ্ন-ক্ৰম আঁতৰি “asked” আৰু প্ৰশ্নশব্দ আগত বহে'),
 'yes_question': ('a yes/no question becomes “asked if” with the statement order and the tense stepped back',
                  'হয়/নহয় প্ৰশ্ন “asked if” ৰ সৈতে বিবৃতি-ক্ৰমত ৰূপান্তৰিত হয় আৰু কাল পিছুৱায়'),
 'imperative': ('the command becomes “ordered + object + to + base verb”, and “here” becomes “there”',
                'আদেশ “ordered + কৰ্ম + to + মূল ক্ৰিয়া” হয়, আৰু “here” ৰ ঠাইত “there”'),
 'exclamation': ('the exclamation becomes “exclaimed that” with “what a/how” turned into “very + adjective”',
                 'আবেগ-বাক্য “exclaimed that” হয় আৰু “what a/how” ৰ ঠাইত “very + বিশেষণ”'),
 'optative': ('the wish becomes “wished that” and “may” steps back to “might”',
              'প্ৰাৰ্থনা “wished that” হয় আৰু “may” পিছুৱাই “might” হয়'),
 'universal': ('a universal truth keeps its present tense, so only the reporting verb and “that” change',
               'সাৰ্বজনীন সত্যই নিজৰ বৰ্তমান কাল ৰাখে, সেয়ে কেৱল ৰিপৰ্টিং ক্ৰিয়া আৰু “that” সলনি হয়'),
}


def group_of(i):
    if i < 61:
        return 'statement'
    if i < 69 or i in (61, 62, 63, 64, 65, 66, 67, 68):
        return 'wh_question' if i < 69 else 'yes_question'
    if i < 81:
        return 'yes_question'
    if i < 91:
        return 'imperative'
    if i < 111:
        return 'exclamation'
    if i < 119:
        return 'optative'
    return 'universal'


def shift_pair(quote, key):
    for needle, qneedle, old, new in PAIRS_SPECIAL:
        if needle in key and qneedle in quote:
            return old, new
    for new, old in PLAIN:
        if new in key.split() and old in quote.split():
            return old, new
    return None, None


def rule(i, q):
    en_stem = q['q']['en']
    quote = re.sub(r'^Change into indirect speech:\s*', '', en_stem).strip()
    key = q['options'][q['correct']]['en']
    g = group_of(i)
    g_en, g_as = GROUP[g]
    old, new = shift_pair(quote, key)
    told = 'said to me' in quote or 'said to him' in quote or 'said to her' in quote
    if g == 'statement' and told:
        g_en += ', and “said to” becomes “told”'
        g_as += ', আৰু “said to” ৰ ঠাইত “told”'
    en = 'In %s %s' % (quote, g_en)
    as_ = '%s — %s' % (quote, g_as)
    if old and new:
        en += ', so “%s” becomes “%s”' % (old, new)
        as_ += ', সেয়ে “%s” → “%s”' % (old, new)
    en += '.'
    as_ += '।'
    if g == 'imperative' and 'not ' in key and 'not ' not in quote:
        en += ' The negative command takes “not to”.'
        as_ += ' নঞৰ্থক আদেশ “not to” লয়।'
    return en, as_, S.SENT[i]

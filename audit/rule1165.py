"""Batch 1165: the non-finite rule each row turns on, with the trigger word taken from the sentence."""
import re

GROUPS = [(0, 38, 'gerund'), (39, 76, 'to_inf'), (77, 96, 'bare'), (97, 105, 'present_part'),
          (106, 111, 'past_part'), (112, 121, 'perfect_part'), (122, 131, 'passive'),
          (132, 141, 'adj_to_inf'), (142, 150, 'gerund_subject')]

TEMPLATE = {
 'gerund': ('“%s” is one of the verbs that take a gerund, so the blank is “%s”, never “to + verb”.',
            '“%s” লগা ক্ৰিয়াই ক্ৰিয়া-বিশেষ্য (-ing) লয়, সেয়ে খালী ঠাইত “%s”, “to + ক্ৰিয়া” নহয়।'),
 'to_inf': ('“%s” takes a to-infinitive, so the blank is “%s”, not a gerund or a past form.',
            '“%s” লগা ক্ৰিয়াই to + মূল ক্ৰিয়া লয়, সেয়ে খালী ঠাইত “%s”, -ing বা অতীত ৰূপ নহয়।'),
 'bare': ('“%s” is followed by the bare infinitive, so the blank is “%s” without “to”.',
          '“%s” ৰ পিছত to নোহোৱা মূল ক্ৰিয়া আহে, সেয়ে খালী ঠাইত “%s”, “to” নালাগে।'),
 'present_part': ('The -ing participle describes the noun or opens a clause, so “%s” is right and a finite form cannot stand there.',
                   'খালী ঠাইত -ing কৃদন্তই বিশেষণ বা উপবাক্য গঢ়ে, সেয়ে “%s” শুদ্ধ, সমাপিকা ৰূপ ইয়াত নাখাটে।'),
 'past_part': ('The noun has received the action, so the past participle “%s” is the adjective here, not -ing or a finite form.',
               'বিশেষ্যই ক্ৰিয়া গ্ৰহণ কৰিছে, সেয়ে পূৰ্ণ কৃদন্ত “%s” ইয়াত বিশেষণ, -ing বা সমাপিকা ৰূপ নহয়।'),
 'perfect_part': ('The clause names an action finished before the main verb, so “Having + past participle” — “%s” — is right.',
                  'উপবাক্যই মূল ক্ৰিয়াৰ আগতে শেষ হোৱা কাম বুজায়, সেয়ে “Having + পূৰ্ণ কৃদন্ত” — “%s” — শুদ্ধ।'),
 'passive': ('The subject receives the action, so the passive non-finite “%s” is right.',
             'কৰ্তাই ক্ৰিয়া গ্ৰহণ কৰে, সেয়ে নিষ্ক্ৰিয় অ-সমাপিকা ৰূপ “%s” শুদ্ধ।'),
 'adj_to_inf': ('“%s” needs a to-infinitive after it, so the blank is “%s”.',
                '“%s” ৰ পিছত to + ক্ৰিয়া লাগে, সেয়ে খালী ঠাইত “%s”।'),
 'gerund_subject': ('The blank is the subject of the sentence, so the gerund “%s” is right and “to + verb” would change the frame.',
                    'খালী ঠাই বাক্যৰ কৰ্তা, সেয়ে ক্ৰিয়া-বিশেষ্য “%s” শুদ্ধ, “to + ক্ৰিয়া” ইয়াত নাখাটে।'),
}

TRIG = {
 77: 'let', 78: 'made', 79: 'let', 80: 'made', 81: 'had better', 82: 'would rather', 83: 'can',
 84: 'must', 85: 'dare not', 86: 'need not', 87: 'heard', 88: 'watched', 89: 'felt', 90: 'noticed',
 91: 'let', 92: 'made', 93: 'saw', 94: 'had better', 95: 'would rather', 96: 'cannot but',
 97: 'the crying baby', 98: 'Looking through the window', 99: 'Walking down the road',
 100: 'the dancing girl', 101: 'stood at the door, waiting', 102: 'Hearing the news',
 103: 'the falling leaves', 104: 'kept me', 105: 'found her', 106: 'the broken glass',
 107: 'the torn book', 108: 'the broken window', 109: 'the damaged car', 110: 'a broken chair',
 111: 'the written letter', 112: 'Having finished his work', 113: 'Having written the letter',
 114: 'Having eaten his dinner', 115: 'Having learnt the truth', 116: 'Having won the match',
 117: 'Having walked for hours', 118: 'Having read the book', 119: 'Having heard the news',
 120: 'Having noticed the mistake', 121: 'Having answered all the questions',
 132: 'It is easy', 133: 'too weak', 134: 'old enough', 135: 'It is important',
 136: 'the first', 137: 'nothing', 138: 'no time', 139: 'likely', 140: 'kind of you',
 141: 'happy',
}


def group_of(i):
    for lo, hi, name in GROUPS:
        if lo <= i <= hi:
            return name
    raise ValueError(i)


def trigger(sentence):
    head = sentence.split('___')[0].strip().rstrip(',')
    toks = head.split()
    return toks[-1] if toks else head


def rule(i, sentence, key):
    g = group_of(i)
    trig = TRIG.get(i) or trigger(sentence)
    en_t, as_t = TEMPLATE[g]
    if g in ('gerund', 'to_inf', 'bare', 'adj_to_inf'):
        return en_t % (trig, key), as_t % (trig, key)
    return en_t % key, as_t % key

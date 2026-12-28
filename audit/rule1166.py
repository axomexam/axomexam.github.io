"""Batch 1166: the collocation rule each row rests on."""

ADJ = set('''good afraid interested proud fond married angry different capable addicted famous responsible
satisfied ashamed aware confident jealous guilty anxious accustomed engaged eligible keen popular sorry thankful
worried blind deaf expert weak rich slow quick fit ready curious careful careless delighted pleased disappointed
familiar friendly cruel kind polite grateful indebted related devoted opposed used superior inferior senior junior
equal indifferent sensitive liable subject exposed committed'''.split())

VERB = set('''agree depends insisted consists belongs listen Look waited asked applied apologised believes
congratulated prevented protect recovered suffers deals dealt indulged resulted succeeded accused suspect reminded
informed warned aimed arrived sat stood worked wrote came went talked died walked flows jumped climbed flew lies
leaned left put poured fell ran swam marched hid placed drove looked lives divided distributed'''.split())

TIME = ('2015', '1990', 'five years', 'Monday', '5 p.m', 'morning', 'time', 'the night', 'the rain stopped')

TEMPLATES = {
 'adj': ('The adjective “%s” takes the preposition “%s” and no other.',
         '“%s” বিশেষণে “%s” পদান্বয়ী অব্যয় লয়, আন নালাগে।'),
 'verb': ('The verb “%s” takes the preposition “%s” after it.',
          '“%s” ক্ৰিয়াৰ পিছত “%s” পদান্বয়ী অব্যয় আহে।'),
 'time': ('The blank marks a time relation, and “%s” is the preposition this time phrase takes.',
          'খালী ঠাইয়ে সময়ৰ সম্পৰ্ক দেখুৱায়, এই সময়-বাক্যাংশই “%s” লয়।'),
 'place': ('The blank names the relation of place or direction, so “%s” is the right preposition here.',
           'খালী ঠাইয়ে ঠাই বা দিশৰ সম্পৰ্ক বুজায়, সেয়ে ইয়াত “%s” শুদ্ধ।'),
 'share': ('The blank says how a group is split, and “%s” is the preposition for that number of people.',
           'খালী ঠাইয়ে গোটটো কেনেকৈ ভগা হৈছে বুজায়, সেই সংখ্যাৰ বাবে “%s” শুদ্ধ।'),
 'choice': ('The blank joins two clauses, and “%s” gives the link this pair of clauses needs.',
            'খালী ঠাইয়ে দুয়ো উপবাক্য জোড়া লাগায়, এই দুয়ো উপবাক্যৰ বাবে “%s” শুদ্ধ সংযোগী।'),
 'article': ('The noun is a named range known to both writer and reader, so “%s” is the article.',
             'বিশেষ্যটো দুয়োপক্ষই জনা নিৰ্দিষ্ট নাম, সেয়ে “%s” article শুদ্ধ।'),
 'verbform': ('The time phrase decides the tense, so the verb form is “%s”.',
              'সময়-বাক্যাংশই কাল নিৰ্ধাৰণ কৰে, সেয়ে ক্ৰিয়াৰ ৰূপ “%s”।'),
}

CHOICE_ROWS = {0, 1}
SHARE_ROWS = {2, 3}


def classify(i, sentence):
    if i in CHOICE_ROWS:
        return 'choice'
    left = sentence.split('___')[0].strip().rstrip(',')
    words = left.split()
    if i == 7:
        return 'article'
    if i in (10, 11):
        return 'verbform'
    if len(words) >= 2 and words[-1] in ADJ and words[-2] in ('is', 'are', 'was', 'were'):
        return 'adj'
    if words and words[-1] in VERB:
        return 'verb'
    tail = sentence.split('___')[-1]
    if any(t in tail for t in TIME):
        return 'time'
    return 'place'


def subject_of(i, sentence):
    left = sentence.split('___')[0].strip().rstrip(',')
    words = left.split()
    if len(words) >= 2 and words[-1] in ADJ and words[-2] in ('is', 'are', 'was', 'were'):
        return 'adj', words[-1]
    if words and words[-1] in VERB:
        return 'verb', words[-1]
    return None, None


def rule(i, sentence, key):
    g = 'share' if i in SHARE_ROWS else classify(i, sentence)
    en_t, as_t = TEMPLATES[g]
    if g in ('adj', 'verb'):
        _, word = subject_of(i, sentence)
        return en_t % (word, key), as_t % (word, key)
    return en_t % key, as_t % key

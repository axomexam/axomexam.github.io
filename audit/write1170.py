"""Batch 1170: tense label in the instruction, Assamese stems, option glosses and reasons."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import gloss1170 as G  # noqa: E402
import render  # noqa: E402
import tense1170 as T  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/tenses/question-001.json'
PREFIX = 'Choose the correct verb form'

FIVE = {
    0: ('We have been living here ___ 2010.', 'আমি 2010 ___ ইয়াত বাস কৰি আছোঁ।',
        'since marks the point of time a state began, and a point of time takes since',
        'since এ আৰম্ভণিৰ নিৰ্দিষ্ট সময় বোঝায়, সেয়ে নিৰ্দিষ্ট সময়ৰ সৈতে since লাগে'),
    1: ('He has been ill ___ two weeks.', 'তেওঁ দুই সপ্তাহ ___ অসুস্থ হৈ আছে।',
        'for marks a length of time, and a length of time takes for',
        'for এ সময়ৰ দৈৰ্ঘ্য বোঝায়, সেয়ে দৈৰ্ঘ্যৰ সৈতে for লাগে'),
    2: ('You will not pass ___ you work hard.', 'তুমি পৰিশ্ৰম নকৰিলে ___ উত্তীৰ্ণ নহ’বা।',
        'unless means if not, so it carries the negative condition by itself',
        'unless ৰ অৰ্থ যদি নহয়, সেয়ে নঞৰ্থক চৰ্তটো নিজেই লৈ যায়'),
    3: ('The meeting will be held ___ Monday.', 'সভাখন সোমবাৰ ___ অনুষ্ঠিত হ’ব।',
        'a day of the week takes the preposition on',
        'সপ্তাহৰ দিনৰ সৈতে on পদান্বয়ী অব্যয় লাগে'),
    4: ('The book ___ I bought yesterday is interesting.', 'মই কালি কিনা কিতাপখন ___ মনোৰম।',
        'a relative pronoun for a thing is which, while who and whom stand for persons',
        'বস্তুৰ বাবে সাপেক্ষ সৰ্বনাম which, আনহাতে who আৰু whom মানুহৰ বাবে'),
}


def main():
    qs = json.load(open('/tmp/b1170.json', encoding='utf8'))
    for i, q in enumerate(qs):
        en = q['q']['en']
        key = q['options'][q['correct']]['en']
        if i in FIVE:
            sentence, stem_as, rule_en, rule_as = FIVE[i]
            q['q']['en'] = sentence
            q['q']['as'] = stem_as
            filled = sentence.replace('___', key)
            q['explanation'] = {
                'en': 'In “%s” %s, so the blank takes “%s”. The other three options do not fit this place. Check: “%s”'
                      % (sentence, rule_en, key, filled),
                'as': '“%s” বাক্যত %s, সেয়ে খালী ঠাইত “%s”। বাকী তিনিটা বিকল্প ইয়াত নাখাটে। পৰীক্ষা: “%s”'
                      % (sentence, rule_as, key, filled),
            }
        else:
            sentence = en[len(PREFIX):].split(':', 1)[1].strip() if en.startswith(PREFIX) else en
            marker, tense = T.marker(sentence)
            q['q']['en'] = '%s (%s): %s' % (PREFIX, tense, sentence)
            as_name = dict((t2, a2) for _m, t2, a2 in T.MARKERS)[tense]
            q['q']['as'] = 'শুদ্ধ ক্ৰিয়াৰ ৰূপ বাছনি কৰা (%s): %s' % (as_name, sentence)
            filled = sentence.replace('___', key)
            q['explanation'] = {
                'en': 'In “%s” the time marker is “%s”, and %s. The other three forms belong to other tenses or '
                      'break the agreement. Check: “%s”' % (sentence, marker, T.RULES_EN[tense], filled),
                'as': '“%s” বাক্যত সময়-চিহ্ন “%s”, আৰু %s। বাকী তিনিটা ৰূপ অন্য কালৰ বা কৰ্তাৰ সৈতে মিলা নাই। '
                      'পৰীক্ষা: “%s”' % (sentence, marker, T.RULES_AS[tense], filled),
            }
        for o in q['options']:
            g = G.gloss(o['en'])
            if g is None:
                raise SystemExit('row %d: no gloss for %r' % (i, o['en']))
            o['as'] = g
    texts = [q['explanation']['en'] for q in qs]
    assert len(set(texts)) == len(texts), 'dup %r' % [t for t in texts if texts.count(t) > 1][:1]
    bad = [(i, [o['as'] for o in q['options']]) for i, q in enumerate(qs) if len({o['as'] for o in q['options']}) != 4]
    assert not bad, 'repeated AS options %r' % bad[:2]
    bad = [i for i, q in enumerate(qs) if q['options'][q['correct']]['en'] not in q['explanation']['en']]
    assert not bad, 'key not named %r' % bad
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()

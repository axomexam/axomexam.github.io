"""Batch 1160: Assamese stems, option glosses and reasons for the articles and determiners bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import opt1160 as O  # noqa: E402
import render  # noqa: E402
import rule1160 as R  # noqa: E402
import sent1160 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/articles-determiners/question-001.json'
NEED = {
 'a': ('the indefinite article that stands before a consonant sound', 'ব্যঞ্জনধ্বনিৰ আগত বহা অনিৰ্দিষ্ট আৰ্টিকেল'),
 'an': ('the indefinite article that stands before a vowel sound', 'স্বৰধ্বনিৰ আগত বহা অনিৰ্দিষ্ট আৰ্টিকেল'),
 'the': ('the definite article, because the sentence points to one particular thing',
         'নিৰ্দিষ্ট আৰ্টিকেল, কাৰণ বাক্যই এটা নিৰ্দিষ্ট বস্তুলৈ আঙুলিয়ায়'),
 'The': ('the definite article, because the sentence points to one particular thing',
         'নিৰ্দিষ্ট আৰ্টিকেল, কাৰণ বাক্যই এটা নিৰ্দিষ্ট বস্তুলৈ আঙুলিয়ায়'),
 'some': ('the amount word of an affirmative sentence', 'ইতিবাচক বাক্যৰ পৰিমাণবাচক শব্দ'),
 'any': ('the amount word of a negative sentence or a question', 'নঞৰ্থক বা প্ৰশ্ন বাক্যৰ পৰিমাণবাচক শব্দ'),
 'much': ('the quantity word that goes with an uncountable noun', 'অগণনীয় বিশেষ্যৰ সৈতে অহা পৰিমাণবাচক শব্দ'),
 'many': ('the quantity word that goes with a countable plural', 'গণনীয় বহুবচনৰ সৈতে অহা পৰিমাণবাচক শব্দ'),
 'few': ('“few”, which says there is almost none of a countable thing', '“few”, যাৰ অৰ্থ গণনীয় বস্তু প্ৰায় নাই'),
 'Few': ('“few”, which says there is almost none of a countable thing', '“few”, যাৰ অৰ্থ গণনীয় বস্তু প্ৰায় নাই'),
 'a few': ('“a few”, which says there is a small number', '“a few”, যাৰ অৰ্থ গণনীয় বস্তু অলপ আছে'),
 'A few': ('“a few”, which says there is a small number', '“a few”, যাৰ অৰ্থ গণনীয় বস্তু অলপ আছে'),
 'little': ('“little”, which says there is almost none of an uncountable thing',
            '“little”, যাৰ অৰ্থ অগণনীয় বস্তু প্ৰায় নাই'),
 'a little': ('“a little”, which says there is a small amount', '“a little”, যাৰ অৰ্থ অগণনীয় বস্তু অলপ আছে'),
 'each': ('“each”, which takes the members one by one', '“each”, যিয়ে সদস্যসকলক এটা এটাকৈ লয়'),
 'Each': ('“each”, which takes the members one by one', '“each”, যিয়ে সদস্যসকলক এটা এটাকৈ লয়'),
 'every': ('“every”, which covers all the members one by one', '“every”, যিয়ে সকলোকে এটা এটাকৈ সামৰি লয়'),
 'Every': ('“every”, which covers all the members one by one', '“every”, যিয়ে সকলোকে এটা এটাকৈ সামৰি লয়'),
 'either': ('“either”, which picks one of exactly two', '“either”, যিয়ে ঠিক দুটাৰ এটা বাছি লয়'),
 'Either': ('“either”, which picks one of exactly two', '“either”, যিয়ে ঠিক দুটাৰ এটা বাছি লয়'),
 'neither': ('“neither”, which says none of exactly two', '“neither”, যিয়ে ঠিক দুটাৰ এটাও নহয় বুলি কয়'),
 'Neither': ('“neither”, which says none of exactly two', '“neither”, যিয়ে ঠিক দুটাৰ এটাও নহয় বুলি কয়'),
 'this': ('the near singular demonstrative', 'ওচৰৰ একবচন নিৰ্দেশক'),
 'This': ('the near singular demonstrative', 'ওচৰৰ একবচন নিৰ্দেশক'),
 'these': ('the near plural demonstrative', 'ওচৰৰ বহুবচন নিৰ্দেশক'),
 'These': ('the near plural demonstrative', 'ওচৰৰ বহুবচন নিৰ্দেশক'),
 'that': ('the far singular demonstrative', 'দূৰৰ একবচন নিৰ্দেশক'),
 'That': ('the far singular demonstrative', 'দূৰৰ একবচন নিৰ্দেশক'),
 'those': ('the far plural demonstrative', 'দূৰৰ বহুবচন নিৰ্দেশক'),
 'Those': ('the far plural demonstrative', 'দূৰৰ বহুবচন নিৰ্দেশক'),
 'all': ('“all”, which needs a plural verb', '“all”, যাৰ সৈতে বহুবচন ক্ৰিয়া লাগে'),
 'no article': ('no article, which a singular countable noun cannot take',
                'কোনো আৰ্টিকেল নহয়, যিটো একবচন গণনীয় বিশেষ্যই ল’ব নোৱাৰে'),
}
DESC = {
 'a': ('the indefinite article for a consonant sound', 'ব্যঞ্জনধ্বনিৰ অনিৰ্দিষ্ট আৰ্টিকেল'),
 'an': ('the indefinite article for a vowel sound', 'স্বৰধ্বনিৰ অনিৰ্দিষ্ট আৰ্টিকেল'),
 'the': ('the definite article', 'নিৰ্দিষ্ট আৰ্টিকেল'),
 'The': ('the definite article', 'নিৰ্দিষ্ট আৰ্টিকেল'),
 'no article': ('no article at all', 'কোনো আৰ্টিকেল নাই'),
 'this': ('the near singular demonstrative', 'ওচৰৰ একবচন নিৰ্দেশক'),
 'This': ('the near singular demonstrative', 'ওচৰৰ একবচন নিৰ্দেশক'),
 'that': ('the far singular demonstrative', 'দূৰৰ একবচন নিৰ্দেশক'),
 'That': ('the far singular demonstrative', 'দূৰৰ একবচন নিৰ্দেশক'),
 'these': ('the near plural demonstrative', 'ওচৰৰ বহুবচন নিৰ্দেশক'),
 'These': ('the near plural demonstrative', 'ওচৰৰ বহুবচন নিৰ্দেশক'),
 'those': ('the far plural demonstrative', 'দূৰৰ বহুবচন নিৰ্দেশক'),
 'Those': ('the far plural demonstrative', 'দূৰৰ বহুবচন নিৰ্দেশক'),
 'some': ('the affirmative amount word', 'ইতিবাচক পৰিমাণবাচক শব্দ'),
 'any': ('the negative-and-question amount word', 'নঞৰ্থক আৰু প্ৰশ্নৰ পৰিমাণবাচক শব্দ'),
 'much': ('the quantity word for uncountable nouns', 'অগণনীয় বিশেষ্যৰ পৰিমাণবাচক শব্দ'),
 'many': ('the quantity word for countable plurals', 'গণনীয় বহুবচনৰ পৰিমাণবাচক শব্দ'),
 'few': ('“few”, almost none of a countable thing', '“few”, গণনীয় বস্তু প্ৰায় নাই'),
 'Few': ('“few”, almost none of a countable thing', '“few”, গণনীয় বস্তু প্ৰায় নাই'),
 'a few': ('“a few”, a small number', '“a few”, গণনীয় বস্তু অলপ'),
 'A few': ('“a few”, a small number', '“a few”, গণনীয় বস্তু অলপ'),
 'little': ('“little”, almost none of an uncountable thing', '“little”, অগণনীয় বস্তু প্ৰায় নাই'),
 'a little': ('“a little”, a small amount', '“a little”, অগণনীয় বস্তু অলপ'),
 'each': ('“each”, one by one', '“each”, এটা এটাকৈ'),
 'Each': ('“each”, one by one', '“each”, এটা এটাকৈ'),
 'every': ('“every”, all of them one by one', '“every”, সকলোকে এটা এটাকৈ'),
 'Every': ('“every”, all of them one by one', '“every”, সকলোকে এটা এটাকৈ'),
 'either': ('“either”, one of two', '“either”, দুটাৰ এটা'),
 'Either': ('“either”, one of two', '“either”, দুটাৰ এটা'),
 'neither': ('“neither”, none of two', '“neither”, দুটাৰ এটাও নহয়'),
 'Neither': ('“neither”, none of two', '“neither”, দুটাৰ এটাও নহয়'),
 'all': ('“all”, the whole group with a plural verb', '“all”, গোটেই গোট, বহুবচন ক্ৰিয়াৰ সৈতে'),
}
WHY_AS = {
 'rivers take the definite article': 'নদীৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'oceans take the definite article': 'মহাসাগৰৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'mountain ranges take the definite article': 'পৰ্বতমালাৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'newspapers take the definite article': 'বাতৰি কাকতৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'holy books take the definite article': 'পৱিত্ৰ গ্ৰন্থৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'musical instruments take the definite article': 'বাদ্যযন্ত্ৰৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'a whole people is named with the definite article': 'গোটেই জাতিটোৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'ordinals take the definite article': 'ক্ৰমবাচক শব্দৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'an adjective used as a class of people takes the definite article': 'শ্ৰেণীবাচক বিশেষণৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'island groups take the definite article': 'দ্বীপপুঞ্জৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'deserts take the definite article': 'মৰুভূমিৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'organisations take the definite article': 'সংগঠনৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'famous monuments take the definite article': 'বিখ্যাত স্মৃতিস্তম্ভৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'bays and seas take the definite article': 'উপসাগৰ আৰু সাগৰৰ নামৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'superlatives take the definite article': 'সৰ্বোত্তম স্তৰৰ আগত নিৰ্দিষ্ট আৰ্টিকেল বসে',
 'this points to one thing near the speaker': '“this” য়ে কওঁ‌তাৰ ওচৰৰ এটা বস্তু দেখুৱায়',
 'these points to several things near the speaker': '“these” য়ে কওঁ‌তাৰ ওচৰৰ কেইবাটাও বস্তু দেখুৱায়',
 'that points to one thing away from the speaker': '“that” য়ে কওঁ‌তাৰ পৰা আঁতৰৰ এটা বস্তু দেখুৱায়',
 'those points to several things away from the speaker': '“those” য়ে কওঁ‌তাৰ পৰা আঁতৰৰ কেইবাটাও বস্তু দেখুৱায়',
 'this points to what is present and near': '“this” য়ে এতিয়া উপস্থিত আৰু ওচৰৰ কথাটো দেখুৱায়',
 'those points to days that are away, in the past': '“those” য়ে অতীতৰ আঁতৰত থকা দিনবোৰলৈ আঙুলিয়ায়',
}

VOWEL_LETTER_CONS_SOUND = {
 'university': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'European': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'useful': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'unique': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'union': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'unit': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'uniform': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'unicorn': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'ewe': ('starts with a vowel letter but opens with the “you” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ইউ” ধ্বনি শুনা যায়'),
 'one-eyed': ('starts with a vowel letter but opens with the “w” sound', 'স্বৰবৰ্ণৰে আৰম্ভ হ’লেও “ৱ” ধ্বনি শুনা যায়'),
 'yellow': ('opens with the “y” consonant sound', '“ৱাই” ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়'),
 'year': ('opens with the “y” consonant sound', '“ৱাই” ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়'),
 'young': ('opens with the “y” consonant sound', '“ৱাই” ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়'),
}
SILENT_H = {'hour', 'honest', 'heir', 'honour'}
LETTER_VOWEL = set('aefhilmnorsx')  # the spoken name of these letters ends in a vowel sound


def np_of(sent):
    m = re.search(r'___\s+([^.?!,]+)', sent)
    return m.group(1).strip() if m else ''


def sound(np_):
    word = np_.split()[0].strip('.,')
    low = word.lower()
    if low in SILENT_H:
        return ('has a silent h, so it opens with a vowel sound', 'ইয়াৰ h নীৰৱ, সেয়ে আৰম্ভণিতে স্বৰধ্বনি আছে')
    if low in VOWEL_LETTER_CONS_SOUND:
        return VOWEL_LETTER_CONS_SOUND[low]
    if re.fullmatch(r'[A-Z]{2,}[a-z]*', word):
        if word[0].lower() in LETTER_VOWEL:
            return ('is read with a letter name that begins with a vowel sound',
                    'আখৰটোৰ নাম স্বৰধ্বনিৰে আৰম্ভ হয়')
        return ('is read with a letter name that begins with a consonant sound',
                'আখৰটোৰ নাম ব্যঞ্জনধ্বনিৰে আৰম্ভ হয়')
    if low[0] in 'aeiou':
        return ('opens with a vowel sound', 'আৰম্ভণিতে স্বৰধ্বনি আছে')
    return ('opens with a consonant sound', 'আৰম্ভণিতে ব্যঞ্জনধ্বনি আছে')


def others_clause(key, q):
    en, as_ = [], []
    for o in q['options']:
        if o['en'] == key:
            continue
        de, da = DESC[o['en']]
        en.append('%s is %s' % (o['en'], de))
        as_.append('%s (%s)' % (o['en'], da))
    return '; '.join(en), '; '.join(as_)


def main():
    qs = json.load(open('/tmp/b1160.json', encoding='utf8'))
    for r, q in enumerate(qs):
        sent = re.sub(r'^Choose the correct article:\s*', '', q['q']['en']).strip()
        key = q['options'][q['correct']]['en']
        np_ = np_of(sent)
        filled = sent.replace('___', key).rstrip('.')
        filled_as = S.SENT[sent].replace('___', key).rstrip('।')
        need_en, need_as = NEED[key]
        if key in ('a', 'an'):
            ev_en, ev_as = sound(np_)
            en = ('The blank needs %s, and “%s” %s, so “%s” is the form English uses here.'
                  % (need_en, np_, ev_en, key))
            as_ = ('খালী ঠাইত %s লাগে, আৰু “%s” ৰ ক্ষেত্ৰত %s, সেয়ে ইয়াত “%s” বহে।'
                   % (need_as, np_, ev_as, key))
        elif r in R.THE:
            tid, npn, why = R.THE[r]
            en = ('The blank needs %s, and “%s” is it: %s, and “%s” is that particular thing.'
                  % (need_en, key, why, npn))
            as_ = ('খালী ঠাইত %s লাগে, আৰু “%s” য়েই সেয়া: %s, আৰু “%s” সেই নিৰ্দিষ্ট বস্তুটো।'
                   % (need_as, key, WHY_AS[why], npn))
        else:
            tid, npn, why = R.DET[r]
            en = ('The blank needs %s, and “%s” is it: %s, and the noun is “%s”.'
                  % (need_en, key, why, npn))
            as_ = ('খালী ঠাইত %s লাগে, আৰু “%s” য়েই সেয়া: %s, আৰু বিশেষ্যটো “%s”。'
                   % (need_as, key, WHY_AS.get(why, 'বাক্যৰ অৰ্থই এই শব্দটো বিচাৰে'), npn))
        oe, oa = others_clause(key, q)
        en += ' The other three cannot stand there - %s.' % oe
        as_ += ' বাকী তিনিটা তাত বহিব নোৱাৰে - %s।' % oa
        en += ' Check: “%s”' % filled
        as_ += ' পৰীক্ষা: “%s”' % filled_as
        q['explanation'] = {'en': en, 'as': as_}
        q['q']['as'] = 'শুদ্ধ আৰ্টিকেল বা নিৰ্ধাৰক বাছনি কৰা: ' + S.SENT[sent]
        for o in q['options']:
            o['as'] = O.OPT[o['en']]
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('duplicate reason: %r' % [t for t in texts if texts.count(t) > 1][:1])
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if key not in q['explanation']['en'].split('.')[0]:
            raise SystemExit('row %d: first sentence does not name %r' % (i, key))
    bad = [(i, [o['en'] for o in q['options']]) for i, q in enumerate(qs)
           if len({o['en'] for o in q['options']}) != 4]
    if bad:
        raise SystemExit('row with repeated options: %r' % bad[:3])
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()

"""Batch 1157: tone options, glosses, Assamese stems and reasons for the precis bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import opt1157 as O  # noqa: E402
import render  # noqa: E402
import sents1156 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/precis-summary/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
LEAD = {
 'Which title best fits the passage?': 'কোনটো শিৰোনামে অনুচ্ছেদটোৰ লগত আটাইতকৈ ভাল মিলে?',
 'What is the main idea of the passage?': 'অনুচ্ছেদটোৰ মূল ভাৱনা কি?',
 'Which statement best summarises the passage?': 'কোনটো বাক্যই অনুচ্ছেদটো আটাইতকৈ ভালদৰে সাৰাংশ দিয়ে?',
 'The passage is mainly concerned with': 'অনুচ্ছেদটো মূলতঃ সম্পৰ্কিত',
 'Which statement is true according to the passage?': 'অনুচ্ছেদ অনুসৰি কোনটো বাক্য সত্য?',
 "The author's purpose is to": 'লেখকৰ উদ্দেশ্য হৈছে',
 'The tone of the passage is': 'অনুচ্ছেদটোৰ সুৰ হৈছে',
 'Read the passage:': 'অনুচ্ছেদ পঢ়া:',
}
# the passage does not do what these tones would need, so they cannot be its tone
FAILS = {
 'Celebratory': ('it would need rejoicing', 'ই আনন্দ উদযাপনৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Advisory': ('it would need instructions to the reader', 'ই পাঠকক নিৰ্দেশনা দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Motivational': ('it would need a call to effort', 'ই পৰিশ্ৰমৰ বাবে প্ৰেৰণা দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Cautionary': ('it would need a warning', 'ই সতৰ্কবাণী দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Appreciative': ('it would need praise', 'ই প্ৰশংসা কৰাৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Persuasive': ('it would need an argument meant to convince', 'ই পতিয়নতুল্য যুক্তি দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Concerned': ('it would need alarm about a problem', 'ই সমস্যাৰ বাবে উদ্বেগ প্ৰকাশৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Factual': ('it would need a bare record of dates and provisions', 'ই কেৱল তাৰিখ আৰু বিধানৰ ৰেকৰ্ড দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Informative': ('it would need plain reporting only', 'ই কেৱল তথ্য প্ৰদানৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Balanced': ('it would need a “however” that turns the point around', 'ই কথা ঘূৰাই দিয়া এটা বৈপৰীত্যৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Encouraging': ('it would need urging the reader on', 'ই পাঠকক উৎসাহ দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Positive': ('it would need a count of gains', 'ই লাভৰ হিচাপ দিয়াৰ প্ৰয়োজন হ’লহেঁতেন'),
}
KEY_TONE = {
 'Informative': ('it reports facts about the subject and adds no praise, advice or warning',
                 'ই বিষয়টোৰ তথ্য দিয়ে, প্ৰশংসা, পৰামৰ্শ বা সতৰ্কবাণী নিদিয়ে'),
 'Factual': ('it records the date and the provisions as they stand',
             'ই তাৰিখ আৰু বিধান যেনে আছে তেনে লিখি ৰাখে'),
 'Celebratory': ('it describes the festival, the dancing and the singing with delight',
                 'ই উৎসৱ, নাচ আৰু গীত আনন্দৰে বৰ্ণনা কৰে'),
 'Advisory': ('it tells the reader what to do about the subject',
              'ই বিষয়টোৰ বিষয়ে পাঠকক কি কৰিব লাগে কয়'),
 'Encouraging': ('it urges the reader on by saying that even a little helps',
                 'ই অলপ কৰিলেও সহায় হয় বুলি পাঠকক উৎসাহ দিয়ে'),
 'Balanced': ('it gives the benefit first and then turns with “However” to the limit',
              'ই প্ৰথমে লাভ কয়, তাৰ পিছত “তথাপিও” ৰে সীমাবদ্ধতালৈ ঘূৰে'),
 'Cautionary': ('it ends on the harm that follows if trees are cut without replanting',
                'ই পুনৰ ৰোপণ নকৰাকৈ গছ কটিলে হোৱা ক্ষতিৰ কথাৰে শেষ হয়'),
 'Positive': ('it counts up the gains the subject has brought',
              'ই বিষয়টোৱে অনা লাভবোৰ গণনা কৰে'),
 'Concerned': ('it calls the problem serious and lists what causes it',
               'ই সমস্যাটোক গুৰুতৰ বুলি কৈ ইয়াৰ কাৰণবোৰ তালিকা কৰে'),
 'Persuasive': ('it argues that conservation matters for balance in nature',
                'ই যুক্তি দিয়ে যে প্ৰকৃতিৰ ভাৰসাম্যৰ বাবে সংৰক্ষণ প্ৰয়োজন'),
 'Appreciative': ('it calls libraries treasure houses of knowledge',
                  'ই পুথিভঁৰালক জ্ঞানৰ ভঁৰাল বুলি কয়'),
 'Motivational': ('it holds up discipline and planning as the road to success',
                  'ই শৃংখলা আৰু পৰিকল্পনাক সফলতাৰ পথ বুলি দেখুৱায়'),
}
TONE_ROWS = {
 13: ['Celebratory', 'Advisory', 'Motivational'], 20: ['Advisory', 'Cautionary', 'Persuasive'],
 27: ['Celebratory', 'Appreciative', 'Motivational'], 34: ['Celebratory', 'Appreciative', 'Motivational'],
 40: ['Celebratory', 'Cautionary', 'Concerned'], 47: ['Celebratory', 'Appreciative', 'Concerned'],
 54: ['Celebratory', 'Appreciative', 'Motivational'], 61: ['Celebratory', 'Appreciative', 'Motivational'],
 68: ['Celebratory', 'Appreciative', 'Motivational'], 75: ['Celebratory', 'Advisory', 'Motivational'],
 82: ['Celebratory', 'Appreciative', 'Motivational'], 89: ['Celebratory', 'Cautionary', 'Advisory'],
 96: ['Celebratory', 'Appreciative', 'Motivational'], 103: ['Celebratory', 'Appreciative', 'Persuasive'],
 110: ['Advisory', 'Cautionary', 'Motivational'], 117: ['Celebratory', 'Appreciative', 'Motivational'],
 124: ['Celebratory', 'Cautionary', 'Motivational'], 131: ['Celebratory', 'Cautionary', 'Concerned'],
 138: ['Celebratory', 'Appreciative', 'Motivational'], 145: ['Celebratory', 'Appreciative', 'Motivational'],
 152: ['Celebratory', 'Appreciative', 'Motivational'], 159: ['Celebratory', 'Cautionary', 'Advisory'],
 166: ['Celebratory', 'Factual', 'Concerned'],
}


def split(q):
    m = re.search(r'(?:Question:|প্ৰশ্ন:)\s*(.+)$', q['q']['en'], re.S)
    lead = m.group(1).strip()
    body = re.sub(r'^Read the passage:\s*', '', q['q']['en'][:m.start()]).strip()
    return body, lead


def gloss(text):
    return O.OPT.get(text) or S.SENT[text]


def reason(i, q, body, lead, sents):
    s1, sn = sents[0], sents[-1]
    key = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    s1a, sna = S.SENT[s1], S.SENT[sn]
    if lead.startswith('Which title'):
        en = ('As a title, %s covers the whole passage: it opens with “%s” and closes on “%s”, and no sentence leaves that '
              'subject. The other three options each name a different subject that the passage never treats.' % (key, s1, sn))
        as_ = ('শিৰোনাম হিচাপে %s য়ে গোটেই অনুচ্ছেদটো সামৰি লয়: ই “%s” ৰে আৰম্ভ হৈ “%s” ৰে শেষ হয়, আৰু একোটা বাক্যই সেই '
               'বিষয় এৰি নাযায়। বাকী তিনিটা বিকল্পই বেলেগ বেলেগ বিষয়ৰ নাম লয়, যিবোৰ অনুচ্ছেদে আলোচনা নকৰে।'
               % (key_as, s1a, sna))
    elif lead.startswith('The passage is mainly'):
        en = ('The passage stays on one subject from “%s” to “%s”, so what it is mainly concerned with is %s. The other '
              'options name subjects that belong to other passages.' % (s1, sn, key))
        as_ = ('অনুচ্ছেদটো “%s” ৰ পৰা “%s” লৈকে একেই বিষয়ত থাকে, সেয়ে ই মূলতঃ %s সম্পৰ্কিত। বাকী বিকল্পবোৰে আন অনুচ্ছেদৰ '
               'বিষয়ৰ নাম লয়।' % (s1a, sna, key_as))
    elif lead.startswith('What is the main idea'):
        en = ('Put the two ends together - “%s” and “%s” - and the passage carries one thought: %s. The other three options '
              'state the main idea of some other passage.' % (s1, sn, key))
        as_ = ('দুয়োটা মূৰ একেলগ কৰিলে - “%s” আৰু “%s” - অনুচ্ছেদে এটাই ভাৱনা বহন কৰে: %s। বাকী তিনিটা বিকল্পই আন কিবা '
               'অনুচ্ছেদৰ মূল ভাৱনা কয়।' % (s1a, sna, key_as))
    elif lead.startswith('Which statement best summarises'):
        en = ('Compressed to a single sentence the passage says: %s; that keeps both the opening claim “%s” and the closing '
              'point “%s”. The other three options summarise other passages.' % (key, s1, sn))
        as_ = ('এটা বাক্যলৈ চুপচাপ কৰিলে অনুচ্ছেদে কয়: %s; ই আৰম্ভণিৰ দাবী “%s” আৰু শেষৰ কথা “%s” দুয়োটাকে ৰাখে। বাকী তিনিটা '
               'বিকল্পই আন অনুচ্ছেদৰ সাৰাংশ দিয়ে।' % (key_as, s1a, sna))
    elif lead.startswith('Which statement is true'):
        en = ('%s is printed word for word inside the passage, so the passage itself confirms it. The other three sentences '
              'never appear in the passage, so it cannot confirm them.' % key)
        as_ = ('%s অনুচ্ছেদৰ ভিতৰত শব্দে শব্দে ছপা হৈ আছে, সেয়ে অনুচ্ছেদে নিজেই ইয়াক সমৰ্থন কৰে। বাকী তিনিটা বাক্য অনুচ্ছেদত '
               'নাই, সেয়ে ইহঁতক সমৰ্থন কৰিব নোৱাৰে।' % key_as)
    elif lead.startswith("The author's purpose"):
        en = ('The passage reports facts about its subject, starting from “%s”, and never asks the reader to act: that makes '
              '%s the purpose. The other options name an aim that would need a call to action the passage never makes.'
              % (s1, key))
        as_ = ('অনুচ্ছেদে “%s” ৰ পৰা আৰম্ভ কৰি নিজৰ বিষয়ৰ তথ্য দিয়ে, পাঠকক কেতিয়াও কাম কৰিবলৈ নকয়: সেয়ে উদ্দেশ্য %s। বাকী '
               'বিকল্পবোৰে এনে লক্ষ্যৰ নাম লয় যাৰ বাবে কাম কৰিবলৈ আহ্বান প্ৰয়োজন, যিটো অনুচ্ছেদে নিদিয়ে।' % (s1a, key_as))
    else:  # tone
        why_en, why_as = KEY_TONE[key]
        fails = TONE_ROWS[i]
        en = ('The passage opens with “%s” and keeps to that subject throughout: %s, so the tone is %s. None of the other '
              'three fits - %s.' % (s1, why_en, key, '; '.join(FAILS[f][0] for f in fails)))
        as_ = ('অনুচ্ছেদটো “%s” ৰে আৰম্ভ হৈ শেষলৈকে সেই বিষয়তে থাকে: %s, সেয়ে সুৰ %s। বাকী তিনিটা একোৱেই নিমিলে - %s।'
               % (s1a, why_as, key_as, '; '.join(FAILS[f][1] for f in fails)))
    return en, as_


def main():
    qs = json.load(open('/tmp/b1157.json', encoding='utf8'))
    for i, q in enumerate(qs):
        body, lead = split(q)
        sents = [p.strip() for p in re.split(r'(?<=\.)\s+', body) if p.strip()]
        if i in TONE_ROWS:
            key = q['options'][q['correct']]['en']
            rest = list(TONE_ROWS[i])
            new = []
            for j in range(len(q['options'])):
                if j == q['correct']:
                    new.append({'en': key, 'as': gloss(key)})
                else:
                    t = rest.pop(0)
                    new.append({'en': t, 'as': gloss(t)})
            q['options'] = new
        for o in q['options']:
            o['as'] = gloss(o['en'])
        en, as_ = reason(i, q, body, lead, sents)
        q['explanation'] = {'en': en, 'as': as_.translate(DIGITS)}
        stem_as = 'অনুচ্ছেদ পঢ়া: ' + ' '.join(S.SENT[s] for s in sents) + ' প্ৰশ্ন: ' + LEAD[lead]
        q['q']['as'] = stem_as
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        dup = [t for t in set(texts) if texts.count(t) > 1]
        raise SystemExit('two rows share a sentence: %r' % dup[:1])
    bad = [(i, o['en']) for i, q in enumerate(qs) for o in q['options'] if not re.search(r'[\u0980-\u09FF]', o['as'])]
    if bad:
        raise SystemExit('option without Assamese: %r' % bad[:3])
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()

"""Batch 1158: glosses, Assamese stems and reasons for the reading-comprehension bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import opt1157 as O7  # noqa: E402
import lead1158 as L  # noqa: E402
import opt1158 as O  # noqa: E402
import render  # noqa: E402
import sents1156 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/reading-comprehension/question-001.json'
DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
STOP = set('the a an of in and is are was were to by its at on for it with that this as from which can be not but '
           'has have been their they them also than then into such'.split())
TONE_FAILS = {
 'Angry': ('it would need anger', 'ই খং প্ৰকাশৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Sad': ('it would need sorrow', 'ই দুখ প্ৰকাশৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Humorous': ('it would need a joke', 'ই ৰসিকতাৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Funny': ('it would need a joke', 'ই ৰসিকতাৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Sarcastic': ('it would need mockery', 'ই বিদ্ৰূপৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Fearful': ('it would need fear', 'ই ভয়ৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Joyful': ('it would need delight', 'ই আনন্দৰ প্ৰয়োজন হ’লহেঁতেন'),
 'Critical': ('it would need fault-finding', 'ই দোষ ধৰাৰ প্ৰয়োজন হ’লহেঁতেন'),
}
TONE_WHY = {
 'Informative': ('it reports facts and adds no anger, mockery or sorrow', 'ই তথ্য দিয়ে, খং, বিদ্ৰূপ বা দুখ নিদিয়ে'),
 'Factual': ('it records the river, its course and its uses as they stand', 'ই নদী, ইয়াৰ গতি আৰু ব্যৱহাৰ যেনে আছে তেনে লিখে'),
 'Celebratory': ('it describes the festival and its music with delight', 'ই উৎসৱ আৰু ইয়াৰ সংগীত আনন্দৰে বৰ্ণনা কৰে'),
 'Advisory': ('it tells the reader what to do about the subject', 'ই বিষয়টোৰ বিষয়ে পাঠকক কি কৰিব লাগে কয়'),
 'Encouraging': ('it urges the reader on with the thought that even a little helps', 'ই অলপ কৰিলেও সহায় হয় বুলি উৎসাহ দিয়ে'),
 'Balanced': ('it gives the benefit first and then turns with “However” to the limit', 'ই প্ৰথমে লাভ কয়, তাৰ পিছত “তথাপিও” ৰে সীমাবদ্ধতালৈ ঘূৰে'),
 'Cautionary': ('it ends on the harm that follows from cutting trees', 'ই গছ কটিলে হোৱা ক্ষতিৰ কথাৰে শেষ হয়'),
 'Positive': ('it counts up the gains the subject has brought', 'ই বিষয়টোৱে অনা লাভবোৰ গণনা কৰে'),
 'Concerned': ('it calls pollution a serious problem and lists its causes', 'ই প্ৰদূষণক গুৰুতৰ সমস্যা বুলি কৈ কাৰণবোৰ তালিকা কৰে'),
 'Persuasive': ('it argues that conservation matters for balance in nature', 'ই যুুক্তি দিয়ে যে প্ৰকৃতিৰ ভাৰসাম্যৰ বাবে সংৰক্ষণ প্ৰয়োজন'),
 'Appreciative': ('it calls libraries treasure houses of knowledge', 'ই পুথিভঁৰালক জ্ঞানৰ ভঁৰাল বুলি কয়'),
 'Motivational': ('it holds up discipline and planning as the road to success', 'ই শৃংখলা আৰু পৰিকল্পনাক সফলতাৰ পথ বুলি দেখুৱায়'),
}


def split(q):
    m = re.search(r'(?:Question:|প্ৰশ্ন:)\s*(.+)$', q['q']['en'], re.S)
    body = re.sub(r'^Read the passage:\s*', '', q['q']['en'][:m.start()]).strip()
    return body, m.group(1).strip()


def toks(t):
    return {w for w in re.findall(r'[a-z]+', t.lower()) if w not in STOP and len(w) > 2}


def gloss(t):
    return (O.OPT.get(t) or O7.OPT.get(t) or S.SENT[t]).translate(DIGITS)


def support(key, sents):
    kt = toks(key)
    best, score = sents[0], -1
    for s in sents:
        sc = len(kt & toks(s)) - 0.01 * len(s)
        if sc > score:
            best, score = s, sc
    return best


def reason(q, body, lead, sents):
    key = q['options'][q['correct']]['en']
    key_as = q['options'][q['correct']]['as']
    others = [o for j, o in enumerate(q['options']) if j != q['correct']]
    s1 = sents[0]
    if lead.startswith('The tone'):
        why_en, why_as = TONE_WHY[key]
        fails = [o['en'] for o in others]
        en = ('The passage opens with “%s” and keeps to that subject: %s, so the tone is %s. None of the other three '
              'fits - %s.' % (s1, why_en, key, '; '.join(TONE_FAILS[f][0] for f in fails)))
        as_ = ('অনুচ্ছেদটো “%s” ৰে আৰম্ভ হৈ সেই বিষয়তে থাকে: %s, সেয়ে সুৰ %s। বাকী তিনি একোৱেই নিমিলে - %s।'
               % (S.SENT[s1], why_as, key_as, '; '.join(TONE_FAILS[f][1] for f in fails)))
        return en, as_
    if lead.startswith(('What is the main idea', 'What is the passage mainly about', 'The passage is about')):
        en = ('Put the ends of the passage together - “%s” and “%s” - and it carries one thought: %s. The other three '
              'options state the main idea of some other passage, so none of them answers this one.' % (s1, sents[-1], key))
        as_ = ('অনুচ্ছেদৰ দুয়োটা মূৰ একেলগ কৰিলে - “%s” আৰু “%s” - ই এটাই ভাৱনা বহন কৰে: %s। বাকী তিনিটা বিকল্পই আন কিবা '
               'অনুচ্ছেদৰ মূল ভাৱনা, সেয়ে এটাও এই প্ৰশ্নৰ উত্তৰ নহয়।' % (S.SENT[s1], S.SENT[sents[-1]], key_as))
        return en, as_
    word = re.search(r"word '([^']+)'", lead)
    if word:
        w = word.group(1)
        line = next((s for s in sents if re.search(r'\b%s\b' % re.escape(w), s, re.I)), s1)
        en = ('In “%s” the word ‘%s’ carries its plain sense, and %s is the option that gives it. Each of the other three '
              'would change what that sentence says.' % (line, w, key))
        as_ = ('“%s” ত ‘%s’ শব্দটোৱে ইয়াৰ সাধাৰণ অৰ্থকে বুজায়, আৰু %s য়ে সেই অৰ্থটো দিয়ে। বাকী তিনিটাই সেই বাক্যৰ অৰ্থ '
               'সলনি কৰি দিলেহেঁতেন।' % (S.SENT[line], w, key_as))
        return en, as_
    if lead.startswith('Which statement is true'):
        en = ('%s is printed inside the passage, so the passage itself confirms it. The other three are not in it, so '
              'nothing here supports them.' % key)
        as_ = ('%s অনুচ্ছেদৰ ভিতৰত ছপা হৈ আছে, সেয়ে অনুচ্ছেদে নিজেই ইয়াক সমৰ্থন কৰে। বাকী তিনিটা তাত নাই, সেয়ে ইহঁতক '
               'ইয়াৰ পৰা কোনো সমৰ্থন নাই।' % key_as)
        return en, as_
    if re.search(r'\bNOT\b', lead):
        named = None
        for o in q['options']:
            if o['en'] == key:
                continue
            ot = {w.rstrip('s') for w in toks(o['en'])}
            ot = {w[:-3] if w.endswith('ing') and len(w) > 5 else w for w in ot}
            for s in sents:
                st = {w.rstrip('s') for w in toks(s)}
                if ot and ot <= st:
                    named = (o['en'], s)
                    break
            if named:
                break
        if not named:
            raise SystemExit('NOT row without a named distractor: %r' % key)
        en = ('The passage does give %s - “%s” names it - and the other two options stand in the same way, but it never '
              'puts %s in that place. So %s is the one the passage leaves out.' % (named[0], named[1], key, key))
        as_ = ('অনুচ্ছেদে %s দিয়ে আছে - “%s” য়ে ইয়াৰ নাম লয় - আৰু বাকী দুটা বিকল্পও একেই ধৰণে আছে, কিন্তু %s ক সেই '
               'স্থানত কেতিয়াও ৰখা নাই। সেয়ে অনুচ্ছেদে যিটো এৰি দিছে সেয়া %s।'
               % (gloss(named[0]), S.SENT[named[1]], key_as, key_as))
        return en, as_
    line = support(key, sents)
    if lead.startswith('Which is mentioned'):
        en = ('The passage puts %s in that place: “%s”. The other three it does not put there, so only %s answers the '
              'question as the passage words it.' % (key, line, key))
        as_ = ('অনুচ্ছেদে %s ক সেই স্থানত ৰাখে: “%s”। বাকী তিনিটা তাত ৰখা নাই, সেয়ে অনুচ্ছেদৰ ভাষাৰে %s য়েই উত্তৰ।'
               % (key_as, S.SENT[line], key_as))
        return en, as_
    en = ('The passage says “%s”, and %s is the option that matches it. The other three do not fit what that sentence '
          'states, so none of them can be the answer.' % (line, key))
    as_ = ('অনুচ্ছেদে কয় “%s”, আৰু %s য়েই ইয়াৰ লগত মিলা বিকল্প। বাকী তিনিটা সেই বাক্যই কোৱা কথাটোৰ লগত নিমিলে, সেয়ে '
           'এটাও উত্তৰ নহয়।' % (S.SENT[line], key_as))
    return en, as_


def main():
    qs = json.load(open('/tmp/b1158.json', encoding='utf8'))
    for i, q in enumerate(qs):
        body, lead = split(q)
        sents = [p.strip() for p in re.split(r'(?<=\.)\s+', body) if p.strip()]
        for o in q['options']:
            o['as'] = gloss(o['en'])
        en, as_ = reason(q, body, lead, sents)
        q['explanation'] = {'en': en, 'as': as_.translate(DIGITS)}
        q['q']['as'] = ('অনুচ্ছেদ পঢ়া: ' + ' '.join(S.SENT[s] for s in sents) + ' প্ৰশ্ন: ' + L.LEAD[lead])
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        dup = [t for t in texts if texts.count(t) > 1][:1]
        raise SystemExit('two rows share a sentence: %r' % dup)
    bad = [(i, o['en']) for i, q in enumerate(qs) for o in q['options'] if not re.search(r'[\u0980-\u09FF]', o['as'])]
    if bad:
        raise SystemExit('option without Assamese: %r' % bad[:3])
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()

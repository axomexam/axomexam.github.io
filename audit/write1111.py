"""Batch 1111: write the 160 parts-of-speech explanations and glosses from the label the sentence yields."""
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1111  # noqa: E402

F = verify1111.F

GLOSS = {'Noun': 'নাম শব্দ', 'Pronoun': 'সৰ্বনাম', 'Verb': 'ক্ৰিয়া', 'Adjective': 'বিশেষণ',
         'Adverb': 'ক্ৰিয়া বিশেষণ', 'Preposition': 'পদান্বয়ী অব্যয়', 'Conjunction': 'সংযোজক অব্যয়',
         'Interjection': 'আবেগসূচক অব্যয়'}
PROP_EN = {'Noun': 'a noun must name something', 'Pronoun': 'a pronoun must replace a noun',
           'Verb': 'a verb must state an action', 'Adjective': 'an adjective must qualify a noun',
           'Adverb': 'an adverb must tell how, when or where',
           'Preposition': 'a preposition must take a noun phrase after it',
           'Conjunction': 'a conjunction must join two parts',
           'Interjection': 'an interjection must stand as a cry on its own'}
PROP_AS = {'Noun': 'বিশেষ্যই কিবা এটাৰ নাম দিব লাগে', 'Pronoun': 'সৰ্বনামে বিশেষ্যৰ ঠাই ল’ব লাগে',
           'Verb': 'ক্ৰিয়াই কাম বা ঘটনা ক’ব লাগে', 'Adjective': 'বিশেষণে বিশেষ্যৰ গুণ ক’ব লাগে',
           'Adverb': 'ক্ৰিয়া বিশেষণে কেনেকৈ, কেতিয়া বা ক’ত ক’ব লাগে',
           'Preposition': 'পদান্বয়ী অব্যয়ৰ পিছত বিশেষ্য পদ লাগে',
           'Conjunction': 'সংযোজকে দুটা অংশ যোগ কৰিব লাগে',
           'Interjection': 'আবেগসূচকে নিজাকৈ আৱেগ প্ৰকাশ কৰিব লাগে'}
DETERMINERS = {'the', 'a', 'an', 'my', 'his', 'her', 'its', 'those', 'this', 'that', 'your', 'our', 'their'}
TIME_ADV = {'tomorrow', 'here', 'soon', 'before', 'nearby', 'everywhere', 'late'}


def ctx_en(sentence, word, pos):
    prev, nxt = verify1111.locate(sentence, word)
    if pos == 'Noun':
        if prev in DETERMINERS:
            return "it follows %r, which asks for a name" % prev
        if nxt in verify1111.VERBS or nxt in verify1111.AUX:
            return "it is the subject of the verb %r" % nxt
        if prev in verify1111.PREPOSITIONS or prev in verify1111.VERBS:
            return "it is the object after %r" % prev
        return 'it names the thing the sentence is about'
    if pos == 'Pronoun':
        if nxt in verify1111.AUX or nxt in verify1111.VERBS:
            return "it is the subject of %r" % nxt
        return "it is the object after %r" % prev
    if pos == 'Verb':
        if prev in verify1111.AUX:
            return "it carries the action after the auxiliary %r" % prev
        if word.lower().endswith('ed'):
            return 'reports what happened, in the past form'
        if word.lower().endswith('ing'):
            return 'names the action in its -ing form'
        if word.lower().endswith('s'):
            return 'agrees with its singular subject in the -s form'
        return 'is the action word the sentence is built on'
    if pos == 'Adjective':
        if nxt in verify1111.NOUNS:
            return "it describes %r straight away" % nxt
        return "it comes after the linking verb %r and describes the subject" % prev
    if pos == 'Adverb':
        if prev in verify1111.VERBS or prev in verify1111.AUX:
            return "it adds that detail to the verb %r" % prev
        if word.lower() in TIME_ADV:
            return 'it fixes the time or place of the action'
        return 'it tells how the action is done'
    if pos == 'Preposition':
        return "it governs %r" % nxt
    if pos == 'Conjunction':
        if prev and nxt:
            return "it joins %r and %r" % (prev, nxt)
        return 'it joins the two parts of the sentence'
    if pos == 'Interjection':
        return "it stands before %r with its own exclamation mark" % nxt
    return ''


def ctx_as(sentence, word, pos):
    prev, nxt = verify1111.locate(sentence, word)
    if pos == 'Noun':
        if prev in DETERMINERS:
            return "%r ৰ পিছত আহি নাম দিয়ে" % prev
        if nxt in verify1111.AUX or nxt in verify1111.VERBS:
            return "%r ক্ৰিয়াৰ কৰ্তা হিচাপে থাকে" % nxt
        return 'বাক্যৰ বিষয়বস্তুৰ নাম দিয়ে'
    if pos == 'Pronoun':
        if nxt in verify1111.AUX or nxt in verify1111.VERBS:
            return "%r ৰ কৰ্তা হিচাপে থাকে" % nxt
        return "%r ৰ পিছত কৰ্ম হিচাপে থাকে" % prev
    if pos == 'Verb':
        if prev in verify1111.AUX:
            return "%r সহায়ক ক্ৰিয়াৰ পিছত কামটো কয়" % prev
        return 'বাক্যৰ কামটো কয়'
    if pos == 'Adjective':
        if nxt in verify1111.NOUNS:
            return "%r ৰ গুণ কয়" % nxt
        return "%r সংযোগী ক্ৰিয়াৰ পিছত কৰ্তাৰ গুণ কয়" % prev
    if pos == 'Adverb':
        if prev in verify1111.VERBS or prev in verify1111.AUX:
            return "%r ক্ৰিয়াৰ কামটো কেনেকৈ হয় তাক কয়" % prev
        return 'কামটো কেনেকৈ বা কেতিয়া হয় তাক কয়'
    if pos == 'Preposition':
        return "%r ৰ আগত থাকি সম্বন্ধ দেখুৱায়" % nxt
    if pos == 'Conjunction':
        if prev and nxt:
            return "%r আৰু %r যোগ কৰে" % (prev, nxt)
        return 'বাক্যৰ দুটা অংশ যোগ কৰে'
    if pos == 'Interjection':
        return "%r ৰ আগত নিজা বিস্ময়বোধক চিনৰ সৈতে থাকে" % nxt
    return ''


def art(pos):
    return 'an' if pos[0] in 'AEI' else 'a'


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        word, sentence = verify1111.stem_parts(q)
        pos = verify1111.label(sentence, word)
        assert pos == q['options'][q['correct']]['en'], (i, pos)
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], GLOSS[o['en']])
        wrong = next(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        en = ("'%s' is %s %s in this sentence, and the sentence itself shows it: %s. Labelling it %s %s would fail that "
              "test, because %s. Check: in '%s', '%s' is %s %s."
              % (word, art(pos), pos, ctx_en(sentence, word, pos), art(wrong), wrong, PROP_EN[wrong], sentence, word,
                 art(pos), pos))
        as_ = ("'%s' এই বাক্যত %s, আৰু বাক্যই নিজেই তাক দেখুৱায়: %s। ইয়াক %s বুলিলে নহ’ব, কাৰণ %s। পৰীক্ষা: '%s' ৰ '%s' "
               "%s।" % (word, GLOSS[pos], ctx_as(sentence, word, pos), GLOSS[wrong], PROP_AS[wrong], sentence, word,
                        GLOSS[pos]))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()

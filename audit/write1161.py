"""Batch 1161: Assamese stems, option glosses and reasons for the conjunctions bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import opt1161 as O  # noqa: E402
import render  # noqa: E402
import sent1161 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/conjunctions/question-001.json'

# How the two halves of a sentence stand to each other, said in a clause that fits after the relation name.
LINK = {
 'addition': ('simply added together', 'সাধাৰণভাৱে যোগ হয়'),
 'contrast': ('pulling in opposite directions', 'পৰস্পৰ বিৰোধী'),
 'a surprising contrast': ('making the second half a surprise after the first', 'দ্বিতীয় অংশক প্ৰথমৰ পিছত আচৰিত কৰি তোলে'),
 'a choice': ('offered as a choice', 'বিকল্প হিচাপে দিয়া হয়'),
 'negative addition': ('both denied', 'দুয়োটাই নাকচ কৰা হয়'),
 'a result': ('the second half following as a result of the first', 'দ্বিতীয় অংশক প্ৰথমৰ ফল কৰি তোলে'),
 'a cause': ('the second half giving the reason for the first', 'দ্বিতীয় অংশক প্ৰথমৰ কাৰণ কৰি তোলে'),
 'a cause or a time': ('giving the reason and the time together', 'কাৰণ আৰু সময় দুয়োটা দিয়ে'),
 'concession': ('the first half admitted and the second kept', 'প্ৰথম অংশ স্বীকাৰ কৰিও দ্বিতীয়টো ৰাখে'),
 'a condition': ('the first half set as the condition for the second', 'প্ৰথম অংশক দ্বিতীয়ৰ চৰ্ত কৰি তোলে'),
 'a negative condition': ('the absence of the first half set as the condition', 'প্ৰথম অংশৰ অভাৱক চৰ্ত কৰি তোলে'),
 'time up to a point': ('the length of the action marked', 'কামটো কিমান সময় চলিল সেয়া কয়'),
 'earlier time': ('the second half placed before the first', 'দ্বিতীয় অংশক প্ৰথমৰ আগত ৰাখে'),
 'later time': ('the second half placed after the first', 'দ্বিতীয় অংশক প্ৰথমৰ পিছত ৰাখে'),
 'time': ('the time of the action marked', 'কামৰ সময় নিৰ্দেশ কৰে'),
 'two things at one time': ('both halves happening together', 'দুয়োটা অংশ একে সময়তে ঘটায়'),
 'a comparison': ('the two things compared', 'দুটা বস্তুৰ তুলনা কৰে'),
 'a clause link': ('the result clause linked to so or such', 'so বা such ৰ ফল উপবাক্য সংযোগ কৰে'),
 'a sequence': ('one thing placed after the other', 'এটাৰ পিছত আনটো ৰাখে'),
 'an unreal comparison': ('compared to something that is not true', 'অসত্য বস্তুৰ লগত তুলনা কৰে'),
 'a purpose': ('the purpose of the first half named', 'প্ৰথম অংশৰ উদ্দেশ্য কয়'),
 'a precaution': ('a guard against what the second half names', 'দ্বিতীয় অংশই কোৱা কথাৰ পৰা সাৱধান কৰে'),
 'time, after the start': ('the point after which the second half follows marked', 'যিটোৰ পিছত দ্বিতীয় অংশ ঘটে সেই সময় কয়'),
 'a choice between two': ('the choice between the two asked', 'দুটাৰ ভিতৰত কোনটো সোধে'),
 'emphatic addition': ('the second thing added with emphasis', 'দ্বিতীয় কথাটো গুৰুত্ব দি যোগ কৰে'),
 'addition of two': ('two things added as equally true', 'দুটা কথা সমানে সত্য হিচাপে যোগ কৰে'),
 'a fixed correlative pair of time': ('the fixed second half of the pair', 'যোৰটোৰ নিৰ্দিষ্ট দ্বিতীয় অংশ হয়'),
 'the alternative result': ('the result that follows if the first is not obeyed named', 'প্ৰথমটো নমানিলে হোৱা ফল কয়'),
 'an example': ('the thing the first half points at introduced', 'প্ৰথম অংশই দেখুওৱা কথাটো আগবঢ়ায়'),
}


def halves(text):
    left, right = text.split('___', 1)
    return left.strip(' ,;'), right.strip(' ,;.')


def others_clause(key, q):
    en, as_ = [], []
    for o in q['options']:
        if o['en'] == key:
            continue
        de, da = O.DESC[o['en']]
        name = o['en'].replace('...', ' … ')
        en.append('%s carries %s' % (name, de))
        as_.append('%s (%s)' % (name, da))
    return '; '.join(en), '; '.join(as_)


def main():
    qs = json.load(open('/tmp/b1161.json', encoding='utf8'))
    for r, q in enumerate(qs):
        sent = re.sub(r'^Choose the correct conjunction:\s*', '', q['q']['en']).strip()
        key = q['options'][q['correct']]['en']
        rel_en, rel_as = O.DESC[key]
        link_en, link_as = LINK[rel_en]
        left, right = halves(sent)
        al, ar = halves(S.SENT[sent])
        filled = sent.replace('___', key).rstrip('.')
        filled_as = S.SENT[sent].replace('___', key).rstrip('।')
        en = ('The blank needs the conjunction “%s”, and its work here is %s: ' % (key.replace('...', ' … '), rel_en))
        as_ = ('খালী ঠাইত “%s” সংযোজক লাগে, আৰু ইয়াৰ কাম %s: ' % (key.replace('...', ' … '), rel_as))
        if left and right:
            en += '“%s” and “%s” %s.' % (left, right, link_en)
            as_ += '“%s” আৰু “%s” %s।' % (al, ar, link_as)
        else:
            en += ('the blank opens the sentence “%s”, so the relation it gives holds between that clause and the '
                   'one that follows.' % right)
            as_ += ('খালী ঠাইয়ে বাক্যটো “%s” আৰম্ভ কৰিছে, সেয়ে ই দিয়া সম্পৰ্কটো পৰৱৰ্তী উপবাক্যৰ লগত হয়।' % ar)
        oe, oa = others_clause(key, q)
        en += ' The other three would bring another relation - %s - and this sentence has nothing of that kind.' % oe
        as_ += ' বাকী তিনিটাই আন সম্পৰ্ক লৈ আহে - %s - আৰু এই বাক্যত তেনে সম্পৰ্ক নাই।' % oa
        en += ' Check: “%s”' % filled
        as_ += ' পৰীক্ষা: “%s”' % filled_as
        q['explanation'] = {'en': en, 'as': as_}
        q['q']['as'] = 'শুদ্ধ সংযোজক বাছনি কৰা: ' + S.SENT[sent]
        for o in q['options']:
            o['as'] = O.OPT[o['en']]
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('duplicate reason: %r' % [t for t in texts if texts.count(t) > 1][:1])
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if key.replace('...', ' … ') not in q['explanation']['en'].split('.')[0]:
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

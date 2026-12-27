"""Batch 1058: Assamese glosses and explanations for the spelling-correction bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/general-english/vocabulary/spelling-correction/question-001.json'
MEAN = json.load(open('audit/pp1058/mean.json', encoding='utf8'))
MEAN = {int(k): v for k, v in MEAN.items()}

# The rule that decides the spelling of a word whose doubling or letter order is the whole question.
RULE = {
    'receive': 'the old rule "i before e except after c" covers this word, so the "ei" order after "c" is right',
    'accommodate': 'both the "c" and the "m" are doubled, which is the usual trap in this word',
    'accommodation': 'both the "c" and the "m" are doubled, as in the verb it comes from',
    'committee': 'the "m", the "t" and the "e" are each doubled at the end',
    'beginning': 'a word of one syllable with one final consonant doubles it before "-ing"',
    'occurrence': 'the final consonant doubles before the suffix',
    'necessary': 'one "c" and two "s" letters, which is the standard trap in this word',
    'embarrass': 'two "r" letters and two "s" letters',
    'harass': 'one "r" and two "s" letters',
    'possess': 'two "s" letters in the middle and two at the end',
    'occasion': 'two "c" letters and one "s"',
    'assistance': 'two "s" letters at the start and "ance" at the end',
    'attendance': 'two "t" letters and "ance" at the end',
    'apparent': 'two "p" letters and "ent" at the end',
    'assassinate': 'four "s" letters, two on each side of the second "a"',
    'tomorrow': 'one "m" and two "r" letters',
    'February': 'both "r" letters are written, though the second is often dropped in speech',
    'Wednesday': 'the "d" and the "e" after "W" are both written',
    'pronunciation': 'the word keeps "nun" in the middle, unlike the verb "pronounce"',
    'supersede': 'the ending is "sede", not "cede"',
    'seize': 'the "ei" order is correct here although no "c" precedes it',
    'cemetery': 'three "e" letters and no "a" at all',
    'committee ': 'the doubled "m", "t" and "e" all belong to the word',
    'guarantee': 'the "u" after "g" is written even though it is not heard',
    'height': 'the "e" comes before the "i", and the word ends in "ht"',
    'forty': 'the "u" of "four" is dropped in this word',
    'fulfil': 'one "l" at the end in this spelling',
    'skillful': 'the "l" doubles only when the suffix is added to "skill"',
    'truly': 'the "e" of "true" is dropped before "-ly"',
    'argument': 'the "e" of "argue" is dropped before "-ment"',
    'judgement': 'the "e" of "judge" is kept before "-ment" in this spelling',
    'acknowledgement': 'the "e" of "acknowledge" is kept before "-ment"',
    'exaggerate': 'two "g" letters and one "r"',
    'parallel': 'one "r" and two "l" letters at the end',
    'personnel': 'two "n" letters and one "l"',
    'vacuum': 'two "u" letters in a row',
    'eccentric': 'two "c" letters at the start',
    'indispensable': 'the ending is "able", not "ible"',
    'manageable': 'the "e" of "manage" is kept before "-able"',
    'noticeable': 'the "e" of "notice" is kept before "-able"',
    'illegible': 'the ending is "ible", not "able"',
    'irregular': 'the prefix is "ir-" before "r"',
    'indebted': 'the "t" is written although it is hardly heard',
    'handkerchief': 'the word is "hand" plus "kerchief", with no "d" dropped',
    'sovereign': 'the "g" is written although it is silent',
    'camouflage': 'the "ou" comes before the "fl"',
    'conscientious': 'the "sc" and the "tious" ending are both kept',
    'conscience': 'the "sc" is kept before "ience"',
    'miniature': 'the "i" after "n" is written although it is slurred in speech',
    'mischievous': 'the word ends in "ous" and has no extra "i" before it',
    'maintenance': 'the word keeps "main" and then "tenance"',
    'questionnaire': 'the "n" doubles before "aire"',
    'millionaire': 'one "l" then "ion" then "aire"',
    'definitely': 'the word is "finite" with "-ly", so no "a" appears',
    'separate': 'there is "par" in the middle, not "per"',
    'desperate': 'there is "sper" in the middle, not "spar"',
    'environment': 'the "n" after "enviro" is kept',
    'government': 'the "n" of "govern" is kept before "ment"',
    'parliament': 'the "ia" is kept in the middle',
    'pronounce': 'the verb keeps "noun" in the middle',
    'restaurant': 'the "au" is kept in the middle',
    'rhythm': 'no vowel stands between the "rh" and the "ythm"',
    'sincerely': 'the word is "sincere" plus "-ly", with the "e" kept',
    'successful': 'two "c" letters and two "s" letters, then one "l"',
    'sufficient': 'two "f" letters and "cient" at the end',
    'efficient': 'two "f" letters and "cient" at the end',
    'occasionally': 'two "c" letters, one "s" and "-ally"',
    'recommend': 'one "c" and two "m" letters',
    'immediately': 'two "m" letters and "ate" at the end',
    'unnecessary': 'the prefix "un-" joins a word with one "n" and two "s" letters',
    'disappear': 'one "s" and two "p" letters',
    'disappoint': 'one "s" and two "p" letters',
    'dissatisfied': 'two "s" letters where the prefix "dis-" meets the stem',
}
GENERIC = ('a spelling is right only when every letter is right, and these options test the one letter that is '
           'commonly slipped')


def describe(key, v):
    k, w = key.lower(), v.lower()
    if len(k) == len(w):
        for idx in range(len(k)):
            if k[idx] != w[idx]:
                return ('writes "%s" at position %d, where the word needs "%s"'
                        % (w[idx], idx + 1, k[idx]), 'en')
    i = 0
    while i < min(len(k), len(w)) and k[i] == w[i]:
        i += 1
    if len(w) < len(k):
        return ('drops the "%s" that belongs after "%s"' % (k[i], k[max(i - 1, 0)]), 'en')
    return ('adds an extra "%s" after "%s"' % (w[i], w[max(i - 1, 0)]), 'en')


def describe_as(key, v):
    k, w = key.lower(), v.lower()
    if len(k) == len(w):
        for idx in range(len(k)):
            if k[idx] != w[idx]:
                return '%d নম্বৰ স্থানত "%s" লিখিছে, কিন্তু "%s"হে লাগে' % (idx + 1, w[idx], k[idx])
    i = 0
    while i < min(len(k), len(w)) and k[i] == w[i]:
        i += 1
    if len(w) < len(k):
        return '"%s" ৰ পিছৰ "%s" এৰি দিছে' % (k[max(i - 1, 0)], k[i])
    return '"%s" ৰ পিছত অতিৰিক্ত "%s" যোগ দিছে' % (w[max(i - 1, 0)], w[i])


# The meaning hint of one row printed the answer itself ("number forty" -> "forty"), so it now describes the
# number without naming it. The options and the key are untouched.
STEM_FIX = {
    34: ("Choose the correctly spelt word for the meaning 'the number after thirty-nine'.",
         "'the number after thirty-nine' অৰ্থৰ শুদ্ধ বানান বাছনি কৰা।"),
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        if i in STEM_FIX:
            q['q']['en'], q['q']['as'] = STEM_FIX[i]
        key = q['options'][q['correct']]['en']
        mean = MEAN[i]
        for o in q['options']:
            o['as'] = mean
        wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        d = [describe(key, w)[0] for w in wrongs]
        rule = RULE.get(key) or GENERIC
        en = ('The four options are one word in rival spellings, and only "%s" carries every letter the word '
              'needs: %s. Reading them letter by letter, "%s" %s; "%s" %s; and "%s" %s. Check: "%s".'
              % (key, rule, wrongs[0], d[0], wrongs[1], d[1], wrongs[2], d[2], key))
        da = [describe_as(key, w) for w in wrongs]
        as_ = ('চাৰিওটা বিকল্প একে শব্দৰ বেলেগ বানান, আৰু মাত্ৰ "%s" তহে শব্দটোৰ প্ৰতিটো আখৰ আছে — %s। আখৰে আখৰে '
               'চালে "%s" ত %s; "%s" ত %s; আৰু "%s" ত %s। পৰীক্ষা: "%s"।'
               % (key, '%s অৰ্থৰ শুদ্ধ বানান' % mean, wrongs[0], da[0], wrongs[1], da[1], wrongs[2], da[2], key))
        q['explanation'] = {'en': en, 'as': as_}
        if len(en.split()) < 35:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short', short)
    print(qs[1]['explanation']['en'])
    print(qs[1]['explanation']['as'])


if __name__ == '__main__':
    main()

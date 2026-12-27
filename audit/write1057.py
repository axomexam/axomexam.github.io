"""Batch 1057: Assamese option glosses and explanations for the sentence-rearrangement bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1057')
import render

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/sentence-rearrangement/'
     'question-001.json')
LEX = json.load(open('audit/pp1057/lex.json', encoding='utf8'))
WORD = re.compile(r"[A-Za-z']+")


def gloss(text):
    out = []
    last = 0
    for m in WORD.finditer(text):
        out.append(text[last:m.start()])
        w = m.group(0)
        g = LEX.get(w.lower())
        assert g, w
        out.append(g)
        last = m.end()
    out.append(text[last:])
    return ''.join(out)


def words_of(text):
    return [w.lower() for w in WORD.findall(text)]


def ordinal(n):
    return {1: 'first', 2: 'second', 3: 'third', 4: 'fourth', 5: 'fifth'}.get(n, '%dth' % n)


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = gloss(o['en'])
        key = q['options'][q['correct']]['en']
        kt = words_of(key)
        given = q['q']['en'].split(':', 1)[1].strip()
        wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        ASORD = {1: 'প্ৰথম', 2: 'দ্বিতীয়', 3: 'তৃতীয়', 4: 'চতুৰ্থ', 5: 'পঞ্চম'}
        breaks, breaks_as = [], []
        for w in wrongs:
            wt = words_of(w)
            pos = next((k for k in range(min(len(kt), len(wt))) if kt[k] != wt[k]), None)
            if pos is None:
                breaks.append('"%s" keeps the words but not the sentence' % w)
                breaks_as.append('"%s" ত শব্দ থাকিলেও বাক্য নাই' % w)
            else:
                breaks.append('"%s" puts "%s" in the %s place, where "%s" belongs'
                              % (w, wt[pos], ordinal(pos + 1), kt[pos]))
                breaks_as.append('"%s" ত "%s" %s স্থানত, কিন্তু তাত "%s"হে লাগে'
                                 % (w, wt[pos], ASORD.get(pos + 1, 'শেষ'), kt[pos]))
        en = ('The group "%s" is one sentence broken into words, and only one order restores the English '
              'declarative sequence of subject, verb, object and then the adverbials of place and time: "%s". '
              'Each rival keeps the same words but damages the sequence — %s, %s, and %s. Choosing any of them '
              'would hand back a word list rather than a sentence. Check: "%s".'
              % (given, key, breaks[0], breaks[1], breaks[2], key))
        as_ = ('"%s" শব্দসমূহ এখন বাক্যৰ ভাঙি দিয়া ৰূপ, আৰু মাত্ৰ এটা ক্ৰমেহে ইংৰাজী বাক্যৰ স্বাভাৱিক ক্ৰম ঘূৰাই আনে, '
               'অৰ্থাৎ কৰ্তা, তাৰ পিছত ক্ৰিয়া, তেন্তে কৰ্ম আৰু শেষত স্থান-সময়ৰ নিৰ্দেশনা — "%s"। বাকী তিনিওটাত একেই '
               'শব্দ থাকিলেও ক্ৰম ভাঙি যায়: %s, %s, আৰু %s। সেয়ে সেইবোৰ বাক্য নহয়, শব্দৰ তালিকাহে। '
               'পৰীক্ষা: "%s"।' % (given, key, breaks_as[0], breaks_as[1], breaks_as[2], key))
        q['explanation'] = {'en': en, 'as': as_}
        if len(en.split()) < 40:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short rows', short)
    print(qs[0]['q']['as'])
    print('OPT AS:', [o['as'] for o in qs[0]['options']])
    print(qs[0]['explanation']['en'])


if __name__ == '__main__':
    main()

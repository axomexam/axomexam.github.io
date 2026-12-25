#!/usr/bin/env python3
"""Batch 954: repair the Assam national parks bank.

Three jobs in one pass: the eleven rows whose wrong options were Arctic or
African animals (Polar bears, Camels, Penguins, Gorillas) get real Assam fauna;
two stems that asked something no page states (Raimona "named after a local
river", "closest to Dispur") are reworded to documented facts with the same
answer in the same slot; and every explanation is written from the park fact.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'assam-national-parks/question-001.json')

STEM = {
    78: ("Which national park of Assam was carved out of the Ripu and Chirang reserved forests of Kokrajhar?",
         "অসমৰ কোনখন ৰাষ্ট্ৰীয় উদ্যান কোকৰাঝাৰৰ ৰিপু আৰু চিৰাং সংৰক্ষিত বনৰ পৰা গঢ় লৈছে?"),
    104: ("Which national park of Assam covers about 200 square kilometres?",
          "অসমৰ কোনখন ৰাষ্ট্ৰীয় উদ্যান প্ৰায় 200 বৰ্গ কিলোমিটাৰত বিস্তৃত?"),
    87: ("Which national park of Assam shares the Chirang-Ripu elephant reserve with Raimona?",
         "অসমৰ কোনখন ৰাষ্ট্ৰীয় উদ্যানে ৰাইমনাৰ লগত চিৰাং-ৰিপু হাতী সংৰক্ষিত অঞ্চল ভাগ কৰে?"),
    108: ("Which national park of Assam is part of a conservation area that crosses into Bhutan?",
          "অসমৰ কোনখন ৰাষ্ট্ৰীয় উদ্যান ভূটানলৈ বিস্তৃত সংৰক্ষণ অঞ্চলৰ অংশ?"),
}

OPT = {
    6: [(0, 'Hoolock gibbons', 'হুলক গিবন'),
        (2, 'Golden langurs', 'সোণালী লাজুকলি'),
        (3, 'Gharials', 'ঘঁৰিয়াল')],
    10: [(0, 'Nilgiri tahr', 'নীলগিৰি তাহৰ'),
         (1, 'Lion-tailed macaque', 'সিংহনেজীয়া বান্দৰ'),
         (3, 'Hangul', 'হাংগুল')],
    20: [(1, 'Nilgiri tahr', 'নীলগিৰি তাহৰ'),
         (2, 'Gharials', 'ঘঁৰিয়াল'),
         (3, 'Gaurs', 'গৱাল')],
    28: [(0, 'Assamese macaque', 'অসমীয়া বান্দৰ'),
         (1, 'Rhesus macaque', 'ৰিছুছ বান্দৰ'),
         (2, 'Capped langur', 'টুপীমূৰীয়া লাজুকলি')],
    37: [(0, 'Golden langur', 'সোণালী লাজুকলি'),
         (2, 'Pygmy hog', 'পিগমি হগ'),
         (3, 'Hoolock gibbon', 'হুলক গিবন')],
    39: [(0, 'Golden langur', 'সোণালী লাজুকলি'),
         (2, 'Rhesus macaque', 'ৰিছুছ বান্দৰ'),
         (3, 'Assamese macaque', 'অসমীয়া বান্দৰ')],
    42: [(1, 'Hoolock gibbon', 'হুলক গিবন'),
         (2, 'Pygmy hog', 'পিগমি হগ'),
         (3, 'Capped langur', 'টুপীমূৰীয়া লাজুকলি')],
    46: [(0, 'Tigers', 'বাঘ'),
         (2, 'Elephants', 'হাতী'),
         (3, 'Wild buffalo', 'বনৰীয়া ম\'হ')],
    51: [(1, 'Golden langur', 'সোণালী লাজুকলি'),
         (2, 'Hoolock gibbon', 'হুলক গিবন'),
         (3, 'Gaur', 'গৱাল')],
    55: [(1, 'Great hornbill', 'ৰাজ ধনেশ'),
         (2, 'House sparrow', 'ঘৰ চিৰিকা'),
         (3, 'Brahminy duck', 'বামুণী হাঁহ')],
    82: [(0, 'Great hornbill', 'ৰাজ ধনেশ'),
         (1, 'House sparrow', 'ঘৰ চিৰিকা'),
         (3, 'Brahminy duck', 'বামুণী হাঁহ')],
    99: [(1, "Assam has eight national parks including Kaziranga, Manas, Nameri, Orang, "
             "Dibru-Saikhowa, Raimona, Dehing Patkai and Sikhna Jwhwlao",
          "অসমত আঠখন ৰাষ্ট্ৰীয় উদ্যান আছে, য'ত কাজিৰঙা, মানস, নামেৰী, ওৰাং, ডিব্ৰু-চৈখোৱা, "
          "ৰাইমনা, দিহিং পাটকাই আৰু শিখনা জহলাও অন্তৰ্ভুক্ত")],
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    dry = '--dry' in sys.argv
    facts = load('audit/facts954.py', 'facts954')
    gloss = load('audit/gloss954.py', 'gloss954').GLOSS
    qs = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(qs):
        en, asm = facts.R[i]
        if i in STEM:
            q['q']['en'], q['q']['as'] = STEM[i]
        for idx, oen, oas in OPT.get(i, []):
            q['options'][idx]['en'] = oen
            q['options'][idx]['as'] = oas
        key = q['options'][q['correct']]
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en_rej = '; '.join(
            '%s is %s' % (w, gloss[w][0]) if w in gloss else '%s does not fit this fact' % w
            for w in wrong)
        as_rej = '; '.join(
            '%s — %s' % (w, gloss[w][1]) if w in gloss else '%s এই কথাত নাখাটে' % w
            for w in wrong)
        q['explanation']['en'] = (en.strip() + ' The other three are not this: ' + en_rej +
                                  ', so none of them answers the question. Check: \'%s\'.' % key['en'])
        q['explanation']['as'] = (asm.strip() + ' বাকী তিনিওটা এই কথা নকয়: ' + as_rej +
                                  ', গতিকে সিহঁতৰ এটাও উত্তৰ নহয়। পৰীক্ষা: \'%s\'।' % key['as'])
    print('rows written:', len(qs))
    if dry:
        for i in (1, 6, 78, 99, 104):
            print('\n[%d] %s' % (i, qs[i]['q']['en']))
            print('OPTS:', ' | '.join(o['en'] for o in qs[i]['options']))
            print('EN:', qs[i]['explanation']['en'])
            print('AS:', qs[i]['explanation']['as'])
    else:
        render.save(P, qs)
        print('written to', P)


if __name__ == '__main__':
    main()

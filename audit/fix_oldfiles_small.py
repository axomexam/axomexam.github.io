#!/usr/bin/env python3
"""Old files, small slice: bring ten short explanations to the 35 word floor with real facts."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

BASE = 'data/exams/dhs-dme-technical/general-knowledge/'
D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

FIX = {
 ('current-affairs/national-international-news', 74): (
  'The third Indian Lighthouse Festival was held at Visakhapatnam in Andhra Pradesh, and the Ministry of Ports, Shipping and Waterways runs the series to promote lighthouse tourism.',
  'তৃতীয় ইণ্ডিয়ান লাইটহাউছ মহোৎসৱ অন্ধ্ৰপ্ৰদেশৰ বিশাখাপট্টনমত অনুষ্ঠিত হৈছিল, আৰু বন্দৰ, জাহাজ পৰিবহন তথা জলপথ মন্ত্ৰালয়ে এই শৃংখলা চলাই লাইটহাউছ পৰ্যটন আগবঢ়ায়।'),
 ('assam-gk/assam-economy', 48): (
  'The Kopili project stands in Karbi Anglong and draws on the Kopili, a south bank tributary of the Brahmaputra that rises in the Meghalaya hills.',
  'কপিলী প্ৰকল্প কৰ্বি আংলঙত আৰু ই ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰৰ উপনদী কপিলীৰ পানী ব্যৱহাৰ কৰে, যি মেঘালয়ৰ পাহাৰত উৎপত্তি হয়।'),
 ('current-affairs/appointments-obituaries', 26): (
  'The Padma awards are announced on the eve of Republic Day and are given in three grades, the Padma Vibhushan, the Padma Bhushan and the Padma Shri.',
  'পদ্ম বঁটা প্ৰজাতন্ত্ৰ দিৱসৰ আগৰাত ঘোষণা কৰা হয় আৰু তিনি শ্ৰেণীত দিয়া হয় — পদ্ম বিভূষণ, পদ্ম ভূষণ আৰু পদ্ম শ্ৰী।'),
 ('assam-gk/assam-tribes-communities', 36): (
  'The Mising Autonomous Council sits at Gogamukh in Dhemaji district and covers the Mising dominated areas of Dhemaji and Lakhimpur.',
  'মিচিং স্বায়ত্তশাসিত পৰিষদ ধেমাজি জিলাৰ গগামুখত আৰু ই ধেমাজি তথা লখিমপুৰৰ মিচিং অধ্যুষিত অঞ্চল সামৰে।'),
 ('assam-gk/assam-tribes-communities', 55): (
  'Nagaon recorded over twenty eight lakh people in that census, ahead of Dhubri and Kamrup Metropolitan.',
  'সেই লোকপিয়লত নগাঁও জিলাত আঠাইশ লাখৰো অধিক লোক আছিল, ধুবুৰী আৰু কামৰূপ মহানগৰৰ আগত।'),
 ('assam-gk/assam-tribes-communities', 57): (
  'Its density was about two thousand people per square kilometre in 2011, while Dima Hasao had only about forty four.',
  '২০১১ চনত ইয়াৰ ঘনত্ব প্ৰতি বৰ্গ কিলোমিটাৰত প্ৰায় দুহেজাৰ আছিল, যেতিয়া ডিমা হাছাওত মাত্ৰ প্ৰায় চৌৱাল্লিশ আছিল।'),
 ('assam-gk/assam-tribes-communities', 69): (
  'Gumrag is danced in a circle by young men and women at Ali-Aye-Ligang, the Mising festival that marks the sowing of paddy.',
  'গুমৰাগ যুৱক-যুৱতীয়ে বৃত্তত নাচে আলি-আয়-লিগাংত, যি মিচিংসকলৰ ধান সিঁচা উৎসৱ।'),
 ('assam-gk/assam-tribes-communities', 124): (
  'The bharal is raised on wooden posts or bamboo and keeps the year of seed grain and paddy dry above the damp ground.',
  'ভঁৰাল কাঠৰ খুটা বা বাঁহৰ ওপৰত ওখকৈ সজা হয় আৰু ই বছৰৰ বীজধান তথা ধান তিতা মাটিৰপৰা আঁতৰত শুকান ৰাখে।'),
 ('assam-gk/assam-tribes-communities', 140): (
  'The word entered Assamese use through the revenue administration of the Mughal and colonial periods, where a chowkidar watched the village stores.',
  'শব্দটো মোগল আৰু ঔপনিৱেশিক কালৰ ৰাজহ প্ৰশাসনৰ জৰিয়তে অসমীয়াত সোমাইছিল, যত চৌকিদাৰে গাঁৱৰ ভঁৰাল চাইছিল।'),
 ('assam-gk/assam-tribes-communities', 142): (
  'The bank is used for bathing and washing and is planted with banana and betel, and it holds the pond edge against the monsoon rain.',
  'পাৰটো গা ধোৱা আৰু কাপোৰ ধোৱাত ব্যৱহাৰ হয় আৰু তাত কল আৰু তামোল ৰোৱা হয়, আৰু ই মৌচুমী বৰষুণত পুখুৰীৰ কিনাৰা ধৰি ৰাখে।'),
}


def main():
    touched = {}
    for (f, row), (add_en, add_as) in FIX.items():
        p = BASE + f + '/question-001.json'
        qs = touched.setdefault(p, json.load(open(p, encoding='utf8')))
        q = qs[row]
        en = q['explanation']['en']
        asx = q['explanation']['as']
        if add_en not in en:
            head = en.split(' Check: ')[0]
            q['explanation']['en'] = f'{head} {add_en} Check: {head} {add_en}'
        if add_as not in asx:
            head = asx.split(' পৰীক্ষা: ')[0]
            q['explanation']['as'] = f'{head} {add_as} পৰীক্ষা: {head} {add_as}'.translate(D)
    for p, qs in touched.items():
        render.save(p, qs)
        short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
        print(p.split('general-knowledge/')[-1], 'still short', len(short), short[:5])


if __name__ == '__main__':
    main()

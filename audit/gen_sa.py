#!/usr/bin/env python3
"""Build statement-assumption explanations: why each assumption is or is not needed, per row."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-assumptions/question-001.json'
qs = json.load(open('/tmp/b1357.json', encoding='utf8'))

# statement -> (what the advice presupposes, en + as, and the two assumptions that must hold, with the reason each)
S = {
 'Please use the lift instead of the stairs.': (
  'The request asks someone to pick the lift over the stairs, so it only works if a lift exists and the stairs are the harder choice for that person.',
  'অনুৰোধটোৱে লিফ্টক চিৰিৰ সলনি বাছনি কৰিবলৈ কয়, গতিকে লিফ্ট থকা আৰু চিৰি সেই ব্যক্তিৰ বাবে কঠিন হোৱা ধৰি লোৱা হৈছে।',
  {'A lift is available in the building.': ('a lift must be there, otherwise the request cannot be carried out at all',
                                            'লিফ্ট থাকিবই লাগে, নহলে অনুৰোধ পালন কৰাই নোৱাৰি'),
   'Some people find the stairs difficult.': ('the stairs must be harder for someone, otherwise there is no reason to prefer the lift',
                                              'কাৰোবাৰ বাবে চিৰি কঠিন হব লাগে, নহলে লিফ্টক অগ্ৰাধিকাৰ দিয়াৰ কাৰণ নাই')}),
 'Join our coaching class to crack the exam.': (
  'The advertisement promises that joining the class leads to success, so it assumes the class really helps and that the exam is not easy to crack without guidance.',
  'বিজ্ঞাপনটোৱে ক্লাছত যোগ দিলে পৰীক্ষা ফাটিব বুলি প্ৰতিশ্ৰুতি দিয়ে, গতিকে ক্লাছে সঁচাকৈ সহায় কৰে আৰু পৰীক্ষা সহজে নফটা ধৰি লোৱা হৈছে।',
  {'The coaching class can help in cracking the exam.': ('the class must actually help, otherwise the promise is empty',
                                                         'ক্লাছে সঁচাকৈ সহায় কৰিব লাগে, নহলে প্ৰতিশ্ৰুতি অৰ্থহীন'),
   'The exam is hard to crack without guidance.': ('the exam must be hard enough to need guidance, otherwise there is nothing to sell',
                                                   'পৰীক্ষা ইমান কঠিন হব লাগে যে সহায়ৰ প্ৰয়োজন হয়, নহলে বেচিবলৈ একো নাই')}),
 'Beware of the dog.': (
  'The warning tells the reader to stay alert, so it only makes sense if the dog can hurt someone and is therefore a real danger.',
  'সতৰ্কবাণীটোৱে সাৱধান হবলৈ কয়, গতিকে কুকুৰটোৱে ক্ষতি কৰিব পাৰে আৰু সেয়ে সঁচা বিপদ বুলি ধৰি লোৱা হৈছে।',
  {'The dog may bite.': ('the warning has no purpose unless the dog can actually hurt someone',
                         'কুকুৰে সঁচাকৈ ক্ষতি কৰিব পাৰিলেহে সতৰ্কবাণীৰ অৰ্থ হয়'),
   'The dog is dangerous.': ('the dog must be a danger, otherwise there is nothing to beware of',
                             'কুকুৰটো বিপদজনক হব লাগে, নহলে সাৱধান হবলৈ একো নাই')}),
 'Please switch off the lights before leaving.': (
  'The request is about saving power when the room empties, so it assumes the lights cost something to run and that someone is about to leave.',
  'অনুৰোধটোৱে ৰুম এৰাৰ আগে বিদ্যুৎ সাঁচিবলৈ কয়, গতিকে লাইট চলিলে খৰচ হয় আৰু কাৰোবাই এৰি যাব বুলি ধৰি লোৱা হৈছে।',
  {'Lights consume electricity.': ('the lights must cost something to run, otherwise switching them off saves nothing',
                                   'লাইট চলিলে কিবা খৰচ হব লাগে, নহলে নুমুৱালে সাঁচ হয় একো নহয়'),
   'Someone will leave the room.': ('somebody must be about to leave, otherwise there is no one to switch them off',
                                    'কাৰোবাই এৰি যাব লাগে, নহলে নুমুৱাবলৈ কোনো নাই')}),
 'Use only boiled water for drinking.': (
  'The advice tells the reader to treat the water before drinking it, so it assumes boiling makes water safe and that unboiled water carries a risk.',
  'উপদেশটোৱে পানী খোৱাৰ আগে উতলাবলৈ কয়, গতিকে উতলালে পানী নিৰাপদ হয় আৰু নুতলোৱা পানীত বিপদ আছে বুলি ধৰি লোৱা হৈছে।',
  {'Boiling makes water safe.': ('boiling must actually clean the water, otherwise the advice does nothing',
                                 'উতলালে সঁচাকৈ পানী নিৰাপদ হব লাগে, নহলে উপদেশে একো নকৰে'),
   'Unboiled water may cause illness.': ('unboiled water must carry a risk, otherwise there is no reason to boil it',
                                         'নুতলোৱা পানীত ৰোগৰ ভয় থাকিব লাগে, নহলে উতলোৱাৰ কাৰণ নাই')}),
 'Apply sunscreen before going out in the sun.': (
  'The advice is about protecting the skin outdoors, so it assumes sunlight can harm the skin and that the cream actually protects it.',
  'উপদেশটো বাহিৰত ছাল সুৰক্ষিত ৰখাৰ বিষয়ে, গতিকে ৰদে ছালৰ ক্ষতি কৰিব পাৰে আৰু ক্ৰীমে সঁচাকৈ সুৰক্ষা দিয়ে বুলি ধৰি লোৱা হৈছে।',
  {'Sunlight can harm the skin.': ('the sun must be able to hurt the skin, otherwise no cream is needed',
                                   'ৰদে ছালৰ ক্ষতি কৰিব পাৰিব লাগে, নহলে ক্ৰীমৰ প্ৰয়োজন নাই'),
   'Sunscreen protects the skin.': ('the cream must actually shield the skin, otherwise applying it is useless',
                                    'ক্ৰীমে সঁচাকৈ ছাল ৰক্ষা কৰিব লাগে, নহলে সানিলে একো লাভ নাই')}),
 'Read the instructions before using the machine.': (
  'The advice asks the user to prepare before operating the machine, so it assumes the machine needs care and that wrong use can hurt.',
  'উপদেশটোৱে যন্ত্ৰ চলোৱাৰ আগে নিৰ্দেশনা পঢ়িবলৈ কয়, গতিকে যন্ত্ৰখন সাৱধানতা বিচাৰে আৰু ভুল ব্যৱহাৰে ক্ষতি কৰে বুলি ধৰি লোৱা হৈছে।',
  {'The machine needs careful handling.': ('the machine must be one that needs care, otherwise instructions do not matter',
                                           'যন্ত্ৰখন সাৱধানতা বিচৰা বিধৰ হব লাগে, নহলে নিৰ্দেশনাৰ অৰ্থ নাই'),
   'Wrong use may cause harm.': ('wrong use must carry a risk, otherwise nobody needs to read anything first',
                                 'ভুল ব্যৱহাৰে ক্ষতি কৰিব পাৰিব লাগে, নহলে আগতে কিয় পঢ়িব')}),
 'Please keep the surroundings clean.': (
  'The request asks the people present to look after the place, so it assumes the place can get dirty and that those people can do something about it.',
  'অনুৰোধটোৱে উপস্থিত মানুহক ঠাইখন চোৱাচিতা কৰিবলৈ কয়, গতিকে ঠাই লেতেৰা হব পাৰে আৰু সেই মানুহে কিবা কৰিব পাৰে বুলি ধৰি লোৱা হৈছে।',
  {'The surroundings can get dirty.': ('the place must be able to get dirty, otherwise cleaning is meaningless',
                                       'ঠাই লেতেৰা হব পাৰিব লাগে, নহলে পৰিষ্কাৰ কৰাৰ অৰ্থ নাই'),
   'People can help in cleaning.': ('the people addressed must be able to act, otherwise the request cannot be met',
                                    'সম্বোধন কৰা মানুহে কাম কৰিব পাৰিব লাগে, নহলে অনুৰোধ পালন নহয়')}),
 'Take this medicine after meals.': (
  'The advice fixes the timing of a dose, so it assumes the timing matters for the medicine to work and that an empty stomach is risky.',
  'উপদেশটোৱে ঔষধ খোৱাৰ সময় নিৰ্ধাৰণ কৰে, গতিকে সময়ে ঔষধৰ কামত প্ৰভাৱ পেলায় আৰু ৰিক্ত পেট বিপদজনক বুলি ধৰি লোৱা হৈছে।',
  {'The medicine works better after food.': ('the timing must change how the medicine acts, otherwise the advice is idle',
                                             'সময়ে ঔষধৰ কাম সলনি কৰিব লাগে, নহলে উপদেশ বিফল'),
   'Taking it on an empty stomach may be harmful.': ('a dose without food must carry a risk, otherwise any time would do',
                                                     'ভাত নোখোৱাকৈ খালে বিপদ থাকিব লাগে, নহলে যিকোনো সময়েই হব')}),
 'Do not park your vehicle here.': (
  'The notice forbids parking in one place, so it assumes parking there causes trouble and that the space is wanted for something else.',
  'নোটিছখন এঠাইত গাড়ী ৰখা নিষেধ কৰে, গতিকে তাত ৰখালে সমস্যা হয় আৰু সেই ঠাই আন কামৰ বাবে লাগে বুলি ধৰি লোৱা হৈছে।',
  {'Parking here causes problems.': ('parking there must cause some trouble, otherwise the ban has no reason',
                                     'তাত ৰখালে কিবা সমস্যা হব লাগে, নহলে নিষেধৰ কাৰণ নাই'),
   'This area is meant for another purpose.': ('the space must be needed for something else, otherwise it could be left for parking',
                                               'ঠাইখন আন কামৰ বাবে লাগিব লাগে, নহলে ৰখাৰ বাবেও এৰি দিব পাৰি')}),
 'Save money for a rainy day.': (
  'The proverb asks the reader to keep money aside, so it assumes hard times can come and that savings really help then.',
  'উক্তিটোৱে ধন সাঁচি ৰাখিবলৈ কয়, গতিকে বেয়া সময় আহিব পাৰে আৰু সাঁচে তেতিয়া সঁচাকৈ সহায় কৰে বুলি ধৰি লোৱা হৈছে।',
  {'Hard times may come.': ('bad times must be possible, otherwise there is nothing to prepare for',
                            'বেয়া সময় আহিব পাৰিব লাগে, নহলে সাজু হবলৈ একো নাই'),
   'Savings help in emergencies.': ('saved money must actually help in a crisis, otherwise saving is pointless',
                                    'সাঁচতীয়া ধনে সঁচাকৈ সংকটত সহায় কৰিব লাগে, নহলে সাঁচ কৰাৰ অৰ্থ নাই')}),
 'Wear a helmet while riding a two-wheeler.': (
  'The advice is about safety on the road, so it assumes accidents can happen and that a helmet reduces injury to the head.',
  'উপদেশটো পথৰ সুৰক্ষাৰ বিষয়ে, গতিকে দুৰ্ঘটনা ঘটিব পাৰে আৰু হেলমেটে মূৰৰ আঘাত কমায় বুলি ধৰি লোৱা হৈছে।',
  {'Accidents can happen.': ('accidents must be possible, otherwise no protection is needed',
                             'দুৰ্ঘটনা ঘটিব পাৰিব লাগে, নহলে সুৰক্ষাৰ প্ৰয়োজন নাই'),
   'A helmet reduces head injury.': ('the helmet must actually shield the head, otherwise wearing it changes nothing',
                                     'হেলমেটে সঁচাকৈ মূৰ ৰক্ষা কৰিব লাগে, নহলে পিন্ধি একো নসলনি হয়')}),
 'Please submit the form before Friday.': (
  'The request sets a cut-off for handing in the form, so it assumes a deadline exists and that lateness has a cost.',
  'অনুৰোধটোৱে ফৰ্ম দাখিলৰ এটা শেষ সময় নিৰ্ধাৰণ কৰে, গতিকে শেষ তাৰিখ আছে আৰু পলম হলে ক্ষতি হয় বুলি ধৰি লোৱা হৈছে।',
  {'There is a deadline for submission.': ('a cut-off must exist, otherwise any day would do',
                                           'শেষ সময় থাকিব লাগে, নহলে যিকোনো দিনেই হব'),
   'Late submission may be rejected.': ('lateness must carry a cost, otherwise the date means nothing',
                                        'পলম হলে ক্ষতি হব লাগে, নহলে তাৰিখৰ অৰ্থ নাই')}),
 'Avoid eating junk food.': (
  'The advice asks the reader to drop one kind of food, so it assumes that food is harmful and that something better is available.',
  'উপদেশটোৱে এবিধ খাদ্য এৰিবলৈ কয়, গতিকে সেই খাদ্য ক্ষতিকাৰক আৰু তাৰ সলনি ভাল খাদ্য উপলব্ধ বুলি ধৰি লোৱা হৈছে।',
  {'Junk food is harmful to health.': ('the food must be bad for health, otherwise there is no reason to avoid it',
                                       'খাদ্যটো স্বাস্থ্যৰ বাবে ক্ষতিকাৰক হব লাগে, নহলে এৰাৰ কাৰণ নাই'),
   'Healthier food choices are available.': ('there must be something else to eat, otherwise the advice cannot be followed',
                                             'খাবলৈ আন কিবা থাকিব লাগে, নহলে উপদেশ মানি চলা নাযায়')}),
 'Book your ticket in advance.': (
  'The advice is about timing a purchase, so it assumes tickets can run out and that booking early is actually possible.',
  'উপদেশটো টিকট কিনাৰ সময়ৰ বিষয়ে, গতিকে টিকট শেষ হব পাৰে আৰু আগতীয়াকৈ বুকিং কৰাৰ সুবিধা আছে বুলি ধৰি লোৱা হৈছে।',
  {'Tickets may not be available later.': ('tickets must be able to run out, otherwise there is no hurry',
                                           'টিকট শেষ হব পাৰিব লাগে, নহলে খৰধৰ কৰাৰ কাৰণ নাই'),
   'Advance booking is possible.': ('early booking must be an option, otherwise the advice cannot be carried out',
                                    'আগতীয়াকৈ বুকিং কৰাৰ সুবিধা থাকিব লাগে, নহলে উপদেশ পালন নহয়')}),
 'Please speak softly in the library.': (
  'The request is about keeping quiet in a reading room, so it assumes noise disturbs the readers and that readers are there.',
  'অনুৰোধটো পঢ়াৰ ঠাইত লাহে লাহে কবলৈ কয়, গতিকে চিঞৰে পঢ়ুৱৈক আমনি কৰে আৰু তাত পঢ়ুৱৈ থাকে বুলি ধৰি লোৱা হৈছে।',
  {'Loud noise disturbs readers.': ('noise must disturb the people there, otherwise silence would not matter',
                                    'চিঞৰে তাত থকা মানুহক আমনি কৰিব লাগে, নহলে মনে মনে থকাৰ প্ৰয়োজন নাই'),
   'People read in the library.': ('readers must actually be present, otherwise there is no one to disturb',
                                   'পঢ়ুৱৈ সঁচাকৈ থাকিব লাগে, নহলে আমনি কৰিবলৈ কোনো নাই')}),
 'Use a mosquito net while sleeping.': (
  'The advice is about protection at night, so it assumes mosquitoes carry disease and that a net keeps them off.',
  'উপদেশটো ৰাতি সুৰক্ষাৰ বিষয়ে, গতিকে মখে ৰোগ বিয়পায় আৰু জালে মহ আঁতৰাই ৰাখে বুলি ধৰি লোৱা হৈছে।',
  {'Mosquitoes spread disease.': ('mosquitoes must be a danger, otherwise a net is not needed',
                                  'মখে বিপদ হব লাগে, নহলে জালৰ প্ৰয়োজন নাই'),
   'A net keeps mosquitoes away.': ('the net must actually keep them off, otherwise sleeping under it changes nothing',
                                    'জালে সঁচাকৈ মহ আঁতৰাই ৰাখিব লাগে, নহলে তলত শুই একো নসলনি হয়')}),
 'Plant more trees.': (
  'The appeal asks for more trees, so it assumes trees do some good and that there is room to plant them.',
  'আহ্বানটোৱে অধিক গছ ৰুবলৈ কয়, গতিকে গছে উপকাৰ কৰে আৰু ৰুবলৈ ঠাই আছে বুলি ধৰি লোৱা হৈছে।',
  {'Trees help the environment.': ('trees must do some good, otherwise planting them is wasted work',
                                   'গছে কিবা উপকাৰ কৰিব লাগে, নহলে ৰোৱা কাম বিফল'),
   'There is space to plant trees.': ('there must be room to plant, otherwise the appeal cannot be followed',
                                      'ৰুবলৈ ঠাই থাকিব লাগে, নহলে আহ্বান মানি চলা নাযায়')}),
 'Keep your password secret.': (
  'The advice is about guarding a password, so it assumes sharing it is risky and that someone else could misuse it.',
  'উপদেশটো পাছৱৰ্ড সুৰক্ষিত ৰখাৰ বিষয়ে, গতিকে share কৰা বিপদজনক আৰু আনৰ দ্বাৰা অপব্যৱহাৰ হব পাৰে বুলি ধৰি লোৱা হৈছে।',
  {'Sharing a password is risky.': ('sharing must be dangerous, otherwise secrecy would not matter',
                                    'share কৰা বিপদজনক হব লাগে, নহলে গোপন ৰখাৰ প্ৰয়োজন নাই'),
   'Others may misuse it.': ('someone else must be able to misuse it, otherwise no harm can follow',
                             'আনে অপব্যৱহাৰ কৰিব পাৰিব লাগে, নহলে ক্ষতিৰ ভয় নাই')}),
 'Exercise daily for good health.': (
  'The advice links a habit to health, so it assumes exercise helps and that doing it daily matters.',
  'উপদেশটোৱে অভ্যাসক স্বাস্থ্যৰ সৈতে জোৰে, গতিকে ব্যায়ামে উপকাৰ কৰে আৰু নিয়মীয়াকৈ কৰাটো গুৰুত্বপূৰ্ণ বুলি ধৰি লোৱা হৈছে।',
  {'Exercise improves health.': ('exercise must actually help, otherwise the advice has no point',
                                 'ব্যায়ামে সঁচাকৈ সহায় কৰিব লাগে, নহলে উপদেশৰ অৰ্থ নাই'),
   'A daily routine matters.': ('regularity must matter, otherwise "daily" would be an idle word',
                                'নিয়মীয়া হোৱাটো গুৰুত্বপূৰ্ণ হব লাগে, নহলে "দৈনিক" শব্দই অৰ্থহীন')}),
 'Wash your hands before eating.': (
  'The advice is about hygiene before a meal, so it assumes hands can carry germs and that washing removes them.',
  'উপদেশটো ভোজনৰ আগে পৰিষ্কাৰতাৰ বিষয়ে, গতিকে হাতত জীৱাণু থাকিব পাৰে আৰু ধোৱে সেইবোৰ আঁতৰায় বুলি ধৰি লোৱা হৈছে।',
  {'Hands may carry germs.': ('hands must be able to carry germs, otherwise washing them is pointless',
                              'হাতত জীৱাণু থাকিব পাৰিব লাগে, নহলে ধোৱাৰ অৰ্থ নাই'),
   'Washing removes germs.': ('washing must actually remove them, otherwise the habit does not help',
                              'ধোৱে সঁচাকৈ জীৱাণু আঁতৰাব লাগে, নহলে অভ্যাসে সহায় নকৰে')}),
 'Do not use a mobile phone while driving.': (
  'The warning forbids a habit at the wheel, so it assumes the phone takes the driver attention and that this can cause accidents.',
  'সতৰ্কবাণীটোৱে চলাই থকাৰ সময়ত এটা অভ্যাস নিষেধ কৰে, গতিকে ফোনে চালকৰ মনোযোগ হৰণ কৰে আৰু ই দুৰ্ঘটনা ঘটাব পাৰে বুলি ধৰি লোৱা হৈছে।',
  {'Using a phone distracts the driver.': ('the phone must take the driver attention, otherwise the ban has no reason',
                                          'ফোনে চালকৰ মনোযোগ হৰণ কৰিব লাগে, নহলে নিষেধৰ কাৰণ নাই'),
   'Distraction can cause accidents.': ('that loss of attention must be dangerous, otherwise nothing bad follows',
                                        'মনোযোগ হেৰোৱাটো বিপদজনক হব লাগে, নহলে একো বেয়া নঘটে')}),
}

NEED_EN = '"{t}" is taken for granted here, because {w}.'
NEED_AS = '"{t}" ইয়াত ধৰি লোৱা হৈছে, কাৰণ {w}।'
OFF_EN = '"{t}" is not needed, because the advice stands whether or not it is true.'
OFF_AS = '"{t}" ৰ প্ৰয়োজন নাই, কাৰণ সেয়া সঁচা হওক বা নহওক, উপদেশ একেই থাকে।'

LABEL = {0: 'Only assumption I is implicit', 1: 'Both assumptions are implicit',
         2: 'Only assumption II is implicit', 3: 'Neither assumption is implicit'}
LABEL_AS = {0: 'কেৱল ধৰণা I নিহিত', 1: 'দুয়োটা ধৰণাই নিহিত',
            2: 'কেৱল ধৰণা II নিহিত', 3: 'কোনো ধৰণাই নিহিত নহয়'}


def parts(q):
    en = q['q']['en']
    st = re.search(r'Statement: (.*?) Assumptions:', en).group(1).strip()
    I = re.search(r'I\. (.*?)\s+II\.', en).group(1).strip()
    II = re.search(r'II\. (.*)$', en).group(1).strip()
    return st, I, II


def parts_as(q):
    as_ = q['q']['as']
    st = re.search(r'বিবৃতি: (.*?) ধাৰণা:', as_).group(1).strip()
    I = re.search(r'I\. (.*?)\s+II\.', as_).group(1).strip().rstrip('।')
    II = re.search(r'II\. (.*)$', as_).group(1).strip().rstrip('।')
    return st, I, II


def verdict(st, t):
    need = S[st][2]
    if t in need:
        return True, need[t]
    return False, None


out = {}
for i, q in enumerate(qs):
    st, I, II = parts(q)
    st_as, I_as, II_as = parts_as(q)
    reason_en, reason_as = S[st][0], S[st][1]
    oki, wi = verdict(st, I)
    okii, wii = verdict(st, II)
    vi = (NEED_EN.format(t=I, w=wi[0]) if oki else OFF_EN.format(t=I))
    va = (NEED_AS.format(t=I_as, w=wi[1]) if oki else OFF_AS.format(t=I_as))
    vii = (NEED_EN.format(t=II, w=wii[0]) if okii else OFF_EN.format(t=II))
    via = (NEED_AS.format(t=II_as, w=wii[1]) if okii else OFF_AS.format(t=II_as))

    if oki and okii:
        cl = ('Both is the only label that keeps the two needs; Only assumption I would drop the second, Only '
              'assumption II would drop the first, and Neither would deny both.')
        cla = ('দুয়োটা ধৰণা ৰাখে কেৱল "দুয়োটা" উত্তৰে; কেৱল I এ দ্বিতীয়টো এৰি দিয়ে, কেৱল II এ প্ৰথমটো এৰি দিয়ে, '
               'আৰু "কোনো নহয়" এ দুয়োটাকে অস্বীকাৰ কৰে।')
        fin = 'both assumptions are needed, so both are implicit'
        fina = 'দুয়োটা ধৰণাৰে প্ৰয়োজন আছে, গতিকে দুয়োটা নিহিত'
    elif oki:
        cl = (f'Only assumption I is right; Both wrongly accepts II ("{II}"), Only assumption II throws away I, and '
              f'Neither denies the need the advice rests on.')
        cla = (f'কেৱল I শুদ্ধ; "দুয়োটা" এ II ("{II_as}") ক ভুলকৈ মানি লয়, "কেৱল II" এ I ক এৰি দিয়ে, আৰু "কোনো নহয়" এ '
               f'উপদেশৰ প্ৰয়োজন অস্বীকাৰ কৰে।')
        fin = 'only the first assumption is needed, so only assumption I is implicit'
        fina = 'কেৱল প্ৰথম ধৰণাৰ প্ৰয়োজন, গতিকে কেৱল ধৰণা I নিহিত'
    elif okii:
        cl = (f'Only assumption II is right; Both wrongly accepts I ("{I}"), Only assumption I throws away II, and '
              f'Neither denies the need the advice rests on.')
        cla = (f'কেৱল II শুদ্ধ; "দুয়োটা" এ I ("{I_as}") ক ভুলকৈ মানি লয়, "কেৱল I" এ II ক এৰি দিয়ে, আৰু "কোনো নহয়" এ '
               f'উপদেশৰ প্ৰয়োজন অস্বীকাৰ কৰে।')
        fin = 'only the second assumption is needed, so only assumption II is implicit'
        fina = 'কেৱল দ্বিতীয় ধৰণাৰ প্ৰয়োজন, গতিকে কেৱল ধৰণা II নিহিত'
    else:
        cl = (f'Neither is right; Both, Only assumption I and Only assumption II each accept at least one claim the '
              f'advice never needs ("{I}" or "{II}").')
        cla = (f'"কোনো নহয়" শুদ্ধ; "দুয়োটা", "কেৱল I" আৰু "কেৱল II" ৰ প্ৰতিটোৱে উপদেশৰ প্ৰয়োজন নোহোৱা কিমানবা এটা '
               f'দাবী মানি লয় ("{I_as}" বা "{II_as}")।')
        fin = 'neither assumption is needed, so neither is implicit'
        fina = 'কোনো ধৰণাৰেই প্ৰয়োজন নাই, গতিকে এটাও নিহিত নহয়'

    out[str(i)] = (f'{reason_en} {vi} {vii} {cl}',
                   f'Check: {fin}, so option "{LABEL[q["correct"]]}" is the one to mark.',
                   f'{reason_as} {va} {via} {cla}',
                   f'পৰীক্ষা: {fina}, গতিকে "{LABEL_AS[q["correct"]]}" উত্তৰটো বাছনি কৰিব।')

json.dump(out, open('audit/expl-sa-1357.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct', len({v[0] for v in out.values()}))
for i in (0, 1, 2, 3):
    print(i, '|', out[str(i)][0][:300])
    print('   AS:', out[str(i)][2][:200])

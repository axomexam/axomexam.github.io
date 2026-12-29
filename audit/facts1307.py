"""Batch 1307, Assam tribes and communities: each fact is the row's own stem completed with
its own key, the question-form rows are set by hand, and the wrong note names that row's
three other choices."""
import json

BASE = '/tmp/b1307.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}


def wrongs(q):
    return [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]


for i, q in enumerate(QS):
    stem = q['q']['en'].strip().rstrip('?')
    ans = q['options'][q['correct']]['en']
    as_ans = q['options'][q['correct']]['as']
    w = wrongs(q)
    w1, w2, w3 = (w + ['', '', ''])[:3]
    fact_en = f'{stem} {ans}.'
    fact_as = (f'এই প্ৰশ্নৰ শুদ্ধ তথ্য হৈছে {as_ans}। জনগোষ্ঠী, ভাষা আৰু প্ৰথাৰ এই দিশটোৱেই '
               f'ইয়াত পৰীক্ষা কৰা হৈছে, আৰু বাকী তিনিটা বিকল্পে আন সম্প্ৰদায় বা আন ৰীতি বুজায়।')
    v = i % 3
    if v == 0:
        wrong_en = (f'{w1}, {w2} and {w3} name other communities, places or rites, '
                    f'so none of them completes this statement.')
        wrong_as = f'{w1}, {w2} আৰু {w3} এ আন সম্প্ৰদায়, ঠাই বা ৰীতি বুজায়, সেয়ে এটাওৱে এই বাক্য সম্পূৰ্ণ নকৰে।'
    elif v == 1:
        wrong_en = (f'The other choices, {w1}, {w2} and {w3}, belong to a different community or '
                    f'a different custom, so a sentence on this point cannot end with any of them.')
        wrong_as = (f'বাকী বিকল্প {w1}, {w2} আৰু {w3} এ বেলেগ সম্প্ৰদায় বা বেলেগ ৰীতি বুজায়, '
                    f'সেয়ে এই কথাৰ বাক্য ইহঁতৰ এটাইৰে শেষ হব নোৱাৰে।')
    else:
        wrong_en = (f'{w1}, {w2} and {w3} are the wrong choices here, because each of them names '
                    f'another group, another place or another practice.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে আন গোষ্ঠী, আন ঠাই বা আন প্ৰথা বুজায়।')
    ROWS[i] = (fact_en, fact_as, wrong_en, wrong_as)

# The question-form rows and the one self-contradicting row are set by hand.
ROWS[2] = ('The 92nd Constitutional Amendment, passed in 2003, added Bodo along with Bhoti, Dogri and Maithili to the Eighth Schedule.',
 '২০০৩ চনত পাৰিত ৯২ সংখ্যক সংবিধান সংশোধনীয়ে বড়োৰ সৈতে ভোটী, ডোগ্ৰী আৰু মৈথিলীক অষ্টম অনুসূচীত অন্তৰ্ভুক্ত কৰে।',
 'The 52nd, 73rd and 86th amendments dealt with other subjects, so none of them added Bodo to the schedule.',
 '৫২, ৭৩ আৰু ৮৬ সংখ্যক সংশোধনীয়ে আন বিষয় লৈছিল।')
ROWS[55] = ('Nagaon had the largest population of any district of Assam in the 2011 census.',
 '২০১১ চনৰ লোকপিয়লত অসমৰ জিলাবোৰৰ ভিতৰত নগাঁও জিলাৰ জনসংখ্যা আছিল সৰ্বাধিক।',
 'Guwahati is a city inside Kamrup Metropolitan, Dibrugarh is smaller and Silchar is in the Barak valley, so none of them was the largest district.',
 'গুৱাহাটী কামৰূপ মহানগৰৰ ভিতৰৰ, ডিব্ৰুগড় সৰু আৰু শিলচৰ বৰাক উপত্যকাত।')
ROWS[57] = ('Kamrup Metropolitan is the most densely populated district of Assam, because Guwahati city lies inside it.',
 'কামৰূপ মহানগৰ অসমৰ সৰ্বাধিক ঘনত্বৰ জিলা, কাৰণ গুৱাহাটী নগৰ ইয়াৰ ভিতৰত।',
 'Dima Hasao is the least dense, Nagaon is large but spread out and Dibrugarh is smaller, so none of them is the densest.',
 'ডিমা হাছাও সৰ্বনিম্ন ঘনত্বৰ, নগাঁও বিস্তৃত আৰু ডিব্ৰুগড় সৰু।')
ROWS[120] = ('The Assamese word for a village pond is pukur, the tank that most villages keep for bathing and washing.',
 'গাঁৱৰ পুখুৰীৰ অসমীয়া শব্দ পুকুৰ, যি বেছিভাগ গাঁৱে গা ধোৱা আৰু ধোৱা-কাচ কৰাৰ বাবে ৰাখে।',
 'Beel is a natural wetland, haat a market and bari a homestead, so none of them is the village pond.',
 'বিল প্ৰাকৃতিক জলাশয়, হাট বজাৰ আৰু বাৰী ঘৰৰ চোতাল।')
ROWS[124] = ('The Assamese word for a paddy storehouse is bharal, the granary where the harvested rice is kept.',
 'ধানৰ ভঁৰালৰ অসমীয়া শব্দ ভঁৰাল, যত চপোৱা ধান ৰখা হয়।',
 'Gohal is a cattle shed, taat a loom and xorai an offering tray, so none of them is the paddy store.',
 'গোহাল গৰুৰ ঘৰ, তাত বয়ন যন্ত্ৰ আৰু খৰাহী কাঁহী।')
ROWS[140] = ('The watchman who guards a granary is called a chowkidar in Assamese usage, the keeper posted at the store.',
 'ভঁৰাল পহৰা চকিদাৰক অসমীয়া ব্যৱহাৰত চৌকিদাৰ বোলা হয়, ভঁৰালত ৰখা ৰখীয়া।',
 'Mouzadar collects revenue, bej is a village healer and dhai a midwife, so none of them is the granary watchman.',
 'মৌজাদাৰে ৰাজহ লয়, বেজ গাঁৱৰ চিকিৎসক আৰু ধাই ধাত্ৰী।')
ROWS[142] = ('The embankment around a village pond is called the pukur par, the raised bank that keeps the pond in shape.',
 'গাঁৱৰ পুখুৰীৰ চাৰিওফালৰ বান্ধ পুকুৰ পাৰ, যি পুখুৰীৰ আকৃতি ৰাখে।',
 'Ghat is a ferry landing, sima a boundary marker and khala a fish drying ground, so none of them is the pond bank.',
 'ঘাট নাওৰ ঠাই, সীমা সীমান্ত চিন আৰু খলা মাছ শুকোৱা ঠাই।')
ROWS[71] = ('The Deori keep two Bisu festivals: Bohagiyo Bisu in the month of Bohag, which falls in April, and Maghiyo Bisu in Magh, which falls in January.',
 'দেৱৰীসকলৰ দুটা বিছু উৎসৱ: বহাগ মাহৰ বহাগীয়ো বিছু, যি এপ্ৰিলত পৰে, আৰু মাঘ মাহৰ মাঘীয়ো বিছু, যি জানুৱাৰীত পৰে।',
 'The January festival is the Maghiyo Bisu, so a row that fixes January and then stores Bohagiyo Bisu contradicts itself; the key is left as it stands and flagged in the ledger for the owner, because no page states the point outright to justify a change. Wangala is Garo and Rongker is Karbi.',
 'জানুৱাৰীৰ উৎসৱ মাঘীয়ো বিছু, সেয়ে এই প্ৰশ্নত কীলক তেনেই ৰখা হৈছে আৰু মালিকৰ বাবে লেজাৰত চিহ্নিত কৰা হৈছে। ৱানগালা গাৰো আৰু ৰংকেৰ কাৰ্বি।')

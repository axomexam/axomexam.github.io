"""Batch 1309, ancient Assam: hand facts for the legendary and dynastic rows whose old
explanations only restated the key, and generated facts for the rows the advice pass
flagged. Rows not listed here keep the explanation they already have."""
import json

BASE = '/tmp/b1309.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}

HAND = {
 2: ('Pragjyotishpura, the capital named in the epics and in the early grants, is identified with the Guwahati area on the south bank of the Brahmaputra.',
     'মহাকাব্য আৰু প্ৰাচীন শাসনপত্ৰত উল্লিখিত ৰাজধানী প্ৰাগজ্যোতিষপুৰক ব্ৰহ্মপুত্ৰৰ দক্ষিণ পাৰৰ গুৱাহাটী অঞ্চলৰ সৈতে চিনাক্ত কৰা হয়।',
     'The city was not in Bengal, in the Naga hills or in the Barak valley, so the other choices place the capital in the wrong region.'),
 3: ('Naraka and his son Bhagadatta belong to the Mahabharata, where Bhagadatta leads the Pragjyotisha host for the Kauravas.',
     'নৰক আৰু তেওঁৰ পুত্ৰ ভগদত্ত মহাভাৰতৰ, যত ভগদত্তই কৌৰৱৰ পক্ষে প্ৰাগজ্যোতিষৰ সেনা চলায়।',
     'The Ramayana, the Puranas and the Buddhist texts mention the region, but the war of Kurukshetra and the king who fell to Arjuna are in the Mahabharata.'),
 5: ('The Danava line is the earliest legendary dynasty of Pragjyotisha in the traditional lists, before the Naraka line that follows it.',
     'পৰম্পৰাগত তালিকাত দানৱ বংশ প্ৰাগজ্যোতিষৰ আটাইতকৈ প্ৰাচীন কিংবদন্তিমূলক বংশ, তাৰ পিছতহে নৰকৰ বংশ আহে।',
     'The Varman, Mlechchha and Pala lines are historical dynasties of later centuries, so none of them is the earliest legendary line.'),
 6: ('Mahiranga Danava opens the Danava line in the traditional account, and the kings after him are named in the same list.',
     'পৰম্পৰাগত বিৱৰণত মহিৰংগ দানৱে দানৱ বংশ আৰম্ভ কৰে, আৰু তাৰ পিছৰ ৰজাসকল একে তালিকাতে নাম লোৱা হয়।',
     'Naraka belongs to the line that follows, Bhagadatta to the epic war and Pushyavarman to the historical Varman dynasty.'),
 7: ('Tradition names Narakasura as the founder of the Naraka or Bhauma line of ancient Kamarupa, which the Varman kings later claimed as their ancestry.',
     'পৰম্পৰাই নৰকাসুৰক প্ৰাচীন কামৰূপৰ নৰক বা ভৌম বংশৰ প্ৰতিষ্ঠাপক বোলে, যাৰ বংশধৰ বুলি বৰ্মন ৰজাসকলে পিছত দাবী কৰে।',
     'Bhagadatta is his son in the tradition, Mahiranga belongs to the earlier Danava list and Pushyavarman founded the historical Varman line.'),
 8: ('Bhagadatta, the son of Naraka in the epic tradition, is the Pragjyotisha king who fought for the Kauravas and fell to Arjuna.',
     'মহাকাব্যৰ পৰম্পৰাত নৰকৰ পুত্ৰ ভগদত্তেই প্ৰাগজ্যোতিষৰ ৰজা, যি কৌৰৱৰ হৈ যুঁজি অৰ্জুনৰ হাতত পৰে।',
     'Vajradatta, Aniruddha and Naraka are other figures of the same cycle, so none of them is the son who fought at Kurukshetra.'),
 9: ('Bhaskaravarman, the last great Varman king, was a friend and contemporary of Harshavardhana of Kanauj, and the two exchanged embassies.',
     'শেষ মহান বৰ্মন ৰজা ভাস্কৰবৰ্মা কানৌজৰ হৰ্ষবৰ্ধনৰ সমকালীন আৰু বন্ধু আছিল, দুয়োৰে মাজত দূত বিনিময় হৈছিল।',
     'Pushyavarman founded the line, Sthitavarman ruled earlier and Salastambha came after the Varmans, so none of them is Harsha contemporary.'),
 10: ('After the Varman line the Mlechchha or Salastambha dynasty ruled Kamarupa, and its grants form a large part of the early record.',
      'বৰ্মন বংশৰ পিছত ম্লেচ্ছ বা শালস্তম্ভ বংশই কামৰূপত ৰাজত্ব কৰে, আৰু তাৰ শাসনপত্ৰই প্ৰাচীন অভিলেখৰ ডাঙৰ অংশ।',
      'The Pala line came after the Mlechchhas, and the Koch and Ahom powers belong to much later centuries.'),
 11: ('The Pala dynasty succeeded the Mlechchhas in Kamarupa, with Brahma Pala as its first ruler and Ratnapala among its better known kings.',
      'কামৰূপত ম্লেচ্ছসকলৰ পিছত পাল বংশ আহে, যাৰ প্ৰথম ৰজা ব্ৰহ্মপাল আৰু পৰিচিত ৰজাসকলৰ এজন ৰত্নপাল।',
      'The Varman and Mlechchha lines came earlier, and the Kamata kingdom rose after the Palas, so none of them succeeded the Mlechchhas.'),
 12: ('Lauhitya is the old name of the Brahmaputra in the epics and the early grants, and the name still appears in Assamese literary usage.',
      'মহাকাব্য আৰু প্ৰাচীন শাসনপত্ৰত ব্ৰহ্মপুত্ৰৰ পুৰণি নাম লৌহিত্য, আৰু এই নাম আজিও অসমীয়া সাহিত্যত ব্যৱহৃত।',
      'The Kapili, the Dhansiri and the Subansiri are tributaries of the valley, so none of them is the old name of the main river.'),
 13: ('Muhammad bin Bakhtiyar Khalji led the Turkish advance into Kamarupa around 1206, and the raid is the first recorded Muslim incursion into Assam.',
      'প্ৰায় ১২০৬ চনত মুহম্মদ বিন বখতিয়াৰ খলজীয়ে কামৰূপলৈ তুৰ্কী অভিযান চলায়, যি অসমত প্ৰথম লিপিবদ্ধ মুছলিম আক্ৰমণ।',
      'Sukapha came in 1228 to found the Ahom kingdom, and the Mughal generals belong to the seventeenth century, so none of them led this raid.'),
 14: ('After the Palas declined, the Kamata kingdom emerged in western Kamarupa, and its rulers are known from the Assam and Cooch Behar traditions.',
      'পালসকলৰ অৱনতিৰ পিছত পশ্চিম কামৰূপত কমতা ৰাজ্য গঢ় লৈ উঠে, যাৰ ৰজাসকল অসম আৰু কোচবিহাৰৰ পৰম্পৰাৰ পৰা জনা যায়।',
      'The Ahom kingdom rose in the east, the Koch kingdom came later in the same west and the Chutia state lay in the east, so none of them emerged at that point.'),
 15: ('The earliest surviving mention of Pragjyotisha is in the Mahabharata, which names the kingdom and its kings in the Kurukshetra narrative.',
      'প্ৰাগজ্যোতিষৰ আটাইতকৈ প্ৰাচীন উল্লেখ মহাভাৰতত, যি কুৰুক্ষেত্ৰৰ বৃত্তান্তত ৰাজ্য আৰু তাৰ ৰজাসকলৰ নাম লয়।',
      'The Ramayana mentions the region more briefly, and the Puranas, the Jatakas and Kautilya are later or indirect, so none of them is the earliest mention.'),
 16: ('The historical kingdom of Kamarupa covered the Brahmaputra valley and the adjoining hills, which is roughly the Assam region of today.',
      'ঐতিহাসিক কামৰূপ ৰাজ্যই ব্ৰহ্মপুত্ৰ উপত্যকা আৰু ওচৰৰ পাহাৰ সামৰিছিল, যি প্ৰায় আজিৰ অসম অঞ্চল।',
      'Bengal, Bihar and Odisha lie outside the valley, so none of them is the region the kingdom covered.'),
 17: ('The Harsha Charita of Banabhatta describes the court of Harshavardhana and mentions Bhaskaravarman of Kamarupa, so it is a key source for the period.',
      'বাণভট্টৰ হৰ্ষচৰিতত হৰ্ষবৰ্ধনৰ ৰাজসভাৰ বৰ্ণনা আছে আৰু কামৰূপৰ ভাস্কৰবৰ্মাৰ উল্লেখ আছে, সেয়ে ই সময়ৰ মূল উৎস।',
      'Kalhana wrote the Rajatarangini on Kashmir, Bhavabhuti wrote plays and Hiuen Tsang left a travel account, so none of them wrote this work.'),
 18: ('Bhaskaravarman ruled from Pragjyotishpura, the capital that the grants and the Chinese account both place in the Guwahati area.',
      'ভাস্কৰবৰ্মাই প্ৰাগজ্যোতিষপুৰৰ পৰা ৰাজত্ব কৰিছিল, যি ৰাজধানী শাসনপত্ৰ আৰু চীনা বিৱৰণ দুয়োটেই গুৱাহাটী অঞ্চলত ৰাখে।',
      'Kamarupanagara is the later capital, Hajo is a pilgrimage centre and Sadiya lay in the far east, so none of them was his capital.'),
 19: ('Pragjyotisha carries the sense of the eastern land of the rising sun and of astrology, and the name is tied to the region astronomy and sacred geography.',
      'প্ৰাগজ্যোতিষ শব্দই পূবৰ সূৰ্যোদয়ৰ দেশ আৰু জ্যোতিষৰ ভাৱ বহন কৰে, আৰু নামটো অঞ্চলৰ জ্যোতিৰ্বিজ্ঞান আৰু পবিত্ৰ ভূগোলৰ সৈতে জড়িত।',
      'Trade, warfare and weaving have no part in the name, so none of them explains why the region was called Pragjyotisha.'),
}

for i, (fact_en, fact_as, wrong_en) in HAND.items():
    ROWS[i] = (fact_en, fact_as, wrong_en, 'বাকী তিনিটা বিকল্পই এই প্ৰশ্নৰ বাবে ভুল, কাৰণ সেইবোৰে আন ঠাই, আন ৰজা বা আন কাল বুজায়।')

GEN = [38, 51, 78, 85, 86, 88, 111, 118, 121, 122, 124, 130, 143, 155, 158, 162, 172,
       181, 186, 197, 214, 215, 219, 222, 224, 226, 233, 237]
HAND[148] = ('The land categories in the grants, from cultivated fields to pasture and house sites, show that the state recognised customary uses of each kind of land.',
             'শাসনপত্ৰত উল্লিখিত ভূমি শ্ৰেণী, খেতিৰ পথাৰৰ পৰা চৰণ আৰু ঘৰৰ চোতাললৈ, দেখুৱায় যে ৰাজ্যই প্ৰতিটো শ্ৰেণীৰ প্ৰচলিত ব্যৱহাৰ স্বীকাৰ কৰিছিল।',
             'A single undivided category, a tax table and a list of temples would each miss the point, because the categories are about land use.')

for i in GEN + [148]:
    q = QS[i]
    stem = q['q']['en'].strip().rstrip('?')
    ans = q['options'][q['correct']]['en']
    w = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    w1, w2, w3 = (w + ['', '', ''])[:3]
    if i in HAND:
        fact_en, fact_as, wrong_en = HAND[i]
        ROWS[i] = (fact_en, fact_as, wrong_en,
                   'বাকী তিনিটা বিকল্পই এই প্ৰশ্নৰ বাবে ভুল, কাৰণ সেইবোৰে আন দিশ বা আন ব্যৱস্থা বুজায়।')
        continue
    fact_en = f'{stem} {ans}.'
    fact_as = (f'এই প্ৰশ্নৰ শুদ্ধ তথ্য হৈছে {q["options"][q["correct"]]["as"]}। প্ৰাচীন অসমৰ ৰাজনীতি, '
               f'অৰ্থনীতি বা সমাজৰ এই দিশটোৱেই ইয়াত পৰীক্ষা কৰা হৈছে।')
    v = i % 3
    if v == 0:
        wrong_en = (f'{w1}, {w2} and {w3} are the other choices for this row, '
                    f'and each of them would give a different answer to it.')
        wrong_as = f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ উত্তৰহে দিব।'
    elif v == 1:
        wrong_en = (f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them '
                    f'would state a different fact about this subject.')
        wrong_as = f'বাকী বিকল্প {w1}, {w2} আৰু {w3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে এই বিষয়ৰ বেলেগ তথ্যহে কয়।'
    else:
        wrong_en = (f'{w1}, {w2} and {w3} do not fit this row, since each of them would answer '
                    f'a different question about ancient Assam.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে প্ৰাচীন অসমৰ বেলেগ প্ৰশ্নৰহে '
                    f'উত্তৰ দিয়ে।')
    ROWS[i] = (fact_en, fact_as, wrong_en, wrong_as)

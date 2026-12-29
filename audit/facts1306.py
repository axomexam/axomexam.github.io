"""Batch 1306, Assam economy: each fact is the row's own stem completed with its own key, and
the wrong note names that row's three other choices."""
import json

BASE = '/tmp/b1306.json'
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
    fact_as = (f'এই প্ৰশ্নৰ শুদ্ধ তথ্য হৈছে {as_ans}। প্ৰশ্নত সোধা কথাটোৰ সৈতে এই তথ্যটোৱেই মিলে, '
               f'আৰু ৰাজ্যৰ অৰ্থনীতিৰ এই দিশটোৱেই ইয়াত পৰীক্ষা কৰা হৈছে।')
    v = i % 3
    if v == 0:
        wrong_en = (f'{w1}, {w2} and {w3} belong to other places, years or heads of work, '
                    f'so none of them completes this statement.')
        wrong_as = f'{w1}, {w2} আৰু {w3} আন ঠাই, বছৰ বা কামৰ, সেয়ে ইহঁতৰ এটাও এই বাক্য সম্পূৰ্ণ নকৰে।'
    elif v == 1:
        wrong_en = (f'The other choices, {w1}, {w2} and {w3}, name something else and would give '
                    f'a different fact, so a sentence on this point cannot end with any of them.')
        wrong_as = (f'বাকী বিকল্প {w1}, {w2} আৰু {w3} এ বেলেগ কথা কয়, সেয়ে এই কথাৰ বাক্য '
                    f'ইহঁতৰ এটাইৰে শেষ হব নোৱাৰে।')
    else:
        wrong_en = (f'{w1}, {w2} and {w3} are the other choices for this row, and each of them '
                    f'would give a different fact about the state economy.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নৰ বাবে ভুল, কাৰণ প্ৰতিটোৱে ৰাজ্যৰ অৰ্থনীতিৰ '
                    f'আন এটা দিশ বুজায়।')
    ROWS[i] = (fact_en, fact_as, wrong_en, wrong_as)

# Three stems are written as questions, so the finished statement is set by hand.
ROWS[0] = ('Assam grows over half of the tea produced in India, which makes it the largest tea producing state of the country.',
 'অসমে ভাৰতৰ আধাতকৈ অধিক চাহ উৎপাদন কৰে, সেয়ে ই দেশৰ সৰ্ববৃহৎ চাহ উৎপাদক ৰাজ্য।',
 'A quarter, a tenth and a fifth would all understate the Assam share, which stands above one half of the national crop.',
 'চাৰিভাগৰ এক, দহভাগৰ এক আৰু পাঁচভাগৰ একে অসমৰ অংশ কম দেখুৱায়।')
ROWS[1] = ('The Singpho community showed the British the tea plant growing wild in Assam, which began the tea industry.',
 'সিংফো জনগোষ্ঠীয়ে অসমত বনৰীয়াকৈ গজা চাহ গছ ব্ৰিটিছক দেখুৱাইছিল, যাৰ পৰা চাহ উদ্যোগ আৰম্ভ হয়।',
 'Rice, mustard and bamboo were already known to the British, so none of them is the plant the Singpho pointed out.',
 'ধান, সৰিয়হ আৰু বাঁহ ব্ৰিটিছে জানিছিলেই।')
ROWS[48] = ('Kopili is the hydro electric project of Assam among these choices, built on the Kopili river.',
 'কপিলী নদীত সজা কপিলী প্ৰকল্প এই বিকল্পবোৰৰ ভিতৰত অসমৰ জলবিদ্যুৎ প্ৰকল্প।',
 'A thermal plant, a gas based station and a solar park would not be hydro projects, so none of them fits the question.',
 'তাপ, গেছ আৰু সৌৰ প্ৰকল্প জলবিদ্যুৎ নহয়।')

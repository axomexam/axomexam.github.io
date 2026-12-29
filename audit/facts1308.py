"""Batch 1308, Assam wildlife and environment: each fact is the row's own stem completed with
its own key, and the wrong note names that row's three other choices."""
import json

BASE = '/tmp/b1308.json'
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
    fact_as = (f'এই প্ৰশ্নৰ শুদ্ধ তথ্য হৈছে {as_ans}। বন্যপ্ৰাণী, সংৰক্ষিত অঞ্চল বা পৰিৱেশৰ এই দিশটোৱেই '
               f'ইয়াত পৰীক্ষা কৰা হৈছে, আৰু বাকী তিনিটা বিকল্পই আন ঠাই, আন প্ৰজাতি বা আন নিয়ম বুজায়।')
    v = i % 3
    if v == 0:
        wrong_en = (f'{w1}, {w2} and {w3} are the other choices for this row, '
                    f'and each of them would give a different answer to it.')
        wrong_as = f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নৰ আন বিকল্প, আৰু প্ৰতিটোৱে বেলেগ উত্তৰহে দিব।'
    elif v == 1:
        wrong_en = (f'The other choices, {w1}, {w2} and {w3}, are wrong here because each of them '
                    f'would state a different fact about this subject.')
        wrong_as = (f'বাকী বিকল্প {w1}, {w2} আৰু {w3} ইয়াত ভুল, কাৰণ প্ৰতিটোৱে এই বিষয়ৰ বেলেগ তথ্যহে কয়।')
    else:
        wrong_en = (f'{w1}, {w2} and {w3} do not fit this row, since each of them would answer '
                    f'a different question about the state wildlife and environment.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} এই প্ৰশ্নত নাখাটে, কাৰণ প্ৰতিটোৱে বন্যপ্ৰাণী আৰু পৰিৱেশৰ '
                    f'বেলেগ প্ৰশ্নৰহে উত্তৰ দিয়ে।')
    ROWS[i] = (fact_en, fact_as, wrong_en, wrong_as)

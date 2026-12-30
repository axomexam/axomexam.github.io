"""Batch 1305, Assam current affairs: each fact is the row's own stem completed with its own
key, so the explanation states the finished sentence and then names the three wrong heads."""
import json
import re

BASE = '/tmp/b1305.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}

VERB = re.compile(
    r"\b(is|was|are|were|deals|deal|provides|provide|aims|aim|focuses|focus|targets|target|"
    r"helps|help|allows|allow|connects|connect|gives|give|raised|raise|serves|serve|included|"
    r"include|emphasised|emphasise|focused|covered|cover|uses|use|promotes|promote|increased|"
    r"increase|conducted|held|completed|affected|drew|required|took|has|have|means|matters|"
    r"supports|support|seeks|works|work)\b")


def subject(q):
    text = q['q']['en'].strip().rstrip('?')
    for pre in ("The Assam government's ", 'The Assam government ', 'The '):
        if text.startswith(pre):
            text = text[len(pre):]
            break
    m = VERB.search(text)
    sub = text[:m.start()].strip() if m else ' '.join(text.split()[:8])
    return sub.rstrip(',').strip() or text


def wrongs(q):
    return [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]


def key(q):
    return q['options'][q['correct']]['en']


ROWS[0] = ('Himanta Biswa Sarma has held the office of Chief Minister of Assam since 2021, so he is the current holder.',
 'হিমন্ত বিশ্ব শৰ্মা ২০২১ চনৰপৰা অসমৰ মুখ্যমন্ত্ৰী পদত, সেয়ে তেওঁ বৰ্তমানৰ পদাধিকাৰী।',
 'Tarun Gogoi, Sarbananda Sonowal and Prafulla Kumar Mahanta are former chief ministers, so none of them is current.',
 'তৰুণ গগৈ, সৰ্বানন্দ সোণোৱাল আৰু প্ৰফুল্ল কুমাৰ মহন্ত পূৰ্বৰ মুখ্যমন্ত্ৰী।')
ROWS[1] = ('Lakshman Prasad Acharya is the Governor of Assam as of 2025, having taken the office in 2023.',
 'লক্ষ্মণ প্ৰসাদ আচাৰ্যই ২০২৫ চনত অসমৰ ৰাজ্যপাল, ২০২৩ চনত পদ গ্ৰহণ কৰি।',
 'Jagdish Mukhi, Banwarilal Purohit and Janaki Ballabh Patnaik held the office earlier, so none of them is the current Governor.',
 'জগদীশ মুখী, বনোৱাৰীলাল পুৰোহিত আৰু জনকী বল্লভ পটনায়ক পূৰ্বে পদত আছিল।')

for i, q in enumerate(QS):
    if i < 2:
        continue
    stem = q['q']['en'].strip().rstrip('?')
    sub, ans, w = subject(q), key(q), wrongs(q)
    w1, w2, w3 = (w + ['', '', ''])[:3]
    fact_en = f'{stem} {ans}.'
    as_ans = q['options'][q['correct']]['as']
    fact_as = (f'{sub} ৰ বিষয়ে শুদ্ধ তথ্য হৈছে {as_ans}। '
               f'এই কথাটোৱেই প্ৰশ্নই সোধা উত্তৰ, আৰু ইয়াক ৰাজ্য চৰকাৰৰ এই কামৰ লগত মিলাই দিয়া হয়।')
    v = i % 3
    if v == 0:
        wrong_en = (f'{w1}, {w2} and {w3} belong elsewhere and name something other than {sub}, '
                    f'so none of them completes the statement about {sub}.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} আন ঠাইৰ আৰু আন বিষয়ৰ, সেয়ে ইহঁতৰ এটাও '
                    f'{sub} ৰ বিষয়ে বাক্য সম্পূৰ্ণ নকৰে।')
    elif v == 1:
        wrong_en = (f'The other choices, {w1}, {w2} and {w3}, belong elsewhere and name something '
                    f'other than {sub}, so a sentence on {sub} cannot end with any of them.')
        wrong_as = (f'বাকী বিকল্প {w1}, {w2} আৰু {w3} আন ঠাইৰ আৰু আন বিষয়ৰ, সেয়ে {sub} ৰ বাক্য '
                    f'ইহঁতৰ এটাইৰে শেষ হব নোৱাৰে।')
    else:
        wrong_en = (f'{w1}, {w2} and {w3} belong elsewhere and name something other than {sub}, '
                    f'so each of them is wrong for this row.')
        wrong_as = (f'{w1}, {w2} আৰু {w3} আন ঠাই আৰু আন বিষয় বুজায়, এই শিতানৰ নহয়, সেয়ে {sub} ৰ '
                    f'বাবে প্ৰতিটোৱে ভুল।')
    ROWS[i] = (fact_en, fact_as, wrong_en, wrong_as)

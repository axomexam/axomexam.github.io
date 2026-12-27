"""Batch 1092: Indian history, polity and economy — 200 explanations, and row 38's stem repaired."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1092')
import render

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'indian-history-polity-economy/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
 38: ('The Salt March of 1930 started from Sabarmati Ashram and ended at —',
      "1930 চনৰ লৱণ যাত্ৰা সবৰমতী আশ্ৰমৰ পৰা আৰম্ভ হৈ ক'ত শেষ হৈছিল —"),
}


EXTRA = {
 48: ('The Rig, Sama, Yajur and Atharva are named in the texts themselves',
      'ঋক, সাম, যজুৰ আৰু অথৰ্ব — এই চাৰিখনৰ নাম বেদতেই দিয়া আছে'),
 67: ('Ten mandalas make up this collection, the oldest of the four',
      'দহ মণ্ডলত ভগোৱা এই সংহিতা চাৰিখনৰ আটাইতকৈ পুৰণি'),
 77: ('The Act set a council over the Governor-General to watch the Company',
      'এই আইনে গৱৰ্ণৰ জেনেৰেলৰ ওপৰত এখন পৰিষদ ৰাখি কোম্পানীৰ কাম চোৱা-চিতা কৰে'),
 94: ('The peasants of Kheda resisted the revenue demand after a failed harvest',
      'খেদাৰ কৃষকসকলে শস্য নহৈ যোৱাৰ পিছত লগা কৰ বন্ধ কৰিবলৈ সত্যাগ্ৰহ কৰিছিল'),
 122: ('If the office falls vacant mid-term the Vice-President acts as President',
      'কাৰ্যকালৰ মাজত পদ খালী হলে উপ-ৰাষ্ট্ৰপতিয়ে কাৰ্যনিবাহী ৰাষ্ট্ৰপতি হয়'),
 131: ('It lets a citizen ask a public authority for information it holds',
      'এই আইনে নাগৰিকক ৰাজহুৱা কৰ্তৃপক্ষৰ পৰা তথ্য বিচৰাৰ অধিকাৰ দিয়ে'),
 182: ('The Governor serves at the pleasure of the President',
      'ৰাজ্যপাল ৰাষ্ট্ৰপতিৰ ইচ্ছাধীন আৰু তেওঁ পাঁচ বছৰৰ আগতেও আঁতৰাব পাৰে'),
 194: ('The Congress under Nehru won that election and formed the first government',
      'সেই নিৰ্বাচনত নেহৰুৰ নেতৃত্বত কংগ্ৰেছে জয়ী হৈ প্ৰথম চৰকাৰ গঠন কৰে'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1092/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3', 'texts4'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    for i, q in enumerate(qs):
        fact, rej, fact_as, rej_as = texts[i]
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        en = '%s. %s.' % (fact.rstrip('.'), rej.rstrip('.'))
        as_ = '%s। %s।' % (fact_as.rstrip('।'), rej_as.rstrip('।'))
        if i in EXTRA:
            en += ' %s.' % EXTRA[i][0].rstrip('.')
            as_ += ' %s।' % EXTRA[i][1].rstrip('।')
        q['explanation'] = {
            'en': '%s So %s is the choice that fits.' % (en, key),
            'as': ('%s সেয়ে %s শুদ্ধ পছন্দ।' % (as_, key_as)).translate(AS_DIGITS),
        }
    for i, (en, as_) in STEMS.items():
        qs[i]['q'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs), 'stems repaired', sorted(STEMS))


if __name__ == '__main__':
    main()

"""Batch 1089: current affairs — explanations, three keys corrected and four stems repaired."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1089')
import render

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'current-affairs/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEM_FIX = {
 33: ('Which sport is traditionally called the national game of India?',
       'পৰম্পৰাগতভাৱে ভাৰতৰ ৰাষ্ট্ৰীয় খেল বুলি কোনটোক কোৱা হয়?'),
 63: ("Who won the 2023 Ballon d'Or?",
      '২০২৩ চনৰ বেলন ডি’অৰ কাকে জিকিছিল?'),
 65: ('Who served as the Chief Justice of India in 2025?',
      '২০২৫ চনত ভাৰতৰ প্ৰধান বিচাৰপতি কোন আছিল?'),
 109: ('The highest point of Assam, about 1,960 metres high, lies in which hill range?',
       'অসমৰ আটাইতকৈ ওক বিন্দু, প্ৰায় 1,960 মিটাৰ, কোন শৈলশ্ৰেণীত আছে?'),
}

KEY_FIX = {109: 'Barail', 110: 'Bhanumati', 122: 'Nagaon'}

EXTRA = {
 20: ('The yen is one of the reserve currencies of Asia and trades against the dollar',
      'ইয়েন এছিয়াৰ সংৰক্ষিত মুদ্ৰাসমূহৰ এটা আৰু ডলাৰৰ বিপৰীতে বিনিময় হয়'),
 27: ('Ottawa lies in Ontario, on the river of the same name',
      'অটৱা অণ্টাৰিঅ’ত, একে নামৰ নদীৰ পাৰত অৱস্থিত'),
 29: ('Diamond is carbon whose atoms sit in a rigid lattice, which is why it is so hard',
      'হীৰা কাৰ্বনৰ এনে ৰূপ যাৰ পৰমাণু কঠিন জালত থাকে, সেয়ে ই ইমান কঠিন'),
 35: ('Bihu is danced to the dhol and the pepa during the spring festival',
      'বসন্ত উৎসৱত ঢোল আৰু পেপাৰ তালত বিহু নচা হয়'),
 36: ('Muga comes from a moth that feeds on som and soalu leaves',
      'মুগা এনে পোকৰ পৰা আহে যিয়ে শম আৰু শোৱালুৰ পাত খায়'),
 53: ('The day recalls the 1911 strike of women garment workers in New York',
      'এই দিনে নিউ য়ৰ্কৰ মহিলা বস্ত্ৰ-শ্ৰমিকৰ 1911 চনৰ ধৰ্মঘট স্মৰণ কৰে'),
 79: ('The mission carried the Vikram lander and the Pragyan rover',
      'এই অভিযানে বিক্ৰম লেণ্ডাৰ আৰু প্ৰজ্ঞান ৰ’ভাৰ কঢ়িয়াইছিল'),
 81: ('The name comes from the old Chinese and Japanese words for the origin of the sun',
      'নামটো সূৰ্যৰ উৎসৰ বাবে ব্যৱহৃত পুৰণি চীনা আৰু জাপানী শব্দৰ পৰা আহিছে'),
 86: ('The thunder dragon stands on the national flag of the country',
      'বজ্ৰ ড্ৰেগন দেশখনৰ ৰাষ্ট্ৰীয় পতাকাত আছে'),
 87: ('The mango is also the national fruit of Pakistan and the Philippines',
      'আম পাকিস্তান আৰু ফিলিপাইনছৰো ৰাষ্ট্ৰীয় ফল'),
 101: ('The state calendar carries Bihu, Ambubachi and the tribal festivals through the year',
      'ৰাজ্যৰ বৰ্ষপঞ্জীত বছৰজুৰি বিহু, আম্বুবাচী আৰু জনজাতীয় উৎসৱ থাকে'),
 106: ('The temple sits on Nilachal hill above the Brahmaputra',
      'মন্দিৰ ব্ৰহ্মপুত্ৰৰ ওপৰত নীলাচল পাহাৰত অৱস্থিত'),
 114: ('The district was carved out of Jorhat and covers the island and its satras',
      'জিলাখন যোৰহাটৰ পৰা গঠিত আৰু দ্বীপ আৰু ইয়াৰ সত্ৰসমূহ সামৰি লয়'),
 123: ('The name comes from the city’s cultural life and a tourism campaign of the 1990s',
      'নামটো চহৰখনৰ সাংস্কৃতিক জীৱন আৰু 1990 ৰ দশকৰ পৰ্যটন অভিযানৰ পৰা আহিছে'),
 126: ('Jupiter is a gas giant with more mass than all the other planets together',
      'বৃহস্পতি গেছীয় দানৱ, যাৰ ভৰ অন্য গ্ৰহসমূহৰ মুঠ ভৰতকৈ বেছি'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1089/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3', 'texts4'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    stems, keys = [], []
    for i, (en, as_) in STEM_FIX.items():
        qs[i]['q']['en'], qs[i]['q']['as'] = en, as_.translate(AS_DIGITS)
        stems.append(i)
    for i, want in KEY_FIX.items():
        idx = [j for j, o in enumerate(qs[i]['options']) if o['en'] == want]
        assert len(idx) == 1, (i, want, idx)
        if qs[i]['correct'] != idx[0]:
            qs[i]['correct'] = idx[0]
            keys.append(i)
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
    render.save(F, qs)
    print('rows', len(qs), 'stems', stems, 'keys', keys)


if __name__ == '__main__':
    main()

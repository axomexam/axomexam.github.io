"""Batch 1093: static GK — 191 explanations in both languages."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1093')
import render

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'static-gk/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


EXTRA = {
 59: ('It took the name Tokyo, eastern capital, when Edo was renamed in 1868',
      '1868 চনত এড’ৰ নাম সলনি হৈ টকিঅ’, অৰ্থ পূবৰ ৰাজধানী, হয়'),
 60: ('It has been the seat of government for most of the last eight centuries',
      'যোৱা আঠ শতিকাৰ বেছিভাগ সময়তে ই চৰকাৰৰ আসন আছিল'),
 62: ('It grew up on the Seine and is the largest city of the country',
      'ই ছেইন নদীৰ কাষত গঢ় লৈ উঠে আৰু দেশখনৰ আটাইতকৈ ডাঙৰ চহৰ'),
 64: ('It was the centre of the Roman Empire and surrounds the Vatican',
      'ই ৰোমান সাম্ৰাজ্যৰ কেন্দ্ৰ আছিল আৰু ভেটিকানক বেৰি আছে'),
 66: ('It was chosen in 1857 as a compromise between English and French Canada',
      '১৮৫৭ চনত ইংৰাজ আৰু ফৰাছী কানাডাৰ মাজত মধ্যস্থ সমাধান হিচাপে বাছনি কৰা হয়'),
 68: ('It stands on the Buriganga and is the largest city of the country',
      'ই বুৰিগংগা নদীৰ কাষত আৰু দেশখনৰ আটাইতকৈ ডাঙৰ চহৰ'),
 70: ('It lies in a Himalayan valley on the Wang Chhu river',
      'ই ৱাং ছু নদীৰ কাষত হিমালয়ৰ উপত্যকাত অৱস্থিত'),
 75: ('It is one of the smallest capital cities in the world by area',
      'মাটিকালিৰ ফালৰ পৰা ই পৃথিৱীৰ আটাইতকৈ সৰু ৰাজধানী চহৰবোৰৰ এটা'),
 76: ('Its full ceremonial name is counted the longest city name in the world',
      'ইয়াৰ সম্পূৰ্ণ আনুষ্ঠানিক নাম পৃথিৱীৰ আটাইতকৈ দীঘল চহৰ নাম বুলি ধৰা হয়'),
 82: ('It lies in the centre of the Arabian peninsula and is the largest city',
      'ই আৰব উপদ্বীপৰ কেন্দ্ৰত আৰু দেশখনৰ আটাইতকৈ ডাঙৰ চহৰ'),
 86: ('It sits at the foot of the Alborz mountains',
      'ই আলবোৰ্জ পৰ্বতমালাৰ গুৰিত অৱস্থিত'),
 87: ('It stands on the Tigris and was the capital of the Abbasid caliphs',
      'ই টাইগ্ৰিছ নদীৰ কাষত আৰু আব্বাছি খলিফাসকলৰ ৰাজধানী আছিল'),
 90: ('It stands on the Nile and is the largest city in the Arab world',
      'ই নীল নদীৰ কাষত আৰু আৰব জগতৰ আটাইতকৈ ডাঙৰ চহৰ'),
 92: ('It began as a railway depot on the line to Lake Victoria',
      'ভিক্টোৰিয়া হ্ৰদলৈ যোৱা ৰেলপথৰ এটা ডিপ’ হিচাপে ইয়াৰ আৰম্ভণি'),
 94: ('It is built across fourteen islands between the lake and the sea',
      'ই হ্ৰদ আৰু সাগৰৰ মাজৰ চৈধ্যটা দ্বীপত বিস্তৃত'),
 95: ('It sits at the head of the Oslofjord',
      'ই অছল’ফিয়ৰ্ডৰ মূৰত অৱস্থিত'),
 100: ('It was rebuilt almost entirely after the Second World War',
       'দ্বিতীয় বিশ্বযুদ্ধৰ পিছত ই প্ৰায় সম্পূৰ্ণৰূপে পুনৰ নিৰ্মিত হয়'),
 112: ('It was rebuilt after the war and is the largest city of the country',
       'যুদ্ধৰ পিছত ই পুনৰ নিৰ্মিত হয় আৰু দেশখনৰ আটাইতকৈ ডাঙৰ চহৰ'),
 116: ('Its symbol, a Devanagari ra with two bars, was adopted in 2010',
       'ইয়াৰ প্ৰতীক, দুডাল ৰেখাযুক্ত দেৱনাগৰী ৰ, ২০১০ চনত গ্ৰহণ কৰা হয়'),
 119: ('It became the currency in 1871 and is divided into 100 sen',
       '১৮৭১ চনত ই মুদ্ৰা হয় আৰু ১০০ ছেনত বিভক্ত'),
 121: ('It is divided into 100 kopecks',
       'ই ১০০ ক’পেকত বিভক্ত'),
 128: ('It is divided into 100 poisha and replaced the Pakistani rupee',
       'ই ১০০ পইছাত বিভক্ত আৰু পাকিস্তানী ৰুপীৰ ঠাই লয়'),
 136: ('It is divided into 100 jeon, though jeon coins are no longer used',
       'ই ১০০ জিয়নত বিভক্ত যদিও জিয়ন মুদ্ৰা এতিয়া চলিত নহয়'),
 141: ('It replaced the qiran as the currency in 1932',
       '১৯৩২ চনত ই কিৰানৰ ঠাই লৈ মুদ্ৰা হয়'),
 143: ('It is divided into 100 agorot',
       'ই ১০০ আগ’ৰটত বিভক্ত'),
 144: ('The current lira replaced the old one in 2005 after a revaluation',
       'মূল্যৰ পুনৰ্নিৰ্ধাৰণৰ পিছত ২০০৫ চনত নতুন লিৰাই পুৰণি লিৰাৰ ঠাই লয়'),
 146: ('It was introduced in 1973 and is divided into 100 kobo',
       '১৯৭৩ চনত ই প্ৰৱৰ্তিত হয় আৰু ১০০ ক’ব’ত বিভক্ত'),
 150: ('It is divided into 100 ore',
       'ই ১০০ অ’ৰত বিভক্ত'),
 159: ('It is divided into 100 centavos',
       'ই ১০০ ছেণ্টাভ’ত বিভক্ত'),
 160: ('It was revalued in 1986 and is divided into 10 hao',
       '১৯৮৬ চনত ইয়াৰ মূল্য পুনৰ্নিৰ্ধাৰিত হয় আৰু ই ১০ হাওত বিভক্ত'),
 165: ('It replaced the Soviet ruble after 1991',
       '১৯৯১ চনৰ পিছত ই ছোভিয়েট ৰুবলৰ ঠাই লয়'),
 169: ('It was redenominated in 2005, with ten thousand old lei to one new leu',
       '২০০৫ চনত ইয়াৰ নামকৰণ সলনি হয়, দহ হাজাৰ পুৰণি লিউৰ বাবে এটা নতুন লিউ'),
 170: ('It is divided into 100 filler, though filler coins have gone',
       'ই ১০০ ফিলাৰত বিভক্ত যদিও ফিলাৰ মুদ্ৰা এতিয়া নাই'),
 172: ('It is divided into 1000 fils and is pegged to the dollar',
       'ই ১০০০ ফিলছত বিভক্ত আৰু ডলাৰৰ সৈতে সংযুক্ত'),
 175: ('It is named after the Ita fort and lies in the foothills',
       'ই ইটা দুৰ্গৰ নামেৰে নামাকৰণ কৰা আৰু পাহাৰৰ গুৰিত অৱস্থিত'),
 176: ('It was the capital of undivided Assam until 1972',
       '১৯৭২ চনলৈকে ই অবিভক্ত অসমৰ ৰাজধানী আছিল'),
 177: ('It stands on a ridge about eleven hundred metres above sea level',
       'ই সাগৰপৃষ্ঠৰ পৰা প্ৰায় এঘাৰ শ মিটাৰ ওপৰত এখন শৈলশ্ৰেণীত অৱস্থিত'),
 179: ('It lies close to the Bangladesh border on the Haora river',
       'ই হাৱৰা নদীৰ কাষত বাংলাদেশ সীমাৰ ওচৰত অৱস্থিত'),
 181: ('It was ancient Pataliputra, the capital of the Mauryas',
       'ই প্ৰাচীন পাটলিপুত্ৰ, মৌৰ্যসকলৰ ৰাজধানী'),
 182: ('It lies on the Chota Nagpur plateau and is known for its waterfalls',
       'ই ছোটানাগপুৰ মালভূমিত আৰু ইয়াৰ জলপ্ৰপাতৰ বাবে বিখ্যাত'),
 183: ('It is called the temple city for its Kalinga temples',
       'কালিংগ মন্দিৰৰ বাবে ই মন্দিৰ নগৰী বুলি জনা যায়'),
 185: ('It was founded in 1727 and is called the Pink City',
       '১৭২৭ চনত ই প্ৰতিষ্ঠিত হয় আৰু গুলপীয়া নগৰী বুলি জনা যায়'),
 187: ('It is the financial capital of the country and its largest city',
       'ই দেশখনৰ বিত্তীয় ৰাজধানী আৰু আটাইতকৈ ডাঙৰ চহৰ'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1093/%s.py' % name)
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
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()

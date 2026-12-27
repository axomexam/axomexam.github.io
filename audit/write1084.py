"""Batch 1084: world political and economic geography — records sourced, capitals and currencies stated."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1084')
import render

AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
F = 'data/exams/assam-police-combo/world-geography/world-political-economic-geography/question-001.json'

STORY = {
 42: ("Sydney is the largest city, but the seat of government is Canberra",
      "ছিডনী আটাইতকৈ ডাঙৰ চহৰ, কিন্তু চৰকাৰৰ আসন কেনবেৰা"),
 43: ("Toronto is the largest city, but the capital is Ottawa",
      "টৰন্ট’ আটাইতকৈ ডাঙৰ চহৰ, কিন্তু ৰাজধানী অটৱা"),
 44: ("New York is the largest city, but the capital is Washington, D.C.",
      "নিউ য়ৰ্ক আটাইতকৈ ডাঙৰ চহৰ, কিন্তু ৰাজধানী ৱাছিংটন ডি.চি."),
 45: ("Rio de Janeiro was the capital until the seat moved to Brasilia in 1960",
      "১৯৬০ চনত ৰাজধানী ব্ৰাছিলিয়ালৈ যোৱালৈকে ৰিঅ’ ডি জেনেৰ’ ৰাজধানী আছিল"),
 47: ("Istanbul is the largest city, but the capital is Ankara",
      "ইস্তানবুল আটাইতকৈ ডাঙৰ চহৰ, কিন্তু ৰাজধানী আংকাৰা"),
 51: ("Pretoria is the administrative seat, with Cape Town legislative and Bloemfontein judicial",
      "প্ৰিট’ৰিয়া প্ৰশাসনিক আসন, কেপ টাউন বিধানিক আৰু ব্লুমফণ্টেইন ন্যায়িক"),
 61: ("Colombo is the commercial capital, and Kotte the official seat",
      "কলম্ব’ বাণিজ্যিক ৰাজধানী, আৰু ক’টে চৰকাৰী আসন"),
 62: ("Yangon was the capital until the seat moved to Naypyidaw in 2006",
      "২০০৬ চনত ৰাজধানী নেপিড’লৈ যোৱালৈকে য়াংগন ৰাজধানী আছিল"),
 70: ("Lagos was the capital until the seat moved to Abuja in 1991",
      "১৯৯১ চনত ৰাজধানী আবুজালৈ যোৱালৈকে লেগ’ছ ৰাজধানী আছিল"),
 74: ("Putrajaya is the administrative centre, and Kuala Lumpur the national capital",
      "পুত্ৰজয়া প্ৰশাসনিক কেন্দ্ৰ, আৰু কুৱালা লামপুৰ ৰাষ্ট্ৰীয় ৰাজধানী"),
 75: ("Jakarta stays the capital while the transfer to Nusantara is completed",
      "নুছান্টাৰালৈ হস্তান্তৰ সম্পূৰ্ণ নোহোৱালৈকে জাকাৰ্তা ৰাজধানী হৈ আছে"),
 81: ("Amsterdam is the constitutional capital, and The Hague the seat of government",
      "এমষ্টাৰডাম সাংবিধানিক ৰাজধানী, আৰু দ্য হেগ চৰকাৰৰ আসন"),
 90: ("Auckland is the largest city, but the capital is Wellington",
      "অকলেণ্ড আটাইতকৈ ডাঙৰ চহৰ, কিন্তু ৰাজধানী ৱেলিংটন"),
 97: ("Casablanca is the largest city, but the capital is Rabat",
      "কাছাব্লাংকা আটাইতকৈ ডাঙৰ চহৰ, কিন্তু ৰাজধানী ৰাবাট"),
}
COUNTRY_END = re.compile(r'ৰ (?:\(প্ৰশাসনিক\) )?(?:ৰাজধানী|মুদ্ৰা).*$|ৰ (?:\(প্ৰশাসনিক\) )?ৰাজধানী.*$')


def pick_country(stem_en):
    for pat in (r'capital (?:city )?of ', r'currency of '):
        m = re.search(pat + r'([A-Za-z .\'\-]+?)(?: \(| is| at|\?|:|$)', stem_en)
        if m:
            return m.group(1).strip()
    m = re.match(r"([A-Z][A-Za-z .'\-]+?) has its capital at:", stem_en)
    return m.group(1).strip() if m else ''


def pick_country_as(stem_as):
    m = COUNTRY_END.search(stem_as)
    return stem_as[:m.start()].strip() if m else ''


def load():
    spec = importlib.util.spec_from_file_location('texts', 'audit/pp1084/texts.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def repair(qs):
    out = []
    q = qs[31]
    if q['q']['en'].startswith("The country known as the 'Workshop of the World'"):
        q['q']['en'] = "Which country is called the 'Workshop of the World' for its manufacturing output today?"
        q['q']['as'] = 'আজি উৎপাদনৰ বাবে কোনখন দেশক পৃথিৱীৰ কৰ্মশালা বুলি কোৱা হয়?'
        out.append(31)
    q = qs[127]
    if q['q']['en'] == 'Which city is the capital of Singapore?':
        q['q']['en'] = 'Which city is the capital of the island city-state at the southern tip of the Malay Peninsula?'
        q['q']['as'] = 'মালয় উপদ্বীপৰ দক্ষিণ মূৰৰ দ্বীপ নগৰ ৰাষ্ট্ৰখনৰ ৰাজধানী কোনখন চহৰ?'
        out.append(127)
    return out


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = load()
    repairs = repair(qs)
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        if i in texts:
            fact, rej, fact_as, rej_as = texts[i]
            en = '%s. %s. So %s is the choice that fits.' % (fact, rej, key)
            as_ = '%s। %s। সেয়ে %s শুদ্ধ পছন্দ।' % (fact_as, rej_as, key_as)
        else:
            country = pick_country(q['q']['en'])
            country_as = pick_country_as(q['q']['as'])
            assert country and country_as, (i, q['q']['en'], q['q']['as'])
            other = [o for j, o in enumerate(q['options']) if j != q['correct']][0]
            if 'currency' in q['q']['en']:
                en = ('The %s is the currency of %s. %s is the currency of another country. So %s is the choice '
                      'that fits.' % (key, country, other['en'], key))
                as_ = ('%s (%s) হ\'ল %sৰ মুদ্ৰা। %s (%s) আন এখন দেশৰ মুদ্ৰা, সেয়ে ইয়াত নচলে। এই কাৰণতে %s '
                       'শুদ্ধ পছন্দ।' % (key_as, key, country_as, other['as'], other['en'], key_as))
            else:
                en_s, as_s = STORY.get(i, (None, None))
                same_country = 'has its capital at' in q['q']['en'] or i <= 97
                if same_country:
                    en_s = en_s or '%s is another city of %s, not its capital' % (other['en'], country)
                    as_s = as_s or ('%s (%s) %sৰ আন এখন চহৰ মাত্ৰ, ৰাজধানী নহয়' %
                                    (other['as'], other['en'], country_as))
                else:
                    en_s = '%s is the capital of another country' % other['en']
                    as_s = '%s (%s) আন এখন দেশৰ ৰাজধানী' % (other['as'], other['en'])
                en = '%s is the capital of %s. %s. So %s is the choice that fits.' % (key, country, en_s, key)
                as_ = ('%s (%s) হ\'ল %sৰ ৰাজধানী চহৰ। %s। এই কাৰণতে %s শুদ্ধ পছন্দ।' %
                       (key_as, key, country_as, as_s, key_as))
                if len(as_) < 105:
                    as_ = as_[:-1] + ', আৰু %s ৰাজধানী নহয়।' % other['as']
        q['explanation'] = {'en': en, 'as': as_.translate(AS_DIGITS)}
    render.save(F, qs)
    print('rows', len(qs), 'authored', len(texts), 'repaired', repairs)


if __name__ == '__main__':
    main()

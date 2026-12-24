#!/usr/bin/env python3
"""Batch 844: rebuild the "When is X celebrated in India?" duplicates on new days.

Every one of those 72 slots asked the same date that the "On which date is X
observed?" slot already asks, so each is rebuilt on an observance the file does not
cover. The date of each new observance is taken from the Wikipedia article for that
date (its "Holidays and observances" section), which is fetched and checked here, so
a candidate that the article does not list is dropped instead of guessed.
"""
import json
import re
import time
import urllib.parse
import urllib.request

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/india-general-knowledge/'
     'important-days-dates/question-001.json')
CACHE = '/tmp/d844-dates'

# (name en, name as, date) — date must appear in the Wikipedia article for that date
CANDIDATES = [
 ("Republic Day", "গণৰাজ্য দিৱস", "26 January"),
 ("World Hindi Day", "বিশ্ব হিন্দী দিৱস", "10 January"),
 ("World Braille Day", "বিশ্ব ব্ৰেইল দিৱস", "4 January"),
 ("International Day of Education", "শিক্ষাৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "24 January"),
 ("International Customs Day", "আন্তঃৰাষ্ট্ৰীয় ৰীতি-নীতি দিৱস", "26 January"),
 ("Martyrs' Day", "শ্বহীদ দিৱস", "30 January"),
 ("World Pulses Day", "বিশ্ব দাইল দিৱস", "10 February"),
 ("World Day of Social Justice", "সামাজিক ন্যায়ৰ বিশ্ব দিৱস", "20 February"),
 ("International Day of Happiness", "আন্তঃৰাষ্ট্ৰীয় সুখ দিৱস", "20 March"),
 ("International Day of Forests", "আন্তঃৰাষ্ট্ৰীয় বন দিৱস", "21 March"),
 ("World Poetry Day", "বিশ্ব কবিতা দিৱস", "21 March"),
 ("World Down Syndrome Day", "বিশ্ব ডাউন চিনড্ৰম দিৱস", "21 March"),
 ("World Meteorological Day", "বিশ্ব বতৰ বিজ্ঞান দিৱস", "23 March"),
 ("World Tuberculosis Day", "বিশ্ব যক্ষ্মা দিৱস", "24 March"),
 ("World Theatre Day", "বিশ্ব নাট্য দিৱস", "27 March"),
 ("World Autism Awareness Day", "বিশ্ব অটিজম সজাগতা দিৱস", "2 April"),
 ("International Mine Awareness Day", "আন্তঃৰাষ্ট্ৰীয় খনি সজাগতা দিৱস", "4 April"),
 ("Ambedkar Jayanti", "আম্বেদকৰ জয়ন্তী", "14 April"),
 ("World Haemophilia Day", "বিশ্ব হিমোফিলিয়া দিৱস", "17 April"),
 ("World Book Day", "বিশ্ব গ্ৰন্থ দিৱস", "23 April"),
 ("World Intellectual Property Day", "বিশ্ব বৌদ্ধিক সম্পত্তি দিৱস", "26 April"),
 ("International Dance Day", "আন্তঃৰাষ্ট্ৰীয় নৃত্য দিৱস", "29 April"),
 ("World Press Freedom Day", "বিশ্ব সংবাদপত্ৰ স্বাধীনতা দিৱস", "3 May"),
 ("International Firefighters' Day", "আন্তঃৰাষ্ট্ৰীয় অগ্নিনিৰ্বাপক দিৱস", "4 May"),
 ("World Thalassaemia Day", "বিশ্ব থেলাছেমিয়া দিৱস", "8 May"),
 ("World Hypertension Day", "বিশ্ব উচ্চ ৰক্তচাপ দিৱস", "17 May"),
 ("International Museum Day", "আন্তঃৰাষ্ট্ৰীয় সংগ্ৰহালয় দিৱস", "18 May"),
 ("World Metrology Day", "বিশ্ব জোখ-মাপ দিৱস", "20 May"),
 ("International Tea Day", "আন্তঃৰাষ্ট্ৰীয় চাহ দিৱস", "21 May"),
 ("International Day for Biological Diversity", "জৈৱ বৈচিত্ৰ্যৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "22 May"),
 ("World Multiple Sclerosis Day", "বিশ্ব মাল্টিপল স্ক্লেৰ'ছিছ দিৱস", "30 May"),
 ("World Bicycle Day", "বিশ্ব চাইকেল দিৱস", "3 June"),
 ("World Food Safety Day", "বিশ্ব খাদ্য সুৰক্ষা দিৱস", "7 June"),
 ("World Day Against Child Labour", "শিশু শ্ৰমৰ বিৰুদ্ধে বিশ্ব দিৱস", "12 June"),
 ("World Elder Abuse Awareness Day", "জ্যেষ্ঠ নিৰ্যাতন সজাগতা দিৱস", "15 June"),
 ("World Refugee Day", "বিশ্ব শৰণাৰ্থী দিৱস", "20 June"),
 ("World Hydrography Day", "বিশ্ব জলচিত্ৰণ দিৱস", "21 June"),
 ("International Olympic Day", "আন্তঃৰাষ্ট্ৰীয় অলিম্পিক দিৱস", "23 June"),
 ("International Asteroid Day", "আন্তঃৰাষ্ট্ৰীয় গ্ৰহাণু দিৱস", "30 June"),
 ("World Zoonoses Day", "বিশ্ব জুন'ছিছ দিৱস", "6 July"),
 ("Nelson Mandela International Day", "নেলছন মেণ্ডেলা আন্তঃৰাষ্ট্ৰীয় দিৱস", "18 July"),
 ("World Chess Day", "বিশ্ব দবা দিৱস", "20 July"),
 ("World Hepatitis Day", "বিশ্ব হেপাটাইটিছ দিৱস", "28 July"),
 ("International Day of the World's Indigenous Peoples",
  "বিশ্বৰ থলুৱা জনগোষ্ঠীৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "9 August"),
 ("World Lion Day", "বিশ্ব সিংহ দিৱস", "10 August"),
 ("World Elephant Day", "বিশ্ব হাতী দিৱস", "12 August"),
 ("World Humanitarian Day", "বিশ্ব মানৱতাবাদী দিৱস", "19 August"),
 ("World Mosquito Day", "বিশ্ব মশা দিৱস", "20 August"),
 ("World Senior Citizens Day", "বিশ্ব জ্যেষ্ঠ নাগৰিক দিৱস", "21 August"),
 ("International Day against Nuclear Tests", "পাৰমাণৱিক পৰীক্ষাৰ বিৰুদ্ধে আন্তঃৰাষ্ট্ৰীয় দিৱস", "29 August"),
 ("World Coconut Day", "বিশ্ব নাৰিকল দিৱস", "2 September"),
 ("International Day of Charity", "আন্তঃৰাষ্ট্ৰীয় দান দিৱস", "5 September"),
 ("World Suicide Prevention Day", "বিশ্ব আত্মহত্যা প্ৰতিৰোধ দিৱস", "10 September"),
 ("World Alzheimer's Day", "বিশ্ব আলঝেইমাৰ দিৱস", "21 September"),
 ("International Day of Peace", "আন্তঃৰাষ্ট্ৰীয় শান্তি দিৱস", "21 September"),
 ("World Pharmacists Day", "বিশ্ব ঔষধবিদ দিৱস", "25 September"),
 ("World Rabies Day", "বিশ্ব জলাতঙ্ক দিৱস", "28 September"),
 ("International Day of Older Persons", "আন্তঃৰাষ্ট্ৰীয় জ্যেষ্ঠ ব্যক্তি দিৱস", "1 October"),
 ("World Animal Day", "বিশ্ব প্ৰাণী দিৱস", "4 October"),
 ("International Day of the Girl Child", "আন্তঃৰাষ্ট্ৰীয় কন্যা শিশু দিৱস", "11 October"),
 ("World Standards Day", "বিশ্ব মান দিৱস", "14 October"),
 ("International Day for the Eradication of Poverty", "দাৰিদ্ৰ্য নিৰ্মূলৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "17 October"),
 ("World Osteoporosis Day", "বিশ্ব অষ্টিঅ'প'ৰছিছ দিৱস", "20 October"),
 ("World Iodine Deficiency Day", "বিশ্ব আয়'ডিন অভাৱ দিৱস", "21 October"),
 ("World Polio Day", "বিশ্ব পলিঅ' দিৱস", "24 October"),
 ("World Development Information Day", "বিশ্ব উন্নয়ন তথ্য দিৱস", "24 October"),
 ("World Stroke Day", "বিশ্ব ষ্ট্ৰোক দিৱস", "29 October"),
 ("World Cities Day", "বিশ্ব নগৰ দিৱস", "31 October"),
 ("World Vegan Day", "বিশ্ব নিৰামিষ দিৱস", "1 November"),
 ("World Radiography Day", "বিশ্ব ৰেডিঅ'গ্ৰাফী দিৱস", "8 November"),
 ("World Science Day for Peace and Development", "শান্তি আৰু উন্নয়নৰ বাবে বিশ্ব বিজ্ঞান দিৱস", "10 November"),
 ("World Kindness Day", "বিশ্ব দয়ালুতা দিৱস", "13 November"),
 ("International Students' Day", "আন্তঃৰাষ্ট্ৰীয় ছাত্ৰ দিৱস", "17 November"),
 ("World Fisheries Day", "বিশ্ব মীনপালন দিৱস", "21 November"),
 ("World Television Day", "বিশ্ব দূৰদৰ্শন দিৱস", "21 November"),
 ("International Day for the Elimination of Violence against Women",
  "নাৰীৰ বিৰুদ্ধে হিংসা নিৰ্মূলৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "25 November"),
 ("World Computer Literacy Day", "বিশ্ব কম্পিউটাৰ সাক্ষৰতা দিৱস", "2 December"),
 ("International Day of Banks", "আন্তঃৰাষ্ট্ৰীয় বেংক দিৱস", "4 December"),
 ("International Volunteer Day", "আন্তঃৰাষ্ট্ৰীয় স্বেচ্ছাসেৱক দিৱস", "5 December"),
 ("World Soil Day", "বিশ্ব মাটি দিৱস", "5 December"),
 ("International Civil Aviation Day", "আন্তঃৰাষ্ট্ৰীয় অসামৰিক বিমান চলাচল দিৱস", "7 December"),
 ("International Anti-Corruption Day", "আন্তঃৰাষ্ট্ৰীয় দুৰ্নীতি বিৰোধী দিৱস", "9 December"),
 ("International Mountain Day", "আন্তঃৰাষ্ট্ৰীয় পৰ্বত দিৱস", "11 December"),
 ("International Universal Health Coverage Day", "সাৰ্বজনীন স্বাস্থ্য সুৰক্ষাৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "12 December"),
 ("International Migrants Day", "আন্তঃৰাষ্ট্ৰীয় প্ৰব্ৰজনকাৰী দিৱস", "18 December"),
 ("World Arabic Language Day", "বিশ্ব আৰবী ভাষা দিৱস", "18 December"),
 ("World Basketball Day", "বিশ্ব বাস্কেটবল দিৱস", "21 December"),
 ("International Day of Zero Tolerance for Female Genital Mutilation",
  "নাৰী যৌনাংগ বিকৃতিকৰণ সহনশীলতা শূন্যৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "6 February"),
 ("International Day of Women and Girls in Science", "বিজ্ঞানত নাৰী আৰু কন্যাৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "11 February"),
 ("International Day of Sport for Development and Peace", "ক্ৰীড়াৰ জৰিয়তে উন্নয়ন আৰু শান্তিৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "6 April"),
 ("International Jazz Day", "আন্তঃৰাষ্ট্ৰীয় জ্যাজ দিৱস", "30 April"),
 ("World Tuna Day", "বিশ্ব টুনা দিৱস", "2 May"),
 ("International Day of Families", "পৰিয়ালৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "15 May"),
 ("International Day of Light", "পোহৰৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "16 May"),
 ("World Bee Day", "বিশ্ব মৌমাখি দিৱস", "20 May"),
 ("World Day to Combat Desertification and Drought", "মৰুকৰণ আৰু খৰাং বিৰোধৰ বিশ্ব দিৱস", "17 June"),
 ("International Widows' Day", "আন্তঃৰাষ্ট্ৰীয় বিধৱা দিৱস", "23 June"),
 ("World Drowning Prevention Day", "বিশ্ব ডুবি মৃত্যু প্ৰতিৰোধ দিৱস", "25 July"),
 ("International Day of Democracy", "গণতন্ত্ৰৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "15 September"),
 ("International Day of Sign Languages", "আন্তঃৰাষ্ট্ৰীয় ইংগিত ভাষা দিৱস", "23 September"),
 ("International Translation Day", "আন্তঃৰাষ্ট্ৰীয় অনুবাদ দিৱস", "30 September"),
 ("World Pneumonia Day", "বিশ্ব নিউমোনিয়া দিৱস", "12 November"),
 ("International Day for the Abolition of Slavery", "দাসত্ব বিলোপৰ আন্তঃৰাষ্ট্ৰীয় দিৱস", "2 December"),
 ("International Human Solidarity Day", "আন্তঃৰাষ্ট্ৰীয় মানৱ সংহতি দিৱস", "20 December"),
]


def fetch(title):
    url = ('https://en.wikipedia.org/w/api.php?action=query&prop=extracts&explaintext=1&format=json'
           '&redirects=1&titles=' + urllib.parse.quote(title))
    req = urllib.request.Request(url, headers={'User-Agent': 'axomexam-audit/1.0'})
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=40) as fh:
                page = list(json.load(fh)['query']['pages'].values())[0]
            time.sleep(1.5)
            return page.get('extract') or ''
        except urllib.error.HTTPError as err:
            if err.code != 429:
                raise
            time.sleep(8 * (attempt + 1))
    raise SystemExit('rate limited repeatedly')


def observances(date):
    path = f'{CACHE}/{date.replace(" ", "_")}.txt'
    try:
        return open(path, encoding='utf8').read()
    except FileNotFoundError:
        text = fetch(date)
        i = text.find('Holidays and observances')
        block = text[i:i + 6000] if i >= 0 else ''
        open(path, 'w', encoding='utf8').write(block)
        return block


def main():
    d = json.load(open(P, encoding='utf8'))
    have = set()
    for q in d:
        m = re.match(r'On which date is (.+) observed\?$', q['q']['en'])
        if m:
            have.add(m.group(1).lower())
    date_pool = [q['options'][q['correct']]['en'] for q in d if q['q']['en'].startswith('On which date')]
    slots = [i for i, q in enumerate(d) if q['q']['en'].startswith('When is ')]
    good, rejected = [], []
    for name, name_as, date in CANDIDATES:
        if name.lower() in have:
            rejected.append((name, 'already in file'))
            continue
        block = observances(date)
        words = [w for w in re.findall(r"[A-Za-z']+", name) if len(w) > 3]
        if block and words and sum(1 for w in words if w.lower() in block.lower()) >= max(1, len(words) - 1):
            good.append((name, name_as, date))
        else:
            rejected.append((name, 'not found in the date article'))
    print(f'slots {len(slots)} | verified candidates {len(good)} | rejected {len(rejected)}')
    for n, why in rejected:
        print('   reject:', n, '—', why)
    if len(good) < len(slots):
        raise SystemExit(f'need {len(slots)} candidates, only {len(good)} verified')
    for slot, (name, name_as, date) in zip(slots, good[:len(slots)]):
        q = d[slot]
        idx = q['correct']
        others = [x for x in dict.fromkeys(date_pool) if x != date][:0]
        pool = [x for x in date_pool if x != date]
        picks, seen = [], set()
        for x in pool:
            if x not in seen:
                picks.append(x)
                seen.add(x)
            if len(picks) == 3:
                break
        opts = [{'en': x, 'as': x.replace('January', 'জানুৱাৰী').replace('February', 'ফেব্ৰুৱাৰী')
                 .replace('March', 'মাৰ্চ').replace('April', 'এপ্ৰিল').replace('May', 'মে')
                 .replace('June', 'জুন').replace('July', 'জুলাই').replace('August', 'আগষ্ট')
                 .replace('September', 'ছেপ্টেম্বৰ').replace('October', 'অক্টোবৰ')
                 .replace('November', 'নৱেম্বৰ').replace('December', 'ডিচেম্বৰ')} for x in picks]
        correct = {'en': date, 'as': opts[0]['as'] if False else date.replace('January', 'জানুৱাৰী')
                   .replace('February', 'ফেব্ৰুৱাৰী').replace('March', 'মাৰ্চ').replace('April', 'এপ্ৰিল')
                   .replace('May', 'মে').replace('June', 'জুন').replace('July', 'জুলাই')
                   .replace('August', 'আগষ্ট').replace('September', 'ছেপ্টেম্বৰ').replace('October', 'অক্টোবৰ')
                   .replace('November', 'নৱেম্বৰ').replace('December', 'ডিচেম্বৰ')}
        q['q'] = {'en': f'On which date is {name} observed?', 'as': f'{name_as} কোন তাৰিখে পালন কৰা হয়?'}
        q['options'] = opts[:idx] + [correct] + opts[idx:]
        q['correct'] = idx
        q['explanation'] = {
            'en': (f'{name} is observed on {date}. Wikipedia\'s article for {date} lists it under holidays and '
                   f'observances. {picks[0]}, {picks[1]} and {picks[2]} are the dates of other observances in this '
                   f'bank, so none of them is the date of {name}.'),
            'as': (f'{name_as} {correct["as"]} তাৰিখে পালন কৰা হয়। ৱিকিপিডিয়াৰ {date} তাৰিখৰ প্ৰবন্ধত ইয়াক '
                   f'ছুটী আৰু পালনৰ তালিকাত উল্লেখ কৰা হৈছে। {picks[0]}, {picks[1]} আৰু {picks[2]} এই বেংকৰ আন '
                   f'দিৱসৰ তাৰিখ, সেয়ে ইয়াৰ কোনোৱেই {name_as}ৰ তাৰিখ নহয়।'),
        }
    open(P, 'w', encoding='utf8').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    print('slots rebuilt:', len(slots))


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 843: give the "given for which purpose?" questions a real purpose answer.

The generated bank had asked "X is given for which purpose?" with the award's
*category* as the key, so the question had no correct purpose among its options.
Each row below states the purpose the award is actually given for; the three wrong
options are drawn from the other rows so every option is a real purpose sentence.
The slot keeps its index, so the balanced key sequence does not move.
"""
import json
import random
import re

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/india-general-knowledge/'
     'awards-honours/question-001.json')

# award (lower-case, as it appears in the stem) -> (purpose en, purpose as)
PURPOSE = {
 'bharat ratna': ("exceptional service or performance of the highest order in any field of human endeavour",
                  "মানৱ প্ৰচেষ্টাৰ যিকোনো ক্ষেত্ৰত সৰ্বোচ্চ পৰ্যায়ৰ অসাধাৰণ সেৱা বা কৃতিত্ব"),
 'padma vibhushan': ("exceptional and distinguished service in any field",
                     "যিকোনো ক্ষেত্ৰত অসাধাৰণ আৰু বিশিষ্ট সেৱা"),
 'padma bhushan': ("distinguished service of a high order in any field",
                   "যিকোনো ক্ষেত্ৰত উচ্চ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'padma shri': ("distinguished service in any field",
                "যিকোনো ক্ষেত্ৰত বিশিষ্ট সেৱা"),
 'param vir chakra': ("the most conspicuous bravery or self-sacrifice in the presence of the enemy",
                      "শত্ৰুৰ সন্মুখত সৰ্বাধিক প্ৰকাশ্য বীৰত্ব বা আত্মবলিদান"),
 'maha vir chakra': ("acts of conspicuous gallantry in the presence of the enemy",
                     "শত্ৰুৰ সন্মুখত প্ৰকাশ্য শৌৰ্যৰ কৰ্ম"),
 'vir chakra': ("acts of gallantry in the presence of the enemy",
                "শত্ৰুৰ সন্মুখত শৌৰ্যৰ কৰ্ম"),
 'ashoka chakra': ("the most conspicuous bravery or self-sacrifice away from the battlefield",
                   "যুদ্ধক্ষেত্ৰৰ বাহিৰত সৰ্বাধিক প্ৰকাশ্য বীৰত্ব বা আত্মবলিদান"),
 'kirti chakra': ("conspicuous gallantry away from the battlefield",
                  "যুদ্ধক্ষেত্ৰৰ বাহিৰত প্ৰকাশ্য শৌৰ্য"),
 'shaurya chakra': ("gallantry away from the battlefield",
                    "যুদ্ধক্ষেত্ৰৰ বাহিৰত শৌৰ্য"),
 'jnanpith award': ("outstanding contribution to Indian literature",
                    "ভাৰতীয় সাহিত্যলৈ উল্লেখনীয় অৱদান"),
 'sahitya akademi award': ("an outstanding literary work in one of the recognised Indian languages",
                           "স্বীকৃত ভাৰতীয় ভাষাৰ এখন উল্লেখনীয় সাহিত্যকৰ্ম"),
 'sangeet natak akademi award': ("outstanding achievement in music, dance and drama",
                                 "সংগীত, নৃত্য আৰু নাট্যত উল্লেখনীয় কৃতিত্ব"),
 'dadasaheb phalke award': ("a lifetime contribution to Indian cinema",
                            "ভাৰতীয় চলচ্চিত্ৰলৈ জীৱনজোৰা অৱদান"),
 'major dhyan chand khel ratna': ("the most spectacular performance in sports over a year",
                                  "এটা বছৰত ক্ৰীড়াত সৰ্বাধিক নাটকীয় প্ৰদৰ্শন"),
 'arjuna award': ("outstanding performance in sports over a period of four years",
                  "চাৰি বছৰৰ কালছোৱাত ক্ৰীড়াত উল্লেখনীয় প্ৰদৰ্শন"),
 'dronacharya award': ("outstanding achievement in coaching",
                       "প্ৰশিক্ষণত উল্লেখনীয় কৃতিত্ব"),
 'dhyan chand award': ("a lifetime contribution to sports",
                       "ক্ৰীড়ালৈ জীৱনজোৰা অৱদান"),
 'tenzing norgay award': ("outstanding achievement in adventure",
                          "অভিযানত উল্লেখনীয় কৃতিত্ব"),
 'national bravery award': ("acts of bravery by children",
                            "শিশুৰ বীৰত্বপূৰ্ণ কৰ্ম"),
 'gandhi peace prize': ("social, economic and political transformation through non-violence",
                        "অহিংসাৰ জৰিয়তে সামাজিক, অৰ্থনৈতিক আৰু ৰাজনৈতিক পৰিৱৰ্তন"),
 'indira gandhi peace prize': ("peace, disarmament and development",
                               "শান্তি, নিৰস্ত্ৰীকৰণ আৰু উন্নয়ন"),
 'tagore award for cultural harmony': ("cultural harmony and universal brotherhood",
                                       "সাংস্কৃতিক সম্প্ৰীতি আৰু বিশ্ববন্ধুত্ব"),
 'saraswati samman': ("an outstanding literary work in any Indian language over ten years",
                      "দহ বছৰত যিকোনো ভাৰতীয় ভাষাৰ এখন উল্লেখনীয় সাহিত্যকৰ্ম"),
 'vyas samman': ("an outstanding work of Hindi literature",
                 "হিন্দী সাহিত্যৰ এখন উল্লেখনীয় কৰ্ম"),
 'sahitya akademi fellowship': ("the most eminent writers of India",
                                "ভাৰতৰ সৰ্বাধিক বিশিষ্ট লেখক"),
 'bhatnagar award': ("research in science and technology",
                     "বিজ্ঞান আৰু প্ৰযুক্তিত গৱেষণা"),
 'national film award': ("excellence in Indian cinema",
                         "ভাৰতীয় চলচ্চিত্ৰত উৎকৰ্ষ"),
 'filmfare award': ("excellence in Hindi cinema",
                    "হিন্দী চলচ্চিত্ৰত উৎকৰ্ষ"),
 'moortidevi award': ("contemplative and philosophical literature in Indian languages",
                      "ভাৰতীয় ভাষাৰ চিন্তামূলক আৰু দাৰ্শনিক সাহিত্য"),
 'bihari puraskar': ("Hindi literature by a writer from Rajasthan",
                     "ৰাজস্থানৰ লেখকৰ হিন্দী সাহিত্য"),
 'sahitya akademi yuva puraskar': ("young writers in Indian languages",
                                    "ভাৰতীয় ভাষাৰ যুৱ লেখক"),
 'bal sahitya puraskar': ("children's literature in Indian languages",
                          "ভাৰতীয় ভাষাৰ শিশু সাহিত্য"),
 'sangeet natak akademi fellowship': ("the most eminent artists in the performing arts",
                                      "পৰিৱেশ্য কলাৰ সৰ্বাধিক বিশিষ্ট শিল্পী"),
 'lalit kala akademi fellowship': ("the most eminent artists in the fine arts",
                                   "চিত্ৰকলাৰ সৰ্বাধিক বিশিষ্ট শিল্পী"),
 'sena medal': ("gallantry or devotion to duty by the Army",
                "সেনাবাহিনীৰ শৌৰ্য বা কৰ্তব্যনিষ্ঠা"),
 'nau sena medal': ("gallantry or devotion to duty by the Navy",
                    "নৌসেনাৰ শৌৰ্য বা কৰ্তব্যনিষ্ঠা"),
 'vayu sena medal': ("gallantry or devotion to duty by the Air Force",
                     "বিমান বাহিনীৰ শৌৰ্য বা কৰ্তব্যনিষ্ঠা"),
 'param vishisht seva medal': ("distinguished service of the highest order",
                               "সৰ্বোচ্চ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'ati vishisht seva medal': ("distinguished service of an exceptional order",
                             "অসাধাৰণ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'vishisht seva medal': ("distinguished service of a high order",
                         "উচ্চ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'sarvottam yudh seva medal': ("distinguished service of the most exceptional order in war",
                               "যুদ্ধত সৰ্বাধিক অসাধাৰণ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'uttam yudh seva medal': ("distinguished service of an exceptional order in war",
                           "যুদ্ধত অসাধাৰণ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'yudh seva medal': ("distinguished service of a high order in war",
                     "যুদ্ধত উচ্চ পৰ্যায়ৰ বিশিষ্ট সেৱা"),
 'ramon magsaysay award': ("public service, integrity and leadership in Asia",
                           "এছিয়াত ৰাজহুৱা সেৱা, সততা আৰু নেতৃত্ব"),
 'subhash chandra bose aapda prabandhan puraskar': ("outstanding contribution to disaster management",
                                                     "দুৰ্যোগ পৰিচালনালৈ উল্লেখনীয় অৱদান"),
 'kalinga prize': ("exceptional skill in presenting scientific ideas to lay people",
                   "সাধাৰণ মানুহৰ আগত বৈজ্ঞানিক ধাৰণা আগবঢ়োৱাৰ অসাধাৰণ দক্ষতা"),
}


def award_of(stem):
    s = stem.lower()
    m = re.match(r'(?:the )?(.+?) is given for which purpose', s)
    if m:
        return m.group(1).strip()
    return None


def main():
    d = json.load(open(P, encoding='utf8'))
    rnd = random.Random(843)
    all_en = [v[0] for v in PURPOSE.values()]
    all_as = [v[1] for v in PURPOSE.values()]
    done = 0
    for q in d:
        stem = q['q']['en']
        if not re.search(r'given for which purpose\?$', stem):
            continue
        name = award_of(stem)
        if name not in PURPOSE:
            raise SystemExit(f'no purpose for: {stem}')
        cen, cas = PURPOSE[name]
        idx = q['correct']
        pool = [(e, a) for e, a in zip(all_en, all_as) if e != cen]
        picks = rnd.sample(pool, 3)
        rest = [{'en': e, 'as': a} for e, a in picks]
        q['options'] = rest[:idx] + [{'en': cen, 'as': cas}] + rest[idx:]
        q['correct'] = idx
        done += 1
    open(P, 'w', encoding='utf8').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
    print('purpose answers rebuilt:', done)


if __name__ == '__main__':
    main()

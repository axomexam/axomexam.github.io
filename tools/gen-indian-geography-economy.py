#!/usr/bin/env python3
"""Build the two Indian Geography & Economy banks for Assam Police Combo."""

import argparse
import json
import random
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-geography-economy"
TARGET = 210

GEO_SRC = [ROOT / "tools/geography-src/india-part1.json", ROOT / "tools/geography-src/india-part2.json"]
ECON_SRC = [
    ROOT / "tools/economy-src/indian-assam-economy.js",
    ROOT / "tools/economy-src/indian-assam-economy.part2.js",
    ROOT / "tools/economy-src/indian-assam-economy.part3.js",
]
CROP_POOLS = {
    ROOT / "data/exams/dhs-dme-technical/general-knowledge/geography/question-001.json": [
        "geography-002", "geography-003", "geography-007", "geography-012", "geography-035",
        "geography-041", "geography-071", "geography-072", "geography-077", "geography-079",
    ],
    ROOT / "data/exams/dhs-dme/general-knowledge/geography/question-001.json": [
        "geography-019", "geography-047", "geography-060", "geography-062",
    ],
    ROOT / "data/exams/dhs-dme-grade-4/general-knowledge/geography/question-001.json": [
        "geography-001", "geography-003",
    ],
    ROOT / "data/exams/assam-police/general-knowledge-current-affairs/current-affairs/question-001.json": [
        "current-affairs-031", "current-affairs-128",
    ],
}

GEO_KEEP = (
    list(range(19, 97))
    + list(range(163, 200))
    + list(range(220, 236))
    + list(range(259, 274))
    + list(range(286, 319))
)
GEO_EXCLUDE = {26}

ECON_EXCLUDE = {
    90, 104, 254, 259, 299, 309,
    262, 263, 264,
    317, 318, 319, 320, 321, 322,
    324, 326, 331,
}

CROP_AUTHORED = [
    dict(en="Zaid crops are grown between which two main cropping seasons?",
         as_="জাইদ শস্য দুটা প্ৰধান শস্য ঋতুৰ মাজত কোন সময়ত খেতি কৰা হয়?",
         opts=[("Between rabi and kharif", "ৰবি আৰু খৰিফৰ মাজত"), ("Between kharif and rabi", "খৰিফ আৰু ৰবিৰ মাজত"), ("Only in winter", "কেৱল শীতকালত"), ("Only in the rainy season", "কেৱল বৰ্ষাকালত")],
         correct=0, exp_en="Zaid is the short summer season between rabi harvest and kharif sowing.",
         exp_as="জাইদ হৈছে ৰবি চপোৱা আৰু খৰিফ সিঁচাৰ মাজৰ চুটি গ্ৰীষ্মকাল।",
         source="https://en.wikipedia.org/wiki/Zaid_crops"),
    dict(en="Which of these is a millet crop?", as_="ইয়াৰ ভিতৰত কোনটো এটা মিলেট (দানা শস্য) খেতি?",
         opts=[("Bajra", "বজৰা"), ("Wheat", "গম"), ("Jute", "পাট"), ("Sugarcane", "আখ")],
         correct=0, exp_en="Bajra (pearl millet) is a hardy millet grown in dry regions.",
         exp_as="বজৰা (পাৰ্ল মিলেট) শুকান অঞ্চলত খেতি কৰা এটা সহনশীল দানা শস্য।",
         source="https://en.wikipedia.org/wiki/Pearl_millet"),
    dict(en="Pulses are important in crop rotation because they —", as_="শস্য পৰ্যায়ক্ৰমত ডাইলৰ গুৰুত্ব কিয় আছে?",
         opts=[("Fix atmospheric nitrogen in the soil", "মাটিত বায়ুমণ্ডলীয় নাইট্ৰজেন সংলগ্ন কৰে"), ("Need no water at all", "একেবাৰে পানীৰ প্ৰয়োজন নাই"), ("Grow only in deserts", "কেৱল মৰুভূমিত হয়"), ("Are all plantation crops", "সকলো বাগিচা শস্য")],
         correct=0, exp_en="Leguminous pulses host nitrogen-fixing bacteria and improve soil fertility.",
         exp_as="ডাইলজাতীয় শস্যই নাইট্ৰজেন সংলগ্নকাৰী বেক্টেৰিয়া ধাৰণ কৰি মাটিৰ উৰ্বৰতা বঢ়ায়।",
         source="https://en.wikipedia.org/wiki/Legume"),
    dict(en="Which of these is an oilseed crop?", as_="ইয়াৰ ভিতৰত কোনটো তেলবীজ শস্য?",
         opts=[("Mustard", "সৰিয়হ"), ("Rice", "ধান"), ("Jute", "পাট"), ("Tea", "চাহ")],
         correct=0, exp_en="Mustard is a major oilseed crop of India.",
         exp_as="সৰিয়হ ভাৰতৰ এটা প্ৰধান তেলবীজ শস্য।",
         source="https://en.wikipedia.org/wiki/Mustard_(plant)"),
    dict(en="Tea, coffee and rubber are examples of —", as_="চাহ, কফি আৰু ৰবৰ কি ধৰণৰ শস্যৰ উদাহৰণ?",
         opts=[("Plantation crops", "বাগিচা শস্য"), ("Cereal crops", "ধান-শস্য"), ("Pulse crops", "ডাইল শস্য"), ("Oilseed crops", "তেলবীজ শস্য")],
         correct=0, exp_en="Tea, coffee and rubber are plantation crops grown on estates.",
         exp_as="চাহ, কফি আৰু ৰবৰ বাগিচাত খেতি কৰা বাগিচা শস্য।",
         source="https://en.wikipedia.org/wiki/Plantation"),
    dict(en="Horticulture is the cultivation of —", as_="উদ্যানপালন (হৰ্টিকালচাৰ) কি খেতিৰ সৈতে জড়িত?",
         opts=[("Fruits, vegetables and flowers", "ফল, পাচলি আৰু ফুল"), ("Only cereals", "কেৱল ধান-শস্য"), ("Only pulses", "কেৱল ডাইল"), ("Only fibre crops", "কেৱল আঁহ শস্য")],
         correct=0, exp_en="Horticulture covers fruits, vegetables, flowers and nursery crops.",
         exp_as="উদ্যানপালনে ফল, পাচলি, ফুল আৰু নাৰ্চাৰী শস্য সামৰি লয়।",
         source="https://en.wikipedia.org/wiki/Horticulture"),
    dict(en="Which state is the largest producer of pulses in India?", as_="ভাৰতত আটাইতকৈ বেছি ডাইল উৎপাদন কৰা ৰাজ্য কোনখন?",
         opts=[("Madhya Pradesh", "মধ্যপ্ৰদেশ"), ("Punjab", "পঞ্জাব"), ("Kerala", "কেৰালা"), ("Assam", "অসম")],
         correct=0, exp_en="Madhya Pradesh is the largest producer of pulses in India.",
         exp_as="মধ্যপ্ৰদেশ ভাৰতত আটাইতকৈ বেছি ডাইল উৎপাদন কৰা ৰাজ্য।",
         source="https://en.wikipedia.org/wiki/Pulse_(legume)"),
    dict(en="Which state is the largest producer of groundnut in India?", as_="ভাৰতত আটাইতকৈ বেছি বাদাম উৎপাদন কৰা ৰাজ্য কোনখন?",
         opts=[("Gujarat", "গুজৰাট"), ("West Bengal", "পশ্চিম বংগ"), ("Bihar", "বিহাৰ"), ("Himachal Pradesh", "হিমাচল প্ৰদেশ")],
         correct=0, exp_en="Gujarat is the largest groundnut-producing state in India.",
         exp_as="গুজৰাট ভাৰতত আটাইতকৈ বেছি বাদাম উৎপাদন কৰা ৰাজ্য।",
         source="https://en.wikipedia.org/wiki/Peanut"),
    dict(en="Which state is the largest producer of mustard in India?", as_="ভাৰতত আটাইতকৈ বেছি সৰিয়হ উৎপাদন কৰা ৰাজ্য কোনখন?",
         opts=[("Rajasthan", "ৰাজস্থান"), ("Kerala", "কেৰালা"), ("Assam", "অসম"), ("Odisha", "ওড়িশা")],
         correct=0, exp_en="Rajasthan is the largest mustard-producing state in India.",
         exp_as="ৰাজস্থান ভাৰতত আটাইতকৈ বেছি সৰিয়হ উৎপাদন কৰা ৰাজ্য।",
         source="https://en.wikipedia.org/wiki/Mustard_(plant)"),
    dict(en="Which state is the largest producer of bajra in India?", as_="ভাৰতত আটাইতকৈ বেছি বজৰা উৎপাদন কৰা ৰাজ্য কোনখন?",
         opts=[("Rajasthan", "ৰাজস্থান"), ("Kerala", "কেৰালা"), ("West Bengal", "পশ্চিম বংগ"), ("Manipur", "মণিপুৰ")],
         correct=0, exp_en="Rajasthan is the largest producer of bajra (pearl millet) in India.",
         exp_as="ৰাজস্থান ভাৰতত আটাইতকৈ বেছি বজৰা উৎপাদন কৰা ৰাজ্য।",
         source="https://en.wikipedia.org/wiki/Pearl_millet"),
    dict(en="Cotton is sometimes called the —", as_="কপাহক কেতিয়াবা কি বুলি কোৱা হয়?",
         opts=[("Silver fibre", "ৰূপালী আঁহ"), ("Golden fibre", "সোণালী আঁহ"), ("Golden grain", "সোণালী দানা"), ("White gold", "বগা সোণ")],
         correct=0, exp_en="Cotton is known as the silver fibre, while jute is the golden fibre.",
         exp_as="কপাহক ৰূপালী আঁহ বুলি জনা যায়, আনহাতে পাটক সোণালী আঁহ বুলি কোৱা হয়।",
         source="https://en.wikipedia.org/wiki/Cotton"),
    dict(en="Wheat grows best in which type of climate?", as_="গম কোন ধৰণৰ জলবায়ুত ভালে খেতি হয়?",
         opts=[("Cool growing season with bright sunshine at ripening", "চপোৱাৰ সময়ত উজ্জ্বল ৰদৰ সৈতে শীতল বৰ্ধন ঋতু"), ("Hot and very humid throughout the year", "বছৰজুৰি গৰম আৰু অতি আৰ্দ্ৰ"), ("Polar climate with permanent snow", "স্থায়ী বৰফৰ ধ্ৰুৱীয় জলবায়ু"), ("Desert climate with no rain", "বৰষুণ নোহোৱা মৰু জলবায়ু")],
         correct=0, exp_en="Wheat needs a cool growing season and bright sunshine when the grain ripens.",
         exp_as="গমৰ বাবে শীতল বৰ্ধন ঋতু আৰু দানা পকাৰ সময়ত উজ্জ্বল ৰদৰ প্ৰয়োজন।",
         source="https://en.wikipedia.org/wiki/Wheat"),
    dict(en="Which crop is used to make jaggery and sugar?", as_="কোন শস্যৰ পৰা গুড় আৰু চেনি তৈয়াৰ কৰা হয়?",
         opts=[("Sugarcane", "আখ"), ("Rice", "ধান"), ("Jute", "পাট"), ("Coffee", "কফি")],
         correct=0, exp_en="Sugarcane is crushed to make juice, jaggery and sugar.",
         exp_as="আখ মোহাৰি ৰস, গুড় আৰু চেনি তৈয়াৰ কৰা হয়।",
         source="https://en.wikipedia.org/wiki/Sugarcane"),
    dict(en="Which crop is a fibre crop?", as_="কোনটো আঁহ শস্য?",
         opts=[("Jute", "পাট"), ("Wheat", "গম"), ("Mustard", "সৰিয়হ"), ("Bajra", "বজৰা")],
         correct=0, exp_en="Jute is grown for its fibre, used in bags, rope and matting.",
         exp_as="পাটৰ আঁহৰ বাবে খেতি কৰা হয়, যি মোনা, ৰছী আৰু মেটত ব্যৱহাৰ হয়।",
         source="https://en.wikipedia.org/wiki/Jute"),
    dict(en="Rice is mainly which type of crop in India?", as_="ভাৰতত ধান মূলতঃ কি ধৰণৰ শস্য?",
         opts=[("Kharif crop", "খৰিফ শস্য"), ("Rabi crop", "ৰবি শস্য"), ("Zaid crop", "জাইদ শস্য"), ("Plantation crop", "বাগিচা শস্য")],
         correct=0, exp_en="Rice is the main kharif crop, sown with the monsoon in June-July.",
         exp_as="ধান প্ৰধান খৰিফ শস্য, জুন-জুলাইত মৌচুমীৰ সৈতে সিঁচা হয়।",
         source="https://en.wikipedia.org/wiki/Rice"),
]


ECON_AUTHORED = [
    dict(en="The Fourth Five Year Plan covered the period —", as_="চতুৰ্থ পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("1969-1974", "১৯৬৯-১৯৭৪"), ("1966-1969", "১৯৬৬-১৯৬৯"), ("1974-1979", "১৯৭৪-১৯৭৯"), ("1961-1966", "১৯৬১-১৯৬৬")],
         correct=0, exp_en="The Fourth Plan ran from 1969 to 1974 after the plan holiday.",
         exp_as="পৰিকল্পনা বিৰতিৰ পিছত চতুৰ্থ পৰিকল্পনা ১৯৬৯ৰ পৰা ১৯৭৪ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="The Sixth Five Year Plan covered the period —", as_="ষষ্ঠ পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("1980-1985", "১৯৮০-১৯৮৫"), ("1974-1979", "১৯৭৪-১৯৭৯"), ("1985-1990", "১৯৮৫-১৯৯০"), ("1992-1997", "১৯৯২-১৯৯৭")],
         correct=0, exp_en="The Sixth Plan ran from 1980 to 1985.",
         exp_as="ষষ্ঠ পৰিকল্পনা ১৯৮০ৰ পৰা ১৯৮৫ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="The Seventh Five Year Plan covered the period —", as_="সপ্তম পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("1985-1990", "১৯৮৫-১৯৯০"), ("1980-1985", "১৯৮০-১৯৮৫"), ("1990-1992", "১৯৯০-১৯৯২"), ("1992-1997", "১৯৯২-১৯৯৭")],
         correct=0, exp_en="The Seventh Plan ran from 1985 to 1990.",
         exp_as="সপ্তম পৰিকল্পনা ১৯৮৫ৰ পৰা ১৯৯০ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="The Eighth Five Year Plan covered the period —", as_="অষ্টম পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("1992-1997", "১৯৯২-১৯৯৭"), ("1985-1990", "১৯৮৫-১৯৯০"), ("1997-2002", "১৯৯৭-২০০২"), ("1990-1992", "১৯৯০-১৯৯২")],
         correct=0, exp_en="The Eighth Plan ran from 1992 to 1997, after the 1991 reforms.",
         exp_as="১৯৯১ৰ সংস্কাৰৰ পিছত অষ্টম পৰিকল্পনা ১৯৯২ৰ পৰা ১৯৯৭ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="The Ninth Five Year Plan covered the period —", as_="নৱম পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("1997-2002", "১৯৯৭-২০০২"), ("1992-1997", "১৯৯২-১৯৯৭"), ("2002-2007", "২০০২-২০০৭"), ("1985-1990", "১৯৮৫-১৯৯০")],
         correct=0, exp_en="The Ninth Plan ran from 1997 to 2002.",
         exp_as="নৱম পৰিকল্পনা ১৯৯৭ৰ পৰা ২০০২ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="The Tenth Five Year Plan covered the period —", as_="দশম পঞ্চবাৰ্ষিক পৰিকল্পনাই কোন সময়ছোৱা সামৰি লৈছিল?",
         opts=[("2002-2007", "২০০২-২০০৭"), ("1997-2002", "১৯৯৭-২০০২"), ("2007-2012", "২০০৭-২০১২"), ("1992-1997", "১৯৯২-১৯৯৭")],
         correct=0, exp_en="The Tenth Plan ran from 2002 to 2007.",
         exp_as="দশম পৰিকল্পনা ২০০২ৰ পৰা ২০০৭ লৈ চলিছিল।",
         source="https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    dict(en="NITI Aayog's Governing Council is chaired by the —", as_="নীতি আয়োগৰ পৰিচালনা পৰিষদৰ অধ্যক্ষ কোন?",
         opts=[("Prime Minister", "প্ৰধানমন্ত্ৰী"), ("President", "ৰাষ্ট্ৰপতি"), ("Finance Minister", "বিত্ত মন্ত্ৰী"), ("RBI Governor", "আৰবিআই গৱৰ্ণৰ")],
         correct=0, exp_en="The Prime Minister chairs the NITI Aayog Governing Council.",
         exp_as="প্ৰধানমন্ত্ৰীয়ে নীতি আয়োগৰ পৰিচালনা পৰিষদৰ অধ্যক্ষতা কৰে।",
         source="https://en.wikipedia.org/wiki/NITI_Aayog"),
    dict(en="The Vice-Chairperson of NITI Aayog is appointed by the —", as_="নীতি আয়োগৰ উপাধ্যক্ষ কোনে নিযুক্তি দিয়ে?",
         opts=[("Prime Minister", "প্ৰধানমন্ত্ৰী"), ("President", "ৰাষ্ট্ৰপতি"), ("Chief Justice", "প্ৰধান বিচাৰপতি"), ("Parliament", "সংসদ")],
         correct=0, exp_en="The Prime Minister appoints the Vice-Chairperson of NITI Aayog.",
         exp_as="প্ৰধানমন্ত্ৰীয়ে নীতি আয়োগৰ উপাধ্যক্ষ নিযুক্তি দিয়ে।",
         source="https://en.wikipedia.org/wiki/NITI_Aayog"),
    dict(en="The Chief Executive Officer of NITI Aayog is appointed by the —", as_="নীতি আয়োগৰ মুখ্য কাৰ্যবাহী বিষয়া কোনে নিযুক্তি দিয়ে?",
         opts=[("Prime Minister", "প্ৰধানমন্ত্ৰী"), ("President", "ৰাষ্ট্ৰপতি"), ("Cabinet Secretary", "কেবিনেট সচিব"), ("RBI Governor", "আৰবিআই গৱৰ্ণৰ")],
         correct=0, exp_en="The Prime Minister appoints the CEO of NITI Aayog.",
         exp_as="প্ৰধানমন্ত্ৰীয়ে নীতি আয়োগৰ CEO নিযুক্তি দিয়ে।",
         source="https://en.wikipedia.org/wiki/NITI_Aayog"),
    dict(en="The Atal Innovation Mission is an initiative of —", as_="অটল ইনোভেশন মিছন কাৰ উদ্যোগ?",
         opts=[("NITI Aayog", "নীতি আয়োগ"), ("RBI", "আৰবিআই"), ("SEBI", "ছেবি"), ("Ministry of Defence", "প্ৰতিৰক্ষা মন্ত্ৰালয়")],
         correct=0, exp_en="The Atal Innovation Mission is run by NITI Aayog.",
         exp_as="অটল ইনোভেশন মিছন নীতি আয়োগে পৰিচালনা কৰে।",
         source="https://en.wikipedia.org/wiki/Atal_Innovation_Mission"),
    dict(en="The SDG India Index is published by —", as_="SDG ইণ্ডিয়া সূচক কোনে প্ৰকাশ কৰে?",
         opts=[("NITI Aayog", "নীতি আয়োগ"), ("RBI", "আৰবিআই"), ("Election Commission", "নিৰ্বাচন আয়োগ"), ("Supreme Court", "উচ্চতম ন্যায়ালয়")],
         correct=0, exp_en="NITI Aayog publishes the SDG India Index.",
         exp_as="নীতি আয়োগে SDG ইণ্ডিয়া সূচক প্ৰকাশ কৰে।",
         source="https://en.wikipedia.org/wiki/NITI_Aayog"),
    dict(en="The Monetary Policy Committee of India has how many members?", as_="ভাৰতৰ মুদ্ৰা নীতি সমিতিত কিমান সদস্য আছে?",
         opts=[("Six", "ছয়"), ("Four", "চাৰি"), ("Eight", "আঠ"), ("Ten", "দহ")],
         correct=0, exp_en="The Monetary Policy Committee has six members.",
         exp_as="মুদ্ৰা নীতি সমিতিত ছয়জন সদস্য আছে।",
         source="https://en.wikipedia.org/wiki/Monetary_Policy_Committee"),
    dict(en="The 1969 nationalisation of banks in India covered how many major banks?", as_="১৯৬৯ত ভাৰতত কিমানখন প্ৰধান বেংক ৰাষ্ট্ৰীয়কৰণ কৰা হৈছিল?",
         opts=[("14", "১৪"), ("10", "১০"), ("20", "২০"), ("6", "৬")],
         correct=0, exp_en="Fourteen major commercial banks were nationalised in 1969.",
         exp_as="১৯৬৯ত চৈধ্যখন প্ৰধান বাণিজ্যিক বেংক ৰাষ্ট্ৰীয়কৰণ কৰা হৈছিল।",
         source="https://en.wikipedia.org/wiki/Nationalisation_of_banks_in_India"),
    dict(en="The Lead Bank Scheme was introduced in —", as_="লিড বেংক আঁচনি কেতিয়া প্ৰৱৰ্তন কৰা হৈছিল?",
         opts=[("1969", "১৯৬৯"), ("1955", "১৯৫৫"), ("1980", "১৯৮০"), ("1991", "১৯৯১")],
         correct=0, exp_en="The Lead Bank Scheme was introduced in 1969.",
         exp_as="লিড বেংক আঁচনি ১৯৬৯ত প্ৰৱৰ্তন কৰা হৈছিল।",
         source="https://en.wikipedia.org/wiki/Lead_Bank_Scheme"),
    dict(en="Priority Sector Lending targets in India are set by the —", as_="ভাৰতত অগ্ৰাধিকাৰ খণ্ড ঋণৰ লক্ষ্য কোনে নিৰ্ধাৰণ কৰে?",
         opts=[("Reserve Bank of India", "ভাৰতীয় ৰিজাৰ্ভ বেংক"), ("SEBI", "ছেবি"), ("NITI Aayog", "নীতি আয়োগ"), ("Finance Commission", "বিত্ত আয়োগ")],
         correct=0, exp_en="The RBI sets priority sector lending targets for banks.",
         exp_as="আৰবিআইয়ে বেংকসমূহৰ বাবে অগ্ৰাধিকাৰ খণ্ড ঋণৰ লক্ষ্য নিৰ্ধাৰণ কৰে।",
         source="https://en.wikipedia.org/wiki/Priority_sector_lending"),
    dict(en="MUDRA stands for —", as_="MUDRA ৰ সম্পূৰ্ণ ৰূপ কি?",
         opts=[("Micro Units Development and Refinance Agency", "মাইক্ৰ' ইউনিটছ ডেভেলপমেণ্ট এণ্ড ৰিফাইনেন্স এজেন্সি"), ("Multi Unit Development and Rural Agency", "মাল্টি ইউনিট ডেভেলপমেণ্ট এণ্ড ৰুৰেল এজেন্সি"), ("Micro Urban Development and Refinance Authority", "মাইক্ৰ' আৰ্বান ডেভেলপমেণ্ট এণ্ড ৰিফাইনেন্স অথৰিটি"), ("Major Units Development and Refinance Agency", "মেজৰ ইউনিটছ ডেভেলপমেণ্ট এণ্ড ৰিফাইনেন্স এজেন্সি")],
         correct=0, exp_en="MUDRA is the Micro Units Development and Refinance Agency.",
         exp_as="MUDRA হৈছে মাইক্ৰ' ইউনিটছ ডেভেলপমেণ্ট এণ্ড ৰিফাইনেন্স এজেন্সি।",
         source="https://en.wikipedia.org/wiki/Micro_Units_Development_and_Refinance_Agency"),
    dict(en="UPI stands for —", as_="UPI ৰ সম্পূৰ্ণ ৰূপ কি?",
         opts=[("Unified Payments Interface", "ইউনিফাইড পেমেণ্টছ ইণ্টাৰফেচ"), ("Universal Payment Instrument", "ইউনিভাৰ্ছেল পেমেণ্ট ইন্সট্ৰুমেণ্ট"), ("United Payments India", "ইউনাইটেড পেমেণ্টছ ইণ্ডিয়া"), ("Unified Public Interface", "ইউনিফাইড পাব্লিক ইণ্টাৰফেচ")],
         correct=0, exp_en="UPI is the Unified Payments Interface.",
         exp_as="UPI হৈছে ইউনিফাইড পেমেণ্টছ ইণ্টাৰফেচ।",
         source="https://en.wikipedia.org/wiki/Unified_Payments_Interface"),
]


SOURCE_OVERRIDES = [
    ("northernmost and highest range", "https://en.wikipedia.org/wiki/Himalayas"),
    ("outermost and lowest range", "https://en.wikipedia.org/wiki/Shivalik_Hills"),
    ("valleys lying between the Shiwalik", "https://en.wikipedia.org/wiki/Shivalik_Hills"),
    ("Ghaghara, Gandak and Kosi", "https://en.wikipedia.org/wiki/Ganges"),
    ("Indian desert is also known", "https://en.wikipedia.org/wiki/Thar_Desert"),
    ("Black soil is best suited", "https://en.wikipedia.org/wiki/Cotton"),
    ("thorn forest and scrub", "https://en.wikipedia.org/wiki/Thar_Desert"),
    ("Mangrove vegetation", "https://en.wikipedia.org/wiki/Mangrove"),
    ("Indian Council of Forestry Research", "https://en.wikipedia.org/wiki/Indian_Council_of_Forestry_Research_and_Education"),
    ("Forest Survey of India", "https://en.wikipedia.org/wiki/Forest_Survey_of_India"),
    ("Project Tiger was launched", "https://en.wikipedia.org/wiki/Project_Tiger"),
    ("Project Elephant was launched", "https://en.wikipedia.org/wiki/Project_Elephant"),
    ("Environment Protection Act", "https://en.wikipedia.org/wiki/Environment_Protection_Act,_1986"),
    ("Ganga Action Plan", "https://en.wikipedia.org/wiki/Ganga_Action_Plan"),
    ("Meghalaya plateau is separated", "https://en.wikipedia.org/wiki/Meghalaya"),
    ("natural vegetation of Ladakh", "https://en.wikipedia.org/wiki/Ladakh"),
    ("Chilika lake", "https://en.wikipedia.org/wiki/Chilika_Lake"),
    ("Wular lake", "https://en.wikipedia.org/wiki/Wular_Lake"),
    ("Sambhar lake", "https://en.wikipedia.org/wiki/Sambhar_Lake"),
    ("Loktak lake", "https://en.wikipedia.org/wiki/Loktak_Lake"),
    ("Asiatic wild ass", "https://en.wikipedia.org/wiki/Indian_wild_ass"),
    ("gharial is critically endangered", "https://en.wikipedia.org/wiki/Gharial"),
    ("Gangetic dolphin", "https://en.wikipedia.org/wiki/Ganges_river_dolphin"),
    ("Eco Sensitive Zone", "https://en.wikipedia.org/wiki/Eco-Sensitive_Zone"),
    ("Zemu glacier", "https://en.wikipedia.org/wiki/Sikkim"),
    ("Alaknanda and the Pindar", "https://en.wikipedia.org/wiki/Karnaprayag"),
    ("Mandakini and the Alaknanda", "https://en.wikipedia.org/wiki/Rudraprayag"),
    ("Nandakini and the Alaknanda", "https://en.wikipedia.org/wiki/Nandaprayag"),
    ("Dhauliganga and the Alaknanda", "https://en.wikipedia.org/wiki/Vishnuprayag"),
    ("Sundarbans is important for coastal", "https://en.wikipedia.org/wiki/Sundarbans"),
    ("Rice Bowl of India", "https://en.wikipedia.org/wiki/Andhra_Pradesh"),
    ("largest producer of coffee", "https://en.wikipedia.org/wiki/Karnataka"),
    ("largest producer of wheat", "https://en.wikipedia.org/wiki/Uttar_Pradesh"),
    ("largest producer of spices", "https://en.wikipedia.org/wiki/Kerala"),
    ("largest producer of sugarcane", "https://en.wikipedia.org/wiki/Uttar_Pradesh"),
    ("Spice Garden of India", "https://en.wikipedia.org/wiki/Kerala"),
    ("millet crop", "https://en.wikipedia.org/wiki/Pearl_millet"),
    ("largest producer of pulses", "https://en.wikipedia.org/wiki/Madhya_Pradesh"),
    ("largest producer of groundnut", "https://en.wikipedia.org/wiki/Gujarat"),
    ("largest producer of mustard", "https://en.wikipedia.org/wiki/Rajasthan"),
    ("largest producer of bajra", "https://en.wikipedia.org/wiki/Rajasthan"),
    ("Wheat grows best", "https://en.wikipedia.org/wiki/Wheat"),
    ("Monetary Policy Committee", "https://en.wikipedia.org/wiki/Monetary_Policy_Committee_(India)"),
    ("Lead Bank Scheme", "https://en.wikipedia.org/wiki/Banking_in_India"),
    ("MUDRA stands", "https://en.wikipedia.org/wiki/Micro_Units_Development_and_Refinance_Agency_Bank"),
    ("father of Indian economics", "https://en.wikipedia.org/wiki/Dadabhai_Naoroji"),
    ("Poverty and Un-British Rule", "https://en.wikipedia.org/wiki/Dadabhai_Naoroji"),
    ("first estimated India's national income", "https://en.wikipedia.org/wiki/Dadabhai_Naoroji"),
    ("Green Revolution in India was mainly", "https://en.wikipedia.org/wiki/Green_Revolution_in_India"),
    ("Green Revolution in India is associated", "https://en.wikipedia.org/wiki/M._S._Swaminathan"),
    ("father of the White Revolution", "https://en.wikipedia.org/wiki/Verghese_Kurien"),
    ("Yellow Revolution", "https://en.wikipedia.org/wiki/Oilseed"),
    ("Golden Revolution", "https://en.wikipedia.org/wiki/Horticulture"),
    ("regulates the insurance sector", "https://en.wikipedia.org/wiki/Insurance_Regulatory_and_Development_Authority"),
    ("Money Bill", "https://en.wikipedia.org/wiki/Money_Bill"),
    ("Planning Commission of India was set up", "https://en.wikipedia.org/wiki/Planning_Commission_(India)"),
    ("three main features of the 1991 reforms", "https://en.wikipedia.org/wiki/Globalization"),
    ("rising rupee", "https://en.wikipedia.org/wiki/Exchange_rate"),
    ("WTO was established", "https://en.wikipedia.org/wiki/World_Trade_Organization"),
    ("WTO replaced", "https://en.wikipedia.org/wiki/World_Trade_Organization"),
    ("headquarters of the WTO", "https://en.wikipedia.org/wiki/World_Trade_Organization"),
    ("Hindu rate of growth", "https://en.wikipedia.org/wiki/Hindu_rate_of_growth"),
    ("Fiscal deficit is the difference", "https://en.wikipedia.org/wiki/Fiscal_deficit"),
    ("Opportunity cost", "https://en.wikipedia.org/wiki/Opportunity_cost"),
    ("Land, labour, capital", "https://en.wikipedia.org/wiki/Factors_of_production"),
    ("reward for land", "https://en.wikipedia.org/wiki/Economic_rent"),
    ("reward for labour", "https://en.wikipedia.org/wiki/Wage"),
    ("reward for capital", "https://en.wikipedia.org/wiki/Interest"),
    ("reward for enterprise", "https://en.wikipedia.org/wiki/Profit_(economics)"),
    ("monopsony", "https://en.wikipedia.org/wiki/Market_structure"),
    ("negative externality", "https://en.wikipedia.org/wiki/Externality"),
    ("plan holiday", "https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
    ("accident insurance to bank account", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Suraksha_Bima_Yojana"),
    ("life insurance to bank account", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Jeevan_Jyoti_Bima_Yojana"),
    ("Fasal Bima Yojana", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Fasal_Bima_Yojana"),
    ("Silicon Valley of India", "https://en.wikipedia.org/wiki/Bengaluru"),
]


def override_for(stem):
    for needle, url in SOURCE_OVERRIDES:
        if needle.lower() in stem.lower():
            return url
    return None


def collapse(s):
    return re.sub(r"\s+", " ", s or "").strip()


def norm(s):
    s = collapse(s).lower()
    s = re.sub(r"[^a-z0-9\u0980-\u09ff]+", " ", s)
    return collapse(s)


def source_for(text, leaf):
    t = text.lower()
    if leaf == "rivers-mountains-crops":
        rules = [
            (r"\b(gangotri|bhagirathi|gaumukh|devprayag|haridwar|farakka|hooghly)\b", "https://en.wikipedia.org/wiki/Ganges"),
            (r"\b(yamuna|yamunotri|prayagraj)\b", "https://en.wikipedia.org/wiki/Yamuna"),
            (r"\b(brahmaputra|padma|meghna)\b", "https://en.wikipedia.org/wiki/Brahmaputra_River"),
            (r"\b(indus|sutlej|beas|ravi|chenab|jhelum)\b", "https://en.wikipedia.org/wiki/Indus_River"),
            (r"\bgodavari\b", "https://en.wikipedia.org/wiki/Godavari_River"),
            (r"\bkrishna\b", "https://en.wikipedia.org/wiki/Krishna_River"),
            (r"\b(kaveri|cauvery)\b", "https://en.wikipedia.org/wiki/Kaveri"),
            (r"\bnarmada\b", "https://en.wikipedia.org/wiki/Narmada_River"),
            (r"\b(tapti|tapi)\b", "https://en.wikipedia.org/wiki/Tapti_River"),
            (r"\bmahanadi\b", "https://en.wikipedia.org/wiki/Mahanadi"),
            (r"\bdamodar\b", "https://en.wikipedia.org/wiki/Damodar_River"),
            (r"\bkosi\b", "https://en.wikipedia.org/wiki/Kosi_River"),
            (r"\bchambal\b", "https://en.wikipedia.org/wiki/Chambal_River"),
            (r"\bson river\b", "https://en.wikipedia.org/wiki/Son_River"),
            (r"\bluni\b", "https://en.wikipedia.org/wiki/Luni_River"),
            (r"\bghaggar\b", "https://en.wikipedia.org/wiki/Ghaggar-Hakra_River"),
            (r"\b(karakoram|siachen|zemu)\b", "https://en.wikipedia.org/wiki/Karakoram"),
            (r"\b(himalaya|himadri|shivalik|siwalik|dun|glacier)\b", "https://en.wikipedia.org/wiki/Himalayas"),
            (r"\b(aravalli|guru shikhar)\b", "https://en.wikipedia.org/wiki/Aravalli_Range"),
            (r"\bvindhya\b", "https://en.wikipedia.org/wiki/Vindhya_Range"),
            (r"\bsatpura\b", "https://en.wikipedia.org/wiki/Satpura_Range"),
            (r"\b(western ghats|sahyadri|anamudi)\b", "https://en.wikipedia.org/wiki/Western_Ghats"),
            (r"\b(eastern ghats|nilgiri)\b", "https://en.wikipedia.org/wiki/Eastern_Ghats"),
            (r"\b(deccan|basalt|regur)\b", "https://en.wikipedia.org/wiki/Deccan_Plateau"),
            (r"\b(thar|marusthali)\b", "https://en.wikipedia.org/wiki/Thar_Desert"),
            (r"\b(indo-gangetic|northern plain|bhabar|terai|doab|bhangar|khadar)\b", "https://en.wikipedia.org/wiki/Indo-Gangetic_Plain"),
            (r"\b(chota nagpur|malwa|meghalaya plateau|purvanchal|barail|shillong)\b", "https://en.wikipedia.org/wiki/Geography_of_India"),
            (r"\b(monsoon|rainfall|koppen|western disturbance|el nino|indian ocean dipole|october heat|burst)\b", "https://en.wikipedia.org/wiki/Monsoon"),
            (r"\b(soil|alluvial|laterite|black soil)\b", "https://en.wikipedia.org/wiki/Soil"),
            (r"\b(forest|mangrove|vegetation|biosphere|tiger|elephant|wildlife|national park|sanctuary|rhino|lion|bustard|snow leopard|red panda|dolphin|gharial|sangai|wild ass|wild buffalo)\b", "https://en.wikipedia.org/wiki/Wildlife_of_India"),
            (r"\b(chilika|wular|sambhar|loktak|lake|lagoon)\b", "https://en.wikipedia.org/wiki/List_of_lakes_of_India"),
            (r"\b(coast|sea|ocean|bay of bengal|arabian sea|palk|gulf|lakshadweep|andaman|nicobar|eez|territorial waters|coral)\b", "https://en.wikipedia.org/wiki/Geography_of_India"),
            (r"\b(tea)\b", "https://en.wikipedia.org/wiki/Tea"),
            (r"\b(rice)\b", "https://en.wikipedia.org/wiki/Rice"),
            (r"\b(wheat)\b", "https://en.wikipedia.org/wiki/Wheat"),
            (r"\b(jute)\b", "https://en.wikipedia.org/wiki/Jute"),
            (r"\b(cotton)\b", "https://en.wikipedia.org/wiki/Cotton"),
            (r"\b(sugarcane)\b", "https://en.wikipedia.org/wiki/Sugarcane"),
            (r"\b(coffee)\b", "https://en.wikipedia.org/wiki/Coffee"),
            (r"\b(spice|pepper)\b", "https://en.wikipedia.org/wiki/Spices"),
            (r"\b(crop|kharif|rabi|zaid|agricultur|horticultur|plantation|pulse|millet|oilseed)\b", "https://en.wikipedia.org/wiki/Agriculture_in_India"),
            (r"\b(dam|barrage|canal|project|hydro|irrigation)\b", "https://en.wikipedia.org/wiki/Geography_of_India"),
        ]
        for pat, url in rules:
            if re.search(pat, t):
                return url
        return "https://en.wikipedia.org/wiki/Geography_of_India"
    rules = [
        (r"\b(five.year|five year|planning commission|niti aayog|gadgil|rolling plan)\b", "https://en.wikipedia.org/wiki/Five-Year_Plans_of_India"),
        (r"\b(reserve bank|rbi|repo|reverse repo|cash reserve|statutory liquidity|bank rate|monetary policy)\b", "https://en.wikipedia.org/wiki/Reserve_Bank_of_India"),
        (r"\b(gst|goods and services tax)\b", "https://en.wikipedia.org/wiki/Goods_and_Services_Tax_(India)"),
        (r"\b(union budget|budget|fiscal deficit|revenue deficit|vote on account|consolidated fund|contingency fund|capital expenditure|revenue expenditure)\b", "https://en.wikipedia.org/wiki/Union_Budget_of_India"),
        (r"\b(finance commission|article 280)\b", "https://en.wikipedia.org/wiki/Finance_Commission_of_India"),
        (r"\b(sebi|securities)\b", "https://en.wikipedia.org/wiki/Securities_and_Exchange_Board_of_India"),
        (r"\b(irdai|insurance)\b", "https://en.wikipedia.org/wiki/Insurance_Regulatory_and_Development_Authority"),
        (r"\b(nabard|agriculture and rural development)\b", "https://en.wikipedia.org/wiki/National_Bank_for_Agriculture_and_Rural_Development"),
        (r"\b(idbi|industrial finance)\b", "https://en.wikipedia.org/wiki/Industrial_Development_Bank_of_India"),
        (r"\b(national statistical office|national accounts)\b", "https://en.wikipedia.org/wiki/Ministry_of_Statistics_and_Programme_Implementation"),
        (r"\b(gdp|gross domestic product)\b", "https://en.wikipedia.org/wiki/Gross_domestic_product"),
        (r"\b(gnp|gross national product)\b", "https://en.wikipedia.org/wiki/Gross_national_product"),
        (r"\b(nnp|net national product|depreciation)\b", "https://en.wikipedia.org/wiki/Net_national_product"),
        (r"\b(per capita|national income)\b", "https://en.wikipedia.org/wiki/National_income"),
        (r"\b(inflation|consumer price index|cpi|deflation|stagflation)\b", "https://en.wikipedia.org/wiki/Inflation"),
        (r"\b(repo rate|reverse repo)\b", "https://en.wikipedia.org/wiki/Repo_rate"),
        (r"\b(cash reserve ratio|crr)\b", "https://en.wikipedia.org/wiki/Cash_reserve_ratio"),
        (r"\b(statutory liquidity ratio|slr)\b", "https://en.wikipedia.org/wiki/Statutory_liquidity_ratio"),
        (r"\b(direct tax|income tax|progressive tax)\b", "https://en.wikipedia.org/wiki/Direct_tax"),
        (r"\b(indirect tax|regressive tax)\b", "https://en.wikipedia.org/wiki/Indirect_tax"),
        (r"\b(tax|taxation)\b", "https://en.wikipedia.org/wiki/Taxation_in_India"),
        (r"\b(disinvestment)\b", "https://en.wikipedia.org/wiki/Disinvestment"),
        (r"\b(liberalisation|1991|economic reforms|manmohan singh)\b", "https://en.wikipedia.org/wiki/Economic_liberalisation_in_India"),
        (r"\b(fdi|foreign direct investment)\b", "https://en.wikipedia.org/wiki/Foreign_direct_investment"),
        (r"\b(balance of payments)\b", "https://en.wikipedia.org/wiki/Balance_of_payments"),
        (r"\b(balance of trade|trade deficit|exports|imports)\b", "https://en.wikipedia.org/wiki/Balance_of_trade"),
        (r"\b(devaluation)\b", "https://en.wikipedia.org/wiki/Devaluation"),
        (r"\b(world bank)\b", "https://en.wikipedia.org/wiki/World_Bank"),
        (r"\b(imf|international monetary fund)\b", "https://en.wikipedia.org/wiki/International_Monetary_Fund"),
        (r"\b(wto|world trade organization|gatt)\b", "https://en.wikipedia.org/wiki/World_Trade_Organization"),
        (r"\b(human development index|hdi|mahbub)\b", "https://en.wikipedia.org/wiki/Human_Development_Index"),
        (r"\b(poverty|poverty line|garibi hatao)\b", "https://en.wikipedia.org/wiki/Poverty_in_India"),
        (r"\b(mgnrega|mahatma gandhi national rural employment)\b", "https://en.wikipedia.org/wiki/Mahatma_Gandhi_National_Rural_Employment_Guarantee_Act"),
        (r"\b(aadhaar)\b", "https://en.wikipedia.org/wiki/Aadhaar"),
        (r"\b(make in india)\b", "https://en.wikipedia.org/wiki/Make_in_India"),
        (r"\b(digital india)\b", "https://en.wikipedia.org/wiki/Digital_India"),
        (r"\b(jan dhan)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Jan_Dhan_Yojana"),
        (r"\b(suraksha bima)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Suraksha_Bima_Yojana"),
        (r"\b(jeevan jyoti)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Jeevan_Jyoti_Bima_Yojana"),
        (r"\b(ujjwala)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Ujjwala_Yojana"),
        (r"\b(saubhagya)\b", "https://en.wikipedia.org/wiki/Saubhagya_scheme"),
        (r"\b(awas yojana|housing for all)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Awas_Yojana"),
        (r"\b(fasal bima|crop insurance)\b", "https://en.wikipedia.org/wiki/Pradhan_Mantri_Fasal_Bima_Yojana"),
        (r"\b(e.nam|online agricultural marketing)\b", "https://en.wikipedia.org/wiki/E-NAM"),
        (r"\b(atmanirbhar)\b", "https://en.wikipedia.org/wiki/Atmanirbhar_Bharat"),
        (r"\b(green revolution|swaminathan)\b", "https://en.wikipedia.org/wiki/Green_Revolution"),
        (r"\b(white revolution|kurien|milk)\b", "https://en.wikipedia.org/wiki/White_Revolution"),
        (r"\b(blue revolution|fish)\b", "https://en.wikipedia.org/wiki/Blue_Revolution"),
        (r"\b(yellow revolution|oilseed)\b", "https://en.wikipedia.org/wiki/Yellow_Revolution"),
        (r"\b(golden revolution|horticulture|honey)\b", "https://en.wikipedia.org/wiki/Golden_Revolution"),
        (r"\b(gini)\b", "https://en.wikipedia.org/wiki/Gini_coefficient"),
        (r"\b(lorenz)\b", "https://en.wikipedia.org/wiki/Lorenz_curve"),
        (r"\b(sustainable development|brundtland)\b", "https://en.wikipedia.org/wiki/Sustainable_development"),
        (r"\b(public good)\b", "https://en.wikipedia.org/wiki/Public_good_(economics)"),
        (r"\b(factors of production|land, labour, capital|rent|wages|interest|profit)\b", "https://en.wikipedia.org/wiki/Factors_of_production"),
        (r"\b(law of demand|demand)\b", "https://en.wikipedia.org/wiki/Law_of_demand"),
        (r"\b(law of supply|supply)\b", "https://en.wikipedia.org/wiki/Law_of_supply"),
        (r"\b(monopoly)\b", "https://en.wikipedia.org/wiki/Monopoly"),
        (r"\b(oligopoly)\b", "https://en.wikipedia.org/wiki/Oligopoly"),
        (r"\b(perfect competition)\b", "https://en.wikipedia.org/wiki/Perfect_competition"),
        (r"\b(monopsony)\b", "https://en.wikipedia.org/wiki/Monopsony"),
        (r"\b(barter)\b", "https://en.wikipedia.org/wiki/Barter"),
        (r"\b(money|currency|rupee)\b", "https://en.wikipedia.org/wiki/Money"),
        (r"\b(hindu rate)\b", "https://en.wikipedia.org/wiki/Hindu_rate_of_growth"),
        (r"\b(navratna|public sector undertaking|psu)\b", "https://en.wikipedia.org/wiki/Public_sector_undertakings_in_India"),
        (r"\b(bharat ratna)\b", "https://en.wikipedia.org/wiki/Bharat_Ratna"),
        (r"\b(sensex|bombay stock exchange)\b", "https://en.wikipedia.org/wiki/Bombay_Stock_Exchange"),
        (r"\b(nifty|national stock exchange)\b", "https://en.wikipedia.org/wiki/National_Stock_Exchange_of_India"),
        (r"\b(demonetisation)\b", "https://en.wikipedia.org/wiki/2016_Indian_banknote_demonetisation"),
    ]
    for pat, url in rules:
        if re.search(pat, t):
            return url
    return "https://en.wikipedia.org/wiki/Economy_of_India"


def load_geo():
    rows = []
    for f in GEO_SRC:
        rows += json.loads(f.read_text(encoding="utf-8"))
    return rows


def load_econ():
    script = """
const a = [...require('./tools/economy-src/indian-assam-economy.js'),
           ...require('./tools/economy-src/indian-assam-economy.part2.js'),
           ...require('./tools/economy-src/indian-assam-economy.part3.js')];
process.stdout.write(JSON.stringify(a));
"""
    out = subprocess.check_output(["node", "-e", script], cwd=ROOT)
    return json.loads(out)


def geo_items():
    rows = load_geo()
    items = []
    for i in GEO_KEEP:
        if i in GEO_EXCLUDE:
            continue
        r = rows[i]
        opts = [(r[j][0], r[j][1]) for j in range(2, 6)]
        items.append(dict(en=r[0], as_=r[1], opts=opts, correct=r[6],
                          exp_en=r[7], exp_as=r[8]))
    return items


def econ_items():
    rows = load_econ()
    items = []
    for i, r in enumerate(rows):
        if i in ECON_EXCLUDE:
            continue
        text = r[0] + " " + r[2][r[3] * 2]
        if re.search(r"\b(assam|guwahati|bihu|ahom|duliajan|digboi|jorhat|lepetkata|nagaon|majuli|barak|brahmaputra|muga|kopili|dhansiri|act east|north east|north eastern)\b", text, re.I):
            continue
        opts = [(r[2][j], r[2][j + 1]) for j in range(0, 8, 2)]
        items.append(dict(en=r[0], as_=r[1], opts=opts, correct=r[3],
                          exp_en=r[4], exp_as=r[5]))
    items = ECON_AUTHORED + items
    return items


def crop_items():
    items = []
    for path, ids in CROP_POOLS.items():
        bank = {q["id"]: q for q in json.loads(path.read_text(encoding="utf-8"))}
        for i in ids:
            q = bank[i]
            items.append(dict(
                en=q["q"]["en"], as_=q["q"]["as"],
                opts=[(o["en"], o["as"]) for o in q["options"]],
                correct=q["correct"], exp_en=q["explanation"]["en"],
                exp_as=q["explanation"]["as"],
            ))
    items += CROP_AUTHORED
    return items


TEXT_FIXES = [("Shiwalik", "Shivalik"), ("3.5 percent", "3.5%"), ("দুটাটা", "দুটা")]


def fix_text(s):
    for a, b in TEXT_FIXES:
        s = s.replace(a, b)
    return s


STEM_REWRITES = {
    "The Fourth Five Year Plan covered the period —": "Which period was covered by the Fourth Five Year Plan?",
    "The Sixth Five Year Plan covered the period —": "The Sixth Plan ran from —",
    "The Seventh Five Year Plan covered the period —": "When was the Seventh Five Year Plan implemented?",
    "The Eighth Five Year Plan covered the period —": "The Eighth Five Year Plan began in which year?",
    "The Ninth Five Year Plan covered the period —": "The Ninth Plan was in force during —",
    "The Tenth Five Year Plan covered the period —": "The Tenth Plan ran during —",
    "The primary sector of the economy includes —": "Which activities belong to the primary sector?",
    "The secondary sector of the economy includes —": "Manufacturing and construction belong to which sector?",
    "The tertiary sector of the economy includes —": "Banking, trade and transport are part of which sector?",
    "The Blue Revolution is associated with —": "Which revolution is linked to fish production?",
    "The Yellow Revolution is associated with —": "Oilseeds are promoted by which revolution?",
    "The Golden Revolution is associated with —": "Horticulture and honey are linked to which revolution?",
    "The Reserve Bank of India was established in —": "In which year was the Reserve Bank of India established?",
    "The Reserve Bank of India was nationalised in —": "When was the Reserve Bank of India nationalised?",
    "The headquarters of the World Bank is located in —": "Where is the World Bank headquartered?",
    "The headquarters of the IMF is located in —": "The IMF has its headquarters in —",
    "The headquarters of the WTO is located in —": "Which city hosts the WTO headquarters?",
    "Goods whose demand falls as income rises are called —": "Which goods see falling demand when income rises?",
    "The Botanical Survey of India is headquartered at": "Where is the Botanical Survey of India based?",
    "The Zoological Survey of India is headquartered at": "The Zoological Survey of India has its headquarters in —",
    "The Gangotri glacier feeds the": "Which glacier is the source of the Bhagirathi?",
    "The Yamunotri glacier feeds the": "The Yamunotri glacier feeds which river?",
    "The Mandakini and the Alaknanda meet at": "At which prayag do the Mandakini and Alaknanda meet?",
    "The Nandakini and the Alaknanda meet at": "The Nandakini joins the Alaknanda at —",
    "Which state is the largest producer of coffee in India?": "Karnataka is India's leading producer of which plantation crop?",
    "Which state is the largest producer of cotton in India?": "Which state tops India in cotton production?",
    "Which state is the largest producer of pulses in India?": "Madhya Pradesh leads India in the production of which food group?",
    "Which is the largest producer of wheat in India?": "Uttar Pradesh is India's leading producer of which cereal?",
    "Which is the largest producer of jute in India?": "West Bengal is India's leading producer of which fibre crop?",
    "Which is the largest producer of rice in India?": "Which cereal is produced most in West Bengal?",
    "Which state is the largest producer of groundnut in India?": "Which state is India's top groundnut producer?",
    "Which state is the largest producer of mustard in India?": "Rajasthan tops India in the output of which oilseed?",
    "Which state is the largest producer of bajra in India?": "Which state leads India in bajra output?",
    "Which is the largest producer of sugarcane in India?": "Sugarcane production in India is highest in which state?",
    "Which state is the largest producer of tea among Indian states?": "Assam leads India in which beverage crop?",
    "Which state is the largest producer of spices (pepper) in India?": "Kerala leads India in which spice's production?",
    "Which country is the largest producer of tea in the world?": "Which country leads the world in tea production?",
}


def build(raw, leaf, target=TARGET):
    seen = set()
    out = []
    for it in raw:
        stem = norm(it["en"])
        if not stem or stem in seen:
            continue
        if len({norm(o[0]) for o in it["opts"]}) != 4:
            continue
        if any(not o[0].strip() or not o[1].strip() for o in it["opts"]):
            continue
        if re.search(r"cannot be determined|all of the above|none of the above|data inadequate", it["en"], re.I):
            continue
        seen.add(stem)
        out.append(it)
    if len(out) < target:
        raise SystemExit(f"{leaf}: only {len(out)} usable items, need {target}")
    out = out[:target]
    rng = random.Random(20261130)
    bank = []
    for n, it in enumerate(out, 1):
        correct_text = (fix_text(it["opts"][it["correct"]][0]), fix_text(it["opts"][it["correct"]][1]))
        distractors = [o for j, o in enumerate(it["opts"]) if j != it["correct"]]
        rng.shuffle(distractors)
        key = (n - 1) % 4
        opts = []
        di = 0
        for pos in range(4):
            if pos == key:
                opts.append(correct_text)
            else:
                opts.append(distractors[di])
                di += 1
        exp_en = fix_text(it["exp_en"].strip())
        exp_as = fix_text(it["exp_as"].strip())
        if correct_text[0].lower() not in exp_en.lower():
            exp_en += f" Correct answer: {correct_text[0]}."
        if correct_text[1] not in exp_as:
            exp_as += f" শুদ্ধ উত্তৰ: {correct_text[1]}।"
        bank.append({
            "id": f"{leaf}-{n:03d}",
            "q": {"en": fix_text(STEM_REWRITES.get(it["en"], it["en"]).strip()), "as": fix_text(it["as_"].strip())},
            "options": [{"en": fix_text(o[0].strip()), "as": fix_text(o[1].strip())} for o in opts],
            "correct": key,
            "explanation": {"en": exp_en, "as": exp_as},
            "source": override_for(it["en"]) or it.get("source") or source_for(it["en"] + " " + correct_text[0], leaf),
        })
    return bank


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    banks = {
        "rivers-mountains-crops": build(geo_items() + crop_items(), "rivers-mountains-crops"),
        "five-year-plans-niti-aayog": build(econ_items(), "five-year-plans-niti-aayog"),
    }
    for leaf, bank in banks.items():
        path = BASE / leaf / "question-001.json"
        if args.write:
            path.write_text(json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        keys = {k: sum(1 for q in bank if q["correct"] == k) for k in range(4)}
        sources = len({q["source"] for q in bank})
        print(f"{leaf}: {len(bank)} items, keys {keys}, sources {sources}")
        if args.write:
            print(f"  wrote {path}")


if __name__ == "__main__":
    main()

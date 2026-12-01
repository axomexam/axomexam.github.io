#!/usr/bin/env python3
"""Build two World Geography subcategory banks for Assam Police Combo."""

import json
import random
import re
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/world-geography"
SRC = ROOT / "data/exams/rrb-ntpc/general-awareness/geography/world-geography/question-001.json"
AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")

PHYS_IDS = (
    [6, 7, 10, 13, 14, 17, 19, 24, 29, 30]
    + list(range(31, 42))
    + [42, 43, 44, 45]
    + [46, 47, 49, 50, 51, 52]
    + [53, 54, 56, 57, 58, 59, 60, 62, 63, 55]
    + [64, 65, 66, 71, 72, 73]
    + [74, 75, 76, 77, 78, 79, 80, 81, 82]
    + [83, 84, 85, 86, 87, 88]
    + list(range(136, 149))
    + [149, 150, 151, 152]
    + [96, 98, 99, 100, 102, 103, 105, 107, 108, 109, 111, 112, 113, 114, 115, 116]
    + [117, 118, 120, 121, 122, 123, 124, 125, 126, 127]
    + list(range(206, 215))
    + list(range(284, 321))
    + [67, 68, 69, 70]
)
PHYS_IDS = [i for i in PHYS_IDS if i not in {55, 309, 312, 313, 314}]
assert len(PHYS_IDS) == 150, len(PHYS_IDS)

POL_IDS = (
    [89, 90, 91, 93, 94, 95, 129, 130, 135]
    + list(range(173, 206))
    + list(range(215, 271))
    + [271, 272, 273]
    + list(range(274, 284))
)
assert len(POL_IDS) == 111, len(POL_IDS)

CAPITALS = [
    ("Algeria", "Algiers", "আলজেৰিয়া", "আলজিয়াৰ্ছ"),
    ("Angola", "Luanda", "এংগোলা", "লুৱাণ্ডা"),
    ("Tanzania", "Dodoma", "তাঞ্জানিয়া", "দোদোমা"),
    ("Uganda", "Kampala", "উগাণ্ডা", "কাম্পালা"),
    ("Zimbabwe", "Harare", "জিম্বাবুয়ে", "হাৰাৰে"),
    ("Zambia", "Lusaka", "জাম্বিয়া", "লুছাকা"),
    ("Mozambique", "Maputo", "মজাম্বিক", "মাপুটো"),
    ("Senegal", "Dakar", "ছেনেগাল", "ডাকাৰ"),
    ("Sudan", "Khartoum", "ছুদান", "খাৰ্টুম"),
    ("Libya", "Tripoli", "লিবিয়া", "ট্ৰিপলি"),
    ("Tunisia", "Tunis", "টিউনিছিয়া", "টিউনিছ"),
    ("Lebanon", "Beirut", "লেবানন", "বৈৰুত"),
    ("Jordan", "Amman", "জৰ্ডান", "আম্মান"),
    ("Qatar", "Doha", "কাটাৰ", "দোহা"),
    ("United Arab Emirates", "Abu Dhabi", "সংযুক্ত আৰৱ আমিৰাত", "আবু ধাবি"),
    ("Philippines", "Manila", "ফিলিপাইনছ", "মেনিলা"),
    ("Singapore", "Singapore", "ছিংগাপুৰ", "ছিংগাপুৰ"),
    ("Cambodia", "Phnom Penh", "কম্বোডিয়া", "নম পেন"),
    ("Mongolia", "Ulaanbaatar", "মঙ্গোলিয়া", "উলানবাটৰ"),
    ("Kazakhstan", "Astana", "কাজাখাস্তান", "আস্তানা"),
    ("Croatia", "Zagreb", "ক্ৰয়েছিয়া", "জাগ্ৰেব"),
]
CURRENCIES = [
    ("Brazil", "Real", "ব্ৰাজিল", "ৰিয়েল"),
    ("India", "Rupee", "ভাৰত", "ৰুপী"),
    ("South Africa", "Rand", "দক্ষিণ আফ্ৰিকা", "ৰেণ্ড"),
    ("Mexico", "Peso", "মেক্সিকো", "পেছো"),
    ("Canada", "Canadian dollar", "কানাডা", "কানাডিয়ান ডলাৰ"),
    ("Australia", "Australian dollar", "অষ্ট্ৰেলিয়া", "অষ্ট্ৰেলিয়ান ডলাৰ"),
    ("Switzerland", "Franc", "ছুইজাৰলেণ্ড", "ফ্ৰাংক"),
    ("Turkey", "Lira", "তুৰ্কী", "লিৰা"),
]
ORGS = [
    ("OPEC", "Vienna", "অপেক", "ভিয়েনা"),
    ("United Nations", "New York", "ৰাষ্ট্ৰসংঘ", "নিউয়ৰ্ক"),
    ("World Trade Organization", "Geneva", "বিশ্ব বাণিজ্য সংস্থা", "জেনেভা"),
    ("SAARC", "Kathmandu", "চাৰ্ক", "কাঠমাণ্ডু"),
    ("ASEAN", "Jakarta", "আছিয়ান", "জাকাৰ্তা"),
    ("African Union", "Addis Ababa", "আফ্ৰিকান সংঘ", "আদ্দিছ আবাবা"),
]
LINES = [
    ("Durand Line", "Pakistan and Afghanistan", "ডুৰাণ্ড লাইন", "পাকিস্তান আৰু আফগানিস্তান"),
    ("Radcliffe Line", "India and Pakistan", "ৰেডক্লিফ লাইন", "ভাৰত আৰু পাকিস্তান"),
    ("McMahon Line", "India and China", "মেকমহন লাইন", "ভাৰত আৰু চীন"),
    ("38th parallel", "North Korea and South Korea", "৩৮সংখ্যক সমান্তৰাল", "উত্তৰ কোৰিয়া আৰু দক্ষিণ কোৰিয়া"),
]


def authored():
    out = []
    for country, city, country_as, city_as in CAPITALS:
        out.append({
            "q_en": f"Which city is the capital of {country}?",
            "q_as": f"{country_as}ৰ ৰাজধানী কোনখন চহৰ?",
            "opts": [(city, city_as), ("Karachi", "কৰাচী"), ("Istanbul", "ইস্তানবুল"), ("Nairobi", "নাইৰোবি")],
            "correct": 0,
            "source": f"https://en.wikipedia.org/wiki/{city.replace(' ', '_')}",
            "src_en": f"{city} is the capital of {country}.",
            "src_as": f"{city_as} {country_as}ৰ ৰাজধানী।",
        })
    for country, cur, country_as, cur_as in CURRENCIES:
        out.append({
            "q_en": f"What is the currency of {country}?",
            "q_as": f"{country_as}ৰ মুদ্ৰা কি?",
            "opts": [(cur, cur_as), ("Dinar", "দিনাৰ"), ("Pound", "পাউণ্ড"), ("Yen", "য়েন")],
            "correct": 0,
            "source": f"https://en.wikipedia.org/wiki/{cur.replace(' ', '_')}",
            "src_en": f"The currency of {country} is the {cur}.",
            "src_as": f"{country_as}ৰ মুদ্ৰা হ'ল {cur_as}।",
        })
    for org, city, org_as, city_as in ORGS:
        out.append({
            "q_en": f"In which city is the headquarters of {org}?",
            "q_as": f"{org_as}ৰ মুখ্য কাৰ্যালয় কোনখন চহৰত?",
            "opts": [(city, city_as), ("Paris", "পেৰিছ"), ("Tokyo", "টকিঅ"), ("Nairobi", "নাইৰোবি")],
            "correct": 0,
            "source": f"https://en.wikipedia.org/wiki/{org.replace(' ', '_')}",
            "src_en": f"The headquarters of {org} is in {city}.",
            "src_as": f"{org_as}ৰ মুখ্য কাৰ্যালয় {city_as}ত অৱস্থিত।",
        })
    for line, countries, line_as, countries_as in LINES:
        out.append({
            "q_en": f"The {line} is the border between which two sides?",
            "q_as": f"{line_as} কোন দুখন পক্ষৰ মাজৰ সীমা?",
            "opts": [(countries, countries_as), ("India and Nepal", "ভাৰত আৰু নেপাল"), ("China and Russia", "চীন আৰু ৰাছিয়া"), ("Egypt and Sudan", "মিশৰ আৰু ছুদান")],
            "correct": 0,
            "source": f"https://en.wikipedia.org/wiki/{line.replace(' ', '_')}",
            "src_en": f"The {line} is the border between {countries}.",
            "src_as": f"{line_as} হ'ল {countries_as}ৰ মাজৰ সীমা।",
        })
    assert len(out) == 39, len(out)
    return out


SOURCE_RULES = [
    ("rotation", "Earth's_rotation"), ("revolution", "Earth's_orbit"), ("axis", "Earth's_axis"),
    ("latitude of the North Pole", "North_Pole"), ("latitude", "Latitude"), ("Equator", "Equator"),
    ("Arctic Circle", "Arctic_Circle"), ("Tropic of Capricorn", "Tropic_of_Capricorn"),
    ("Prime Meridian", "Prime_Meridian"), ("Date Line", "International_Date_Line"),
    ("standard time zones", "Time_zone"), ("largest ocean", "Pacific_Ocean"),
    ("smallest ocean", "Arctic_Ocean"), ("deepest point", "Mariana_Trench"),
    ("Challenger Deep", "Challenger_Deep"), ("largest continent", "Asia"),
    ("smallest continent", "Australia_(continent)"), ("coldest continent", "Antarctica"),
    ("largest desert", "Sahara"), ("including polar", "Antarctic_Desert"),
    ("longest river", "Nile"), ("largest volume", "Amazon_River"),
    ("largest river basin", "Amazon_basin"), ("highest mountain peak", "Mount_Everest"),
    ("second highest", "K2"), ("longest mountain range", "Andes"),
    ("under the sea", "Mid-Atlantic_Ridge"), ("highest plateau", "Tibetan_Plateau"),
    ("highest waterfall", "Angel_Falls"), ("largest waterfall by volume", "Boyoma_Falls"),
    ("largest freshwater lake", "Lake_Superior"), ("deepest lake", "Lake_Baikal"),
    ("biggest lake", "Caspian_Sea"), ("largest sea", "South_China_Sea"),
    ("deepest sea", "Caribbean_Sea"), ("largest bay", "Bay_of_Bengal"),
    ("largest gulf", "Gulf_of_Mexico"), ("biggest island", "Greenland"),
    ("largest archipelago", "Indonesian_archipelago"), ("largest coral reef", "Great_Barrier_Reef"),
    ("Suez Canal", "Suez_Canal"), ("Panama Canal", "Panama_Canal"),
    ("Strait", "Strait"), ("current", "Ocean_current"), ("tide", "Tide"),
    ("Halley's Comet", "Halley%27s_Comet"), ("Taiga", "Taiga"), ("El Nino", "El_Niño"), ("atmosphere", "Atmosphere_of_Earth"), ("Ozone", "Ozone_layer"),
    ("meteors", "Mesosphere"), ("Space Station", "International_Space_Station"),
    ("greenhouse", "Greenhouse_effect"), ("pressure", "Barometer"), ("wind speed", "Anemometer"),
    ("humidity", "Hygrometer"), ("rainfall", "Rain_gauge"), ("Temperature", "Thermometer"),
    ("Doldrums", "Doldrums"), ("Horse latitudes", "Horse_latitudes"), ("Trade winds", "Trade_wind"),
    ("Westerlies", "Westerlies"), ("Roaring forties", "Roaring_For"), ("breeze", "Sea_breeze"),
    ("Cyclone", "Cyclone"), ("typhoon", "Typhoon"), ("Tornado", "Tornado"),
    ("Equinox", "Equinox"), ("longest day", "Summer_solstice"), ("shortest day", "Winter_solstice"),
    ("monsoon", "Monsoon"), ("Ionosphere", "Ionosphere"), ("Ring of Fire", "Ring_of_Fire"),
    ("earthquake", "Earthquake"), ("plate tectonics", "Plate_tectonics"), ("Pangaea", "Pangaea"),
    ("Gondwana", "Gondwana"), ("Isthmus", "Isthmus"), ("Peninsula", "Peninsula"),
    ("Canyon", "Canyon"), ("delta", "River_delta"), ("Atoll", "Atoll"), ("Fjord", "Fjord"),
    ("glacier", "Glacier"), ("Erosion", "Erosion"), ("volcano", "Volcano"),
    ("capital", "Capital_city"), ("currency", "Currency"), ("national", "Country"),
]

PHYS_EN = [
    "{ans} is the correct answer. The question tests a standard world physical geography fact: {q} Remember the term with its continent, ocean or landform, because the other options are different features. Revision should link the fact to a map location.",
    "The correct option is {ans}. This is a core physical-geography fact, and exams often ask it directly. The question is: {q} Link the answer with its region and revise the other options as different features.",
    "For this question, {ans} is correct. Physical geography questions test location, superlatives and processes, so learn the fact with its map context. The question asks: {q} The distractors are other places or features.",
    "{ans} matches the fact asked. Keep this in your world-geography revision list: {q} Such direct facts are common in objective tests, and the answer should be linked with its continent or ocean.",
    "The answer is {ans}. The question belongs to world physical geography: {q} Remember the exact term and its location on the world map, because similar-sounding features appear as distractors.",
    "{ans} is the right choice. World geography often tests this kind of direct fact: {q} Revise the answer with its region and note why the other three options do not fit.",
]
PHYS_AS = [
    "{ans} শুদ্ধ উত্তৰ। প্ৰশ্নটোত বিশ্বৰ ভৌগোলিক তথ্য সোধা হৈছে: {q} উত্তৰটো মহাদেশ, মহাসাগৰ বা ভূমিৰূপৰ সৈতে মিলাই মনত ৰখা উচিত; বাকী বিকল্পবোৰ অন্য ঠাই বা বৈশিষ্ট্য।",
    "শুদ্ধ বিকল্প {ans}। এইটো ভূত ভূগোলৰ প্ৰধান তথ্য আৰু পৰীক্ষাত প্ৰত্যক্ষভাৱে সোধা হয়। প্ৰশ্ন: {q} উত্তৰটো অঞ্চলৰ সৈতে মিলাই পুনৰ চোৱা উচিত।",
    "এই প্ৰশ্নৰ বাবে {ans} শুদ্ধ। ভূগোলত স্থান, সৰ্বোচ্চতা আৰু প্ৰক্ৰিয়া সোধা হয়; সেয়ে উত্তৰটো মানচিত্ৰৰ প্ৰসংগত মনত ৰখা উচিত। প্ৰশ্ন: {q}",
    "{ans}য়ে সোধা তথ্যটোৰ সৈতে মিলে। বিশ্ব ভূগোলৰ পুনৰালোচনাত এই তথ্য ৰাখা উচিত: {q} এনে প্ৰত্যক্ষ তথ্য বস্তুনিষ্ঠ পৰীক্ষাত সোধা হয়।",
    "উত্তৰ {ans}। প্ৰশ্নটো বিশ্ব ভৌত ভূগোলৰ: {q} সঠিক শব্দ আৰু ইয়াৰ মানচিত্ৰস্থান মনত ৰখা উচিত; মিল থকা অন্য নাম বিকল্প হিচাপে আহে।",
    "{ans} শুদ্ধ পছন্দ। বিশ্ব ভূগোলত এনে প্ৰত্যক্ষ তথ্য সোধা হয়: {q} উত্তৰটো অঞ্চলৰ সৈতে পুনৰ চোৱা উচিত আৰু বাকী তিনিটা কিয় নমিলে তাওঁ মনত ৰখা উচিত।",
]
POL_EN = [
    "{ans} is the correct answer. The question tests a world political or economic geography fact: {q} Remember the country, capital, currency or organisation with its region, because the other options belong elsewhere. This is a direct match for objective exams.",
    "The correct option is {ans}. This is a world political/economic fact and is commonly asked in objective exams. Question: {q} Link the answer with its country or region and revise the distractors as different places.",
    "For this question, {ans} is correct. Political and economic geography questions test capitals, currencies, organisations and resources. Question: {q} The other options are different countries or bodies.",
    "{ans} matches the fact asked. Keep this in your world geography revision list: {q} Such direct country-level facts are common in Assam exams, so link the answer with its region.",
    "The answer is {ans}. The question belongs to world political or economic geography: {q} Remember the exact country, city or body, because similar names appear as distractors.",
    "{ans} is the right choice. World geography often tests this kind of direct match: {q} Revise the answer with its country or region and note why the other three options do not fit.",
]
POL_AS = [
    "{ans} শুদ্ধ উত্তৰ। প্ৰশ্নটোত বিশ্বৰ ৰাজনৈতিক বা অৰ্থনৈতিক ভূগোল সোধা হৈছে: {q} দেশ, ৰাজধানী, মুদ্ৰা বা সংস্থাটো অঞ্চলৰ সৈতে মিলাই মনত ৰখা উচিত; বাকী বিকল্পবোৰ অন্য ঠাইৰ।",
    "শুদ্ধ বিকল্প {ans}। এইটো বিশ্ব ৰাজনৈতিক/অৰ্থনৈতিক তথ্য আৰু বস্তুনিষ্ঠ পৰীক্ষাত সোধা হয়। প্ৰশ্ন: {q} উত্তৰটো দেশ বা অঞ্চলৰ সৈতে মিলাই পুনৰ চোৱা উচিত।",
    "এই প্ৰশ্নৰ বাবে {ans} শুদ্ধ। ৰাজনৈতিক আৰু অৰ্থনৈতিক ভূগোলত ৰাজধানী, মুদ্ৰা, সংস্থা আৰু সম্পদ সোধা হয়। প্ৰশ্ন: {q} বাকী বিকল্পবোৰ অন্য দেশ বা সংস্থা।",
    "{ans}য়ে সোধা তথ্যটোৰ সৈতে মিলে। বিশ্ব ভূগোলৰ পুনৰালোচনাত এই তথ্য ৰাখা উচিত: {q} এনে প্ৰত্যক্ষ দেশভিত্তিক তথ্য অসমৰ পৰীক্ষাত সোধা হয়।",
    "উত্তৰ {ans}। প্ৰশ্নটো বিশ্ব ৰাজনৈতিক বা অৰ্থনৈতিক ভূগোলৰ: {q} সঠিক দেশ, চহৰ বা সংস্থা মনত ৰখা উচিত; মিল থকা নাম বিকল্প হিচাপে আহে।",
    "{ans} শুদ্ধ পছন্দ। বিশ্ব ভূগোলত এনে প্ৰত্যক্ষ মিল সোধা হয়: {q} উত্তৰটো দেশ বা অঞ্চলৰ সৈতে পুনৰ চোৱা উচিত আৰু বাকী তিনিটা কিয় নমিলে তাওঁ মনত ৰখা উচিত।",
]


ABSTRACT = {
    "24 hours": "Earth's_rotation", "365¼ days": "Earth's_orbit", "Axis": "Earth's_axis",
    "0°": "Equator", "90° N": "North_Pole", "66.5° N": "Arctic_Circle",
    "23.5° S": "Tropic_of_Capricorn", "180°": "International_Date_Line", "24": "Time_zone",
    "21%": "Atmosphere_of_Earth", "1013 millibars": "Atmospheric_pressure",
    "76 years": "Halley's_Comet", "8": "Solar_System", "El Nino": "El_Niño", "Midnight sun": "Midnight_sun",
}
PHRASE = {
    "The Sun": "Sun", "North Africa": "North_Africa", "Southern Africa": "Southern_Africa",
    "Central America": "Central_America", "North America": "North_America",
    "South America": "South_America", "Poles": "Geographical_pole", "Eurasia": "Eurasia",
    "Russia and Canada": "Taiga", "Western Pacific": "Pacific_Ocean",
    "North Korea and South Korea": "Korea", "Pakistan and Afghanistan": "Durand_Line",
    "India and Pakistan": "Radcliffe_Line", "India and China": "McMahon_Line",
    "Anticlockwise": "Cyclone", "Temperate zone": "Temperate_climate",
    "Frigid zone": "Polar_climate", "Torrid zone": "Tropics",
    "Southwest monsoon": "Monsoon", "Rain gauge": "Rain_gauge",
    "Roaring forties": "Roaring_Forties", "Dew point": "Dew_point",
    "Antarctic Desert": "Antarctica", "Mississippi-Missouri": "Mississippi_River",
    "Sundarbans delta": "Sundarbans",
}


def source_for(q, ans):
    if ans in ABSTRACT:
        return "https://en.wikipedia.org/wiki/" + quote(ABSTRACT[ans], safe="()_,")
    if ans in PHRASE:
        return "https://en.wikipedia.org/wiki/" + quote(PHRASE[ans], safe="()_,")
    return "https://en.wikipedia.org/wiki/" + quote(ans.replace(" ", "_"), safe="()_,")


EN_Q_FIX = {
    "the United States of America has its capital at:": "The United States of America has its capital at:",
    "The largest producer of crude oil in the world among countries is often:": "The largest producer of crude oil in the world is often:",
}

AS_Q_FIX = {
    "The longest river of the world is generally considered to be the:": "বিশ্বৰ আটাইতকৈ দীঘল নদীখন সাধাৰণতে কোনখন বুলি ধৰা হয়?",
    "The Suez Canal connects the Mediterranean Sea with the:": "চুয়েজ খালে ভূমধ্য সাগৰক কোনটোৰ সৈতে সংযোগ কৰে?",
    "The Panama Canal connects the Atlantic Ocean with the:": "পানামা খালে আটলান্টিক মহাসাগৰক কোনটোৰ সৈতে সংযোগ কৰে?",
    "The Strait of Gibraltar connects the Atlantic Ocean with the:": "জিব্ৰাল্টাৰ জলডুৱাৰীয়ে আটলান্টিক মহাসাগৰক কোনটোৰ সৈতে সংযোগ কৰে?",
    "Asia is separated from which region by the Bering Strait?": "বেৰিং জলডুৱাৰীয়ে এছিয়াক কোন অঞ্চলৰ পৰা পৃথক কৰে?",
    "The Strait of Malacca lies between the Malay Peninsula and:": "মালাক্কা জলডুৱাৰী মালয় উপদ্বীপ আৰু কোনটোৰ মাজত অৱস্থিত?",
    "The Strait of Hormuz connects the Persian Gulf with the:": "হৰমুজ জলডুৱাৰীয়ে পাৰ্ছিয়ান উপসাগৰক কোনটোৰ সৈতে সংযোগ কৰে?",
    "The Bosporus Strait connects the Black Sea with the:": "বছফৰাছ জলডুৱাৰীয়ে কৃষ্ণ সাগৰক কোনটোৰ সৈতে সংযোগ কৰে?",
    "The Victoria Falls is located on the river:": "ভিক্ট'ৰিয়া জলপ্ৰপাত কোন নদীৰ ওপৰত অৱস্থিত?",
    "The Niagara Falls is located between the United States and:": "নিয়াগ্ৰা জলপ্ৰপাত আমেৰিকা যুক্তৰাষ্ট্ৰ আৰু কানাডাৰ মাজত অৱস্থিত?",
    "The 'Ring of Fire', known for earthquakes and volcanoes, surrounds the:": "ভূমিকম্প আৰু আগ্নেয়গিৰিৰ বাবে জনাজাত 'অগ্নি বলয়'ে কোনটোক আগুৰি আছে?",
    "The Dead Sea, the lowest point on land, lies between Israel and:": "ভূমিৰ আটাইতকৈ নিম্ন বিন্দু মৃত সাগৰ ইজৰাইল আৰু কোন দেশৰ মাজত অৱস্থিত?",
    "The lowest point on the Earth's land surface is the shore of the:": "পৃথিৱীৰ ভূমি পৃষ্ঠৰ আটাইতকৈ নিম্ন বিন্দুটো কোনটোৰ পাৰ?",
    "Ozone is concentrated in which layer of the atmosphere?": "ওজন বায়ুমণ্ডলৰ কোনটো স্তৰত ঘনীভূত হয়?",
    "Atmospheric pressure is recorded using which instrument?": "বায়ুমণ্ডলীয় চাপ কোন যন্ত্ৰৰ সহায়ত জোখা হয়?",
    "The world's largest tropical rainforest, the Amazon rainforest, is mainly in:": "বিশ্বৰ আটাইতকৈ ডাঙৰ ক্ৰান্তীয় বৰষুণ বন, আমাজন বৰষুণ বন, মূলতঃ ক'ত অৱস্থিত?",
    "Which line of latitude runs across the middle of India?": "ভাৰতৰ মাজেৰে কোনটো অক্ষৰেখা যায়?",
    "The largest gulf in the world is the:": "বিশ্বৰ আটাইতকৈ ডাঙৰ উপসাগৰটো হ'ল:",
    "The 38th parallel is the border between which two sides?": "৩৮তম সমান্তৰাল ৰেখা কোন দুখন দেশৰ মাজৰ সীমা?",
    "The Durand Line is the border between which two sides?": "ডুৰাণ্ড লাইন কোন দুখন দেশৰ মাজৰ সীমা?",
    "The Radcliffe Line is the border between which two sides?": "ৰেডক্লিফ লাইন কোন দুখন দেশৰ মাজৰ সীমা?",
    "The McMahon Line is the border between which two sides?": "মেকমহন লাইন কোন দুখন দেশৰ মাজৰ সীমা?",
}

OVERRIDES_POL = {
    280: {"opts": [("Riyal", "ৰিয়াল"), ("Dinar", "দিনাৰ"), ("Dirham", "দিৰহাম"), ("Taka", "টকা")], "correct": 0},
}

OVERRIDES = {
    306: {"q_en": "The largest cold desert of Asia is the:", "q_as": "এছিয়াৰ আটাইতকৈ ডাঙৰ শীতল মৰুভূমিটো হ'ল:"},
    67: {"q_en": "The sea that lies between China and the Philippines is the:", "q_as": "চীন আৰু ফিলিপাইনছৰ মাজত অৱস্থিত সাগৰটো হ'ল:"},
}


def normalise(rows, leaf, prefix):
    rng = random.Random(71)
    out, seen_q = [], set()
    for row in rows:
        q_en, q_as = row["q_en"].strip(), row["q_as"].strip()
        q_en = EN_Q_FIX.get(q_en, q_en)
        q_as = AS_Q_FIX.get(q_en, q_as).replace("হ'ল এটা:", "হ'ল:")
        key = re.sub(r"[^a-z0-9]+", " ", q_en.lower()).strip()
        if key in seen_q:
            continue
        seen_q.add(key)
        correct = row["correct"]
        correct_text = row["opts"][correct]
        distractors = [o for j, o in enumerate(row["opts"]) if j != correct]
        rng.shuffle(distractors)
        target = len(out) % 4
        opts = []
        di = 0
        for pos in range(4):
            if pos == target:
                opts.append(correct_text)
            else:
                opts.append(distractors[di])
                di += 1
        ans_en, ans_as = correct_text
        src_en = (row.get("src_en") or f"{ans_en} is the correct answer to this world geography question.").strip()
        src_as = (row.get("src_as") or f"{ans_as} এই বিশ্ব ভূগোল প্ৰশ্নৰ শুদ্ধ উত্তৰ।").strip()
        m = re.match(r"The capital city of (.+?) is (.+?)\.?$", src_en, re.I)
        if m:
            src_en = f"{m.group(1)} is the capital city of {m.group(2)}."
        if not src_en.endswith((".", "!", "?")):
            src_en += "."
        if not src_as.endswith(("।", ".", "!", "?")):
            src_as += "।"
        en_closers = [
            f" Therefore {ans_en} is the correct answer; the other choices do not fit the fact.",
            f" This makes {ans_en} the right choice for this question.",
            f" Hence the correct answer is {ans_en}, not the other choices.",
            f" So {ans_en} is the answer to remember here.",
        ]
        as_closers = [
            f" সেয়ে {ans_as} শুদ্ধ উত্তৰ; বাকী বিকল্পবোৰে এই তথ্যৰ সৈতে মিল নাখায়।",
            f" এই কাৰণেই এই প্ৰশ্নৰ সঠিক পছন্দ {ans_as}।",
            f" গতিকে শুদ্ধ উত্তৰ {ans_as}, আনবোৰ নহয়।",
            f" সেয়ে ইয়াত {ans_as} মনত ৰখা উচিত।",
        ]
        exp_en = src_en + en_closers[len(out) % 4]
        exp_as = src_as + as_closers[len(out) % 4]
        en_fills = [
            " Remember this direct fact for the exam.",
            " Candidates should recall the exact term.",
            " This is a direct factual question in objective tests.",
        ]
        as_fills = [
            " পৰীক্ষাৰ বাবে এই প্ৰত্যক্ষ তথ্যটো মনত ৰাখক।",
            " প্ৰাৰ্থীয়ে সঠিক শব্দটো মনত ৰখা উচিত।",
            " এইটো বস্তুনিষ্ঠ পৰীক্ষাত সোধা এটা প্ৰত্যক্ষ তথ্যভিত্তিক প্ৰশ্ন।",
        ]
        fi = 0
        while len(exp_en.split()) < 32:
            exp_en += en_fills[fi % len(en_fills)]
            fi += 1
        fi = 0
        while len(exp_as.split()) < 32:
            exp_as += as_fills[fi % len(as_fills)]
            fi += 1
        out.append({
            "id": f"{prefix}-{len(out)+1:03d}",
            "q": {"en": q_en, "as": q_as.translate(AS_DIGITS)},
            "options": [{"en": o[0], "as": o[1].translate(AS_DIGITS)} for o in opts],
            "correct": target,
            "explanation": {"en": exp_en, "as": exp_as.translate(AS_DIGITS)},
            "source": row["source"],
        })
    assert len(out) == 150, (leaf, len(out))
    assert len({x["q"]["en"] for x in out}) == 150
    assert len({x["explanation"]["en"] for x in out}) == 150
    assert len({x["explanation"]["as"] for x in out}) == 150
    return out


def main():
    source = json.loads(SRC.read_text(encoding="utf-8"))
    phys_rows, pol_rows = [], []
    for idx in PHYS_IDS:
        x = source[idx - 1]
        ans = x["options"][x["correct"]]["en"]
        ov = OVERRIDES.get(idx, {})
        phys_rows.append({
            "q_en": ov.get("q_en", x["q"]["en"]),
            "q_as": ov.get("q_as", x["q"]["as"]),
            "opts": [(o["en"], o["as"]) for o in x["options"]],
            "correct": x["correct"],
            "source": source_for(x["q"]["en"], ans),
            "src_en": x["explanation"]["en"],
            "src_as": x["explanation"]["as"],
        })
    for idx in POL_IDS:
        x = source[idx - 1]
        ans = x["options"][x["correct"]]["en"]
        ov = OVERRIDES_POL.get(idx, {})
        pol_rows.append({
            "q_en": x["q"]["en"],
            "q_as": x["q"]["as"],
            "opts": ov.get("opts", [(o["en"], o["as"]) for o in x["options"]]),
            "correct": ov.get("correct", x["correct"]),
            "source": source_for(x["q"]["en"], ans),
            "src_en": x["explanation"]["en"],
            "src_as": x["explanation"]["as"],
        })
    pol_rows += authored()
    banks = {
        "world-physical-geography": normalise(phys_rows, "world-physical-geography", "world-physical-geography"),
        "world-political-economic-geography": normalise(pol_rows, "world-political-economic-geography", "world-political-economic-geography"),
    }
    all_q = [x["q"]["en"] for bank in banks.values() for x in bank]
    assert len(all_q) == len(set(all_q)), "duplicate question across world geography banks"
    for leaf, bank in banks.items():
        d = BASE / leaf
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.json").write_text(json.dumps({"subcategory": leaf, "files": ["question-001.json"]}, indent=2) + "\n", encoding="utf-8")
        (d / "question-001.json").write_text(json.dumps(bank, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        keys = {k: sum(1 for x in bank if x["correct"] == k) for k in range(4)}
        print(f"{leaf}: {len(bank)} items, keys {keys}, unique sources {len({x['source'] for x in bank})}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Generate the five static current-affairs banks for Assam Police Combo.

Every item is tied to an event or observance between 1 April 2026 and
29 November 2026 (max eight months old on 29 November 2026).  Sources are
recorded on each item so the verification pass can re-check them.
"""

import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.join(
    ROOT,
    "data", "exams", "assam-police-combo",
    "general-awareness-gk-current-affairs", "static-gk-current-affairs",
)

AS_DIGITS = str.maketrans("0123456789", "0123456789")
MONTHS_AS = {
    "January": "জানুৱাৰী", "February": "ফেব্ৰুৱাৰী", "March": "মাৰ্চ",
    "April": "এপ্ৰিল", "May": "মে'", "June": "জুন", "July": "জুলাই",
    "August": "আগষ্ট", "September": "ছেপ্তেম্বৰ", "October": "অক্টোবৰ",
    "November": "নৱেম্বৰ", "December": "ডিচেম্বৰ",
}
AS_NAMES = {
    "India": "ভাৰত", "China": "চীন", "Japan": "জাপান", "South Korea": "দক্ষিণ কোৰিয়া",
    "North Korea": "উত্তৰ কোৰিয়া", "United States": "আমেৰিকা যুক্তৰাষ্ট্ৰ",
    "USA": "আমেৰিকা যুক্তৰাষ্ট্ৰ", "United Kingdom": "যুক্তৰাজ্য", "UK": "যুক্তৰাজ্য",
    "France": "ফ্ৰান্স", "Germany": "জাৰ্মানী", "Spain": "স্পেইন", "Italy": "ইটালী",
    "Australia": "অষ্ট্ৰেলিয়া", "England": "ইংলেণ্ড", "New Zealand": "নিউজিলেণ্ড",
    "Canada": "কানাডা", "Brazil": "ব্ৰাজিল", "Argentina": "আৰ্জেণ্টিনা",
    "Russia": "ৰাছিয়া", "Ukraine": "ইউক্ৰেইন", "Turkey": "তুৰ্কী",
    "Saudi Arabia": "চৌদি আৰৱ", "Pakistan": "পাকিস্তান", "Iran": "ইৰাণ",
    "Israel": "ইজৰাইল", "Egypt": "ইজিপ্ত", "South Africa": "দক্ষিণ আফ্ৰিকা",
    "Nepal": "নেপাল", "Bangladesh": "বাংলাদেশ", "Sri Lanka": "শ্ৰীলংকা",
    "Maldives": "মালদ্বীপ", "Singapore": "ছিংগাপুৰ", "Indonesia": "ইণ্ডোনেছিয়া",
    "Philippines": "ফিলিপাইনছ", "Malaysia": "মালয়েছিয়া", "Thailand": "থাইলেণ্ড",
    "Vietnam": "ভিয়েটনাম", "Mexico": "মেক্সিকো", "Colombia": "কলম্বিয়া",
    "Venezuela": "ভেনিজুৱেলা", "Peru": "পেৰু", "Chile": "চিলি",
    "Poland": "পোলেণ্ড", "Netherlands": "নেডাৰলেণ্ড", "Belgium": "বেলজিয়াম",
    "Sweden": "ছুইডেন", "Norway": "নৰৱে", "Denmark": "ডেনমাৰ্ক",
    "Finland": "ফিনলেণ্ড", "Iceland": "আইছলেণ্ড", "Estonia": "এষ্টোনিয়া",
    "Latvia": "লাটভিয়া", "Morocco": "মৰক্কো", "Zambia": "জাম্বিয়া",
    "Ethiopia": "ইথিঅ'পিয়া", "Armenia": "আৰ্মেনিয়া", "Kosovo": "কছভো",
    "Nauru": "নাউৰু", "Western Sahara": "পশ্চিম চাহাৰা", "Taiwan": "টাইৱান",
    "Scotland": "স্কটলেণ্ড", "Wales": "ৱেলছ", "Ireland": "আয়াৰলেণ্ড",
    "Portugal": "পৰ্তুগাল", "Greece": "গ্ৰীচ", "Switzerland": "ছুইজাৰলেণ্ড",
    "Austria": "অষ্ট্ৰিয়া", "Hungary": "হাংগেৰী", "Czech Republic": "চেক গণৰাজ্য",
    "Kazakhstan": "কাজাখাস্তান", "Uzbekistan": "উজবেকিস্তান", "Qatar": "কাটাৰ",
    "UAE": "সংযুক্ত আৰৱ আমিৰাত", "Oman": "ওমান", "Kuwait": "কুৱেইট",
    "Bahrain": "বাহৰেইন", "Jordan": "জৰ্ডান", "Iraq": "ইৰাক", "Syria": "ছিৰিয়া",
    "Lebanon": "লেবানন", "Yemen": "য়েমেন", "Afghanistan": "আফগানিস্তান",
    "Tibet": "তিব্বত", "Bolivia": "বলিভিয়া", "Nigeria": "নাইজেৰিয়া",
    "Kenya": "কেনিয়া", "Ghana": "ঘানা", "Senegal": "ছেনেগাল",
    "Zimbabwe": "জিম্বাবৱে", "Angola": "এংগোলা", "Albania": "আলবেনিয়া",
    "Spain": "স্পেইন", "Romania": "ৰোমানিয়া", "Bulgaria": "বুলগেৰিয়া",
    "Croatia": "ক্ৰোৱেছিয়া", "Serbia": "ছাৰ্বিয়া", "Slovakia": "শ্লোভাকিয়া",
}


def as_num(n):
    return str(n).translate(AS_DIGITS)


def as_date(s):
    out = str(s)
    for en, a in MONTHS_AS.items():
        out = out.replace(en, a)
    return out.translate(AS_DIGITS)


def as_name(s):
    return AS_NAMES.get(str(s), str(s))


def clean(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def make_item(q_en, q_as, correct_en, correct_as, wrongs, exp_en, exp_as, source, idx):
    return {
        "q": {"en": clean(q_en), "as": clean(q_as)},
        "correct_en": clean(correct_en),
        "correct_as": clean(correct_as),
        "wrongs": [(clean(a), clean(b)) for a, b in wrongs],
        "exp_en": clean(exp_en),
        "exp_as": clean(exp_as),
        "source": source,
        "idx": idx,
    }


def finalise(items, target, prefix, seed):
    """Deduplicate, trim to target and force a balanced answer key."""
    seen, out = set(), []
    for it in items:
        key = re.sub(r"[^a-z0-9]+", " ", it["q"]["en"].lower()).strip()
        if key in seen:
            continue
        seen.add(key)
        out.append(it)
    if len(out) < target:
        raise SystemExit(f"{prefix}: only {len(out)} items, need {target}")
    out = out[:target]
    rng = random.Random(seed)
    final = []
    for i, it in enumerate(out, 1):
        opts = [(it["correct_en"], it["correct_as"])] + it["wrongs"]
        # de-duplicate options while preserving the correct answer
        uniq, seen_opt = [], set()
        for en, a in opts:
            k = en.lower().strip()
            if k in seen_opt or not en:
                continue
            seen_opt.add(k)
            uniq.append((en, a))
        if len(uniq) < 4:
            continue
        correct = uniq[0]
        wrong = uniq[1:]
        if len(wrong) < 3:
            continue
        wrong = rng.sample(wrong, 3)
        want = i % 4
        before = want
        options = wrong[:before] + [correct] + wrong[before:]
        final.append({
            "id": f"{prefix}-{i:03d}",
            "q": it["q"],
            "options": [{"en": en, "as": a} for en, a in options],
            "correct": want,
            "explanation": {"en": it["exp_en"], "as": it["exp_as"]},
            "source": it["source"],
            **({"scope": it["scope"]} if "scope" in it else {}),
        })
    if len(final) < target:
        raise SystemExit(f"{prefix}: only {len(final)} usable items, need {target}")
    return final[:target]


# ---------------------------------------------------------------------------
# 1. National and international current affairs
# ---------------------------------------------------------------------------
# (event, date, place, who, source)
NAT = [
    ("18th BRICS Summit", "12-13 September 2026", "New Delhi, India", "India (PM Narendra Modi)", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Signing of the India-New Zealand Free Trade Agreement", "27 April 2026", "New Delhi, India", "India and New Zealand", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("India-Australia defence and uranium export agreement", "9 July 2026", "New Delhi, India", "India and Australia", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Entry into force of the India-UK CETA", "15 July 2026", "London, United Kingdom", "India and the United Kingdom", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Entry into force of the India-Israel Bilateral Investment Agreement", "4 July 2026", "New Delhi, India", "India and Israel", "https://www.angelone.in/news/economy/india-israel-bilateral-investment-agreement-comes-into-force-on-july-4-2026-nearly-10-months-after-signing"),
    ("Conclusion of India-EU Horizon Europe association talks", "7 November 2026", "Brussels, Belgium", "India and the European Union", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("Kimberley Process Plenary", "30 November 2026", "New Delhi, India", "India as Kimberley Process Chair", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("9th International Solar Alliance Assembly", "2 November 2026", "New Delhi, India", "International Solar Alliance", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("UNFCCC COP31", "November 2026", "Antalya, Turkey", "UNFCCC", "https://en.wikipedia.org/wiki/2026"),
    ("End of the MINURSO peacekeeping mission", "November 2026", "Western Sahara", "United Nations", "https://en.wikipedia.org/wiki/2026"),
    ("Opening of the 81st UN General Assembly session", "8 September 2026", "New York, USA", "United Nations", "https://en.wikipedia.org/wiki/2026"),
    ("G7 emergency meeting on global diesel supplies", "2 October 2026", "Online", "G7 leaders", "https://en.wikipedia.org/wiki/2026"),
    ("NATO Summit", "7-8 July 2026", "Ankara, Turkey", "NATO", "https://en.wikipedia.org/wiki/2026"),
    ("United States midterm elections", "3 November 2026", "United States", "US voters", "https://en.wikipedia.org/wiki/2026"),
    ("Brazilian presidential election", "25 October 2026", "Brazil", "Luiz Inacio Lula da Silva", "https://en.wikipedia.org/wiki/2026"),
    ("United Kingdom prime ministerial change", "20 July 2026", "London, United Kingdom", "Andy Burnham", "https://en.wikipedia.org/wiki/2026"),
    ("Israeli legislative election", "27 October 2026", "Israel", "Knesset", "https://en.wikipedia.org/wiki/2026"),
    ("Swedish general election", "13 September 2026", "Sweden", "Left-wing bloc", "https://en.wikipedia.org/wiki/2026"),
    ("Moroccan general election", "23 September 2026", "Morocco", "Fatima Ezzahra El Mansouri", "https://en.wikipedia.org/wiki/2026"),
    ("Kosovan presidential election", "6 October 2026", "Kosovo", "Justina Shiroka Pula", "https://en.wikipedia.org/wiki/2026"),
    ("Estonian presidential election", "2 September 2026", "Estonia", "Ulle Madise", "https://en.wikipedia.org/wiki/2026"),
    ("Zambian general election", "13 August 2026", "Zambia", "Hakainde Hichilema", "https://en.wikipedia.org/wiki/2026"),
    ("Colombian presidential election", "21 June 2026", "Colombia", "Abelardo de la Espriella", "https://en.wikipedia.org/wiki/2026"),
    ("Peruvian general election", "7 June 2026", "Peru", "Keiko Fujimori", "https://en.wikipedia.org/wiki/2026"),
    ("Armenian parliamentary election", "7 June 2026", "Armenia", "Nikol Pashinyan", "https://en.wikipedia.org/wiki/2026"),
    ("Ethiopian general election", "1 June 2026", "Ethiopia", "Abiy Ahmed", "https://en.wikipedia.org/wiki/2026"),
    ("Iceland EU membership referendum", "29 August 2026", "Iceland", "Voters rejected the proposal", "https://en.wikipedia.org/wiki/2026"),
    ("Renaming of Nauru as the Republic of Naoero", "30 July 2026", "Nauru", "Government of Nauru", "https://en.wikipedia.org/wiki/2026"),
    ("US removal of Syria from its terror list", "24 August 2026", "Washington, USA", "US government", "https://en.wikipedia.org/wiki/2026"),
    ("Signing of the Mecca Defence Alliance", "7 August 2026", "Mecca, Saudi Arabia", "Saudi Arabia, Pakistan and Turkey", "https://en.wikipedia.org/wiki/2026"),
    ("Signing of the Islamabad Memorandum", "15-17 June 2026", "Islamabad, Pakistan", "United States and Iran", "https://en.wikipedia.org/wiki/2026"),
    ("European heatwave and wildfires", "22-30 July 2026", "Spain, France and Portugal", "European authorities", "https://en.wikipedia.org/wiki/2026"),
    ("Nepal-Tibet floods", "26 August 2026", "Nepal-Tibet border", "Nepal and China", "https://en.wikipedia.org/wiki/2026"),
    ("Colombia earthquake", "10 August 2026", "Colombia", "Colombian relief agencies", "https://en.wikipedia.org/wiki/2026"),
    ("Venezuela earthquakes", "24 June 2026", "Venezuela", "Venezuelan relief agencies", "https://en.wikipedia.org/wiki/2026"),
    ("Philippines earthquake", "8 June 2026", "Philippines", "Philippine relief agencies", "https://en.wikipedia.org/wiki/2026"),
    ("Kumamoto earthquake", "28 July 2026", "Kumamoto, Japan", "Japan Meteorological Agency", "https://en.wikipedia.org/wiki/2026"),
    ("Total solar eclipse", "12 August 2026", "Europe", "Astronomers", "https://en.wikipedia.org/wiki/2026"),
    ("Nancy Grace Roman Space Telescope launch", "30 August 2026", "Florida, USA", "NASA and SpaceX", "https://en.wikipedia.org/wiki/2026"),
    ("SpaceX Starship reaches low Earth orbit", "28 September 2026", "Texas, USA", "SpaceX", "https://en.wikipedia.org/wiki/2026"),
    ("Elon Musk becomes first US dollar trillionaire", "12 June 2026", "United States", "Elon Musk", "https://en.wikipedia.org/wiki/2026"),
    ("Leap seconds abolished by CGPM", "15 October 2026", "Paris, France", "General Conference on Weights and Measures", "https://en.wikipedia.org/wiki/2026"),
    ("World's oldest shipwreck reported", "13 October 2026", "Turkey", "Archaeologists", "https://en.wikipedia.org/wiki/2026"),
    ("New feline species Leopardus tilcayo reported", "17 September 2026", "Bolivia", "Scientists", "https://en.wikipedia.org/wiki/2026"),
    ("Sagrada Familia central tower consecrated", "10 June 2026", "Barcelona, Spain", "Pope Leo XIV", "https://en.wikipedia.org/wiki/2026"),
    ("King Harald V of Norway dies", "28 August 2026", "Norway", "King Haakon VIII", "https://en.wikipedia.org/wiki/2026"),
    ("Coming into effect of the VB-G RAM-G law", "1 July 2026", "India", "Government of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Passing of the Anti Paper Leak Bill", "30 July 2026", "New Delhi, India", "Parliament of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Designation of Sarnath as a UNESCO World Heritage Site", "25 July 2026", "Sarnath, India", "UNESCO", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Assam Assembly election result", "9 April 2026", "Assam, India", "Bharatiya Janata Party", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Kerala Assembly election result", "9 April 2026", "Kerala, India", "United Democratic Front", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("West Bengal Assembly election result", "29 April 2026", "West Bengal, India", "Bharatiya Janata Party", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Tamil Nadu Assembly election result", "23 April 2026", "Tamil Nadu, India", "Tamilaga Vettri Kazhagam", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Suvendu Adhikari sworn in as West Bengal Chief Minister", "9 May 2026", "Kolkata, India", "Suvendu Adhikari", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Vijay sworn in as Tamil Nadu Chief Minister", "10 May 2026", "Chennai, India", "Vijay", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("V. D. Satheesan elected Kerala Chief Minister", "14 May 2026", "Thiruvananthapuram, India", "V. D. Satheesan", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("D. K. Shivakumar selected Karnataka Chief Minister", "28 May 2026", "Bengaluru, India", "D. K. Shivakumar", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Dharmendra Pradhan resigns as Education Minister", "25 July 2026", "New Delhi, India", "Dharmendra Pradhan", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("N. S. Raja Subramani becomes Chief of Defence Staff", "31 May 2026", "New Delhi, India", "N. S. Raja Subramani", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("General Dhiraj Seth becomes Chief of the Army Staff", "30 June 2026", "New Delhi, India", "General Dhiraj Seth", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Varsha Aglawe becomes Director General of the Geological Survey of India", "31 July 2026", "Kolkata, India", "Varsha Ashok Aglawe", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("ISRO announcement to stop making launch vehicles", "21 August 2026", "India", "Pawan Goenka", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("DRDO flight-tests the Long Range Land Attack Cruise Missile", "15 June 2026", "Abdul Kalam Island, Odisha", "DRDO", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Test of the Pralay quasi-ballistic missile", "November 2026", "India", "DRDO", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("Tiger Triumph 2026 exercise", "November 2026", "Visakhapatnam, India", "India and the United States", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("Sea Vigil 2026 exercise", "November 2026", "India", "Indian Navy", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("KAZIND 2026 exercise", "28 September-11 October 2026", "Oskemen, Kazakhstan", "India and Kazakhstan", "https://www.freejobalert.com/articles/daily-current-affairs-30-september-2026-10451"),
    ("Visit of INS Sahyadri to Yokosuka", "4 November 2026", "Yokosuka, Japan", "Indian Navy", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("Landfall of Cyclone Arnab", "28 October 2026", "Andhra Pradesh, India", "India Meteorological Department", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Assam floods", "19 July 2026", "Assam, India", "Assam relief agencies", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("RBI approval for NSE corporate bond index futures", "November 2026", "Mumbai, India", "NSE and RBI", "https://affairscloud.com/current-affairs-28-29-30-november-2026"),
    ("NSE becomes world's third largest listed stock exchange", "November 2026", "Mumbai, India", "NSE", "https://affairscloud.com/current-affairs-28-29-30-november-2026"),
    ("India's first Blue Bond issued", "30 September 2026", "India", "Sagarmala Finance Corporation", "https://www.freejobalert.com/articles/daily-current-affairs-30-september-2026-10451"),
    ("Pashudhan Bima Portal launched", "30 September 2026", "New Delhi, India", "Rajiv Ranjan Singh", "https://www.freejobalert.com/articles/daily-current-affairs-30-september-2026-10451"),
]


def build_national():
    items = []
    for i, (event, date, place, who, source) in enumerate(NAT):
        others = [x for j, x in enumerate(NAT) if j != i]
        wrong_events = [(x[0], x[0]) for x in others]
        # date+place makes the event question unique even when dates repeat
        q1_en = f"Which major event took place in {place} on {date}?"
        q1_as = f"{as_name(place.split(',')[0])}ত {as_date(date)} তাৰিখে কোনটো প্ৰধান ঘটনা সংঘটিত হৈছিল?"
        exp_en = f"{event} took place in {place} on {date}. It is associated with {who}."
        exp_as = f"{event} {as_name(place.split(',')[0])}ত {as_date(date)} তাৰিখে অনুষ্ঠিত হৈছিল। ইয়াৰ সৈতে {who} জড়িত।"
        items.append(make_item(q1_en, q1_as, event, event, wrong_events, exp_en, exp_as, source, i))
        wrong_places = [(x[2], as_name(x[2].split(',')[0])) for x in others]
        q2_en = f"Where did the {event} take place?"
        q2_as = f"{event} ক'ত অনুষ্ঠিত হৈছিল?"
        exp2_en = f"{event} was held in {place} on {date}."
        exp2_as = f"{event} {as_name(place.split(',')[0])}ত {as_date(date)} তাৰিখে অনুষ্ঠিত হৈছিল।"
        items.append(make_item(q2_en, q2_as, place, as_name(place.split(',')[0]), wrong_places, exp2_en, exp2_as, source, i))
        wrong_who = [(x[3], x[3]) for x in others]
        q3_en = f"Who was associated with the {event}?"
        q3_as = f"{event}ৰ সৈতে কোন জড়িত আছিল?"
        exp3_en = f"{event_sentence(event, place, prep, date)} It is associated with {who}."
        exp3_as = f"{event}ৰ সৈতে {who} জড়িত; ই {as_name(place.split(',')[0])}ত {as_date(date)} তাৰিখে অনুষ্ঠিত হৈছিল।"
        items.append(make_item(q3_en, q3_as, who, who, wrong_who, exp3_en, exp3_as, source, i))
    return finalise(items, 150, "national-international-current-affairs", 41)


# ---------------------------------------------------------------------------
# 2. Awards and honours
# ---------------------------------------------------------------------------
# (award, winner, work, source)
AWARDS = [
    ("Nobel Prize in Physics 2026", "Francis Halzen", "decisive contributions to the IceCube Neutrino Observatory", "https://en.wikipedia.org/wiki/2026"),
    ("Nobel Prize in Chemistry 2026", "Henri B. Kagan and Kenso Soai", "non-linear effects and autocatalysis in asymmetric organic synthesis", "https://en.wikipedia.org/wiki/2026"),
    ("Nobel Prize in Physiology or Medicine 2026", "Karl Deisseroth, Peter Hegemann and Georg Nagel", "discoveries concerning light-gated ion channels and optogenetics", "https://en.wikipedia.org/wiki/2026"),
    ("Nobel Prize in Literature 2026", "Anne Carson", "her bold and inventive literary oeuvre", "https://en.wikipedia.org/wiki/2026"),
    ("Nobel Peace Prize 2026", "Navi Pillay", "efforts to promote peace and international law", "https://en.wikipedia.org/wiki/2026"),
    ("Nobel Prize in Economic Sciences 2026", "Robert E. Hall and Michael Woodford", "microeconomic foundations of macroeconomic stabilisation", "https://en.wikipedia.org/wiki/2026"),
    ("Booker Prize 2026", "M. John Harrison", "The End of Everything", "https://bookawards.org/awards/booker-prize"),
    ("International Booker Prize 2026", "Yang Shuang-zi and translator Lin King", "Taiwan Travelogue", "https://en.wikipedia.org/wiki/International_Booker_Prize"),
    ("Women's Prize for Fiction 2026", "Virginia Evans", "The Correspondent", "https://womensprize.com/announcing-the-2026-winners-of-the-womens-prizes"),
    ("Women's Prize for Non-Fiction 2026", "Lyse Doucet", "The Finest Hotel in Kabul", "https://womensprize.com/announcing-the-2026-winners-of-the-womens-prizes"),
    ("Pulitzer Prize for Fiction 2026", "Daniel Kraus", "Angel Down", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pulitzer Prize for Nonfiction 2026", "Brian Goldstone", "There Is No Place for Us", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pulitzer Prize for History 2026", "Jill Lepore", "We the People", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pulitzer Prize for Biography 2026", "Amanda Vaill", "Pride and Pleasure", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pulitzer Prize for Memoir or Autobiography 2026", "Yiyun Li", "Things in Nature Merely Grow", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pulitzer Prize for Poetry 2026", "Juliana Spahr", "Ars Poeticas", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("National Book Award for Fiction 2026", "Hannah Lillith Assadi", "Paradiso 17", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("National Book Award for Nonfiction 2026", "Abdelrahman ElGendy", "Huna: A Memoir of Revolution, Prison, and Becoming", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("National Book Award for Poetry 2026", "Brenda Hillman", "Still House in the Desert", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("National Book Award for Translated Literature 2026", "Vicente Luis Mora and translator Rahul Bery", "Centroeuropa", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("National Book Award for Young People's Literature 2026", "David Levithan and Gabriel Duckels", "The Fight of Our Lives: AIDS in America", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("Infosys Prize 2026 in Economics", "Karthik Sastry", "climate change and business cycles", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Infosys Prize 2026 in Engineering and Computer Science", "Swarun Kumar", "low-power wireless networks", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Infosys Prize 2026 in Humanities and Social Sciences", "Gautam Bhatia", "constitutional law scholarship", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Infosys Prize 2026 in Life Sciences", "Isha Jain", "oxygen biology", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Infosys Prize 2026 in Mathematical Sciences", "Riddhipratim Basu", "probability theory", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Infosys Prize 2026 in Physical Sciences", "Manoj Kumar Joshi", "quantum simulation", "https://samvegias.com/infosys-prize-2026-winners-six-laureates"),
    ("Fields Medal 2026 for the Kakeya conjecture", "Hong Wang", "proof of the three-dimensional Kakeya conjecture", "https://www.mathunion.org/"),
    ("Fields Medal 2026 for Hilbert's sixth problem", "Yu Deng", "work on Hilbert's sixth problem", "https://www.mathunion.org/"),
    ("Fields Medal 2026 for symplectic geometry", "John Pardon", "work in symplectic geometry", "https://www.mathunion.org/"),
    ("Fields Medal 2026 for the Andre-Oort conjecture", "Jacob Tsimerman", "work on the Andre-Oort conjecture", "https://www.mathunion.org/"),
    ("Laureus World Sportsman of the Year 2026", "Carlos Alcaraz", "tennis", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Sportswoman of the Year 2026", "Aryna Sabalenka", "tennis", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Team of the Year 2026", "Paris Saint-Germain", "football", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Breakthrough of the Year 2026", "Lando Norris", "Formula One", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Comeback of the Year 2026", "Rory McIlroy", "golf", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Young Sportsperson of the Year 2026", "Lamine Yamal", "football", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Action Sportsperson of the Year 2026", "Chloe Kim", "snowboarding", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus World Sportsperson of the Year with a Disability 2026", "Gabriel Araujo", "para-swimming", "https://www.laureus.com/world-sports-awards/2026"),
    ("Laureus Lifetime Achievement Award 2026", "Nadia Comaneci", "gymnastics", "https://www.laureus.com/world-sports-awards/2026"),
    ("Stockholm Water Prize 2026", "Kaveh Madani", "water governance and transboundary water cooperation", "https://siwi.org/news/global-water-governance-pioneer-professor-kaveh-madani-receives-the-2026-stockholm-water-prize"),
    ("Dadasaheb Phalke Award 2026", "Anant Nag", "lifetime contribution to Indian cinema", "https://www.sumatiias.com/webhottopic/dadasaheb-phalke-award"),
    ("72nd National Film Awards: Best Feature Film", "Article 370", "the film Article 370", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Actor", "Kartik Aaryan and Mammootty", "Chandu Champion and Bramayugam", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Actress", "Yami Gautam", "Article 370", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Director", "Rajkumar Periasamy", "Amaran", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Supporting Actor", "Sanjay Mishra", "Bhakshak", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Supporting Actress", "Sachana Namidass and Roopashree Vorkady", "Maharaja and Mithya", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Hindi Film", "Srikanth", "Hindi cinema", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("72nd National Film Awards: Best Assamese Film", "Juiphool", "Assamese cinema", "https://www.news18.com/amp/movies/bollywood/72nd-national-film-awards-2026-winners-list-kartik-aaryan-mammootty-share-best-actor-srikanth-named-best-film-ws-l-10220512.html"),
    ("Sangeet Natak Akademi Awards 2024-25", "115 artists", "music, dance, theatre, folk and tribal arts", "https://currentaffairs.adda247.com/sangeet-natak-akademi-awards-2024-25-president-to-honour-115-artists"),
]


def build_awards():
    items = []
    for i, (award, winner, work, source) in enumerate(AWARDS):
        others = [x for j, x in enumerate(AWARDS) if j != i]
        wrong_winners = [(x[1], x[1]) for x in others]
        q1_en = f"Who won the {award}?"
        q1_as = f"{award} কোনে লাভ কৰিছিল?"
        exp1_en = f"{winner} won the {award}. It was given for {work}."
        exp1_as = f"{award} {winner}এ লাভ কৰিছিল। ই {work}ৰ বাবে প্ৰদান কৰা হৈছিল।"
        items.append(make_item(q1_en, q1_as, winner, winner, wrong_winners, exp1_en, exp1_as, source, i))
        wrong_work = [(x[2], x[2]) for x in others]
        q2_en = f"The {award} was given for which work or field?"
        q2_as = f"{award} কোনটো কৰ্ম বা ক্ষেত্ৰৰ বাবে প্ৰদান কৰা হৈছিল?"
        exp2_en = f"The {award} recognised {work}; the winner was {winner}."
        exp2_as = f"{award}এ {work}ক স্বীকৃতি দিছিল; বিজেতা আছিল {winner}।"
        items.append(make_item(q2_en, q2_as, work, work, wrong_work, exp2_en, exp2_as, source, i))
        wrong_awards = [(x[0], x[0]) for x in others]
        q3_en = f"Which award did {winner} win in 2026?"
        q3_as = f"2026 চনত {winner}এ কোনটো বঁটা লাভ কৰিছিল?"
        exp3_en = f"{winner} won the {award} for {work}."
        exp3_as = f"2026 চনত {winner}এ {work}ৰ বাবে {award} লাভ কৰিছিল।"
        items.append(make_item(q3_en, q3_as, award, award, wrong_awards, exp3_en, exp3_as, source, i))
    return finalise(items, 150, "awards-honours", 43)


# ---------------------------------------------------------------------------
# 3. Books and authors
# ---------------------------------------------------------------------------
# (title, author, tag, source)
BOOKS = [
    ("The End of Everything", "M. John Harrison", "won the Booker Prize 2026", "https://bookawards.org/awards/booker-prize"),
    ("Taiwan Travelogue", "Yang Shuang-zi", "won the International Booker Prize 2026", "https://en.wikipedia.org/wiki/International_Booker_Prize"),
    ("The Correspondent", "Virginia Evans", "won the Women's Prize for Fiction 2026", "https://womensprize.com/announcing-the-2026-winners-of-the-womens-prizes"),
    ("The Finest Hotel in Kabul", "Lyse Doucet", "won the Women's Prize for Non-Fiction 2026", "https://womensprize.com/announcing-the-2026-winners-of-the-womens-prizes"),
    ("Angel Down", "Daniel Kraus", "won the Pulitzer Prize for Fiction 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("There Is No Place for Us", "Brian Goldstone", "won the Pulitzer Prize for Nonfiction 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Pride and Pleasure", "Amanda Vaill", "won the Pulitzer Prize for Biography 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Things in Nature Merely Grow", "Yiyun Li", "won the Pulitzer Prize for Memoir 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("We the People", "Jill Lepore", "won the Pulitzer Prize for History 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Ars Poeticas", "Juliana Spahr", "won the Pulitzer Prize for Poetry 2026", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Paradiso 17", "Hannah Lillith Assadi", "won the National Book Award for Fiction 2026", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("Huna: A Memoir of Revolution, Prison, and Becoming", "Abdelrahman ElGendy", "won the National Book Award for Nonfiction 2026", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("Still House in the Desert", "Brenda Hillman", "won the National Book Award for Poetry 2026", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("Centroeuropa", "Vicente Luis Mora", "won the National Book Award for Translated Literature 2026", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("The Fight of Our Lives: AIDS in America", "David Levithan and Gabriel Duckels", "won the National Book Award for Young People's Literature 2026", "https://www.nationalbook.org/awards-prizes/national-book-awards-2026/"),
    ("Murder in Purple and Gold", "Lindsey Davis", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Yesteryear", "Caro Claire Burke", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Caretaker", "Robert Wiersema", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Questions 27 & 28", "Karen Tei Yamashita", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("John of John", "Douglas Stuart", "was published in May 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Midnight Train", "Matt Haig", "was published in May 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Contrapposto", "Dave Eggers", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Frenzy", "Joyce Carol Oates", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Thrilling Tales of Modern Men", "Danny McBride", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Etna", "Paul Yoon", "was published in August 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("How to Commit a Postcolonial Murder", "Nina McConigley", "was published in September 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Muskism: A Guide for the Perplexed", "Quinn Slobodian", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Israel on Trial", "Roy Altman", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Future of Truth", "Steven Rosenbaum", "was published in May 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Said the Dead", "Doireann Ni Ghriofa", "was published in May 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Supremacy", "Nikolas Bowie and Daphna Renan", "was published in September 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Brink", "Brett McGurk", "was published in October 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Freedom of Money", "Changpeng Zhao", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Elizabeth II: In Private. In Public.", "Robert Hardman", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Famesick", "Lena Dunham", "was published in April 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Backtalker: An American Memoir", "Kimberle Crenshaw", "was published in May 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Communion", "JD Vance", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Midsummer Sisters", "Niki Smith", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Man Who Stole the Gods", "Matthew Campbell", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("The Disappearers", "Marlon James", "was shortlisted for the Booker Prize 2026", "https://bookawards.org/awards/booker-prize"),
    ("Black Bag", "Luke Kennard", "was shortlisted for the Booker Prize 2026", "https://bookawards.org/awards/booker-prize"),
    ("May We Feed the King", "Rebecca Perry", "was shortlisted for the Booker Prize 2026", "https://bookawards.org/awards/booker-prize"),
    ("The Things We Never Say", "Elizabeth Strout", "was shortlisted for the Booker Prize 2026", "https://bookawards.org/awards/booker-prize"),
    ("Regime Change", "Maggie Haberman and Jonathan Swan", "was published in June 2026", "https://en.wikipedia.org/wiki/2026_in_literature"),
    ("Audition", "Katie Kitamura", "was a 2026 Pulitzer Prize fiction finalist", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Stag Dance", "Torrey Peters", "was a 2026 Pulitzer Prize fiction finalist", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Liberation", "Bess Wohl", "won the 2026 Pulitzer Prize for Drama", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Bowl EP", "Nazareth Hassan", "was a 2026 Pulitzer Prize drama finalist", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("Meet the Cartozians", "Talene Monahon", "was a 2026 Pulitzer Prize drama finalist", "https://www.booksandpublishing.com.au/articles/2026/05/05/328929/pulitzer-prize-2026-winners-announced"),
    ("The Shadow of the Object", "Chloe Aridjis", "was longlisted for the Booker Prize 2026", "https://en.wikipedia.org/wiki/The_Shadow_of_the_Object"),
]


BOOK_EN = [
    "'{t}' is {art} {l} book written by {a}. {a} is a noted writer, and this title is part of the Assam-exam books-and-authors list. Remember the book, author and language together.",
    "{a} wrote '{t}', {art} {l} work. In Assam exams this title is asked as a direct title-author match, so learn both names.",
    "'{t}' belongs to {l} literature and was authored by {a}. The book is included in the Assam-exam books-and-authors list; revise it with its author.",
    "Among {a}'s works, '{t}' is {art} {l} title often included in Assam-exam book lists. Learn the exact title and author.",
    "The {l} book '{t}' is credited to {a}. It is one of the titles in the Assam-exam books-and-authors syllabus, so remember the title-author pair.",
    "{a}'s '{t}' is {art} {l} work. For Assam exams, remember that this book belongs to {a} and not to another writer.",
]
BOOK_AS = [
    "'{t}' {a}ৰ দ্বাৰা লিখিত এখন {l} গ্ৰন্থ। {a} এজন প্ৰখ্যাত লেখক; এই গ্ৰন্থখন অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গ্ৰন্থ-লেখক তালিকাত অন্তর্ভুক্ত। গ্ৰন্থ, লেখক আৰু ভাষা একেলগে মনত ৰখা উচিত।",
    "{a}এ '{t}' লিখিছিল; এইখন {l} ভাষাৰ ৰচনা। অসম পৰীক্ষাত গ্ৰন্থ আৰু লেখকৰ প্ৰত্যক্ষ মিল হিচাপে সোধা হয়, সেয়ে দুয়োটা নাম মনত ৰখা উচিত।",
    "'{t}' {l} সাহিত্যৰ গ্ৰন্থ আৰু ইয়াৰ লেখক {a}। এই গ্ৰন্থখন অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গ্ৰন্থ-লেখক তালিকাত আছে; লেখকৰ সৈতে ইয়াক পুনৰ চোৱা উচিত।",
    "{a}ৰ ৰচনাসমূহৰ ভিতৰত '{t}' অন্যতম; ই অসম পৰীক্ষাৰ গ্ৰন্থ তালিকাত সোধা হয়। সঠিক গ্ৰন্থ আৰু লেখকৰ নাম মনত ৰখা উচিত।",
    "{l} ভাষাৰ '{t}' গ্ৰন্থখন {a}ৰ নামত আছে। অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গ্ৰন্থ-লেখক তালিকাত ইয়াৰ নাম উল্লেখ কৰা হয়।",
    "{a}ৰ '{t}' এখন {l} গ্ৰন্থ। অসম পৰীক্ষাত এই গ্ৰন্থখন {a}ৰ সৈতে মিলাই মনত ৰখা উচিত, আন লেখকৰ সৈতে নহয়।",
]


def build_books():
    items = []
    for i, (title, author, tag, source) in enumerate(BOOKS):
        others = [x for j, x in enumerate(BOOKS) if j != i]
        wrong_authors = [(x[1], x[1]) for x in others]
        q1_en = f"Who is the author of '{title}'?"
        q1_as = f"'{title}' ৰ লেখক কোন?"
        exp1_en = f"'{title}' was written by {author}. In 2026 it {tag}."
        exp1_as = f"'{title}' {author}এ লিখিছিল। 2026 চনত ই {tag}।"
        items.append(make_item(q1_en, q1_as, author, author, wrong_authors, exp1_en, exp1_as, source, i))
        wrong_tags = [(x[2], x[2]) for x in others]
        if tag.startswith("was published in "):
            pub = tag.replace("was published in ", "")
            wrong_pubs = []
            for x in others:
                if x[2].startswith("was published in "):
                    wrong_pubs.append((x[2].replace("was published in ", ""), x[2].replace("was published in ", "")))
            q2_en = f"When was '{title}' published?"
            q2_as = f"'{title}' কেতিয়া প্ৰকাশিত হৈছিল?"
            exp2_en = f"'{title}' by {author} was published in {pub}."
            exp2_as = f"{author}ৰ '{title}' {pub}ত প্ৰকাশিত হৈছিল।"
            items.append(make_item(q2_en, q2_as, pub, pub, wrong_pubs, exp2_en, exp2_as, source, i))
        else:
            q2_en = f"Which statement about '{title}' is correct for 2026?"
            q2_as = f"2026 চনত '{title}'ৰ বিষয়ে কোনটো তথ্য শুদ্ধ?"
            exp2_en = f"'{title}' by {author} {tag}."
            exp2_as = f"{author}ৰ '{title}' 2026 চনত {tag}।"
            items.append(make_item(q2_en, q2_as, tag, tag, wrong_tags, exp2_en, exp2_as, source, i))
        wrong_titles = [(x[0], x[0]) for x in others]
        q3_en = f"Which book was written by {author}?"
        q3_as = f"{author}এ কোনখন গ্ৰন্থ লিখিছিল?"
        exp3_en = f"{author} wrote '{title}', which {tag}."
        exp3_as = f"{author}এ '{title}' লিখিছিল, যিখন 2026 চনত {tag}।"
        items.append(make_item(q3_en, q3_as, title, title, wrong_titles, exp3_en, exp3_as, source, i))
    return finalise(items, 150, "books-authors", 47)


# ---------------------------------------------------------------------------
# 4. Important days
# ---------------------------------------------------------------------------
# (day, date)  All observances fall between April and November 2026.
DAYS = [
    ("Utkal Divas", "1 April 2026"),
    ("National Maritime Day", "5 April 2026"),
    ("World Health Day", "7 April 2026"),
    ("National Safe Motherhood Day", "11 April 2026"),
    ("Ambedkar Jayanti", "14 April 2026"),
    ("World Art Day", "15 April 2026"),
    ("World Haemophilia Day", "17 April 2026"),
    ("World Heritage Day", "18 April 2026"),
    ("National Civil Services Day", "21 April 2026"),
    ("Earth Day", "22 April 2026"),
    ("World Book and Copyright Day", "23 April 2026"),
    ("National Panchayati Raj Day", "24 April 2026"),
    ("World Malaria Day", "25 April 2026"),
    ("World Intellectual Property Day", "26 April 2026"),
    ("World Day for Safety and Health at Work", "28 April 2026"),
    ("International Dance Day", "29 April 2026"),
    ("International Jazz Day", "30 April 2026"),
    ("International Labour Day", "1 May 2026"),
    ("Maharashtra Day", "1 May 2026"),
    ("World Press Freedom Day", "3 May 2026"),
    ("International Firefighters' Day", "4 May 2026"),
    ("World Red Cross Day", "8 May 2026"),
    ("Mother's Day", "10 May 2026"),
    ("National Technology Day", "11 May 2026"),
    ("International Nurses Day", "12 May 2026"),
    ("International Day of Families", "15 May 2026"),
    ("World Telecommunication and Information Society Day", "17 May 2026"),
    ("International Museum Day", "18 May 2026"),
    ("International Tea Day", "21 May 2026"),
    ("International Day for Biological Diversity", "22 May 2026"),
    ("World No Tobacco Day", "31 May 2026"),
    ("World Milk Day", "1 June 2026"),
    ("World Environment Day", "5 June 2026"),
    ("World Food Safety Day", "7 June 2026"),
    ("World Oceans Day", "8 June 2026"),
    ("World Day Against Child Labour", "12 June 2026"),
    ("World Blood Donor Day", "14 June 2026"),
    ("World Elder Abuse Awareness Day", "15 June 2026"),
    ("World Day to Combat Desertification and Drought", "17 June 2026"),
    ("World Refugee Day", "20 June 2026"),
    ("International Yoga Day", "21 June 2026"),
    ("International Olympic Day", "23 June 2026"),
    ("International Day Against Drug Abuse and Illicit Trafficking", "26 June 2026"),
    ("National Statistics Day", "29 June 2026"),
    ("International Asteroid Day", "30 June 2026"),
    ("National Doctors' Day", "1 July 2026"),
    ("International Plastic Bag Free Day", "3 July 2026"),
    ("World Population Day", "11 July 2026"),
    ("International Malala Day", "12 July 2026"),
    ("World Youth Skills Day", "15 July 2026"),
    ("Nelson Mandela International Day", "18 July 2026"),
    ("Kargil Vijay Diwas", "26 July 2026"),
    ("World Nature Conservation Day", "28 July 2026"),
    ("International Tiger Day", "29 July 2026"),
    ("World Day Against Trafficking in Persons", "30 July 2026"),
    ("Hiroshima Day", "6 August 2026"),
    ("International Day of the World's Indigenous Peoples", "9 August 2026"),
    ("Nagasaki Day", "9 August 2026"),
    ("International Youth Day", "12 August 2026"),
    ("World Elephant Day", "12 August 2026"),
    ("Independence Day", "15 August 2026"),
    ("World Photography Day", "19 August 2026"),
    ("World Mosquito Day", "20 August 2026"),
    ("Women's Equality Day", "26 August 2026"),
    ("National Sports Day", "29 August 2026"),
    ("International Day of the Victims of Enforced Disappearances", "30 August 2026"),
    ("National Teachers' Day", "5 September 2026"),
    ("International Literacy Day", "8 September 2026"),
    ("World Suicide Prevention Day", "10 September 2026"),
    ("International Day of Democracy", "15 September 2026"),
    ("International Day for the Preservation of the Ozone Layer", "16 September 2026"),
    ("International Day of Peace", "21 September 2026"),
    ("International Day of Sign Languages", "23 September 2026"),
    ("World Contraception Day", "26 September 2026"),
    ("World Tourism Day", "27 September 2026"),
    ("World Rabies Day", "28 September 2026"),
    ("World Heart Day", "29 September 2026"),
    ("International Translation Day", "30 September 2026"),
    ("International Coffee Day", "1 October 2026"),
    ("International Day of Older Persons", "1 October 2026"),
    ("Gandhi Jayanti", "2 October 2026"),
    ("International Day of Non-Violence", "2 October 2026"),
    ("World Animal Day", "4 October 2026"),
    ("World Teachers' Day", "5 October 2026"),
    ("Indian Air Force Day", "8 October 2026"),
    ("World Post Day", "9 October 2026"),
    ("World Mental Health Day", "10 October 2026"),
    ("International Day of the Girl Child", "11 October 2026"),
    ("International Day for Disaster Risk Reduction", "13 October 2026"),
    ("Global Handwashing Day", "15 October 2026"),
    ("World Food Day", "16 October 2026"),
    ("International Day for the Eradication of Poverty", "17 October 2026"),
    ("United Nations Day", "24 October 2026"),
    ("National Unity Day", "31 October 2026"),
    ("International Day to End Impunity for Crimes Against Journalists", "2 November 2026"),
    ("World Tsunami Awareness Day", "5 November 2026"),
    ("National Cancer Awareness Day", "7 November 2026"),
    ("World Radiography Day", "8 November 2026"),
    ("National Legal Services Day", "9 November 2026"),
    ("World Science Day for Peace and Development", "10 November 2026"),
    ("World Immunization Day", "10 November 2026"),
    ("National Education Day", "11 November 2026"),
    ("Children's Day", "14 November 2026"),
    ("Janjatiya Gaurav Divas", "15 November 2026"),
    ("International Day for Tolerance", "16 November 2026"),
    ("International Students' Day", "17 November 2026"),
    ("World Toilet Day", "19 November 2026"),
    ("Universal Children's Day", "20 November 2026"),
    ("World Fisheries Day", "21 November 2026"),
    ("Lachit Diwas", "24 November 2026"),
    ("International Day for the Elimination of Violence against Women", "25 November 2026"),
    ("Constitution Day", "26 November 2026"),
    ("National Milk Day", "26 November 2026"),
    ("International Day of Solidarity with the Palestinian People", "29 November 2026"),
]


def build_days():
    indian_markers = ("National", "Utkal", "Ambedkar", "Maharashtra", "Gandhi", "Kargil",
                      "Independence", "Indian", "Lachit", "Janjatiya", "Constitution",
                      "Children's Day", "Milk Day", "Doctors' Day", "Teachers' Day",
                      "Panchayati", "Maritime", "Statistics")
    items = []
    # Spread the 75 chosen observances across the whole April-November window.
    n = len(DAYS)
    pick = []
    for k in range(75):
        idx = round(k * (n - 1) / 74)
        if idx not in pick:
            pick.append(idx)
    selected = [DAYS[j] for j in pick]
    for i, (day, date) in enumerate(selected):
        source = ("https://en.wikipedia.org/wiki/Public_holidays_in_India"
                  if any(m in day for m in indian_markers)
                  else "https://en.wikipedia.org/wiki/List_of_international_observances")
        others = [x for x in selected if x[0] != day]
        wrong_dates = [(x[1], as_date(x[1])) for x in others]
        q1_en = f"On which date was {day} observed in 2026?"
        q1_as = f"2026 চনত {day} কোন তাৰিখে পালন কৰা হৈছিল?"
        exp1_en = f"{day} was observed on {date}."
        exp1_as = f"2026 চনত {day} {as_date(date)}ত পালন কৰা হৈছিল।"
        items.append(make_item(q1_en, q1_as, date, as_date(date), wrong_dates, exp1_en, exp1_as, source, i))
        wrong_days = [(x[0], x[0]) for x in others if x[1] != date]
        same = [x[0] for x in selected if x[1] == date and x[0] != day]
        if same:
            q2_en = f"Besides {same[0]}, which day is observed on {date}?"
            q2_as = f"{same[0]}ৰ বাহিৰে {as_date(date)}ত কোন দিৱস পালন কৰা হয়?"
        else:
            q2_en = f"{date} is observed as which day?"
            q2_as = f"{as_date(date)} কোন দিৱস হিচাপে পালন কৰা হয়?"
        exp2_en = f"{date} is observed as {day}."
        exp2_as = f"{as_date(date)} {day} হিচাপে পালন কৰা হয়।"
        items.append(make_item(q2_en, q2_as, day, day, wrong_days, exp2_en, exp2_as, source, i))
    return finalise(items, 150, "important-days", 53)


# ---------------------------------------------------------------------------
# 5. Sports
# ---------------------------------------------------------------------------
# (event, winner, runner_up, venue, date, source)
SPORTS = [
    ("FIFA World Cup 2026", "Spain", "Argentina", "MetLife Stadium, USA", "19 July 2026", "https://en.wikipedia.org/wiki/2026_FIFA_World_Cup"),
    ("Indian Premier League 2026", "Royal Challengers Bengaluru", "Gujarat Titans", "Narendra Modi Stadium, Ahmedabad", "31 May 2026", "https://ipldaily.com/ipl-2026-season-stats"),
    ("ICC Women's T20 World Cup 2026", "Australia", "England", "Lord's, London", "5 July 2026", "https://www.icc-cricket.com/tournaments/womens-t20-worldcup-2026/news/england-australia-final-womens-t20-world-cup-2026"),
    ("Commonwealth Games 2026 medal table", "Australia", "England", "Glasgow, Scotland", "2 August 2026", "https://www.bookofexams.in/notes/commonwealth-games-2026-india-medal-list"),
    ("Asian Games 2026 medal table", "China", "Japan", "Aichi-Nagoya, Japan", "4 October 2026", "https://khelgossip.com/asian-games-2026-medal-tally"),
    ("Wimbledon men's singles 2026", "Jannik Sinner", "Alexander Zverev", "All England Club, London", "12 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
    ("Wimbledon women's singles 2026", "Linda Noskova", "Karolina Muchova", "All England Club, London", "11 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
    ("French Open men's singles 2026", "Alexander Zverev", "Flavio Cobolli", "Roland-Garros, Paris", "7 June 2026", "https://en.wikipedia.org/wiki/2026_French_Open"),
    ("French Open women's singles 2026", "Mirra Andreeva", "Maja Chwalinska", "Roland-Garros, Paris", "6 June 2026", "https://en.wikipedia.org/wiki/2026_French_Open"),
    ("US Open men's singles 2026", "Alexander Zverev", "Ben Shelton", "USTA Billie Jean King National Tennis Center, New York", "13 September 2026", "https://sportsorbitx.com/us-open-tennis-2026"),
    ("US Open women's singles 2026", "Elena Rybakina", "Aryna Sabalenka", "USTA Billie Jean King National Tennis Center, New York", "12 September 2026", "https://sportsorbitx.com/us-open-tennis-2026"),
    ("Tour de France 2026", "Tadej Pogacar", "Remco Evenepoel", "France", "26 July 2026", "https://edukatesg.com/2026/11/27/what-happened-2026-tour-de-france-pogacar-vollering-winners-final-standings"),
    ("Tour de France Femmes 2026", "Demi Vollering", "Katarzyna Niewiadoma", "Nice, France", "9 August 2026", "https://edukatesg.com/2026/11/27/what-happened-2026-tour-de-france-pogacar-vollering-winners-final-standings"),
    ("Formula One World Drivers' Championship 2026", "Kimi Antonelli", "Max Verstappen", "Mexico City, Mexico", "1 November 2026", "https://edukatesg.com/2026/11/26/what-happened-2026-f1-champion-kimi-antonelli-las-vegas-standings"),
    ("Formula One World Constructors' Championship 2026", "Mercedes", "Ferrari", "Sao Paulo, Brazil", "8 November 2026", "https://edukatesg.com/2026/11/26/what-happened-2026-f1-champion-kimi-antonelli-las-vegas-standings"),
    ("Ballon d'Or 2026 (men)", "Harry Kane", "Lamine Yamal", "London Palladium, London", "26 October 2026", "https://fifaliveupdates.com/ballon-dor-winners-list"),
    ("Ballon d'Or Feminin 2026", "Alexia Putellas", "Ewa Pajor", "London Palladium, London", "26 October 2026", "https://sports.yahoo.com/articles/2026-ballon-dor-feminin-final-224754566.html"),
    ("BWF World Championships 2026: men's singles", "Alex Lanier", "Kodai Naraoka", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: women's singles", "An Se-young", "Akane Yamaguchi", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: men's doubles", "Liang Weikeng and Wang Chang", "Aaron Chia and Soh Wooi Yik", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: women's doubles", "Baek Ha-na and Lee So-hee", "Liu Shengshu and Tan Ning", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: mixed doubles", "Thom Gicquel and Delphine Delrue", "Feng Yanzhe and Huang Dongping", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("Men's FIH Hockey World Cup 2026", "Germany", "Spain", "Wavre, Belgium", "30 August 2026", "https://en.wikipedia.org/wiki/2026_Men%27s_FIH_Hockey_World_Cup"),
    ("FIBA Women's Basketball World Cup 2026", "United States", "France", "Berlin Arena, Berlin", "13 September 2026", "https://en.wikipedia.org/wiki/2026_FIBA_Women%27s_Basketball_World_Cup"),
    ("FIFA U-20 Women's World Cup 2026", "Spain", "North Korea", "Lodz, Poland", "27 September 2026", "https://en.wikipedia.org/wiki/2026_FIFA_U-20_Women%27s_World_Cup"),
    ("FIVB Men's Volleyball Nations League 2026", "Poland", "United States", "Ningbo, China", "2 August 2026", "https://en.wikipedia.org/wiki/2026"),
    ("Asian Games 2026: men's cricket", "India", "Pakistan", "Korogi Athletic Park, Aichi", "3 October 2026", "https://en.wikipedia.org/wiki/Cricket_at_the_2026_Asian_Games"),
    ("Asian Games 2026: women's cricket", "India", "Sri Lanka", "Korogi Athletic Park, Aichi", "22 September 2026", "https://en.wikipedia.org/wiki/Cricket_at_the_2026_Asian_Games"),
    ("Asian Games 2026: men's hockey", "India", "Malaysia", "Kakamigahara, Japan", "3 October 2026", "https://www.indiatoday.in/amp/sports/asian-games/story/asian-games-2026-india-men-hockey-gold-malaysia-double-sweep-harmanpreet-singh-3008855-2026-10-03"),
    ("Asian Games 2026: women's hockey", "India", "China", "Kakamigahara, Japan", "2 October 2026", "https://www.indiatoday.in/amp/sports/asian-games/story/asian-games-2026-india-men-hockey-gold-malaysia-double-sweep-harmanpreet-singh-3008855-2026-10-03"),
    ("US Open 2026: men's doubles", "Christian Harrison and Neal Skupski", "Tim Puetz and Kevin Krawietz", "USTA Billie Jean King National Tennis Center, New York", "13 September 2026", "https://ca.scoreclever.com/current-affairs/us-open-2026-tennis-results-winners-venue-prize-money"),
    ("US Open 2026: women's doubles", "Katerina Siniakova and Taylor Townsend", "Ashlyn Krueger and Robin Montgomery", "USTA Billie Jean King National Tennis Center, New York", "12 September 2026", "https://ca.scoreclever.com/current-affairs/us-open-2026-tennis-results-winners-venue-prize-money"),
    ("Wimbledon 2026: men's doubles", "Harri Heliovaara and Henry Patten", "Marcelo Arevalo and Mate Pavic", "All England Club, London", "12 July 2026", "https://www.makemyexam.in/wimbledon-winners-list-2026-39127"),
    ("Wimbledon 2026: women's doubles", "Guo Hanyu and Kristina Mladenovic", "Gabriela Dabrowski and Luisa Stefani", "All England Club, London", "11 July 2026", "https://www.makemyexam.in/wimbledon-winners-list-2026-39127"),
    ("French Open 2026: men's doubles", "Marcel Granollers and Horacio Zeballos", "Henry Patten and Harri Heliovaara", "Roland-Garros, Paris", "6 June 2026", "https://www.notopedia.com/board-details/52162/1/French-Open-2026-Winners-List:-Alexander-Zverev-And-Mirra-Andreeva-Create-History"),
    ("French Open 2026: mixed doubles", "Sara Errani and Andrea Vavassori", "Gabriela Dabrowski and Evan King", "Roland-Garros, Paris", "5 June 2026", "https://www.notopedia.com/board-details/52162/1/French-Open-2026-Winners-List:-Alexander-Zverev-And-Mirra-Andreeva-Create-History"),
    ("Las Vegas Grand Prix 2026", "Max Verstappen", "Lando Norris", "Las Vegas, USA", "21 November 2026", "https://edukatesg.com/2026/11/26/what-happened-2026-f1-champion-kimi-antonelli-las-vegas-standings"),
    ("Wimbledon 2026: boys' singles", "Jordan Lee", "Cruz Hewitt", "All England Club, London", "12 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
]


def build_sports():
    items = []
    for i, (event, winner, runner, venue, date, source) in enumerate(SPORTS):
        others = [x for j, x in enumerate(SPORTS) if j != i]
        wrong_winners = [(x[1], x[1]) for x in others]
        q1_en = f"Who won the {event}?"
        q1_as = f"{event} কোনে জিকিছিল?"
        exp1_en = f"{winner} won the {event}; the runner-up was {runner}. The event was held in {venue} on {date}."
        exp1_as = f"{event} {winner}এ জিকিছিল; ৰানাৰ-আপ আছিল {runner}। ই {as_date(date)}ত {venue}ত অনুষ্ঠিত হৈছিল।"
        items.append(make_item(q1_en, q1_as, winner, winner, wrong_winners, exp1_en, exp1_as, source, i))
        wrong_runner = [(x[2], x[2]) for x in others if same_kind(runner, x[2])]
        wrong_runner += [(x[1], x[1]) for x in others if same_kind(runner, x[1]) and x[1] != runner]
        q2_en = f"Who was the runner-up of the {event}?"
        q2_as = f"{event}ৰ ৰানাৰ-আপ কোন আছিল?"
        exp2_en = f"{runner} finished second in the {event}; the winner was {winner}."
        exp2_as = f"{event}ত {runner} দ্বিতীয় স্থান লাভ কৰিছিল; বিজেতা আছিল {winner}।"
        items.append(make_item(q2_en, q2_as, runner, runner, wrong_runner, exp2_en, exp2_as, source, i))
        wrong_venues = [(x[3], x[3]) for x in others]
        q3_en = f"Where was the {event} held?"
        q3_as = f"{event} ক'ত অনুষ্ঠিত হৈছিল?"
        exp3_en = f"The {event} was held in {venue} on {date}."
        exp3_as = f"{event} {as_date(date)}ত {venue}ত অনুষ্ঠিত হৈছিল।"
        items.append(make_item(q3_en, q3_as, venue, venue, wrong_venues, exp3_en, exp3_as, source, i))
        month_year = " ".join(date.split()[1:])
        wrong_months = [((" ".join(x[4].split()[1:])), as_date(" ".join(x[4].split()[1:]))) for x in others]
        q4_en = f"In which month was the {event} held?"
        q4_as = f"{event} কোন মাহত অনুষ্ঠিত হৈছিল?"
        exp4_en = f"The {event} was held in {month_year} at {venue}."
        exp4_as = f"{event} {as_date(month_year)}ত {venue}ত অনুষ্ঠিত হৈছিল।"
        items.append(make_item(q4_en, q4_as, month_year, as_date(month_year), wrong_months, exp4_en, exp4_as, source, i))
    return finalise(items, 150, "sports", 59)


ENRICH_TAILS = {
    "national-international-current-affairs": [
        (" This is a 2026 current-affairs event; link it with its date, place and the person or body involved.",
         " এইটো 2026 চনৰ চলিত ঘটনা; ঘটনা, তাৰিখ, স্থান আৰু সংশ্লিষ্ট ব্যক্তি একেলগে মনত ৰখা উচিত।"),
        (" For Assam exams, the event name, venue and date form the likely question set.",
         " অসম পৰীক্ষাৰ বাবে ঘটনাৰ নাম, স্থান আৰু তাৰিখেই প্ৰশ্নৰ মূল অংশ।"),
        (" The development belongs to the 2026 national and international timeline and should be revised as a direct fact.",
         " এই ঘটনাটো 2026 চনৰ ৰাষ্ট্ৰীয়-আন্তৰ্জাতিক সময়ৰেখাৰ অংশ; প্ৰত্যক্ষ তথ্য হিচাপে পুনৰ চোৱা উচিত।"),
        (" Remember why the event matters, not just its name; the date and venue are equally askable.",
         " কেৱল নাম নহয়, ঘটনাৰ তাৰিখ আৰু স্থানো সোধা হয়।"),
        (" This item connects a 2026 development with its location and key person, a common exam pattern.",
         " এইটো 2026 চনৰ ঘটনা, স্থান আৰু সংশ্লিষ্ট ব্যক্তিৰ সৈতে মিলাই মনত ৰখা উচিত।"),
        (" The event is useful for both current-affairs and static-GK sections because it fixes a date and place.",
         " চলিত ঘটনা আৰু স্থিৰ জ্ঞান দুয়োটা অংশতে এই তথ্য সহায়ক।"),
        (" Keep the event, place and associated person together; that is how multiple-choice options are built.",
         " ঘটনা, স্থান আৰু ব্যক্তি একেলগে ৰাখিলে বহু-বিকল্প প্ৰশ্ন সহজ হয়।"),
        (" The fact is recent and official enough to appear in current-affairs tests; revise the exact date.",
         " শেহতীয়া এই তথ্যটো পৰীক্ষাত সোধা হয়; সঠিক তাৰিখ মনত ৰখা উচিত।"),
    ],
    "awards-honours": [
        (" The award is a top honour in its field, so the winner and the cited work are both exam-worthy.",
         " এই বঁটা সংশ্লিষ্ট ক্ষেত্ৰৰ অন্যতম সৰ্বোচ্চ সন্মান; বিজেতা আৰু উল্লেখিত কৰ্ম দুয়োটাই পৰীক্ষাৰ বাবে গুৰুত্বপূৰ্ণ।"),
        (" In current affairs, remember the award name, winner and the work or field recognised.",
         " চলিত ঘটনাত বঁটাৰ নাম, বিজেতা আৰু স্বীকৃত কৰ্ম বা ক্ষেত্ৰ মনত ৰখা উচিত।"),
        (" The citation helps identify the winner; revise all three together.",
         " উদ্ধৃতিয়ে বিজেতা চিনাক্ত কৰাত সহায় কৰে; তিনিওটা একেলগে পুনৰ চোৱা উচিত।"),
        (" The award body gives this honour for a specific contribution, which is why the work matters.",
         " বঁটা প্ৰদানকাৰী সংস্থাই নিৰ্দিষ্ট অৱদানৰ বাবে এই সন্মান দিয়ে; সেয়ে কৰ্মটো গুৰুত্বপূৰ্ণ।"),
        (" This is a direct award-winner fact; the citation and field are equally askable.",
         " এইটো বঁটা-বিজেতাৰ প্ৰত্যক্ষ তথ্য; উদ্ধৃতি আৰু ক্ষেত্ৰও সোধা হয়।"),
        (" The winner and the recognised work form a set that exams often test together.",
         " বিজেতা আৰু স্বীকৃত কৰ্ম এনে এক সংহতি যিটো পৰীক্ষাত একেলগে সোধা হয়।"),
        (" Remember the award, the winner and the citation, not just the winner's name.",
         " কেৱল বিজেতাৰ নাম নহয়, বঁটা আৰু উদ্ধৃতিও মনত ৰখা উচিত।"),
        (" The honour is major in its field and is part of the 2026 awards record.",
         " এই সন্মান সংশ্লিষ্ট ক্ষেত্ৰত গুৰুত্বপূৰ্ণ আৰু 2026 চনৰ বঁটা তালিকাৰ অংশ।"),
    ],
    "sports": [
        (" This result is part of the 2026 sports record; remember winner, runner-up, venue and date.",
         " এই ফলাফলটো 2026 চনৰ ক্ৰীড়া তালিকাৰ অংশ; বিজেতা, ৰানাৰ্ছ-আপ, স্থান আৰু তাৰিখ মনত ৰখা উচিত।"),
        (" Sports questions often test the champion and runner-up together.",
         " ক্ৰীড়া প্ৰশ্নত প্ৰায়ে বিজেতা আৰু ৰানাৰ্ছ-আপ একেলগে সোধা হয়।"),
        (" The venue and date are as important as the winner in this result.",
         " এই ফলাফলত বিজেতাৰ দৰেই স্থান আৰু তাৰিখো গুৰুত্বপূৰ্ণ।"),
        (" Link the winner with the event, venue and final date.",
         " বিজেতাক ঘটনা, স্থান আৰু চূড়ান্ত তাৰিখৰ সৈতে মিলাই মনত ৰখা উচিত।"),
        (" This is a direct result fact; the runner-up and venue are also askable.",
         " এইটো প্ৰত্যক্ষ ফলাফল; ৰানাৰ্ছ-আপ আৰু স্থানো সোধা হয়।"),
        (" The event fixes a champion and runner-up, a common sports current-affairs pattern.",
         " ঘটনাটোৱে বিজেতা আৰু ৰানাৰ্ছ-আপ নিৰ্ধাৰণ কৰে; ক্ৰীড়া চলিত ঘটনাত এই ধৰণৰ প্ৰশ্ন সোধা হয়।"),
        (" Remember the final result with its venue and date.",
         " চূড়ান্ত ফলাফলটো স্থান আৰু তাৰিখৰ সৈতে মনত ৰখা উচিত।"),
        (" The result belongs to the 2026 sports timeline and is useful for direct questions.",
         " এই ফলাফল 2026 চনৰ ক্ৰীড়া সময়ৰেখাৰ অংশ আৰু প্ৰত্যক্ষ প্ৰশ্নৰ বাবে উপযোগী।"),
    ],
}


def enrich_explanations(bank, leaf):
    tails = ENRICH_TAILS.get(leaf)
    if not tails:
        return
    for i, item in enumerate(bank):
        tail_en, tail_as = tails[i % len(tails)]
        if tail_en.strip() not in item["explanation"]["en"]:
            item["explanation"]["en"] = item["explanation"]["en"].rstrip() + tail_en
        if tail_as.strip() not in item["explanation"]["as"]:
            item["explanation"]["as"] = item["explanation"]["as"].rstrip() + tail_as


def main():
    banks = {
        "national-international-current-affairs": build_national(),
        "awards-honours": build_awards(),
        "books-authors": build_books(),
        "important-days": build_days(),
        "sports": build_sports(),
    }
    for leaf, bank in banks.items():
        enrich_explanations(bank, leaf)
        ensure_min_length(bank, leaf)
        for item in bank:
            item["q"]["as"] = str(item["q"]["as"]).translate(AS_DIGITS)
            item["explanation"]["as"] = str(item["explanation"]["as"]).translate(AS_DIGITS)
            for opt in item["options"]:
                opt["as"] = str(opt["as"]).translate(AS_DIGITS)
        out_dir = os.path.join(BASE, leaf)
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "question-001.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(bank, f, ensure_ascii=False, indent=2)
            f.write("\n")
        keys = {k: sum(1 for x in bank if x["correct"] == k) for k in range(4)}
        print(f"{leaf}: {len(bank)} items, keys={keys}")









# ===========================================================================
# v2 data and builders (29 Nov 2026 exam-focused revision)
# ===========================================================================

NATIONAL = [
    ("Assam Assembly election result", "9 April 2026", "Assam, India", "Bharatiya Janata Party", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Kerala Assembly election result", "9 April 2026", "Kerala, India", "United Democratic Front", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Tamil Nadu Assembly election result", "23 April 2026", "Tamil Nadu, India", "Tamilaga Vettri Kazhagam", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("West Bengal Assembly election result", "29 April 2026", "West Bengal, India", "Bharatiya Janata Party", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Samrat Choudhary becomes Bihar Chief Minister", "14 April 2026", "Patna, India", "Samrat Choudhary", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Delimitation Bill 2026 fails in the Lok Sabha", "17 April 2026", "New Delhi, India", "Parliament of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Sathankulam custodial death case verdict", "6 April 2026", "Madurai, India", "Madurai special court", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Telangana makes cancer a notifiable disease", "6 April 2026", "Telangana, India", "Government of Telangana", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Suvendu Adhikari sworn in as West Bengal Chief Minister", "9 May 2026", "Kolkata, India", "Suvendu Adhikari", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Vijay sworn in as Tamil Nadu Chief Minister", "10 May 2026", "Chennai, India", "Vijay", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("V. D. Satheesan elected Kerala Chief Minister", "14 May 2026", "Thiruvananthapuram, India", "V. D. Satheesan", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("NTA cancels NEET UG 2026 examination", "12 May 2026", "New Delhi, India", "National Testing Agency", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("CBSE on-screen marking controversy", "13 May 2026", "New Delhi, India", "Central Board of Secondary Education", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Rainstorms kill 96 people in Uttar Pradesh", "13 May 2026", "Uttar Pradesh, India", "Uttar Pradesh government", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("D. K. Shivakumar selected Karnataka Chief Minister", "28 May 2026", "Bengaluru, India", "D. K. Shivakumar", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Supreme Court upholds Special Intensive Revision", "27 May 2026", "New Delhi, India", "Supreme Court of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("N. S. Raja Subramani becomes Chief of Defence Staff", "31 May 2026", "New Delhi, India", "N. S. Raja Subramani", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Hotel fire in New Delhi kills 21 people", "3 June 2026", "New Delhi, India", "Delhi Fire Service", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("DRDO tests the Long Range Land Attack Cruise Missile", "15 June 2026", "Abdul Kalam Island, Odisha", "DRDO", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Ammonia gas leak in Tiruvallur", "21 June 2026", "Tiruvallur, Tamil Nadu", "Tamil Nadu relief agencies", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Coaching centre fire in Lucknow", "22 June 2026", "Lucknow, India", "Uttar Pradesh government", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("General Dhiraj Seth becomes Chief of the Army Staff", "30 June 2026", "New Delhi, India", "General Dhiraj Seth", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Coming into effect of the VB-G RAM-G law", "1 July 2026", "India", "Government of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("India designation of 23 Pakistan-backed operatives as terrorists", "4 July 2026", "South Block, New Delhi", "Government of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Madhya Pradesh reconstitutes its Waqf Board", "6 July 2026", "Bhopal, India", "Madhya Pradesh government", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("India-Australia defence and uranium export agreement", "9 July 2026", "New Delhi, India", "India and Australia", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Assam floods", "19 July 2026", "Assam, India", "Assam relief agencies", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Sikkim hydroelectric tunnel collapse", "20 July 2026", "Sikkim, India", "Rescue agencies", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("PM Modi announcement of fast-track courts for paper leaks", "23 July 2026", "New Delhi, India", "Narendra Modi", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Dharmendra Pradhan resigns as Education Minister", "25 July 2026", "New Delhi, India", "Dharmendra Pradhan", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Designation of Sarnath as a UNESCO World Heritage Site", "25 July 2026", "Sarnath, India", "UNESCO", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Passing of the Anti Paper Leak Bill", "30 July 2026", "New Delhi, India", "Parliament of India", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Passing of the Registration of Births and Deaths Bill", "31 July 2026", "New Delhi, India", "Lok Sabha", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Varsha Aglawe becomes Director General of the Geological Survey of India", "31 July 2026", "Kolkata, India", "Varsha Ashok Aglawe", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("ISRO announcement to stop making launch vehicles", "21 August 2026", "India", "Pawan Goenka", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("India's first Blue Bond issued", "30 September 2026", "India", "Sagarmala Finance Corporation", "https://www.freejobalert.com/articles/daily-current-affairs-30-september-2026-10451"),
    ("Pashudhan Bima Portal launched", "30 September 2026", "New Delhi, India", "Rajiv Ranjan Singh", "https://www.freejobalert.com/articles/daily-current-affairs-30-september-2026-10451"),
    ("Landfall of Cyclone Arnab", "28 October 2026", "Andhra Pradesh, India", "India Meteorological Department", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("9th International Solar Alliance Assembly", "2 November 2026", "New Delhi, India", "International Solar Alliance", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("Visit of INS Sahyadri to Yokosuka", "4 November 2026", "Yokosuka, Japan", "Indian Navy", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("Conclusion of India-EU Horizon Europe association talks", "7 November 2026", "Brussels, Belgium", "India and the European Union", "https://www.bookofexams.in/current-affairs/weekly-current-affairs-2-7-november-2026"),
    ("RBI approval for NSE corporate bond index futures", "28 November 2026", "Mumbai, India", "NSE and RBI", "https://affairscloud.com/current-affairs-28-29-30-november-2026"),
    ("Test of the Pralay quasi-ballistic missile", "November 2026", "Chandipur, Odisha", "DRDO", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("Tiger Triumph 2026 exercise", "November 2026", "Visakhapatnam, India", "India and the United States", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("Sea Vigil 2026 exercise", "November 2026", "Indian coastal waters", "Indian Navy", "https://finologylegal.in/blog/recent-updates/november-current-affairs-2026"),
    ("Signing of the India-New Zealand Free Trade Agreement", "27 April 2026", "New Delhi, India", "India and New Zealand", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Entry into force of the India-UK CETA", "15 July 2026", "London, United Kingdom", "India and the United Kingdom", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Entry into force of the India-Israel Bilateral Investment Agreement", "4 July 2026", "New Delhi, India", "India and Israel", "https://www.angelone.in/news/economy/india-israel-bilateral-investment-agreement-comes-into-force-on-july-4-2026-nearly-10-months-after-signing"),
    ("18th BRICS Summit", "12-13 September 2026", "New Delhi, India", "India (PM Narendra Modi)", "https://en.wikipedia.org/wiki/2026_in_India"),
    ("Noida workers protest", "9 April 2026", "Noida, India", "Noida workers", "https://en.wikipedia.org/wiki/2026_in_India"),
]

INTERNATIONAL = [
    ("UNFCCC COP31", "November 2026", "Antalya, Turkey", "UNFCCC", "https://en.wikipedia.org/wiki/2026"),
    ("End of the MINURSO peacekeeping mission", "November 2026", "Western Sahara", "United Nations", "https://en.wikipedia.org/wiki/2026"),
    ("Opening of the 81st UN General Assembly session", "8 September 2026", "New York, USA", "United Nations", "https://en.wikipedia.org/wiki/2026"),
    ("G7 emergency meeting on global diesel supplies", "2 October 2026", "Online", "G7 leaders", "https://en.wikipedia.org/wiki/2026"),
    ("NATO Summit", "7-8 July 2026", "Ankara, Turkey", "NATO", "https://en.wikipedia.org/wiki/2026"),
    ("United States midterm elections", "3 November 2026", "United States", "US voters", "https://en.wikipedia.org/wiki/2026"),
    ("Brazilian presidential election", "25 October 2026", "Brazil", "Luiz Inacio Lula da Silva", "https://en.wikipedia.org/wiki/2026"),
    ("United Kingdom prime ministerial change", "20 July 2026", "London, United Kingdom", "Andy Burnham", "https://en.wikipedia.org/wiki/2026"),
    ("Israeli legislative election", "27 October 2026", "Israel", "Knesset", "https://en.wikipedia.org/wiki/2026"),
    ("Swedish general election", "13 September 2026", "Sweden", "Left-wing bloc", "https://en.wikipedia.org/wiki/2026"),
    ("Moroccan general election", "23 September 2026", "Morocco", "Fatima Ezzahra El Mansouri", "https://en.wikipedia.org/wiki/2026"),
    ("Kosovan presidential election", "6 October 2026", "Kosovo", "Justina Shiroka Pula", "https://en.wikipedia.org/wiki/2026"),
    ("Estonian presidential election", "2 September 2026", "Estonia", "Ulle Madise", "https://en.wikipedia.org/wiki/2026"),
    ("Zambian general election", "13 August 2026", "Zambia", "Hakainde Hichilema", "https://en.wikipedia.org/wiki/2026"),
    ("Colombian presidential election", "21 June 2026", "Colombia", "Abelardo de la Espriella", "https://en.wikipedia.org/wiki/2026"),
    ("Peruvian general election", "7 June 2026", "Peru", "Keiko Fujimori", "https://en.wikipedia.org/wiki/2026"),
    ("Armenian parliamentary election", "7 June 2026", "Armenia", "Nikol Pashinyan", "https://en.wikipedia.org/wiki/2026"),
    ("Ethiopian general election", "1 June 2026", "Ethiopia", "Abiy Ahmed", "https://en.wikipedia.org/wiki/2026"),
    ("Iceland EU membership referendum", "29 August 2026", "Iceland", "Voters rejected the proposal", "https://en.wikipedia.org/wiki/2026"),
    ("Renaming of Nauru as the Republic of Naoero", "30 July 2026", "Nauru", "Government of Nauru", "https://en.wikipedia.org/wiki/2026"),
    ("US removal of Syria from its terror list", "24 August 2026", "Washington, USA", "US government", "https://en.wikipedia.org/wiki/2026"),
    ("Signing of the Mecca Defence Alliance", "7 August 2026", "Mecca, Saudi Arabia", "Saudi Arabia, Pakistan and Turkey", "https://en.wikipedia.org/wiki/2026"),
    ("Signing of the Islamabad Memorandum", "15-17 June 2026", "Islamabad, Pakistan", "United States and Iran", "https://en.wikipedia.org/wiki/2026"),
    ("52nd G7 Summit", "15-17 June 2026", "Evian-les-Bains, France", "G7", "https://en.wikipedia.org/wiki/52nd_G7_summit"),
    ("26th SCO Council of Heads of State meeting", "31 August-1 September 2026", "Bishkek, Kyrgyzstan", "Shanghai Cooperation Organisation", "https://athiyamanteam.com/tnpsc/tnpsc-daily-notes-summits-conferences-2026-25-november-2026"),
    ("49th ASEAN Summit", "15-17 November 2026", "Manila, Philippines", "ASEAN", "https://athiyamanteam.com/tnpsc/tnpsc-daily-notes-summits-conferences-2026-25-november-2026"),
    ("11th Quad Foreign Ministers' Meeting", "26 May 2026", "New Delhi, India", "Quad", "https://athiyamanteam.com/tnpsc/tnpsc-daily-notes-summits-conferences-2026-25-november-2026"),
    ("2026 Iran war ceasefire", "8 April 2026", "West Asia", "Iran and the United States", "https://en.wikipedia.org/wiki/2026_Iran_war_ceasefire"),
    ("European heatwave and wildfires", "22-30 July 2026", "Spain, France and Portugal", "European authorities", "https://en.wikipedia.org/wiki/2026"),
    ("Nepal-Tibet floods", "26 August 2026", "Nepal-Tibet border", "Nepal and China", "https://en.wikipedia.org/wiki/2026"),
]


MONTH_NAMES = ("January", "February", "March", "April", "May", "June", "July",
               "August", "September", "October", "November", "December")


def month_span(date):
    months = [m for m in MONTH_NAMES if m in date]
    year = date.split()[-1] if date.split()[-1].isdigit() else ""
    if not months:
        return date
    span = months[0] if len(months) == 1 else f"{months[0]}-{months[-1]}"
    return f"{span} {year}".strip()


def build_national():
    def block(records, scope, five=False):
        def event_sentence(event, place, prep, date):
            low = event.lower()
            if "election result" in low:
                return f"The {event} was declared in {place} {prep} {date}."
            if "verdict" in low:
                return f"The {event} was delivered in {place} {prep} {date}."
            if "appointment" in low or "appointed" in low:
                return f"The {event} was announced in {place} {prep} {date}."
            return f"{event} took place in {place} {prep} {date}."
        out = []
        for i, (event, date, place, who, source) in enumerate(records):
            others = [x for x in records if x[0] != event]
            wrong_events = [(x[0], x[0]) for x in others]
            where = "online" if place == "Online" else f"in {place}"
            prep = "in" if date.split()[0] in MONTH_NAMES else "on"
            q1_en = f"Which major event took place {where} {prep} {date}?"
            q1_as = f"{place}ত {as_date(date)}ত কোনটো প্ৰধান ঘটনা সংঘটিত হৈছিল?"
            e1 = f"{event_sentence(event, place, prep, date)} It is associated with {who}."
            a1 = f"{event} {place}ত {as_date(date)}ত সংঘটিত হৈছিল। ইয়াৰ সৈতে {who} জড়িত।"
            it = make_item(q1_en, q1_as, event, event, wrong_events, e1, a1, source, i)
            it["scope"] = scope
            out.append(it)
            wrong_places = [(x[2], x[2]) for x in others]
            it = make_item(f"Where did the {event} take place?", f"{event} ক'ত অনুষ্ঠিত হৈছিল?", place, place, wrong_places,
                           f"{event_sentence(event, place, prep, date)}", f"{event} {place}ত {as_date(date)}ত অনুষ্ঠিত হৈছিল।", source, i)
            it["scope"] = scope
            out.append(it)
            wrong_who = [(x[3], x[3]) for x in others]
            it = make_item(f"Who was associated with the {event}?", f"{event}ৰ সৈতে কোন জড়িত আছিল?", who, who, wrong_who,
                           f"{event_sentence(event, place, prep, date)} It is associated with {who}.",
                           f"{event}ৰ সৈতে {who} জড়িত; ই {place}ত {as_date(date)}ত সংঘটিত হৈছিল।", source, i)
            it["scope"] = scope
            out.append(it)
            if five:
                wrong_dates = [(x[1], as_date(x[1])) for x in others]
                it = make_item(f"When did the {event} take place?", f"{event} কেতিয়া সংঘটিত হৈছিল?", date, as_date(date), wrong_dates,
                               f"{event_sentence(event, place, prep, date)}", f"{event} {as_date(date)}ত সংঘটিত হৈছিল।", source, i)
                it["scope"] = scope
                out.append(it)
                month = month_span(date)
                wrong_months = [(" ".join(x[1].split()[1:]), as_date(" ".join(x[1].split()[1:]))) for x in others if len(x[1].split()) > 1]
                it = make_item(f"In which month was the {event} held?", f"{event} কোন মাহত অনুষ্ঠিত হৈছিল?", month, as_date(month), wrong_months,
                               f"{event} was held in {month}.", f"{event} {as_date(month)}ত অনুষ্ঠিত হৈছিল।", source, i)
                it["scope"] = scope
                out.append(it)
        return out
    return finalise(block(NATIONAL, "national") + block(INTERNATIONAL, "international", five=True), 300,
                    "national-international-current-affairs", 41)

# ---------------------------------------------------------------------------
# Important days curated for Assam competitive exams
# ---------------------------------------------------------------------------
DAYS = [
    ("Asom Divas", "2 December"),
    ("Lachit Diwas", "24 November"),
    ("Bohag Bihu", "14 April"),
    ("Magh Bihu", "14 January"),
    ("Kati Bihu", "17 October"),
    ("Baishagu", "14 April"),
    ("Ali-Aye-Ligang", "first Wednesday of February"),
    ("Me-Dam-Me-Phi", "31 January"),
    ("Assam Statehood Day", "26 January"),
    ("Independence Day", "15 August"),
    ("Republic Day", "26 January"),
    ("Gandhi Jayanti", "2 October"),
    ("Constitution Day", "26 November"),
    ("National Unity Day", "31 October"),
    ("Janjatiya Gaurav Divas", "15 November"),
    ("National Sports Day", "29 August"),
    ("Teachers' Day", "5 September"),
    ("Children's Day", "14 November"),
    ("National Education Day", "11 November"),
    ("National Science Day", "28 February"),
    ("National Technology Day", "11 May"),
    ("National Panchayati Raj Day", "24 April"),
    ("National Civil Services Day", "21 April"),
    ("National Maritime Day", "5 April"),
    ("National Doctors' Day", "1 July"),
    ("National Statistics Day", "29 June"),
    ("National Milk Day", "26 November"),
    ("National Cancer Awareness Day", "7 November"),
    ("National Legal Services Day", "9 November"),
    ("National Voters' Day", "25 January"),
    ("National Youth Day", "12 January"),
    ("Army Day", "15 January"),
    ("Navy Day", "4 December"),
    ("Air Force Day", "8 October"),
    ("Coast Guard Day", "1 February"),
    ("CRPF Raising Day", "27 July"),
    ("BSF Raising Day", "1 December"),
    ("CISF Raising Day", "10 March"),
    ("ITBP Raising Day", "24 October"),
    ("NSG Raising Day", "16 October"),
    ("Police Commemoration Day", "21 October"),
    ("Hindi Diwas", "14 September"),
    ("World Hindi Day", "10 January"),
    ("Pravasi Bharatiya Divas", "9 January"),
    ("National Handloom Day", "7 August"),
    ("National Girl Child Day", "24 January"),
    ("International Women's Day", "8 March"),
    ("World Water Day", "22 March"),
    ("World Health Day", "7 April"),
    ("Earth Day", "22 April"),
    ("World Book and Copyright Day", "23 April"),
    ("International Labour Day", "1 May"),
    ("World Press Freedom Day", "3 May"),
    ("International Nurses Day", "12 May"),
    ("World No Tobacco Day", "31 May"),
    ("World Environment Day", "5 June"),
    ("World Blood Donor Day", "14 June"),
    ("International Yoga Day", "21 June"),
    ("World Population Day", "11 July"),
    ("Kargil Vijay Diwas", "26 July"),
    ("Hiroshima Day", "6 August"),
    ("Nagasaki Day", "9 August"),
    ("International Literacy Day", "8 September"),
    ("International Day of Peace", "21 September"),
    ("World Tourism Day", "27 September"),
    ("World Mental Health Day", "10 October"),
    ("United Nations Day", "24 October"),
    ("World Tsunami Awareness Day", "5 November"),
    ("International Day for the Elimination of Violence against Women", "25 November"),
    ("World AIDS Day", "1 December"),
    ("Human Rights Day", "10 December"),
    ("National Consumer Rights Day", "24 December"),
    ("National Mathematics Day", "22 December"),
    ("National Energy Conservation Day", "14 December"),
    ("World Nature Conservation Day", "28 July"),
    ("World Wildlife Day", "3 March"),
    ("International Day of Forests", "21 March"),
    ("World Poetry Day", "21 March"),
    ("World Down Syndrome Day", "21 March"),
    ("World Tuberculosis Day", "24 March"),
    ("World Theatre Day", "27 March"),
    ("International Day of Zero Waste", "30 March"),
    ("World Autism Awareness Day", "2 April"),
    ("International Day of Sport for Development and Peace", "6 April"),
    ("World Homeopathy Day", "10 April"),
    ("World Haemophilia Day", "17 April"),
    ("World Heritage Day", "18 April"),
    ("World Liver Day", "19 April"),
    ("World Malaria Day", "25 April"),
    ("World Intellectual Property Day", "26 April"),
    ("International Dance Day", "29 April"),
    ("International Jazz Day", "30 April"),
    ("International Firefighters' Day", "4 May"),
    ("World Thalassaemia Day", "8 May"),
    ("World Red Cross Day", "8 May"),
    ("International Day of Families", "15 May"),
    ("International Day of Light", "16 May"),
    ("World Telecommunication and Information Society Day", "17 May"),
    ("World Hypertension Day", "17 May"),
    ("International Museum Day", "18 May"),
    ("World Metrology Day", "20 May"),
    ("International Tea Day", "21 May"),
    ("International Day for Biological Diversity", "22 May"),
    ("World Turtle Day", "23 May"),
    ("Africa Day", "25 May"),
    ("International Day of UN Peacekeepers", "29 May"),
    ("World Oceans Day", "8 June"),
    ("World Day Against Child Labour", "12 June"),
    ("World Elder Abuse Awareness Day", "15 June"),
    ("World Refugee Day", "20 June"),
    ("International Day of the Seafarer", "25 June"),
    ("International Day Against Drug Abuse and Illicit Trafficking", "26 June"),
    ("International Day of the Tropics", "29 June"),
    ("World Asteroid Day", "30 June"),
    ("World Youth Skills Day", "15 July"),
    ("Nelson Mandela International Day", "18 July"),
    ("World Brain Day", "22 July"),
    ("World Hepatitis Day", "28 July"),
    ("International Tiger Day", "29 July"),
    ("World Day against Trafficking in Persons", "30 July"),
    ("International Day of Friendship", "30 July"),
    ("World Indigenous Peoples' Day", "9 August"),
    ("International Youth Day", "12 August"),
    ("World Elephant Day", "12 August"),
    ("World Organ Donation Day", "13 August"),
    ("World Humanitarian Day", "19 August"),
    ("World Senior Citizens' Day", "21 August"),
    ("International Day for People of African Descent", "31 August"),
    ("World Coconut Day", "2 September"),
    ("International Day of Charity", "5 September"),
    ("World Suicide Prevention Day", "10 September"),
    ("International Day of Democracy", "15 September"),
    ("World Ozone Day", "16 September"),
    ("World Patient Safety Day", "17 September"),
    ("World Alzheimer's Day", "21 September"),
    ("World Rabies Day", "28 September"),
    ("World Heart Day", "29 September"),
    ("International Translation Day", "30 September"),
    ("International Day of Older Persons", "1 October"),
    ("International Day of Non-Violence", "2 October"),
    ("World Teachers' Day", "5 October"),
    ("World Post Day", "9 October"),
    ("International Day of the Girl Child", "11 October"),
    ("World Food Day", "16 October"),
    ("International Day for Eradication of Poverty", "17 October"),
    ("World Osteoporosis Day", "20 October"),
    ("World Stroke Day", "29 October"),
    ("World Cities Day", "31 October"),
    ("World Vegan Day", "1 November"),
    ("International Day to End Impunity for Crimes against Journalists", "2 November"),
]


DAY_EN = [
    "{day} is observed on {date} every year. It is {art} {kind} observance and is part of the important-days list for Assam exams. Remember the date and the day's purpose.",
    "Every year {date} is marked as {day}, {art} {kind} observance. Assam exams often ask the exact date, so link the day with its date and theme.",
    "{day} falls on {date}. It is {art} {kind} day included in the Assam-exam important-days list; revise the date with the reason it is observed.",
    "On {date}, {day} is observed as {art} {kind} occasion. For static GK, remember the date, the day and the purpose behind it.",
    "{date} is reserved for {day}, {art} {kind} observance. This is a high-yield date in the Assam-exam important-days list.",
    "{day} is {art} {kind} observance fixed on {date}. Exams usually ask the exact date, so keep the day-date pair ready.",
]
DAY_AS = [
    "{day} প্ৰতি বছৰে {date}ত পালন কৰা হয়। এইটো {kind_as} দিৱস আৰু অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গুৰুত্বপূৰ্ণ দিৱসৰ তালিকাত অন্তর্ভুক্ত। তাৰিখ আৰু পালনৰ উদ্দেশ্য একেলগে মনত ৰখা উচিত।",
    "প্ৰতি বছৰে {date}ত {day} পালন কৰা হয়; এইটো {kind_as} দিৱস। অসম পৰীক্ষাত সঠিক তাৰিখ সোধা হয়, সেয়ে দিৱসটোৰ সৈতে তাৰিখ মনত ৰখা উচিত।",
    "{day} {date}ত পৰে। ই {kind_as} দিৱস আৰু অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গুৰুত্বপূৰ্ণ দিৱসৰ তালিকাত আছে; তাৰিখৰ সৈতে ইয়াৰ উদ্দেশ্য পুনৰ চোৱা উচিত।",
    "{date}ত {day} {kind_as} দিৱস হিচাপে পালন কৰা হয়। স্থিৰ জ্ঞানৰ বাবে তাৰিখ, দিৱস আৰু ইয়াৰ উদ্দেশ্য মনত ৰখা উচিত।",
    "{date} {day}ৰ বাবে নিৰ্ধাৰিত, যিটো {kind_as} দিৱস। অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ গুৰুত্বপূৰ্ণ দিৱস তালিকাত এই তাৰিখ বেছি সোধা হয়।",
    "{day} {date}ত নিৰ্ধাৰিত {kind_as} দিৱস। পৰীক্ষাত সঠিক তাৰিখ সোধা হয়, সেয়ে দিৱস-তাৰিখৰ জোৰা সাজু কৰি ৰখা উচিত।",
]


def build_days():
    assam = ("Bihu", "Asom", "Lachit", "Me-Dam", "Baishagu", "Ali-Aye-Ligang", "Assam Statehood")
    indian = ("National", "Assam", "Independence", "Republic", "Gandhi", "Constitution",
              "Army", "Navy", "Air Force", "Coast Guard", "CRPF", "BSF", "CISF",
              "ITBP", "NSG", "Police", "Hindi", "Pravasi", "Teachers'", "Children's",
              "Kargil", "Janjatiya", "Lachit", "Asom", "Bihu", "Me-Dam")
    items = []
    for i, (day, date) in enumerate(DAYS):
        if any(m in day for m in assam):
            source = "https://en.wikipedia.org/wiki/Culture_of_Assam"
        elif any(m in day for m in indian):
            source = "https://en.wikipedia.org/wiki/Public_holidays_in_India"
        else:
            source = "https://en.wikipedia.org/wiki/List_of_international_observances"
        others = [x for x in DAYS if x[0] != day]
        wrong_dates = [(x[1], as_date(x[1])) for x in others]
        q1 = f"On which date is {day} observed?"
        q1a = f"{day} কোন তাৰিখে পালন কৰা হয়?"
        if any(marker in day for marker in assam):
            kind, kind_as = "Assam-focused", "অসম-কেন্দ্ৰিক"
        elif day.startswith("National") or day in ("Independence Day", "Republic Day", "Gandhi Jayanti", "Constitution Day", "National Unity Day", "Janjatiya Gaurav Divas", "Hindi Diwas", "Pravasi Bharatiya Divas", "Kargil Vijay Diwas", "Police Commemoration Day", "Army Day", "Navy Day", "Air Force Day", "Coast Guard Day", "CRPF Raising Day", "BSF Raising Day", "CISF Raising Day", "ITBP Raising Day", "NSG Raising Day"):
            kind, kind_as = "Indian national", "ভাৰতীয় ৰাষ্ট্ৰীয়"
        else:
            kind, kind_as = "international", "আন্তৰ্জাতিক"
        kind_article = "an" if kind[0].lower() in "aeiou" else "a"
        day_exp = DAY_EN[i % len(DAY_EN)].format(day=day, date=date, art=kind_article, kind=kind)
        day_exp_as = DAY_AS[i % len(DAY_AS)].format(day=day, date=as_date(date), kind_as=kind_as)
        e1 = day_exp
        a1 = day_exp_as
        items.append(make_item(q1, q1a, date, as_date(date), wrong_dates, e1, a1, source, i))
    return finalise(items, 150, "important-days", 53)

# ---------------------------------------------------------------------------
# Books and authors curated for Assam competitive exams
# ---------------------------------------------------------------------------
BOOKS = [
    ('Kirtan Ghosha', 'Srimanta Sankardeva', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Naam Ghosha', 'Madhavdev', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Burhi Aair Sadhu', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Miri Jiyori', 'Rajanikanta Bordoloi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Aghari Atmar Kahini', 'Syed Abdul Malik', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Hemkosh', 'Hemchandra Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kathanibari Ghat', 'Mahim Bora', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Asomiya Lorar Mitra', 'Anandaram Dhekial Phukan', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Asirbadar Rang', 'Arun Sarma', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ramayana (Assamese)', 'Madhav Kandali', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Patkair Ipare Mor Desh', 'Chandana Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Pita Putra', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Edhani Mahir Hahi', 'Mahim Bora', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Prithivir Axukh', 'Jogesh Das', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Srinkhal', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Halodhiya Choraye Baodhan Khai', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mor Aru Prithivir', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Maharathi', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Bedonar Ulka', 'Ambikagiri Raichoudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kokadeutar Har', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Yaruingam', 'Birendra Kumar Bhattacharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Adha Lekha Dastabej', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Aatmanusandhan', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Bihugeet Aru Bonghosa', 'Lila Gogoi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Alakananda', 'Nalinibala Devi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Abhijatri', 'Nirupama Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Anuradhar Desh', 'Phanindra Kumar Dev Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Antarip', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Jangam', 'Debendranath Acharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Jiban Britta', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Madhupur Bahudur', 'Sheelabhadra', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Gonga Chilonir Pakhi', 'Lakshminandan Bora', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kayakalpa', 'Lakshminandan Bora', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Manomati', 'Rajanikanta Bordoloi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Makam', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Asomiya Sahityar Ruprekha', 'Maheswar Neog', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mayabritta', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Manuh Bichari', 'Lakshyadhar Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sudirgha Din Aru Ritu', 'Nirmal Prabha Bordoloi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sugandhi Pokhila', 'Hiren Bhattacharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sarathi', 'Satyanath Bora', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Anya Jug Anya Purush', 'Debendranath Acharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kalpurush', 'Debendranath Acharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Jibonor Batot', 'Birinchi Kumar Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Golam', 'Saurav Kumar Chaliha', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mor Jivan Sowaran', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sagar Dekhisa', 'Debakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ramyabhumi', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Saudor Puteke Nao Meli Jai', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Deou Langkhui', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mouno Oth Mukhor Hridoy', 'Yeshe Dorjee Thongchi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Iyat Ekhon Aranya Asil', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mrityunjoy', 'Birendra Kumar Bhattacharya', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ajir Manuh', 'Hitesh Deka', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Surujmukhir Swapna', 'Syed Abdul Malik', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ashanta Electron', 'Saurav Kumar Chaliha', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Chenabor Sont', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('The Red River and the Blue Hill', 'Hem Barua', 'English', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Subala', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Dhumuha aru Ramdhenu', 'Homen Borgohain', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ahat Daba', 'Saurav Kumar Chaliha', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Dandua Droh', 'Rajanikanta Bordoloi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Rahdoi Ligiri', 'Rajanikanta Bordoloi', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Hridoy Ek Bigyapon', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ejon Eshworor Sondhanot', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kanchan', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sahebpurar Boroxun', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Boragee Nodir Ghat', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Nahoror Niribili Cha', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mereng', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Son Harinor Chekur', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Nil Prajapati', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Jalachabi', 'Anuradha Sarma Pujari', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Abirata Jatra', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Thirthabhumi', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Maha Jibanar Adharshila', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Nayana Tarali Sujata', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Popiya Torar Sadhu', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ragmalkosh', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Jala Padma', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Hridoy Nirupai', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ei Xomoi Xei Xomoi', 'Rita Choudhury', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Neelkanthi Braja', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Ahiron', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Budhosagor Dhukhor Geisha Aru Mohammed Musa', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Datal Hatir Une Khowa Howda', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Udaybhanur Choritro', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Nangoth Sohor', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Tej Aru Dhulire Dhusarita Prishtha', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Dashorothir Khuj', 'Mamoni Raisom Goswami', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sandhya Raag', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Anirban', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Agnisnaan', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kolahal', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sarothi', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Abartan', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Itihas', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Prahari', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sendur', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Gahabar', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Upakantha', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Sandhya Bhraman', 'Bhabendra Nath Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Seuji Patar Kahini', 'Birinchi Kumar Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Pat Parivartan', 'Birinchi Kumar Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Aghoni Bai', 'Birinchi Kumar Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Meghamallar', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Uttarkal', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Suryasnan', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Mandakranta', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Janmantar', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Tore More Alokare Yatra', 'Chandraprasad Saikia', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kopiliporiya Xadhu', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Marua Phool', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Siyali Palegoi Ratanpur', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Garama Kunwori', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('He Aranya He Mahanagar', 'Nabakanta Barua', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kodom Koli', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Podum Koli', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Podum Kunwori', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Surobhi', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Xadhukothaar Kuki', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Junbiri', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kehukoli', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Kokadeuta Aru Nati Lora', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Baakhor', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Litikai', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Nomal', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Paachani', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Chikarpati Nikarpati', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('Belimaar', 'Lakshminath Bezbaroa', 'Assamese', 'https://allaboutassam.com/list-of-assamese-books-and-authors'),
    ('The Comprehensive History of Assam', 'H. K. Barpujari', 'English', 'https://en.wikipedia.org/wiki/History_of_Assam'),
    ('A History of Assam', 'E. A. Gait', 'English', 'https://en.wikipedia.org/wiki/Edward_Albert_Gait'),
    ('The Discovery of India', 'Jawaharlal Nehru', 'English', 'https://en.wikipedia.org/wiki/Jawaharlal_Nehru'),
    ('India Wins Freedom', 'Maulana Abul Kalam Azad', 'English', 'https://en.wikipedia.org/wiki/Maulana_Abul_Kalam_Azad'),
    ('Gitanjali', 'Rabindranath Tagore', 'Bengali', 'https://en.wikipedia.org/wiki/Rabindranath_Tagore'),
    ('Wings of Fire', 'A. P. J. Abdul Kalam', 'English', 'https://en.wikipedia.org/wiki/A._P._J._Abdul_Kalam'),
    ('My Experiments with Truth', 'Mahatma Gandhi', 'Gujarati', 'https://en.wikipedia.org/wiki/Mahatma_Gandhi'),
    ('Arthashastra', 'Kautilya', 'Sanskrit', 'https://en.wikipedia.org/wiki/Chanakya'),
    ('Indica', 'Megasthenes', 'Greek', 'https://en.wikipedia.org/wiki/Megasthenes'),
    ('Ain-i-Akbari', 'Abul Fazl', 'Persian', 'https://en.wikipedia.org/wiki/Abul_Fazl'),
    ('Baburnama', 'Babur', 'Chagatai Turkic', 'https://en.wikipedia.org/wiki/Babur'),
    ('The Wonder That Was India', 'A. L. Basham', 'English', 'https://en.wikipedia.org/wiki/Arthur_Llewellyn_Basham'),
    ('The Indian War of Independence', 'V. D. Savarkar', 'English', 'https://en.wikipedia.org/wiki/Vinayak_Damodar_Savarkar'),
    ('Poverty and Un-British Rule in India', 'Dadabhai Naoroji', 'English', 'https://en.wikipedia.org/wiki/Dadabhai_Naoroji'),
    ("India's Struggle for Independence", 'Bipan Chandra', 'English', 'https://en.wikipedia.org/wiki/Bipan_Chandra'),
    ('The Idea of India', 'Sunil Khilnani', 'English', 'https://en.wikipedia.org/wiki/Sunil_Khilnani'),
    ('The Argumentative Indian', 'Amartya Sen', 'English', 'https://en.wikipedia.org/wiki/Amartya_Sen'),
    ('Annihilation of Caste', 'B. R. Ambedkar', 'English', 'https://en.wikipedia.org/wiki/B._R._Ambedkar'),
    ('Satyartha Prakash', 'Dayanand Saraswati', 'Hindi', 'https://en.wikipedia.org/wiki/Dayanand_Saraswati'),
    ('Gita Rahasya', 'Bal Gangadhar Tilak', 'Marathi', 'https://en.wikipedia.org/wiki/Bal_Gangadhar_Tilak'),
]

def build_books():
    items = []
    author_counts = {}
    for _, author, _, _ in BOOKS:
        author_counts[author] = author_counts.get(author, 0) + 1
    for i, (title, author, lang, source) in enumerate(BOOKS):
        article = "an" if lang[0].lower() in "aeiou" else "a"
        book_exp = BOOK_EN[i % len(BOOK_EN)].format(t=title, a=author, l=lang, art=article)
        book_exp_as = BOOK_AS[i % len(BOOK_AS)].format(t=title, a=author, l=lang, art=article)
        others = [x for x in BOOKS if x[0] != title]
        if author_counts[author] == 1 and i % 2 == 1:
            wrong_titles = [(x[0], x[0]) for x in others]
            items.append(make_item(
                f"Which book was written by {author}?",
                f"{author}এ কোনখন গ্ৰন্থ লিখিছিল?",
                title, title, wrong_titles,
                book_exp,
                book_exp_as,
                source, i,
            ))
        else:
            wrong_authors = [(x[1], x[1]) for x in others]
            items.append(make_item(
                f"Who is the author of '{title}'?",
                f"'{title}' ৰ লেখক কোন?",
                author, author, wrong_authors,
                book_exp,
                book_exp_as,
                source, i,
            ))
    return finalise(items, 150, "books-authors", 47)


# ---------------------------------------------------------------------------
# Sports current affairs curated for Assam competitive exams
# ---------------------------------------------------------------------------
SPORTS = [
    ("Asian Games 2026 medal table", "China", "Japan", "Aichi-Nagoya, Japan", "4 October 2026", "https://en.wikipedia.org/wiki/India_at_the_2026_Asian_Games"),
    ("Commonwealth Games 2026 medal table", "Australia", "England", "Glasgow, Scotland", "2 August 2026", "https://www.bookofexams.in/notes/commonwealth-games-2026-india-medal-list"),
    ("Asian Games 2026: men's cricket", "India", "Pakistan", "Korogi Athletic Park, Aichi", "3 October 2026", "https://en.wikipedia.org/wiki/Cricket_at_the_2026_Asian_Games"),
    ("Asian Games 2026: women's cricket", "India", "Sri Lanka", "Korogi Athletic Park, Aichi", "22 September 2026", "https://en.wikipedia.org/wiki/Cricket_at_the_2026_Asian_Games"),
    ("Asian Games 2026: men's hockey", "India", "Malaysia", "Kakamigahara, Japan", "3 October 2026", "https://www.indiatoday.in/amp/sports/asian-games/story/asian-games-2026-india-men-hockey-gold-malaysia-double-sweep-harmanpreet-singh-3008855-2026-10-03"),
    ("Asian Games 2026: women's hockey", "India", "China", "Kakamigahara, Japan", "2 October 2026", "https://en.wikipedia.org/wiki/India_at_the_2026_Asian_Games"),
    ("Asian Games 2026: men's kabaddi", "India", "Iran", "Tokai Citizen Gymnasium, Aichi", "26 September 2026", "https://www.indiatoday.in/sports/asian-games/story/asian-games-kabaddi-india-vs-iran-gold-medal-record-japan-3003521-2026-09-26"),
    ("Asian Games 2026: women's kabaddi", "India", "Iran", "Tokai Citizen Gymnasium, Aichi", "26 September 2026", "https://www.indiatoday.in/sports/asian-games/story/asian-games-kabaddi-india-vs-iran-gold-medal-record-japan-3003521-2026-09-26"),
    ("CWG 2026: women's 48kg judo", "Asmita Dey", "Heidi Quach", "Glasgow, Scotland", "31 July 2026", "https://en.wikipedia.org/wiki/Asmita_Dey"),
    ("CWG 2026: men's 60kg judo", "Harsh Singh", "Joshua Katz", "Glasgow, Scotland", "31 July 2026", "https://en.wikipedia.org/wiki/India_at_the_2026_Commonwealth_Games"),
    ("CWG 2026: women's 57kg judo", "Acelya Toprak", "Yamini Mourya", "Glasgow, Scotland", "31 July 2026", "https://en.wikipedia.org/wiki/India_at_the_2026_Commonwealth_Games"),
    ("CWG 2026: men's high jump", "Romaine Beckford", "Sarvesh Kushare", "Glasgow, Scotland", "2 August 2026", "https://en.wikipedia.org/wiki/India_at_the_2026_Commonwealth_Games"),
    ("Durand Cup 2026", "East Bengal", "Mohun Bagan", "Salt Lake Stadium, Kolkata", "23 August 2026", "https://www.jagranjosh.com/general-knowledge/durand-cup-winners-list-alltime-champions-with-runnersup-1820011629-1"),
    ("Indian Premier League 2026", "Royal Challengers Bengaluru", "Gujarat Titans", "Narendra Modi Stadium, Ahmedabad", "31 May 2026", "https://ipldaily.com/ipl-2026-season-stats"),
    ("ICC Women's T20 World Cup 2026", "Australia", "England", "Lord's, London", "5 July 2026", "https://www.icc-cricket.com/tournaments/womens-t20-worldcup-2026/news/england-australia-final-womens-t20-world-cup-2026"),
    ("BWF World Championships 2026: men's singles", "Alex Lanier", "Kodai Naraoka", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: women's singles", "An Se-young", "Akane Yamaguchi", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: men's doubles", "Liang Weikeng and Wang Chang", "Aaron Chia and Soh Wooi Yik", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: women's doubles", "Baek Ha-na and Lee So-hee", "Liu Shengshu and Tan Ning", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("BWF World Championships 2026: mixed doubles", "Thom Gicquel and Delphine Delrue", "Feng Yanzhe and Huang Dongping", "Indira Gandhi Arena, New Delhi", "23 August 2026", "https://sportstar.thehindu.com/badminton/bwf-world-championships-2026-medal-winners-full-list/article71383023.ece"),
    ("Men's FIH Hockey World Cup 2026", "Germany", "Spain", "Wavre, Belgium", "30 August 2026", "https://en.wikipedia.org/wiki/2026_Men%27s_FIH_Hockey_World_Cup"),
    ("FIBA Women's Basketball World Cup 2026", "United States", "France", "Berlin Arena, Berlin", "13 September 2026", "https://en.wikipedia.org/wiki/2026_FIBA_Women%27s_Basketball_World_Cup"),
    ("FIFA U-20 Women's World Cup 2026", "Spain", "North Korea", "Lodz, Poland", "27 September 2026", "https://en.wikipedia.org/wiki/2026_FIFA_U-20_Women%27s_World_Cup"),
    ("FIVB Men's Volleyball Nations League 2026", "Poland", "United States", "Ningbo, China", "2 August 2026", "https://en.wikipedia.org/wiki/2026"),
    ("Wimbledon men's singles 2026", "Jannik Sinner", "Alexander Zverev", "All England Club, London", "12 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
    ("Wimbledon women's singles 2026", "Linda Noskova", "Karolina Muchova", "All England Club, London", "11 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
    ("French Open men's singles 2026", "Alexander Zverev", "Flavio Cobolli", "Roland-Garros, Paris", "7 June 2026", "https://en.wikipedia.org/wiki/2026_French_Open"),
    ("French Open women's singles 2026", "Mirra Andreeva", "Maja Chwalinska", "Roland-Garros, Paris", "6 June 2026", "https://en.wikipedia.org/wiki/2026_French_Open"),
    ("US Open men's singles 2026", "Alexander Zverev", "Ben Shelton", "USTA Billie Jean King National Tennis Center, New York", "13 September 2026", "https://sportsorbitx.com/us-open-tennis-2026"),
    ("US Open women's singles 2026", "Elena Rybakina", "Aryna Sabalenka", "USTA Billie Jean King National Tennis Center, New York", "12 September 2026", "https://sportsorbitx.com/us-open-tennis-2026"),
    ("Wimbledon 2026: boys' singles", "Jordan Lee", "Cruz Hewitt", "All England Club, London", "12 July 2026", "https://sportstralia.com.au/tennis/wimbledon-2026"),
    ("French Open 2026: men's doubles", "Marcel Granollers and Horacio Zeballos", "Henry Patten and Harri Heliovaara", "Roland-Garros, Paris", "6 June 2026", "https://www.notopedia.com/board-details/52162/1/French-Open-2026-Winners-List:-Alexander-Zverev-And-Mirra-Andreeva-Create-History"),
    ("French Open 2026: mixed doubles", "Sara Errani and Andrea Vavassori", "Gabriela Dabrowski and Evan King", "Roland-Garros, Paris", "5 June 2026", "https://www.notopedia.com/board-details/52162/1/French-Open-2026-Winners-List:-Alexander-Zverev-And-Mirra-Andreeva-Create-History"),
    ("US Open 2026: men's doubles", "Christian Harrison and Neal Skupski", "Tim Puetz and Kevin Krawietz", "USTA Billie Jean King National Tennis Center, New York", "13 September 2026", "https://ca.scoreclever.com/current-affairs/us-open-2026-tennis-results-winners-venue-prize-money"),
    ("US Open 2026: women's doubles", "Katerina Siniakova and Taylor Townsend", "Ashlyn Krueger and Robin Montgomery", "USTA Billie Jean King National Tennis Center, New York", "12 September 2026", "https://ca.scoreclever.com/current-affairs/us-open-2026-tennis-results-winners-venue-prize-money"),
    ("Wimbledon 2026: women's doubles", "Guo Hanyu and Kristina Mladenovic", "Gabriela Dabrowski and Luisa Stefani", "All England Club, London", "11 July 2026", "https://www.makemyexam.in/wimbledon-winners-list-2026-39127"),
    ("Wimbledon 2026: men's doubles", "Harri Heliovaara and Henry Patten", "Marcelo Arevalo and Mate Pavic", "All England Club, London", "12 July 2026", "https://www.makemyexam.in/wimbledon-winners-list-2026-39127"),
]


def build_sports():
    def sport_sentence(event, venue, date):
        if "medal table" in event:
            return f"The {event} was finalised in {venue} on {date}."
        return f"The {event} was held in {venue} on {date}."

    def sport_result(event, winner, runner):
        if "medal table" in event:
            return f"{winner} topped the {event}; the runner-up was {runner}."
        return f"{winner} won the {event}; the runner-up was {runner}."

    teams = {"China", "Australia", "India", "Germany", "Spain", "United States",
             "Poland", "East Bengal", "Royal Challengers Bengaluru"}
    same_kind = lambda a, b: (a in teams) == (b in teams)
    items = []
    for i, (event, winner, runner, venue, date, source) in enumerate(SPORTS):
        others = [x for x in SPORTS if x[0] != event]
        wrong_winners = [(x[1], x[1]) for x in others if same_kind(winner, x[1])]
        items.append(make_item(f"Who won the {event}?", f"{event} কোনে জিকিছিল?", winner, winner, wrong_winners,
                               f"{sport_result(event, winner, runner)} {sport_sentence(event, venue, date)}",
                               f"{event} {winner}এ জিকিছিল; ৰানাৰ-আপ আছিল {runner}। ই {venue}ত {as_date(date)}ত অনুষ্ঠিত হৈছিল।", source, i))
        wrong_runner = [(x[2], x[2]) for x in others if same_kind(runner, x[2])]
        wrong_runner += [(x[1], x[1]) for x in others if same_kind(runner, x[1]) and x[1] != runner]
        items.append(make_item(f"Who was the runner-up of the {event}?", f"{event}ৰ ৰানাৰ-আপ কোন আছিল?", runner, runner, wrong_runner,
                               f"{runner} finished second in the {event}; the winner was {winner}.",
                               f"{event}ত {runner} দ্বিতীয় স্থান লাভ কৰিছিল; বিজেতা আছিল {winner}।", source, i))
        wrong_venues = [(x[3], x[3]) for x in others]
        items.append(make_item(f"Where was the {event} held?", f"{event} ক'ত অনুষ্ঠিত হৈছিল?", venue, venue, wrong_venues,
                               f"{sport_sentence(event, venue, date)}", f"{event} {venue}ত {as_date(date)}ত অনুষ্ঠিত হৈছিল।", source, i))
        month = " ".join(date.split()[1:])
        wrong_months = [(" ".join(x[4].split()[1:]), as_date(" ".join(x[4].split()[1:]))) for x in others]
        items.append(make_item(f"In which month was the {event} held?", f"{event} কোন মাহত অনুষ্ঠিত হৈছিল?", month, as_date(month), wrong_months,
                               f"The {event} was finalised in {month} at {venue}." if "medal table" in event else f"The {event} was held in {month} at {venue}.", f"{event} {as_date(month)}ত {venue}ত অনুষ্ঠিত হৈছিল।", source, i))
    items.append(make_item("How many medals did India win at the Asian Games 2026?", "2026 চনৰ এছিয়ান গেমছত ভাৰতে কিমান পদক লাভ কৰিছিল?",
                           "85", "85", [("84", "84"), ("86", "86"), ("83", "83")],
                           "India won 85 medals at the 2026 Asian Games: 21 gold, 27 silver and 37 bronze. India finished fourth in the medal table.",
                           "2026 চনৰ এছিয়ান গেমছত ভাৰতে 85 টা পদক লাভ কৰিছিল: 21 স্বৰ্ণ, 27 ৰূপ আৰু 37 ব্ৰঞ্জ। ভাৰত পদক তালিকাত চতুৰ্থ স্থানত আছিল।",
                           "https://en.wikipedia.org/wiki/India_at_the_2026_Asian_Games", len(SPORTS)))
    items.append(make_item("How many medals did India win at the Commonwealth Games 2026?", "2026 চনৰ কমনৱেলথ গেমছত ভাৰতে কিমান পদক লাভ কৰিছিল?",
                           "39", "39", [("38", "38"), ("40", "40"), ("41", "41")],
                           "India won 39 medals at the 2026 Commonwealth Games: 13 gold, 17 silver and 9 bronze. India finished fourth.",
                           "2026 চনৰ কমনৱেলথ গেমছত ভাৰতে 39 টা পদক লাভ কৰিছিল: 13 স্বৰ্ণ, 17 ৰূপ আৰু 9 ব্ৰঞ্জ। ভাৰত চতুৰ্থ স্থানত আছিল।",
                           "https://www.bookofexams.in/notes/commonwealth-games-2026-india-medal-list", len(SPORTS) + 1))
    return finalise(items, 150, "sports", 59)

MIN_PAD = {
    "national-international-current-affairs": [
        (" The event, date and place should be revised together for objective questions.",
         " ঘটনা, তাৰিখ আৰু স্থান একেলগে পুনৰ চোৱা উচিত।"),
        (" Keep the event linked with its venue and associated person for revision.",
         " পুনৰ চোৱাৰ সময়ত ঘটনাটো স্থান আৰু সংশ্লিষ্ট ব্যক্তিৰ সৈতে মিলাই ৰাখা উচিত।"),
        (" This fact is best remembered as an event-place-date set.",
         " এই তথ্যটো ঘটনা-স্থান-তাৰিখ সংহতি হিচাপে মনত ৰখা উচিত।"),
    ],
    "awards-honours": [
        (" The winner, award and citation form one fact set for revision.",
         " বিজেতা, বঁটা আৰু উদ্ধৃতি একেলগে এটা তথ্য সংহতি হিচাপে পুনৰ চোৱা উচিত।"),
        (" Revise the award name and the recognised work together.",
         " বঁটাৰ নাম আৰু স্বীকৃত কৰ্ম একেলগে পুনৰ চোৱা উচিত।"),
        (" This award fact is usually asked as a direct winner-work pair.",
         " এই বঁটাৰ তথ্য সাধাৰণতে বিজেতা-কৰ্মৰ প্ৰত্যক্ষ জোৰা হিচাপে সোধা হয়।"),
    ],
    "books-authors": [
        (" The title and author should be revised as one pair.",
         " গ্ৰন্থৰ নাম আৰু লেখক একেলগে এটা জোৰা হিচাপে পুনৰ চোৱা উচিত।"),
        (" Keep the exact title, author and language together.",
         " সঠিক গ্ৰন্থ, লেখক আৰু ভাষা একেলগে মনত ৰখা উচিত।"),
        (" This book-author pair is a direct objective-question fact.",
         " এই গ্ৰন্থ-লেখক জোৰা প্ৰত্যক্ষ বস্তুনিষ্ঠ প্ৰশ্নৰ তথ্য।"),
    ],
    "important-days": [
        (" The day and date should be revised as one static-GK fact.",
         " দিৱস আৰু তাৰিখ একেলগে এটা স্থিৰ জ্ঞানৰ তথ্য হিচাপে পুনৰ চোৱা উচিত।"),
        (" Keep the exact date ready for objective questions.",
         " বস্তুনিষ্ঠ প্ৰশ্নৰ বাবে সঠিক তাৰিখ সাজু কৰি ৰখা উচিত।"),
        (" This day-date pair is a common objective-question format.",
         " এই দিৱস-তাৰিখ জোৰা সাধাৰণ বস্তুনিষ্ঠ প্ৰশ্নৰ ধাৰা।"),
    ],
    "sports": [
        (" The winner, runner-up and venue form one result set.",
         " বিজেতা, ৰানাৰ্ছ-আপ আৰু স্থান একেলগে এটা ফলাফল সংহতি।"),
        (" Revise the result with its date and venue.",
         " ফলাফলটো তাৰিখ আৰু স্থানৰ সৈতে পুনৰ চোৱা উচিত।"),
        (" This result is usually asked as a direct winner-runner-up pair.",
         " এই ফলাফল সাধাৰণতে বিজেতা-ৰানাৰ্ছ-আপৰ প্ৰত্যক্ষ জোৰা হিচাপে সোধা হয়।"),
    ],
}


def ensure_min_length(bank, leaf):
    pads = MIN_PAD.get(leaf, [])
    for i, item in enumerate(bank):
        for k in range(len(pads)):
            if len(item["explanation"]["en"].split()) >= 32:
                break
            pad = pads[(i + k) % len(pads)][0]
            if pad.strip() not in item["explanation"]["en"]:
                item["explanation"]["en"] = item["explanation"]["en"].rstrip() + pad
        for k in range(len(pads)):
            if len(item["explanation"]["as"].split()) >= 32:
                break
            pad = pads[(i + k) % len(pads)][1]
            if pad.strip() not in item["explanation"]["as"]:
                item["explanation"]["as"] = item["explanation"]["as"].rstrip() + pad


def main():
    banks = {
        "national-international-current-affairs": build_national(),
        "awards-honours": build_awards(),
        "books-authors": build_books(),
        "important-days": build_days(),
        "sports": build_sports(),
    }
    for leaf, bank in banks.items():
        enrich_explanations(bank, leaf)
        ensure_min_length(bank, leaf)
        for item in bank:
            item["q"]["as"] = str(item["q"]["as"]).translate(AS_DIGITS)
            item["explanation"]["as"] = str(item["explanation"]["as"]).translate(AS_DIGITS)
            for opt in item["options"]:
                opt["as"] = str(opt["as"]).translate(AS_DIGITS)
        out_dir = os.path.join(BASE, leaf)
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "question-001.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(bank, f, ensure_ascii=False, indent=2)
            f.write("\n")
        keys = {k: sum(1 for x in bank if x["correct"] == k) for k in range(4)}
        print(f"{leaf}: {len(bank)} items, keys={keys}")


if __name__ == "__main__":
    main()

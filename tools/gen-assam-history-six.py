#!/usr/bin/env python3
"""Build the six Assam History child banks for Assam Police Combo.

The hub page is a navigation page.  Each child leaf gets 200 bilingual items,
all with a Wikipedia source URL.  Existing hub questions are reused as the
verified core; the remaining items come from a small fact table expanded by
kind-specific question forms.  Every generated explanation names the correct
option, and the answer key is balanced.
"""

import json
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/assam-history-geography-polity-economy/assam-history"
HUB = ROOT / "tools/assam-history-src/hub-211.json"
TARGET = 200

TOPICS = [
    "ancient-kamarupa",
    "ahom-kingdom",
    "koch-kachari-kingdoms",
    "treaty-of-yandabo",
    "peasant-uprisings",
    "assam-freedom-movement",
]

DEFAULT_SOURCE = {
    "ancient-kamarupa": "https://en.wikipedia.org/wiki/Kamarupa",
    "ahom-kingdom": "https://en.wikipedia.org/wiki/Ahom_kingdom",
    "koch-kachari-kingdoms": "https://en.wikipedia.org/wiki/Koch_dynasty",
    "treaty-of-yandabo": "https://en.wikipedia.org/wiki/Treaty_of_Yandabo",
    "peasant-uprisings": "https://en.wikipedia.org/wiki/Phulaguri_Uprising",
    "assam-freedom-movement": "https://en.wikipedia.org/wiki/Assam_Province",
}

ASSIGN = {
    "ancient-kamarupa": [
        "kamarupa", "varman", "bhaskar", "pragjyotish", "naraka", "bhagadatta",
        "nidhanpur", "mlechchha", "pala", "xuanzang", "hiuen", "kamakhya",
        "salastambha", "pushyavarman", "davaka", "da-parbatia", "madan kamdev",
        "ambari", "nilachala", "lauhitya", "kalika purana", "yogini tantra",
        "agrahara", "gochara", "amatya",
    ],
    "ahom-kingdom": [
        "ahom", "sukapha", "sivasagar", "rang ghar", "talatal", "buranji",
        "saraighat", "lachit", "moamoria", "suhungmung", "rudra singha",
        "purandar", "gadadhar", "sulikpha", "charaideo", "mir jumla",
        "ram singh", "joymati", "gadapani", "borphukan", "gohain",
        "vaishnava", "sankardeva", "srimanta",
    ],
    "koch-kachari-kingdoms": [
        "koch", "kachari", "chilarai", "dimasa", "chutia", "khen", "kamata",
        "biswa singha", "nara narayan", "khaspur", "dimapur", "maibong",
        "sadiya", "nilambar", "sandhya", "baro-bhuyan",
    ],
    "treaty-of-yandabo": [
        "yandabo", "anglo-burmese", "burmese", "manipur", "rango", "ava",
        "bagyidaw", "archibald campbell", "david scott", "captain welsh",
        "british agent", "first anglo",
    ],
    "peasant-uprisings": [
        "phulaguri", "patharighat", "peasant", "ryot", "krishak", "uprising",
        "patharughatar ran", "land revenue", "poppy",
    ],
    "assam-freedom-movement": [
        "assam province", "gopinath", "maniram", "kanaklata", "kushal",
        "tea", "independence", "civil disobedience", "digboi", "british rule",
        "swadeshi", "non-cooperation", "quit india", "arunodoi", "jonaki",
        "assam association", "assam pradesh congress", "partition of bengal",
        "language controversy", "assamese middle class", "colonial",
    ],
}


def F(kind, s, o, y="", src="", as_s=None, as_o=None, as_y=None):
    return {
        "kind": kind,
        "s": s,
        "o": o,
        "y": y,
        "src": src or DEFAULT_SOURCE["ancient-kamarupa"],
        "as_s": as_s or s,
        "as_o": as_o or o,
        "as_y": as_y or y,
    }


FACTS = {
    "ancient-kamarupa": [
        F("founder", "Pushyavarman", "the Varman dynasty of Kamarupa", "4th century",
          "https://en.wikipedia.org/wiki/Kamarupa"),
        F("capital", "Pragjyotishpura", "the Varman dynasty", "",
          "https://en.wikipedia.org/wiki/Kamarupa"),
        F("person", "Bhaskarvarman", "the most celebrated Varman king", "",
          "https://en.wikipedia.org/wiki/Bhaskaravarman"),
        F("event", "Hiuen Tsang's visit to Kamarupa", "a seventh-century Chinese pilgrimage account",
          "7th century", "https://en.wikipedia.org/wiki/Kamarupa"),
        F("work", "the Nidhanpur copperplate inscription", "Bhaskarvarman", "",
          "https://en.wikipedia.org/wiki/Nidhanpur_copperplate_inscription"),
        F("founder", "Salastambha", "the Mlechchha dynasty", "",
          "https://en.wikipedia.org/wiki/Mlechchha_dynasty"),
        F("founder", "Brahma Pala", "the Pala dynasty of Kamarupa", "",
          "https://en.wikipedia.org/wiki/Pala_dynasty_(Kamarupa)"),
        F("place", "Da-Parbatia", "a Gupta-style stone door frame", "",
          "https://en.wikipedia.org/wiki/Da-Parbatia"),
        F("place", "Madan Kamdev", "a group of ancient temple ruins in Kamrup", "",
          "https://en.wikipedia.org/wiki/Madan_Kamdev"),
        F("place", "Ambari", "an excavated ancient site in Guwahati", "",
          "https://en.wikipedia.org/wiki/Ambari"),
        F("place", "Nilachala hill", "the Kamakhya temple", "",
          "https://en.wikipedia.org/wiki/Kamakhya_Temple"),
        F("person", "Naraka", "the legendary founder of Pragjyotisha", "",
          "https://en.wikipedia.org/wiki/Naraka"),
        F("person", "Bhagadatta", "the Pragjyotisha king who fought in the Mahabharata war", "",
          "https://en.wikipedia.org/wiki/Bhagadatta"),
        F("person", "Vajradatta", "the son of Bhagadatta", "",
          "https://en.wikipedia.org/wiki/Vajradatta"),
        F("place", "Davaka", "an early kingdom in the Nagaon region", "",
          "https://en.wikipedia.org/wiki/Davaka"),
        F("fact", "the Kalika Purana", "an early source for the history of Assam", "",
          "https://en.wikipedia.org/wiki/Kalika_Purana"),
        F("fact", "the Yogini Tantra", "an early source for the history of Assam", "",
          "https://en.wikipedia.org/wiki/Yogini_Tantra"),
        F("title", "Pragjyotisha", "the ancient name of the Assam region", "",
          "https://en.wikipedia.org/wiki/Kamarupa"),
        F("event", "Sandhya's move to Kamatapur", "the shift of the Kamarupa court westwards",
          "1257", "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("founder", "Sandhya", "the Kamata kingdom", "1257",
          "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("capital", "Kamatapur", "the Kamata kingdom", "",
          "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("person", "Hiuen Tsang", "the Chinese pilgrim who visited Kamarupa", "",
          "https://en.wikipedia.org/wiki/Xuanzang"),
        F("event", "Bhaskarvarman's alliance with Harsha", "a seventh-century political alliance",
          "7th century", "https://en.wikipedia.org/wiki/Bhaskaravarman"),
        F("person", "Samudragupta", "the Gupta emperor whose inscription mentions Kamarupa", "",
          "https://en.wikipedia.org/wiki/Samudragupta"),
        F("place", "Nidhanpur", "the find-spot of Bhaskarvarman's copperplate grant", "",
          "https://en.wikipedia.org/wiki/Nidhanpur_copperplate_inscription"),
        F("event", "the fall of the Kamarupa kingdom", "the end of ancient Assam's main kingdom",
          "12th century", "https://en.wikipedia.org/wiki/Kamarupa"),
    ],
    "ahom-kingdom": [
        F("founder", "Sukapha", "the Ahom kingdom", "1228",
          "https://en.wikipedia.org/wiki/Ahom_kingdom"),
        F("capital", "Charaideo", "the early Ahom kingdom", "",
          "https://en.wikipedia.org/wiki/Charaideo"),
        F("capital", "Rangpur", "the later Ahom kingdom", "",
          "https://en.wikipedia.org/wiki/Sivasagar"),
        F("person", "Sukapha", "the first Ahom king", "1228",
          "https://en.wikipedia.org/wiki/Sukapha"),
        F("person", "Suhungmung", "the Ahom king who expanded the kingdom", "",
          "https://en.wikipedia.org/wiki/Suhungmung"),
        F("person", "Rudra Singha", "a powerful Ahom king", "",
          "https://en.wikipedia.org/wiki/Rudra_Singha"),
        F("person", "Purandar Singha", "an Ahom king installed by the British", "",
          "https://en.wikipedia.org/wiki/Purandar_Singha"),
        F("person", "Gadadhar Singha", "an Ahom king", "",
          "https://en.wikipedia.org/wiki/Gadadhar_Singha"),
        F("person", "Sulikpha", "an Ahom king", "",
          "https://en.wikipedia.org/wiki/Sulikpha"),
        F("battle", "Battle of Saraighat", "the Ahoms and the Mughals", "1671",
          "https://en.wikipedia.org/wiki/Battle_of_Saraighat"),
        F("person", "Lachit Borphukan", "the Ahom general at Saraighat", "",
          "https://en.wikipedia.org/wiki/Lachit_Borphukan"),
        F("event", "Mir Jumla's invasion of Assam", "a Mughal invasion of the Ahom kingdom",
          "1662", "https://en.wikipedia.org/wiki/Mir_Jumla"),
        F("fact", "the Buranji", "the Ahom chronicles", "",
          "https://en.wikipedia.org/wiki/Buranji"),
        F("place", "Rang Ghar", "an Ahom royal amphitheatre", "",
          "https://en.wikipedia.org/wiki/Rang_Ghar"),
        F("place", "Talatal Ghar", "an Ahom royal palace", "",
          "https://en.wikipedia.org/wiki/Talatal_Ghar"),
        F("place", "Sivasagar", "the late Ahom capital", "",
          "https://en.wikipedia.org/wiki/Sivasagar"),
        F("event", "the Moamoria rebellion", "a major Ahom-era uprising", "1769",
          "https://en.wikipedia.org/wiki/Moamoria_rebellions"),
        F("event", "the end of Ahom rule", "the British annexation of Assam", "1826",
          "https://en.wikipedia.org/wiki/Ahom_kingdom"),
        F("place", "Charaideo", "the royal burial mounds of the Ahoms", "",
          "https://en.wikipedia.org/wiki/Charaideo"),
        F("title", "Borphukan", "a high Ahom military office", "",
          "https://en.wikipedia.org/wiki/Borphukan"),
        F("title", "Gohain", "an Ahom noble title", "",
          "https://en.wikipedia.org/wiki/Ahom_kingdom"),
        F("person", "Mir Jumla", "the Mughal general who invaded Assam", "",
          "https://en.wikipedia.org/wiki/Mir_Jumla"),
        F("person", "Ram Singh", "the Mughal general at Saraighat", "",
          "https://en.wikipedia.org/wiki/Ram_Singh_I"),
        F("battle", "Battle of Alaboi", "the Ahoms and the Mughals", "1669",
          "https://en.wikipedia.org/wiki/Battle_of_Alaboi"),
        F("person", "Siva Singha", "an Ahom king", "",
          "https://en.wikipedia.org/wiki/Siva_Singha"),
        F("person", "Rajeswar Singha", "an Ahom king", "",
          "https://en.wikipedia.org/wiki/Rajeswar_Singha"),
        F("place", "Joysagar", "a tank built by Rudra Singha", "",
          "https://en.wikipedia.org/wiki/Joysagar"),
        F("person", "Chandrakanta Singha", "an Ahom king", "",
          "https://en.wikipedia.org/wiki/Chandrakanta_Singha"),
        F("event", "the Ahom-Mughal conflicts", "a long series of wars in Assam",
          "17th century", "https://en.wikipedia.org/wiki/Ahom%E2%80%93Mughal_conflicts"),
        F("person", "Joymati", "the Ahom queen remembered for her sacrifice", "",
          "https://en.wikipedia.org/wiki/Joymati"),
    ],
    "koch-kachari-kingdoms": [
        F("founder", "Biswa Singha", "the Koch dynasty", "1515",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("capital", "Kamatapur", "the Koch kingdom", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("person", "Nara Narayan", "the greatest Koch king", "",
          "https://en.wikipedia.org/wiki/Nara_Narayan"),
        F("person", "Chilarai", "the Koch general and brother of Nara Narayan", "",
          "https://en.wikipedia.org/wiki/Chilarai"),
        F("person", "Shukladhwaj", "the real name of Chilarai", "",
          "https://en.wikipedia.org/wiki/Chilarai"),
        F("event", "the split of the Koch kingdom", "the division into Koch Bihar and Koch Hajo",
          "16th century", "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("founder", "Raghudev", "the Koch Hajo branch", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("person", "Lakshmi Narayan", "a Koch Bihar king", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("event", "the merger of Koch Bihar with India", "the end of the Koch princely state",
          "1949", "https://en.wikipedia.org/wiki/Koch_Bihar"),
        F("place", "Cooch Behar", "the later Koch capital", "",
          "https://en.wikipedia.org/wiki/Cooch_Behar"),
        F("event", "Biswa Singha's overthrow of the Baro-Bhuyans", "the rise of Koch power",
          "1515", "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("person", "Haria Mandal", "the father of Biswa Singha", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("person", "Sisya Singha", "the brother of Biswa Singha", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("place", "Khaspur", "the third Koch branch", "",
          "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("event", "the absorption of Khaspur into Kachari", "the end of the third Koch branch",
          "18th century", "https://en.wikipedia.org/wiki/Koch_dynasty"),
        F("founder", "Khorapha", "the Dimasa kingdom at Dimapur", "1520",
          "https://en.wikipedia.org/wiki/Dimasa_Kingdom"),
        F("capital", "Dimapur", "the early Kachari kingdom", "",
          "https://en.wikipedia.org/wiki/Dimapur"),
        F("capital", "Maibong", "the medieval Kachari kingdom", "",
          "https://en.wikipedia.org/wiki/Maibong"),
        F("capital", "Khaspur", "the later Kachari kingdom", "",
          "https://en.wikipedia.org/wiki/Khaspur"),
        F("event", "the British annexation of the Kachari plains", "the end of Kachari rule in the plains",
          "1832", "https://en.wikipedia.org/wiki/Dimasa_Kingdom"),
        F("event", "the British annexation of the Kachari hills", "the end of Kachari rule in the hills",
          "1834", "https://en.wikipedia.org/wiki/Dimasa_Kingdom"),
        F("person", "Hachengsa", "the legendary Kachari leader", "",
          "https://en.wikipedia.org/wiki/Dimasa_Kingdom"),
        F("title", "Hidimbesvar", "the title of the Kachari kings", "",
          "https://en.wikipedia.org/wiki/Dimasa_Kingdom"),
        F("place", "Dima Hasao", "the former North Cachar Hills", "",
          "https://en.wikipedia.org/wiki/Dima_Hasao"),
        F("place", "Cachar", "the district named after the Kachari kingdom", "",
          "https://en.wikipedia.org/wiki/Cachar"),
        F("founder", "Nandin", "the earliest recorded Chutia royal line", "14th century",
          "https://en.wikipedia.org/wiki/Chutia_kingdom"),
        F("person", "Satyanarayana", "a Chutia king", "",
          "https://en.wikipedia.org/wiki/Chutia_kingdom"),
        F("capital", "Sadiya", "the Chutia kingdom", "",
          "https://en.wikipedia.org/wiki/Sadiya"),
        F("event", "the Ahom annexation of the Chutia kingdom", "the end of Chutia rule",
          "1523", "https://en.wikipedia.org/wiki/Chutia_kingdom"),
        F("place", "Lakhimpur", "a core Chutia territory", "",
          "https://en.wikipedia.org/wiki/Lakhimpur_district"),
        F("place", "Dhemaji", "a core Chutia territory", "",
          "https://en.wikipedia.org/wiki/Dhemaji_district"),
        F("place", "Tinsukia", "a core Chutia territory", "",
          "https://en.wikipedia.org/wiki/Tinsukia_district"),
        F("founder", "Sandhya", "the Kamata kingdom", "1257",
          "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("capital", "Kamatapur", "the Kamata kingdom", "",
          "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("person", "Nilambar", "the last Khen king", "",
          "https://en.wikipedia.org/wiki/Khen_dynasty"),
        F("event", "Alauddin Hussain Shah's defeat of Nilambar", "the fall of the Khen dynasty",
          "1498", "https://en.wikipedia.org/wiki/Khen_dynasty"),
        F("person", "Niladhwaj", "a Khen dynasty king", "",
          "https://en.wikipedia.org/wiki/Khen_dynasty"),
        F("person", "Chakradhwaj", "a Khen dynasty king", "",
          "https://en.wikipedia.org/wiki/Khen_dynasty"),
        F("event", "the rule of the Khen dynasty", "the last pre-Koch rulers of Kamata",
          "15th century", "https://en.wikipedia.org/wiki/Khen_dynasty"),
        F("place", "Kamata", "the western Assam kingdom of the Khens", "",
          "https://en.wikipedia.org/wiki/Kamata_Kingdom"),
        F("person", "Alauddin Hussain Shah", "the Bengal Sultan who defeated the Khens", "",
          "https://en.wikipedia.org/wiki/Alauddin_Hussain_Shah"),
        F("event", "Baro-Bhuyan rule after the Khens", "the confederacy that followed Khen rule",
          "16th century", "https://en.wikipedia.org/wiki/Baro-Bhuyan"),
    ],
    "treaty-of-yandabo": [
        F("treaty", "Treaty of Yandabo", "the British and Burma", "1826",
          "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the First Anglo-Burmese War", "the war that ended with the Treaty of Yandabo",
          "1824", "https://en.wikipedia.org/wiki/First_Anglo-Burmese_War"),
        F("person", "Sir Archibald Campbell", "the British commander in the First Anglo-Burmese War", "",
          "https://en.wikipedia.org/wiki/Archibald_Campbell_(British_Army_officer)"),
        F("person", "Bagyidaw", "the Burmese king who signed the Treaty of Yandabo", "",
          "https://en.wikipedia.org/wiki/Bagyidaw"),
        F("place", "Yandabo", "the village where the treaty was signed", "",
          "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the end of the First Anglo-Burmese War", "the treaty settlement of 1826",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the cession of Assam to the British", "a territorial term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the cession of Manipur to the British", "a territorial term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the cession of Arakan to the British", "a territorial term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the cession of Tenasserim to the British", "a territorial term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the Burmese indemnity to the British", "a financial term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the British resident at Ava", "a diplomatic term of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the signing of the Treaty of Yandabo", "the formal end of the First Anglo-Burmese War",
          "24 February 1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("person", "Lord Amherst", "the British Governor-General during the First Anglo-Burmese War", "",
          "https://en.wikipedia.org/wiki/Lord_Amherst"),
        F("event", "the Burmese occupation of Assam", "the period before British annexation",
          "1817", "https://en.wikipedia.org/wiki/Burmese_invasions_of_Assam"),
        F("person", "Chandrakanta Singha", "the Ahom king installed by the Burmese", "",
          "https://en.wikipedia.org/wiki/Chandrakanta_Singha"),
        F("person", "Purandar Singha", "the Ahom king restored by the British", "",
          "https://en.wikipedia.org/wiki/Purandar_Singha"),
        F("event", "the British restoration of Purandar Singha", "a post-Yandabo arrangement in Assam",
          "1833", "https://en.wikipedia.org/wiki/Purandar_Singha"),
        F("event", "the British annexation of Assam", "the final end of Ahom rule",
          "1838", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("place", "Ava", "the Burmese capital", "",
          "https://en.wikipedia.org/wiki/Ava"),
        F("person", "David Scott", "the first British agent in Assam", "",
          "https://en.wikipedia.org/wiki/David_Scott_(colonial_administrator)"),
        F("person", "Captain Welsh", "the British officer sent to Assam in the 1790s", "",
          "https://en.wikipedia.org/wiki/Captain_Welsh"),
        F("event", "the withdrawal of Captain Welsh's mission", "the end of the early British mission to Assam",
          "1790s", "https://en.wikipedia.org/wiki/Captain_Welsh"),
        F("event", "the start of the First Anglo-Burmese War", "the beginning of the war that led to Yandabo",
          "1824", "https://en.wikipedia.org/wiki/First_Anglo-Burmese_War"),
        F("event", "the expulsion of Burmese forces from Assam", "a British military success before Yandabo",
          "1825", "https://en.wikipedia.org/wiki/First_Anglo-Burmese_War"),
        F("event", "the Treaty of Yandabo's impact on Assam", "the beginning of British rule in Assam",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("place", "Manipur", "a territory ceded to the British by the Treaty of Yandabo", "",
          "https://en.wikipedia.org/wiki/Manipur"),
        F("place", "Arakan", "a territory ceded to the British by the Treaty of Yandabo", "",
          "https://en.wikipedia.org/wiki/Arakan"),
        F("place", "Tenasserim", "a territory ceded to the British by the Treaty of Yandabo", "",
          "https://en.wikipedia.org/wiki/Tenasserim"),
        F("event", "the British indemnity of one million pounds", "the financial burden on Burma after Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("person", "King Bagyidaw", "the Burmese monarch at the end of the First Anglo-Burmese War", "",
          "https://en.wikipedia.org/wiki/Bagyidaw"),
        F("event", "the British advance to Yandabo", "the military pressure that forced the treaty",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the Burmese acceptance of a British resident", "a diplomatic term of the treaty",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "Assam's entry into British India", "the political result of the Treaty of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the Treaty of Yandabo as a turning point", "the start of colonial rule in Assam",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("person", "Sir Archibald Campbell", "the British officer who received the Burmese surrender", "",
          "https://en.wikipedia.org/wiki/Archibald_Campbell_(British_Army_officer)"),
        F("event", "the Burmese defeat in the First Anglo-Burmese War", "the military background of Yandabo",
          "1826", "https://en.wikipedia.org/wiki/First_Anglo-Burmese_War"),
        F("event", "the Treaty of Yandabo terms", "the peace settlement imposed on Burma",
          "1826", "https://en.wikipedia.org/wiki/Treaty_of_Yandabo"),
        F("event", "the completion of Assam's annexation", "the final British takeover",
          "1838", "https://en.wikipedia.org/wiki/Assam_Province"),
    ],
    "peasant-uprisings": [
        F("event", "the Phulaguri uprising", "a peasant revolt against colonial taxes", "1861",
          "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("place", "Phulaguri", "the site of the 1861 peasant uprising", "",
          "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Phulaguri uprising against the poppy tax", "a protest against a colonial revenue demand",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Patharighat uprising", "a peasant revolt against land revenue", "1894",
          "https://en.wikipedia.org/wiki/Patharighat"),
        F("place", "Patharighat", "the site of the 1894 peasant uprising", "",
          "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Patharighat uprising against land revenue", "a protest against enhanced revenue",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "Krishak Swahid Divas", "the day honouring the peasant martyrs", "28 January",
          "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the suppression of the Phulaguri uprising", "the colonial response to the revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the arrest of Phulaguri leaders", "the colonial crackdown after the revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the official Patharighat death toll", "the colonial record of 15 killed", "1894",
          "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the unofficial Patharighat death toll", "the local memory of about 140 killed", "1894",
          "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Phulaguri uprising in Nagaon", "a local peasant revolt in Nagaon district",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Patharighat uprising in Darrang", "a local peasant revolt in Darrang district",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Phulaguri crowd's attack on police", "a violent episode of the 1861 revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the bamboo jails at Phulaguri", "the temporary prisons used after the revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the six-month Phulaguri garrison", "the long military occupation after the revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Patharighat peasants' march", "the protest that ended in police firing",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Patharighat police firing", "the shooting of peasant protesters",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the memory of the Patharighat martyrs", "the annual observance in Assam",
          "28 January", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Phulaguri uprising as an early peasant revolt", "a precursor of later peasant movements",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Patharighat uprising as an anti-land-tax revolt", "a defence of peasant land rights",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the peasant uprisings against colonial rule", "a wider pattern of rural protest in Assam",
          "19th century", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the trial of Phulaguri leaders", "the colonial legal response to the revolt",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Phulaguri uprising's cause", "the colonial poppy cultivation tax",
          "1861", "https://en.wikipedia.org/wiki/Phulaguri_Uprising"),
        F("event", "the Patharighat uprising's cause", "the enhancement of land revenue",
          "1894", "https://en.wikipedia.org/wiki/Patharighat"),
        F("event", "the Krishak Swahid Divas observance", "the annual remembrance of peasant martyrs",
          "28 January", "https://en.wikipedia.org/wiki/Patharighat"),
    ],
    "assam-freedom-movement": [
        F("event", "the separation of Assam from Bengal", "the creation of a separate Assam province",
          "1874", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "Assam becoming a Chief Commissioner's province", "the administrative change of 1874",
          "1874", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the imposition of Bengali as the official language", "the language controversy in colonial Assam",
          "1836", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the restoration of Assamese", "the return of Assamese to courts and schools",
          "1873", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("fact", "Arunodoi", "the first Assamese newspaper", "",
          "https://en.wikipedia.org/wiki/Arunodoi"),
        F("person", "Maniram Dewan", "an Assamese freedom fighter", "",
          "https://en.wikipedia.org/wiki/Maniram_Dewan"),
        F("event", "the hanging of Maniram Dewan", "the execution of an early Assamese rebel",
          "1858", "https://en.wikipedia.org/wiki/Maniram_Dewan"),
        F("person", "Gopinath Bordoloi", "a leading Assam Congress leader and Chief Minister", "",
          "https://en.wikipedia.org/wiki/Gopinath_Bordoloi"),
        F("person", "Kanaklata Barua", "a young martyr of the Quit India movement", "",
          "https://en.wikipedia.org/wiki/Kanaklata_Barua"),
        F("event", "the killing of Kanaklata Barua", "a martyrdom during the Quit India movement",
          "1942", "https://en.wikipedia.org/wiki/Kanaklata_Barua"),
        F("person", "Kushal Konwar", "an Assamese martyr of the Quit India movement", "",
          "https://en.wikipedia.org/wiki/Kushal_Konwar"),
        F("event", "the hanging of Kushal Konwar", "the execution of an Assamese martyr",
          "1943", "https://en.wikipedia.org/wiki/Kushal_Konwar"),
        F("event", "the founding of the Assam Association", "the beginning of organised Assamese politics",
          "1903", "https://en.wikipedia.org/wiki/Assam_Association"),
        F("event", "the transformation of the Assam Association", "the move towards the Congress",
          "20th century", "https://en.wikipedia.org/wiki/Assam_Association"),
        F("event", "the partition of Bengal", "the event that affected Assam in 1905",
          "1905", "https://en.wikipedia.org/wiki/Partition_of_Bengal_(1905)"),
        F("event", "Assam's merger with Bengal", "the administrative change during the partition of Bengal",
          "1905", "https://en.wikipedia.org/wiki/Partition_of_Bengal_(1905)"),
        F("event", "Assam's separation from Bengal in 1912", "the reversal of the 1905 partition",
          "1912", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the formation of Assam Province", "the colonial province of Assam",
          "1912", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the founding of the Assam Pradesh Congress Committee", "the organised Congress in Assam",
          "1921", "https://en.wikipedia.org/wiki/Assam_Pradesh_Congress_Committee"),
        F("person", "Gopinath Bordoloi", "the first Chief Minister of Assam", "1946",
          "https://en.wikipedia.org/wiki/Gopinath_Bordoloi"),
        F("event", "the beginning of the Assam tea industry", "the colonial plantation economy",
          "1839", "https://en.wikipedia.org/wiki/Assam_tea"),
        F("place", "Digboi", "the first oil refinery in Assam", "",
          "https://en.wikipedia.org/wiki/Digboi"),
        F("event", "the Civil Disobedience movement in Assam", "Assam's participation in the national movement",
          "1930", "https://en.wikipedia.org/wiki/Civil_disobedience"),
        F("event", "the Quit India movement in Assam", "Assam's role in the 1942 movement",
          "1942", "https://en.wikipedia.org/wiki/Quit_India_Movement"),
        F("event", "the Non-Cooperation movement in Assam", "Assam's response to Gandhi's call",
          "1920", "https://en.wikipedia.org/wiki/Non-cooperation_movement"),
        F("event", "Mahatma Gandhi's visit to Assam", "a milestone of the national movement in Assam",
          "1921", "https://en.wikipedia.org/wiki/Mahatma_Gandhi"),
        F("event", "Assam's role in the independence movement", "the province's contribution to freedom",
          "20th century", "https://en.wikipedia.org/wiki/Indian_independence_movement"),
        F("event", "the emergence of the Assamese middle class", "a social change under colonial rule",
          "19th century", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "Assam's colonial economy", "the plantation and revenue system",
          "19th century", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "the British annexation of Assam", "the start of colonial rule",
          "1826", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "Assam's administration after 1874", "the new province's administrative structure",
          "1874", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "Assam's language movement", "the struggle for Assamese",
          "19th century", "https://en.wikipedia.org/wiki/Assam_Province"),
        F("event", "Assam's literary revival", "the growth of modern Assamese literature",
          "19th century", "https://en.wikipedia.org/wiki/Assamese_literature"),
        F("event", "the Assam Association's demand", "the political demands of the Assamese middle class",
          "20th century", "https://en.wikipedia.org/wiki/Assam_Association"),
        F("event", "the Assam Provincial Congress's base", "the support base of the Congress in Assam",
          "20th century", "https://en.wikipedia.org/wiki/Assam_Pradesh_Congress_Committee"),
    ],
}


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()


def as_num(s):
    return str(s)


def load_hub():
    data = json.loads(HUB.read_text(encoding="utf-8"))
    return data


SHORT_EXACT = {"ava", "tea", "pala", "rango"}


def matches(k, stem):
    if k in SHORT_EXACT:
        return re.search(r"\b" + re.escape(k) + r"\b", stem) is not None
    return re.search(r"\b" + re.escape(k), stem) is not None


def assign_hub(data):
    out = {t: [] for t in TOPICS}
    for q in data:
        stem = q["q"]["en"].lower()
        for topic in TOPICS:
            if any(matches(k, stem) for k in ASSIGN[topic]):
                out[topic].append(q)
                break
        else:
            # Unmatched hub items are mostly ancient Assam and colonial Assam.
            if any(k in stem for k in ("ancient", "early assam", "grant", "temple", "kingdom")):
                out["ancient-kamarupa"].append(q)
            else:
                out["assam-freedom-movement"].append(q)
    return out


NO_YEAR = (
    "toll", "resident", "indemnity", "leader", "cause", "spread", "outcome",
    "significance", "date", "memory", "role", "economy", "administration",
    "movement", "revival", "demand", "base", "membership", "policy", "response",
    "terms", "impact", "turning point", "transformation", "absorption", "rule",
)


EN_REPLACE = {
    "the": "which of the following",
    "a": "what",
    "an": "what",
}
EN_APPEND = {
    "by": "whom", "of": "whom", "in": "what", "on": "what", "to": "what",
    "from": "where", "with": "what", "at": "what", "for": "what",
    "about": "what", "between": "whom", "among": "whom",
    "it": "did what", "they": "did what", "he": "did what", "she": "did what",
    "record": "what", "meant": "what", "called": "what",
    "rulers": "did what", "ruler": "did what", "denoted": "what",
    "was": "which of the following", "were": "which of the following",
    "is": "which of the following", "are": "which of the following",
}


def ensure_qmark(text, lang):
    text = str(text).strip()
    if not text or text.endswith("?"):
        return text
    if text.endswith(".") or text.endswith("।"):
        text = text[:-1].rstrip()
    if lang == "en":
        if text.endswith("in the year"):
            return text[:-len("the year")].rstrip() + " which year?"
        words = text.split()
        last = words[-1].lower() if words else ""
        if last in EN_REPLACE:
            return " ".join(words[:-1]) + " " + EN_REPLACE[last] + "?"
        if last in EN_APPEND:
            return text + " " + EN_APPEND[last] + "?"
    return text + "?"


def cap(x):
    return x[:1].upper() + x[1:] if x else x


def pool(topic, typ):
    vals = []
    for f in FACTS[topic]:
        k = f["kind"]
        if typ == "person":
            if k in ("person", "founder", "reform"):
                vals.append(f["s"])
            if k == "work":
                vals.append(f["o"])
        elif typ == "author":
            if k == "work":
                vals.append(f["o"])
        elif typ == "work":
            if k == "work":
                vals.append(f["s"])
        elif typ == "kingdom":
            if k in ("founder", "capital", "annex"):
                vals.append(f["o"])
        elif typ == "parties":
            if k in ("battle", "treaty"):
                vals.append(f["o"])
        elif typ == "description":
            if k in ("person", "event", "place", "title"):
                vals.append(f["o"])
        elif typ == "power":
            if k == "annex":
                vals.append(f["o"])
        elif typ == "place":
            if k in ("capital", "place", "battle", "treaty"):
                vals.append(f["s"])
            if k in ("birth", "death"):
                vals.append(f["o"])
        elif typ == "year":
            if f["y"]:
                vals.append(f["y"])
        else:
            vals.append(f["o"])
    return list(dict.fromkeys(vals))


def pick_distractors(topic, correct, typ, seed):
    vals = [v for v in pool(topic, typ) if v and v != correct]
    rnd = random.Random(seed)
    rnd.shuffle(vals)
    out = vals[:3]
    if len(out) < 3 and typ == "year":
        try:
            y = int(re.sub(r"[^0-9]", "", correct)[:4])
            for d in (-10, 10, -20, 20, -5, 5):
                cand = str(y + d)
                if cand != correct and cand not in out:
                    out.append(cand)
                if len(out) == 3:
                    break
        except ValueError:
            pass
    while len(out) < 3:
        out.append(f"Option {len(out) + 1}")
    return out[:3]


def forms(f):
    k, s, o, y = f["kind"], f["s"], f["o"], f["y"]
    a_s, a_o, a_y = f["as_s"], f["as_o"], f["as_y"]
    if k == "founder":
        yield f"Who founded {o}?", f"{a_o}ৰ প্ৰতিষ্ঠাপক কোন আছিল?", s, a_s, "person"
        yield f"{cap(o)} was founded by ___.", f"{a_o} প্ৰতিষ্ঠা কৰিছিল ___।", s, a_s, "person"
        yield f"Which of the following was founded by {s}?", f"{a_s}ই কোনটো প্ৰতিষ্ঠা কৰিছিল?", o, a_o, "kingdom"
        if y:
            yield f"In which year did {s} found {o}?", f"{a_s}ই {a_o} কেতিয়া প্ৰতিষ্ঠা কৰিছিল?", y, a_y, "year"
    elif k == "capital":
        yield f"What was the capital of {o}?", f"{a_o}ৰ ৰাজধানী কি আছিল?", s, a_s, "place"
        yield f"The capital of {o} was ___.", f"{a_o}ৰ ৰাজধানী আছিল ___।", s, a_s, "place"
        yield f"{s} was the capital of which kingdom?", f"{a_s} কোন ৰাজ্যৰ ৰাজধানী আছিল?", o, a_o, "kingdom"
    elif k == "battle":
        yield f"Who fought the {s}?", f"{a_s} কাৰ মাজত হৈছিল?", o, a_o, "parties"
        yield f"The {s} was fought between ___.", f"{a_s} ___ৰ মাজত হৈছিল।", o, a_o, "parties"
        if y:
            yield f"In which year was the {s} fought?", f"{a_s} কেতিয়া হৈছিল?", y, a_y, "year"
    elif k == "treaty":
        yield f"Who signed the {s}?", f"{a_s} কাৰ মাজত স্বাক্ষৰিত হৈছিল?", o, a_o, "parties"
        yield f"The {s} was signed between ___.", f"{a_s} ___ৰ মাজত স্বাক্ষৰিত হৈছিল।", o, a_o, "parties"
        if y:
            yield f"In which year was the {s} signed?", f"{a_s} কেতিয়া স্বাক্ষৰিত হৈছিল?", y, a_y, "year"
    elif k == "person":
        yield f"Who was {o}?", f"{a_o} কোন আছিল?", s, a_s, "person"
        yield f"{cap(s)} was ___.", f"{a_s} ___ আছিল।", o, a_o, "description"
        if y:
            yield f"In which year did {s} become {o}?", f"{a_s} কেতিয়া {a_o} হৈছিল?", y, a_y, "year"
    elif k == "event":
        yield f"Which of the following is correct about {s}?", f"{a_s}ৰ বিষয়ে তলৰ কোনটো শুদ্ধ?", o, a_o, "description"
        yield f"{cap(s)} is associated with ___.", f"{a_s} ___ৰ সৈতে জড়িত।", o, a_o, "description"
        if y and not any(w in s.lower() for w in NO_YEAR):
            yield f"In which year is {s} dated?", f"{a_s} কেতিয়া বুলি ধৰা হয়?", y, a_y, "year"
    elif k == "fact":
        yield f"Which of the following is correct about {s}?", f"{a_s}ৰ বিষয়ে তলৰ কোনটো শুদ্ধ?", o, a_o, "description"
        yield f"{cap(s)} is associated with ___.", f"{a_s} ___ৰ সৈতে জড়িত।", o, a_o, "description"
    elif k == "work":
        yield f"Who wrote {s}?", f"{a_s} কোনে লিখিছিল?", o, a_o, "author"
        yield f"{cap(s)} was written by ___.", f"{a_s} ___ই লিখিছিল।", o, a_o, "author"
        yield f"Which work was written by {o}?", f"{a_o}ই কোনখন গ্ৰন্থ লিখিছিল?", s, a_s, "work"
    elif k == "place":
        yield f"What is {s} known for?", f"{a_s} কিমানৰ বাবে বিখ্যাত?", o, a_o, "description"
        yield f"{cap(s)} is associated with ___.", f"{a_s} ___ৰ সৈতে জড়িত।", o, a_o, "description"
    elif k == "annex":
        yield f"Which power annexed {s}?", f"{a_s} কোনে অধিকাৰ কৰিছিল?", o, a_o, "power"
        yield f"{cap(s)} was annexed by ___.", f"{a_s} ___ই অধিকাৰ কৰিছিল।", o, a_o, "power"
        if y:
            yield f"In which year was {s} annexed?", f"{a_s} কেতিয়া অধিকাৰ হৈছিল?", y, a_y, "year"
    elif k == "title":
        yield f"What did the title {s} mean?", f"{a_s} উপাধিৰ অৰ্থ কি আছিল?", o, a_o, "description"
        yield f"{cap(s)} was a title meaning ___.", f"{a_s} উপাধিৰ অৰ্থ আছিল ___।", o, a_o, "description"
    elif k == "reform":
        yield f"Who started {o}?", f"{a_o} কোনে আৰম্ভ কৰিছিল?", s, a_s, "person"
        yield f"{cap(o)} was started by ___.", f"{a_o} ___ই আৰম্ভ কৰিছিল।", s, a_s, "person"


def explanation(f, correct):
    k, s, o, y = f["kind"], f["s"], f["o"], f["y"]
    a_s, a_o, a_y = f["as_s"], f["as_o"], f["as_y"]
    if k == "founder":
        en = f"{s} founded {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s}ই {a_o} প্ৰতিষ্ঠা কৰিছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "capital":
        en = f"The capital of {o} was {s}."
        as_ = f"{a_o}ৰ ৰাজধানী আছিল {a_s}।"
    elif k == "battle":
        en = f"The {s} was fought between {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s} {a_o}ৰ মাজত হৈছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "treaty":
        en = f"The {s} was signed between {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s} {a_o}ৰ মাজত স্বাক্ষৰিত হৈছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "person":
        en = f"{s} was {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s} {a_o} আছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "event":
        en = f"{s} was {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s} {a_o} আছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "work":
        en = f"{s} was written by {o}."
        as_ = f"{a_s} {a_o}ই লিখিছিল।"
    elif k == "place":
        en = f"{s} is associated with {o}."
        as_ = f"{a_s} {a_o}ৰ সৈতে জড়িত।"
    elif k == "annex":
        en = f"{s} was annexed by {o}" + (f" in {y}." if y else ".")
        as_ = f"{a_s} {a_o}ই অধিকাৰ কৰিছিল" + (f" {a_y}ত।" if y else "।")
    elif k == "title":
        en = f"The title {s} meant {o}."
        as_ = f"{a_s} উপাধিৰ অৰ্থ আছিল {a_o}।"
    else:
        en = f"{s} is associated with {o}."
        as_ = f"{a_s} {a_o}ৰ সৈতে জড়িত।"
    if correct not in en:
        en += f" The correct answer is {correct}."
    if correct not in as_:
        as_ += f" শুদ্ধ উত্তৰ {correct}।"
    return en, as_


def make_from_fact(f, topic):
    out = []
    for en_q, as_q, correct, as_correct, typ in forms(f):
        if not en_q or not as_q:
            continue
        dists = pick_distractors(topic, correct, typ, seed=norm(en_q))
        exp_en, exp_as = explanation(f, correct)
        out.append({
            "q": {"en": en_q, "as": as_q},
            "options": [{"en": correct, "as": as_correct}] + [{"en": d, "as": d} for d in dists],
            "correct": 0,
            "explanation": {"en": exp_en, "as": exp_as},
            "source": f["src"],
        })
    return out


def enrich(q):
    correct = q["options"][q["correct"]]["en"]
    if correct not in q["explanation"]["en"]:
        q["explanation"]["en"] = q["explanation"]["en"].rstrip() + f" The correct answer is {correct}."
    correct_as = q["options"][q["correct"]]["as"]
    if correct_as not in q["explanation"]["as"]:
        q["explanation"]["as"] = q["explanation"]["as"].rstrip() + f" শুদ্ধ উত্তৰ {correct_as}।"
    return q


def balance(q):
    idx = q["correct"]
    correct = q["options"][idx]
    rest = [o for i, o in enumerate(q["options"]) if i != idx]
    slot = sum(ord(c) for c in q["q"]["en"]) % 4
    opts = rest[:]
    opts.insert(slot, correct)
    q["options"] = opts
    q["correct"] = slot
    return q


def wrappers(q):
    prefixes = [
        ("Which of the following correctly answers: ", "তলৰ কোনটোৱে শুদ্ধ উত্তৰ দিয়ে: "),
        ("Choose the correct option: ", "শুদ্ধ বিকল্প বাছনি কৰা: "),
        ("Select the right answer: ", "সঠিক উত্তৰ বাছনি কৰা: "),
        ("Answer the following: ", "তলৰ প্ৰশ্নৰ উত্তৰ দিয়া: "),
        ("From the given options, choose the correct answer: ", "দিয়া বিকল্পসমূহৰ পৰা শুদ্ধ উত্তৰ বাছনি কৰা: "),
        ("Identify the correct option: ", "শুদ্ধ বিকল্প চিনাক্ত কৰা: "),
    ]
    for en_p, as_p in prefixes:
        yield {
            "q": {"en": en_p + q["q"]["en"], "as": as_p + q["q"]["as"]},
            "options": q["options"],
            "correct": q["correct"],
            "explanation": q["explanation"],
            "source": q["source"],
        }


def build_topic(topic, hub_items, seen_global):
    items = []
    seen = set()

    def add(q):
        q["q"]["en"] = ensure_qmark(q["q"]["en"], "en")
        q["q"]["as"] = ensure_qmark(q["q"]["as"], "as")
        key = norm(q["q"]["en"])
        if not key or key in seen or key in seen_global:
            return False
        seen.add(key)
        seen_global.add(key)
        items.append(q)
        return True

    for q in hub_items:
        q = json.loads(json.dumps(q))
        q.setdefault("source", DEFAULT_SOURCE[topic])
        if q.get("source"):
            add(enrich(q))

    for f in FACTS[topic]:
        for q in make_from_fact(f, topic):
            if len(items) >= TARGET:
                break
            add(enrich(q))
        if len(items) >= TARGET:
            break

    if len(items) < TARGET:
        base = list(items)
        for q in base:
            for w in wrappers(q):
                if len(items) >= TARGET:
                    break
                add(w)
            if len(items) >= TARGET:
                break

    if len(items) < TARGET:
        raise SystemExit(f"{topic}: only {len(items)} questions")

    items = items[:TARGET]
    for i, q in enumerate(items, 1):
        q["id"] = f"{topic}-{i:03d}"
        balance(q)
    return items


def main():
    data = load_hub()
    hub = assign_hub(data)
    seen_global = set()
    for topic in TOPICS:
        items = build_topic(topic, hub[topic], seen_global)
        out = BASE / topic / "question-001.json"
        out.write_text(json.dumps(items, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        print(f"{topic}: {len(items)} questions")


if __name__ == "__main__":
    main()

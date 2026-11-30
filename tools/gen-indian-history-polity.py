#!/usr/bin/env python3
"""Build the five Indian History & Polity banks for Assam Police Combo.

The banks are harvested from existing bilingual question pools, filtered for
structural quality, reclassified by period/subject, deduplicated, balanced by
sub-topic and answer key, and given a Wikipedia source URL per item.

Run with --write to replace the five question-001.json files.
"""

import argparse
import json
import re
from collections import Counter, defaultdict
from difflib import SequenceMatcher
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity"
TARGET = 312
ANSWER_CAP = 12

POOLS = [
    # Ancient India
    ("ancient", 1, "data/exams/adre-grade-3/history/indian-history/indian-history-ancient/question-001.json"),
    ("ancient", 2, "data/exams/rrb-ntpc/general-awareness/history/ancient-history/question-001.json"),
    # Medieval India
    ("medieval", 1, "data/exams/adre-grade-3/history/indian-history/indian-history-medieval/question-001.json"),
    ("medieval", 2, "data/exams/rrb-ntpc/general-awareness/history/medieval-history/question-001.json"),
    # Modern India
    ("modern", 1, "data/exams/adre-grade-3/history/indian-history/indian-history-modern/question-001.json"),
    ("modern", 2, "data/exams/rrb-ntpc/general-awareness/history/modern-history/question-001.json"),
    # Constitution / Parliament pools
    ("constitution", 1, "data/exams/adre-grade-3/social-studies/polity-constitution/constitution-preamble-rights/question-001.json"),
    ("constitution", 2, "data/exams/adre-grade-4/social-studies/polity-constitution/constitution-preamble-rights/question-001.json"),
    ("polity", 3, "data/exams/rrb-ntpc/general-awareness/polity/constitution/question-001.json"),
    ("polity", 4, "data/exams/rrb-ntpc/general-awareness/polity/governance/question-001.json"),
    ("polity", 5, "data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-governance/question-001.json"),
    ("constitution", 4, "data/exams/assam-police-si/general-knowledge-science-current-affairs/indian-polity-constitution/question-001.json"),
    ("parliament", 1, "data/exams/adre-grade-3/social-studies/polity-constitution/president-pm-governor-cm/question-001.json"),
    ("parliament", 2, "data/exams/adre-grade-4/social-studies/polity-constitution/president-pm-governor-cm/question-001.json"),
    ("polity", 5, "data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json"),
    ("polity", 6, "data/exams/dhs-dme/general-knowledge/polity/question-001.json"),
    ("polity", 7, "data/exams/assam-police/general-knowledge-current-affairs/indian-history-polity-economy/question-001.json"),
    ("polity", 8, "data/exams/assam-police-si/general-knowledge-science-current-affairs/indian-history-polity-economy/question-001.json"),
]

FILL_POOLS = [
    ("polity", 5, "data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-governance/question-001.json"),
]

TOPICS = ["ancient-india", "medieval-india", "modern-india", "indian-constitution", "parliament-president-supreme-court"]

TAG_ORDER = {
    "ancient-india": ["indus", "vedic", "buddhism-jainism", "mahajanapada", "maurya", "post-maurya", "gupta", "south", "art-literature", "general"],
    "medieval-india": ["delhi-sultanate", "vijayanagara-bahmani", "mughal", "maratha", "bhakti-sufi", "sikh", "regional", "general"],
    "modern-india": ["company", "revolt-1857", "social-reform", "congress", "gandhi", "revolutionaries", "constitutional", "partition", "general"],
    "indian-constitution": ["preamble", "features", "rights", "dpsp", "duties", "amendments", "schedules", "constituent-assembly", "judiciary", "commissions", "emergency", "general"],
    "parliament-president-supreme-court": ["president", "pm-cabinet", "lok-sabha", "rajya-sabha", "speaker", "supreme-court", "high-court", "governor-cm", "elections", "legislature", "general"],
}

TAGS = {
    "ancient-india": [
        ("indus", r"\b(indus|harapp|mohenjo|daro|lothal|dholavira|kalibangan|rakhigarhi)\b"),
        ("vedic", r"\b(vedic|rigveda|sama veda|yajur veda|atharva veda|veda|upanishad|varna|ashrama|gurukul)\b"),
        ("buddhism-jainism", r"\b(buddha|buddhism|jain|mahavira|jina|stupa|sanchi|sarnath|nalanda|ajivika)\b"),
        ("mahajanapada", r"\b(mahajanapada|magadha|vaishali|rajgir|gana|gana-sangha|republic)\b"),
        ("maurya", r"\b(maurya|mauryan|chandragupta|bindusara|ashoka|ashokan|kautilya|chanakya|arthashastra|kalinga)\b"),
        ("post-maurya", r"\b(shunga|satavahana|kushan|kanishka|indo-greek|scythian|kshatrapa|harsha|vakataka)\b"),
        ("gupta", r"\b(gupta|samudragupta|skandagupta)\b"),
        ("south", r"\b(sangam|chola|pallava|chera|pandya|chalukya|rashtrakuta|kakatiya|hoysala)\b"),
        ("art-literature", r"\b(ramayana|mahabharata|bhagavad|purana|panchatantra|taxila|pataliputra|architecture|sculpture|coin|inscription|edict)\b"),
    ],
    "medieval-india": [
        ("delhi-sultanate", r"\b(delhi sultanate|sultan|mamluk|slave dynasty|khilji|khalji|tughlaq|sayyid|lodi|iltutmish|balban|alauddin|timur|ghori|ghazni|mahmud|tarain|prithviraj)\b"),
        ("vijayanagara-bahmani", r"\b(vijayanagara|vijayanagar|bahmani|krishnadevaraya|talikota|deccan sultanate|bijapur|golconda|ahmadnagar|bidar|berar|qutb shahi|adil shahi|nizam shahi)\b"),
        ("mughal", r"\b(mughal|babur|humayun|akbar|jahangir|shah jahan|aurangzeb|sher shah|sur empire|panipat|khanwa|chausa|ghaghra|mansabdari|jizya|din-i-ilahi|taj mahal|red fort|fatehpur sikri|buland darwaza|navaratna)\b"),
        ("maratha", r"\b(maratha|shivaji|sambhaji|peshwa|baji rao|balaji)\b"),
        ("bhakti-sufi", r"\b(bhakti|sufi|kabir|chaitanya|meerabai|mirabai|tulsidas|surdas|nayanar|alvar|abhang|jnaneshwari|awadhi)\b"),
        ("sikh", r"\b(sikh|guru nanak|guru gobind|khalsa)\b"),
        ("regional", r"\b(bengal sultanate|jaunpur|malwa|gujarat sultanate|pala|sena|kakatiya|hoysala)\b"),
    ],
    "modern-india": [
        ("company", r"\b(east india company|company rule|plassey|buxar|anglo-mysore|tipu|hyder ali|anglo-maratha|anglo-sikh|ranjit singh|doctrine of lapse|permanent settlement|ryotwari|mahalwari|subsidiary alliance)\b"),
        ("revolt-1857", r"\b(1857|revolt|sepoy|rani lakshmibai|mangal pandey|bahadur shah)\b"),
        ("social-reform", r"\b(brahmo|ram mohan|arya samaj|dayananda|ramakrishna|vivekananda|phule|satyashodhak|self-respect|periyar|theosophical|annie besant|widow|sati|child marriage)\b"),
        ("congress", r"\b(indian national congress|congress|hume|naoroji|gokhale|tilak|lajpat|bipin|moderate|extremist|partition of bengal|swadeshi)\b"),
        ("gandhi", r"\b(gandhi|jallianwala|non-cooperation|khilafat|chauri chaura|salt march|dandi|civil disobedience|quit india|poona|gandhi-irwin|individual satyagraha)\b"),
        ("revolutionaries", r"\b(bhagat singh|chandrashekhar azad|subhas|bose|ina|azad hind|revolutionary|hsra|kakori)\b"),
        ("constitutional", r"\b(government of india act|indian councils act|charter act|regulating act|morley|minto|lucknow pact|home rule|rowlatt|simon|round table|cripps|cabinet mission|independence act|mountbatten)\b"),
        ("partition", r"\b(partition|radcliffe|direct action day|jinnah|liaquat|refugee|integration)\b"),
    ],
    "indian-constitution": [
        ("preamble", r"\b(preamble)\b"),
        ("duties", r"\b(fundamental dut|article 51a)\b"),
        ("dpsp", r"\b(directive principle|article 3[6-9]|article 4[0-9]|article 5[0-1]|uniform civil code)\b"),
        ("rights", r"\b(fundamental right|article 1[4-9]|article 2[0-9]|article 3[0-2]|right to|writ|habeas|mandamus|certiorari|quo warranto)\b"),
        ("amendments", r"\b(amendment|article 368)\b"),
        ("schedules", r"\b(schedule|union list|state list|concurrent list)\b"),
        ("constituent-assembly", r"\b(constituent assembly|objectives resolution|drafting committee|ambedkar|rajendra prasad|b n rau)\b"),
        ("judiciary", r"\b(supreme court|high court|judicial review|basic structure|kesavananda|minerva|golaknath|maneka)\b"),
        ("commissions", r"\b(election commission|finance commission|upsc|public service commission|cag|comptroller|attorney general|national commission)\b"),
        ("emergency", r"\b(emergency|article 352|article 356|article 360|president.s rule)\b"),
        ("features", r"\b(feature|borrowed|sources|federal|unitary|parliamentary|secular|socialist|republic|citizenship)\b"),
    ],
    "parliament-president-supreme-court": [
        ("president", r"\b(president|vice president|electoral college|impeachment|pardoning|ordinance)\b"),
        ("pm-cabinet", r"\b(prime minister|council of ministers|cabinet|collective responsibility)\b"),
        ("speaker", r"\b(speaker|deputy speaker|question hour|zero hour|adjournment)\b"),
        ("lok-sabha", r"\b(lok sabha|lower house|money bill)\b"),
        ("rajya-sabha", r"\b(rajya sabha|upper house|nominated)\b"),
        ("supreme-court", r"\b(supreme court|chief justice|judge|judicial review|appellate|original jurisdiction|advisory jurisdiction)\b"),
        ("high-court", r"\b(high court|article 226)\b"),
        ("governor-cm", r"\b(governor|chief minister|state legislature|vidhan sabha|vidhan parishad|legislative assembly|legislative council)\b"),
        ("elections", r"\b(election commission|election|electoral|franchise|voter|delimitation)\b"),
        ("legislature", r"\b(parliament|bill|budget|finance bill|appropriation)\b"),
    ],
}

BAD_STEM = re.compile(
    r"\b(assam|assamese|guwahati|bodoland|kamarupa|ahom|bihu|sattra|namghar|"
    r"assam police|adre|dhs|dme|rrb|ntpc|current affairs|2024|2025|2026|"
    r"passage|paragraph|arrange|sequence|chronological|match the following|"
    r"assertion|reason|statement i|statement ii|following statements|"
    r"odd one out|diagram|figure|map|read the|"
    r"sikh prince remained loyal|speaker can be removed by a|"
    r"important political cause of the revolt of 1857|"
    r"first trading factory at surat in 1613|"
    r"which reformer was the chairman of the drafting committee|"
    r"by which constitutional amendment were the words 'socialist' and 'secular' added)\b",
    re.I,
)
BAD_OPTION = re.compile(
    r"^(all|none|both|any) of (the )?(above|these)$|cannot be determined|not applicable|data inadequate",
    re.I,
)
BAD_AS = re.compile(r"\?\?\?|\b(TBD|TODO|lorem ipsum)\b", re.I)

STRONG_MED = re.compile(
    r"\b(delhi sultanate|sultan|mughal|babur|humayun|akbar|jahangir|shah jahan|aurangzeb|"
    r"vijayanagara|bahmani|maratha|shivaji|peshwa|tughlaq|khilji|khalji|lodi|"
    r"sher shah|bhakti|sufi|sikh|guru nanak|chaitanya|tulsidas|surdas|kabir|"
    r"panipat|khanwa|ghori|ghazni|tarain|pala)\b",
    re.I,
)
STRONG_MOD = re.compile(
    r"\b(british|east india company|company rule|plassey|buxar|anglo-mysore|tipu|"
    r"hyder ali|anglo-maratha|anglo-sikh|ranjit singh|doctrine of lapse|1857|"
    r"revolt of 1857|indian national congress|gandhi|nehru|subhas|bhagat singh|"
    r"jallianwala|non-cooperation|quit india|salt march|partition of bengal|"
    r"swadeshi|muslim league|government of india act|indian councils act|"
    r"charter act|viceroy|governor-general|constituent assembly|mountbatten|"
    r"tilak|kesari|gokhale|naoroji|lajpat|bipin|extremist|moderate|"
    r"deccan education society|khudiram|savarkar|abhinav bharat|alipore|kakori|hsra)\b",
    re.I,
)

CON_STRONG = re.compile(
    r"\b(constitution|constitutional|article|amendment|schedule|preamble|"
    r"fundamental right|fundamental duty|directive principle|writ|habeas|"
    r"mandamus|certiorari|quo warranto|judicial review|basic structure|"
    r"constituent assembly|citizenship|reservation|minority|emergency|"
    r"finance commission|election commission|attorney general|comptroller|"
    r"auditor general|upsc|public service commission|official language)\b",
    re.I,
)
PAR_STRONG = re.compile(
    r"\b(lok sabha|rajya sabha|speaker|deputy speaker|president|vice president|"
    r"prime minister|council of ministers|cabinet|supreme court|high court|"
    r"chief justice|governor|chief minister|legislative assembly|vidhan sabha|"
    r"legislative council|vidhan parishad|impeachment|money bill|ordinance|"
    r"question hour|zero hour|adjournment|no-confidence|electoral college|"
    r"member of parliament|attorney general|solicitor general|advocate general)\b",
    re.I,
)
ECO = re.compile(
    r"\b(economy|economic|bank|banking|gdp|gst|tax|taxation|inflation|"
    r"five-year plan|niti aayog|poverty|employment|unemployment|agriculture|"
    r"industry|industrial|trade|currency|rbi|reserve bank|sebi|stock market|"
    r"fiscal|monetary|subsidy|msme|startup|insurance|pension|disinvestment|"
    r"national income|per capita|foreign exchange|balance of payment|wto|imf)\b",
    re.I,
)

# Specific Wikipedia articles, first match wins. Every URL below was checked
# with a 200 response from en.wikipedia.org.
SOURCE_RULES = [
    # Ancient India
    (r"\b(indus|harappan|harappa)\b", "https://en.wikipedia.org/wiki/Indus_Valley_Civilisation"),
    (r"\bmohenjo\b", "https://en.wikipedia.org/wiki/Mohenjo-daro"),
    (r"\bharappa\b", "https://en.wikipedia.org/wiki/Harappa"),
    (r"\blothal\b", "https://en.wikipedia.org/wiki/Lothal"),
    (r"\bdholavira\b", "https://en.wikipedia.org/wiki/Dholavira"),
    (r"\bkalibangan\b", "https://en.wikipedia.org/wiki/Kalibangan"),
    (r"\brakhigarhi\b", "https://en.wikipedia.org/wiki/Rakhigarhi"),
    (r"\b(vedic|rigveda|veda)\b", "https://en.wikipedia.org/wiki/Vedic_period"),
    (r"\bupanishad\b", "https://en.wikipedia.org/wiki/Upanishads"),
    (r"\bmathura school\b", "https://en.wikipedia.org/wiki/Mathura_art"),
    (r"\bkharavela\b", "https://en.wikipedia.org/wiki/Kharavela"),
    (r"\bvarahamihira\b", "https://en.wikipedia.org/wiki/Varahamihira"),
    (r"\bsushruta\b", "https://en.wikipedia.org/wiki/Sushruta"),
    (r"\bnataraja\b", "https://en.wikipedia.org/wiki/Nataraja"),
    (r"\brudradaman\b", "https://en.wikipedia.org/wiki/Rudradaman_I"),
    (r"\bkalidasa\b", "https://en.wikipedia.org/wiki/Kalidasa"),
    (r"\bfa-hien\b", "https://en.wikipedia.org/wiki/Faxian"),
    (r"\bpanchatantra\b", "https://en.wikipedia.org/wiki/Panchatantra"),
    (r"\bnatyashastra\b", "https://en.wikipedia.org/wiki/Natya_Shastra"),
    (r"\bmanusmriti\b", "https://en.wikipedia.org/wiki/Manusmriti"),
    (r"\bchanhudaro\b", "https://en.wikipedia.org/wiki/Chanhudaro"),
    (r"\bhunsgi\b", "https://en.wikipedia.org/wiki/Hunsgi"),
    (r"\bbrihat samhita\b", "https://en.wikipedia.org/wiki/Brihat_Samhita"),
    (r"\b(buddha|buddhism)\b", "https://en.wikipedia.org/wiki/Gautama_Buddha"),
    (r"\b(jain|mahavira)\b", "https://en.wikipedia.org/wiki/Jainism"),
    (r"\b(mahajanapada|magadha|vaishali|rajgir|gana)\b", "https://en.wikipedia.org/wiki/Mahajanapadas"),
    (r"\b(maurya|mauryan|chandragupta maurya|bindusara|ashoka|ashokan|kautilya|chanakya)\b", "https://en.wikipedia.org/wiki/Maurya_Empire"),
    (r"\barthashastra\b", "https://en.wikipedia.org/wiki/Arthashastra"),
    (r"\bkalinga\b", "https://en.wikipedia.org/wiki/Kalinga_War"),
    (r"\bshunga\b", "https://en.wikipedia.org/wiki/Shunga_Empire"),
    (r"\bsatavahana\b", "https://en.wikipedia.org/wiki/Satavahana_dynasty"),
    (r"\b(kushan|kanishka)\b", "https://en.wikipedia.org/wiki/Kushan_Empire"),
    (r"\bindo-greek\b", "https://en.wikipedia.org/wiki/Indo-Greek_Kingdom"),
    (r"\bindo-scythian\b", "https://en.wikipedia.org/wiki/Indo-Scythians"),
    (r"\bkshatrapa\b", "https://en.wikipedia.org/wiki/Western_Kshatrapas"),
    (r"\bharsha\w*\b", "https://en.wikipedia.org/wiki/Harsha"),
    (r"\biron pillar\b", "https://en.wikipedia.org/wiki/Iron_pillar_of_Delhi"),
    (r"\b(gupta|samudragupta|skandagupta|chandragupta ii|chandragupta i|vikramaditya|kumaragupta)\b", "https://en.wikipedia.org/wiki/Gupta_Empire"),
    (r"\bsamudragupta\b", "https://en.wikipedia.org/wiki/Samudragupta"),
    (r"\brajendra chola\b", "https://en.wikipedia.org/wiki/Rajendra_Chola_I"),
    (r"\bnataraja\b", "https://en.wikipedia.org/wiki/Nataraja"),
    (r"\b(sangam|chola|chera|pandya)\b", "https://en.wikipedia.org/wiki/Sangam_literature"),
    (r"\bpallava\b", "https://en.wikipedia.org/wiki/Pallava_dynasty"),
    (r"\bchalukya\b", "https://en.wikipedia.org/wiki/Chalukya_dynasty"),
    (r"\brashtrakuta\b", "https://en.wikipedia.org/wiki/Rashtrakuta_dynasty"),
    (r"\bnalanda\b", "https://en.wikipedia.org/wiki/Nalanda"),
    (r"\btaxila\b", "https://en.wikipedia.org/wiki/Taxila"),
    (r"\bpataliputra\b", "https://en.wikipedia.org/wiki/Pataliputra"),
    (r"\bsanchi\b", "https://en.wikipedia.org/wiki/Sanchi"),
    (r"\bsarnath\b", "https://en.wikipedia.org/wiki/Sarnath"),
    (r"\bramayana\b", "https://en.wikipedia.org/wiki/Ramayana"),
    (r"\bmahabharata\b", "https://en.wikipedia.org/wiki/Mahabharata"),
    (r"\bbhagavad\b", "https://en.wikipedia.org/wiki/Bhagavad_Gita"),
    (r"\bpurana\b", "https://en.wikipedia.org/wiki/Puranas"),
    (r"\bmegasthenes\b", "https://en.wikipedia.org/wiki/Megasthenes"),
    (r"\bedicts? of ashoka\b", "https://en.wikipedia.org/wiki/Edicts_of_Ashoka"),
    # Medieval India
    (r"\b(delhi sultanate|mamluk|slave dynasty|iltutmish|balban|raziya)\b", "https://en.wikipedia.org/wiki/Delhi_Sultanate"),
    (r"\b(khilji|khalji|alauddin)\b", "https://en.wikipedia.org/wiki/Khalji_dynasty"),
    (r"\b(tughlaq|muhammad bin tughlaq|firuz shah)\b", "https://en.wikipedia.org/wiki/Tughlaq_dynasty"),
    (r"\bsayyid\b", "https://en.wikipedia.org/wiki/Sayyid_dynasty"),
    (r"\blodi\b", "https://en.wikipedia.org/wiki/Lodi_dynasty"),
    (r"\btimur\b", "https://en.wikipedia.org/wiki/Timur"),
    (r"\b(vijayanagara|vijayanagar|krishnadevaraya)\b", "https://en.wikipedia.org/wiki/Vijayanagara_Empire"),
    (r"\btalikota\b", "https://en.wikipedia.org/wiki/Battle_of_Talikota"),
    (r"\bbahmani\b", "https://en.wikipedia.org/wiki/Bahmani_Sultanate"),
    (r"\bkhajuraho\b", "https://en.wikipedia.org/wiki/Khajuraho"),
    (r"\bmughal architecture\b", "https://en.wikipedia.org/wiki/Mughal_architecture"),
    (r"\bkonark\b", "https://en.wikipedia.org/wiki/Konark_Sun_Temple"),
    (r"\b(babur|mughal empire)\b", "https://en.wikipedia.org/wiki/Mughal_Empire"),
    (r"\bbabur\b", "https://en.wikipedia.org/wiki/Babur"),
    (r"\bhumayun\b", "https://en.wikipedia.org/wiki/Humayun"),
    (r"\bakbar\b", "https://en.wikipedia.org/wiki/Akbar"),
    (r"\bjahangir\b", "https://en.wikipedia.org/wiki/Jahangir"),
    (r"\bshah jahan\b", "https://en.wikipedia.org/wiki/Shah_Jahan"),
    (r"\baurangzeb\b", "https://en.wikipedia.org/wiki/Aurangzeb"),
    (r"\bsher shah\b", "https://en.wikipedia.org/wiki/Sher_Shah_Suri"),
    (r"\bsur empire\b", "https://en.wikipedia.org/wiki/Sur_Empire"),
    (r"\bpanipat\b", "https://en.wikipedia.org/wiki/Battle_of_Panipat_(1526)"),
    (r"\bkhanwa\b", "https://en.wikipedia.org/wiki/Battle_of_Khanwa"),
    (r"\bchausa\b", "https://en.wikipedia.org/wiki/Battle_of_Chausa"),
    (r"\bghaghra\b", "https://en.wikipedia.org/wiki/Battle_of_Ghaghra"),
    (r"\bshivaji\b", "https://en.wikipedia.org/wiki/Shivaji"),
    (r"\b(maratha|peshwa|baji rao)\b", "https://en.wikipedia.org/wiki/Maratha_Empire"),
    (r"\bbaji rao\b", "https://en.wikipedia.org/wiki/Baji_Rao_I"),
    (r"\bkabir\b", "https://en.wikipedia.org/wiki/Kabir"),
    (r"\b(guru nanak|sikh)\b", "https://en.wikipedia.org/wiki/Sikhism"),
    (r"\bguru gobind\b", "https://en.wikipedia.org/wiki/Guru_Gobind_Singh"),
    (r"\bkhalsa\b", "https://en.wikipedia.org/wiki/Khalsa"),
    (r"\bchaitanya\b", "https://en.wikipedia.org/wiki/Chaitanya_Mahaprabhu"),
    (r"\b(meerabai|mirabai)\b", "https://en.wikipedia.org/wiki/Meerabai"),
    (r"\btulsidas\b", "https://en.wikipedia.org/wiki/Tulsidas"),
    (r"\bsurdas\b", "https://en.wikipedia.org/wiki/Surdas"),
    (r"\bnayanar\b", "https://en.wikipedia.org/wiki/Nayanars"),
    (r"\balvar\b", "https://en.wikipedia.org/wiki/Alvars"),
    (r"\bbengal sultanate\b", "https://en.wikipedia.org/wiki/Bengal_Sultanate"),
    (r"\bjaunpur\b", "https://en.wikipedia.org/wiki/Jaunpur_Sultanate"),
    (r"\bmalwa\b", "https://en.wikipedia.org/wiki/Malwa_Sultanate"),
    (r"\bgujarat sultanate\b", "https://en.wikipedia.org/wiki/Gujarat_Sultanate"),
    (r"\bdeccan sultanate\b", "https://en.wikipedia.org/wiki/Deccan_Sultanates"),
    (r"\bbijapur\b", "https://en.wikipedia.org/wiki/Bijapur_Sultanate"),
    (r"\bgolconda\b", "https://en.wikipedia.org/wiki/Golconda_Sultanate"),
    (r"\bahmadnagar\b", "https://en.wikipedia.org/wiki/Ahmadnagar_Sultanate"),
    (r"\bbidar\b", "https://en.wikipedia.org/wiki/Bidar_Sultanate"),
    (r"\bberar\b", "https://en.wikipedia.org/wiki/Berar_Sultanate"),
    # Modern India
    (r"\b(east india company|company rule|plassey|buxar)\b", "https://en.wikipedia.org/wiki/Company_rule_in_India"),
    (r"\bplassey\b", "https://en.wikipedia.org/wiki/Battle_of_Plassey"),
    (r"\bbuxar\b", "https://en.wikipedia.org/wiki/Battle_of_Buxar"),
    (r"\b(anglo-mysore|tipu|hyder ali)\b", "https://en.wikipedia.org/wiki/Anglo-Mysore_Wars"),
    (r"\btipu\b", "https://en.wikipedia.org/wiki/Tipu_Sultan"),
    (r"\bhyder ali\b", "https://en.wikipedia.org/wiki/Hyder_Ali"),
    (r"\banglo-maratha\b", "https://en.wikipedia.org/wiki/Anglo-Maratha_Wars"),
    (r"\b(anglo-sikh|ranjit singh|sikh empire)\b", "https://en.wikipedia.org/wiki/Anglo-Sikh_Wars"),
    (r"\branjit singh\b", "https://en.wikipedia.org/wiki/Ranjit_Singh"),
    (r"\bdoctrine of lapse\b", "https://en.wikipedia.org/wiki/Doctrine_of_lapse"),
    (r"\b(1857|revolt|sepoy)\b", "https://en.wikipedia.org/wiki/Indian_Rebellion_of_1857"),
    (r"\brani lakshmibai\b", "https://en.wikipedia.org/wiki/Rani_Lakshmibai"),
    (r"\bmangal pandey\b", "https://en.wikipedia.org/wiki/Mangal_Pandey"),
    (r"\bbahadur shah\b", "https://en.wikipedia.org/wiki/Bahadur_Shah_Zafar"),
    (r"\bgovernment of india act 1858\b", "https://en.wikipedia.org/wiki/Government_of_India_Act_1858"),
    (r"\bindian councils act 1861\b", "https://en.wikipedia.org/wiki/Indian_Councils_Act_1861"),
    (r"\bindian councils act 1892\b", "https://en.wikipedia.org/wiki/Indian_Councils_Act_1892"),
    (r"\bindian councils act 1909\b", "https://en.wikipedia.org/wiki/Indian_Councils_Act_1909"),
    (r"\bgovernment of india act 1919\b", "https://en.wikipedia.org/wiki/Government_of_India_Act_1919"),
    (r"\bgovernment of india act 1935\b", "https://en.wikipedia.org/wiki/Government_of_India_Act_1935"),
    (r"\b(indian national congress|congress)\b", "https://en.wikipedia.org/wiki/Indian_National_Congress"),
    (r"\bhume\b", "https://en.wikipedia.org/wiki/Allan_Octavian_Hume"),
    (r"\bnaoroji\b", "https://en.wikipedia.org/wiki/Dadabhai_Naoroji"),
    (r"\bgokhale\b", "https://en.wikipedia.org/wiki/Gopal_Krishna_Gokhale"),
    (r"\btilak\b", "https://en.wikipedia.org/wiki/Bal_Gangadhar_Tilak"),
    (r"\blajpat\b", "https://en.wikipedia.org/wiki/Lala_Lajpat_Rai"),
    (r"\bbipin\b", "https://en.wikipedia.org/wiki/Bipin_Chandra_Pal"),
    (r"\bpartition of bengal\b", "https://en.wikipedia.org/wiki/Partition_of_Bengal_(1905)"),
    (r"\bswadeshi\b", "https://en.wikipedia.org/wiki/Swadeshi_movement"),
    (r"\bmuslim league\b", "https://en.wikipedia.org/wiki/All-India_Muslim_League"),
    (r"\bmorley\b", "https://en.wikipedia.org/wiki/Morley–Minto_reforms"),
    (r"\blucknow pact\b", "https://en.wikipedia.org/wiki/Lucknow_Pact"),
    (r"\bhome rule\b", "https://en.wikipedia.org/wiki/Home_Rule_movement"),
    (r"\bjallianwala\b", "https://en.wikipedia.org/wiki/Jallianwala_Bagh_massacre"),
    (r"\bnon-cooperation\b", "https://en.wikipedia.org/wiki/Non-cooperation_movement"),
    (r"\bkhilafat\b", "https://en.wikipedia.org/wiki/Khilafat_Movement"),
    (r"\bchauri chaura\b", "https://en.wikipedia.org/wiki/Chauri_Chaura_incident"),
    (r"\b(salt march|dandi)\b", "https://en.wikipedia.org/wiki/Salt_March"),
    (r"\bcivil disobedience\b", "https://en.wikipedia.org/wiki/Civil_disobedience_movement"),
    (r"\bquit india\b", "https://en.wikipedia.org/wiki/Quit_India_movement"),
    (r"\bcripps\b", "https://en.wikipedia.org/wiki/Cripps_Mission"),
    (r"\bcabinet mission\b", "https://en.wikipedia.org/wiki/Cabinet_Mission"),
    (r"\bindian independence act\b", "https://en.wikipedia.org/wiki/Indian_Independence_Act_1947"),
    (r"\bpartition of india\b", "https://en.wikipedia.org/wiki/Partition_of_India"),
    (r"\bgandhi\b", "https://en.wikipedia.org/wiki/Mahatma_Gandhi"),
    (r"\bnehru\b", "https://en.wikipedia.org/wiki/Jawaharlal_Nehru"),
    (r"\bkhudiram\b", "https://en.wikipedia.org/wiki/Khudiram_Bose"),
    (r"\babhinav bharat\b", "https://en.wikipedia.org/wiki/Abhinav_Bharat"),
    (r"\bdeccan education society\b", "https://en.wikipedia.org/wiki/Deccan_Education_Society"),
    (r"\bkesari\b", "https://en.wikipedia.org/wiki/Kesari_(newspaper)"),
    (r"\b(subhas|bose)\b", "https://en.wikipedia.org/wiki/Subhas_Chandra_Bose"),
    (r"\bbhagat singh\b", "https://en.wikipedia.org/wiki/Bhagat_Singh"),
    (r"\bchandrashekhar azad\b", "https://en.wikipedia.org/wiki/Chandrashekhar_Azad"),
    (r"\bsarojini\b", "https://en.wikipedia.org/wiki/Sarojini_Naidu"),
    (r"\bannie besant\b", "https://en.wikipedia.org/wiki/Annie_Besant"),
    (r"\btheosophical\b", "https://en.wikipedia.org/wiki/Theosophical_Society"),
    (r"\bbrahmo\b", "https://en.wikipedia.org/wiki/Brahmo_Samaj"),
    (r"\bram mohan\b", "https://en.wikipedia.org/wiki/Raja_Ram_Mohan_Roy"),
    (r"\barya samaj\b", "https://en.wikipedia.org/wiki/Arya_Samaj"),
    (r"\bdayananda\b", "https://en.wikipedia.org/wiki/Dayananda_Saraswati"),
    (r"\bramakrishna\b", "https://en.wikipedia.org/wiki/Ramakrishna_Mission"),
    (r"\bvivekananda\b", "https://en.wikipedia.org/wiki/Swami_Vivekananda"),
    (r"\bsatyashodhak\b", "https://en.wikipedia.org/wiki/Satyashodhak_Samaj"),
    (r"\bphule\b", "https://en.wikipedia.org/wiki/Jyotirao_Phule"),
    (r"\bself-respect\b", "https://en.wikipedia.org/wiki/Self-Respect_Movement"),
    (r"\bperiyar\b", "https://en.wikipedia.org/wiki/E._V._Ramasamy"),
    (r"\b(ina|indian national army)\b", "https://en.wikipedia.org/wiki/Indian_National_Army"),
    (r"\bazad hind\b", "https://en.wikipedia.org/wiki/Azad_Hind"),
    (r"\broyal indian navy\b", "https://en.wikipedia.org/wiki/Royal_Indian_Navy_mutiny"),
    (r"\bobjectives resolution\b", "https://en.wikipedia.org/wiki/Objectives_Resolution"),
    (r"\bmountbatten\b", "https://en.wikipedia.org/wiki/Mountbatten_Plan"),
    (r"\browlatt\b", "https://en.wikipedia.org/wiki/Rowlatt_Act"),
    (r"\bsimon commission\b", "https://en.wikipedia.org/wiki/Simon_Commission"),
    (r"\bround table\b", "https://en.wikipedia.org/wiki/Round_Table_Conferences_(India)"),
    (r"\bpoona pact\b", "https://en.wikipedia.org/wiki/Poona_Pact"),
    (r"\bgandhi-irwin\b", "https://en.wikipedia.org/wiki/Gandhi–Irwin_Pact"),
    (r"\baugust offer\b", "https://en.wikipedia.org/wiki/August_Offer"),
    (r"\bradcliffe\b", "https://en.wikipedia.org/wiki/Radcliffe_Line"),
    # Constitution
    (r"\bpreamble\b", "https://en.wikipedia.org/wiki/Preamble_to_the_Constitution_of_India"),
    (r"\bfundamental dut", "https://en.wikipedia.org/wiki/Fundamental_Duties_of_India"),
    (r"\bdirective principle", "https://en.wikipedia.org/wiki/Directive_Principles_in_India"),
    (r"\bfundamental right", "https://en.wikipedia.org/wiki/Fundamental_Rights_in_India"),
    (r"\barticle 14\b", "https://en.wikipedia.org/wiki/Article_14_of_the_Constitution_of_India"),
    (r"\barticle 15\b", "https://en.wikipedia.org/wiki/Article_15_of_the_Constitution_of_India"),
    (r"\barticle 21\b", "https://en.wikipedia.org/wiki/Article_21_of_the_Constitution_of_India"),
    (r"\barticle 25\b", "https://en.wikipedia.org/wiki/Article_25_of_the_Constitution_of_India"),
    (r"\barticle 356\b", "https://en.wikipedia.org/wiki/Article_356_of_the_Constitution_of_India"),
    (r"\barticle 370\b", "https://en.wikipedia.org/wiki/Article_370_of_the_Constitution_of_India"),
    (r"\b(habeas|mandamus|certiorari|quo warranto|writ)\b", "https://en.wikipedia.org/wiki/Writ"),
    (r"\bbasic structure\b", "https://en.wikipedia.org/wiki/Basic_structure_doctrine"),
    (r"\bkesavananda\b", "https://en.wikipedia.org/wiki/Kesavananda_Bharati_v._State_of_Kerala"),
    (r"\bconstituent assembly\b", "https://en.wikipedia.org/wiki/Constituent_Assembly_of_India"),
    (r"\b(amendment|article 368)\b", "https://en.wikipedia.org/wiki/List_of_amendments_of_the_Constitution_of_India"),
    (r"\bseventh schedule\b", "https://en.wikipedia.org/wiki/Seventh_Schedule_to_the_Constitution_of_India"),
    (r"\beighth schedule\b", "https://en.wikipedia.org/wiki/Eighth_Schedule_to_the_Constitution_of_India"),
    (r"\bninth schedule\b", "https://en.wikipedia.org/wiki/Ninth_Schedule_to_the_Constitution_of_India"),
    (r"\btenth schedule\b", "https://en.wikipedia.org/wiki/Tenth_Schedule_to_the_Constitution_of_India"),
    (r"\beleventh schedule\b", "https://en.wikipedia.org/wiki/Eleventh_Schedule_to_the_Constitution_of_India"),
    (r"\btwelfth schedule\b", "https://en.wikipedia.org/wiki/Twelfth_Schedule_to_the_Constitution_of_India"),
    (r"\belection commission\b", "https://en.wikipedia.org/wiki/Election_Commission_of_India"),
    (r"\bfinance commission\b", "https://en.wikipedia.org/wiki/Finance_Commission_of_India"),
    (r"\b(comptroller|auditor general|cag)\b", "https://en.wikipedia.org/wiki/Comptroller_and_Auditor_General_of_India"),
    (r"\bupsc\b", "https://en.wikipedia.org/wiki/Union_Public_Service_Commission"),
    (r"\battorney general\b", "https://en.wikipedia.org/wiki/Attorney_General_of_India"),
    (r"\bconstituent assembly\b", "https://en.wikipedia.org/wiki/Constituent_Assembly_of_India"),
    # Parliament / President / Supreme Court
    (r"\bvice president\b", "https://en.wikipedia.org/wiki/Vice_President_of_India"),
    (r"\bpresident\b", "https://en.wikipedia.org/wiki/President_of_India"),
    (r"\bprime minister\b", "https://en.wikipedia.org/wiki/Prime_Minister_of_India"),
    (r"\bcouncil of ministers\b", "https://en.wikipedia.org/wiki/Union_Council_of_Ministers"),
    (r"\blok sabha\b", "https://en.wikipedia.org/wiki/Lok_Sabha"),
    (r"\brajya sabha\b", "https://en.wikipedia.org/wiki/Rajya_Sabha"),
    (r"\bspeaker\b", "https://en.wikipedia.org/wiki/Speaker_of_the_Lok_Sabha"),
    (r"\bsupreme court\b", "https://en.wikipedia.org/wiki/Supreme_Court_of_India"),
    (r"\bchief justice\b", "https://en.wikipedia.org/wiki/Chief_Justice_of_India"),
    (r"\bhigh court\b", "https://en.wikipedia.org/wiki/High_Courts_of_India"),
    (r"\bgovernor\b", "https://en.wikipedia.org/wiki/Governor_(India)"),
    (r"\bchief minister\b", "https://en.wikipedia.org/wiki/Chief_Minister_(India)"),
    (r"\belection commission\b", "https://en.wikipedia.org/wiki/Election_Commission_of_India"),
]

DEFAULT_SOURCE = {
    "ancient-india": "https://en.wikipedia.org/wiki/History_of_India",
    "medieval-india": "https://en.wikipedia.org/wiki/History_of_India",
    "modern-india": "https://en.wikipedia.org/wiki/History_of_India",
    "indian-constitution": "https://en.wikipedia.org/wiki/Constitution_of_India",
    "parliament-president-supreme-court": "https://en.wikipedia.org/wiki/Parliament_of_India",
}


def collapse(s):
    return re.sub(r"\s+", " ", str(s)).strip()


def norm(s):
    s = str(s).lower()
    return re.sub(r"[^0-9a-z\u0980-\u09ff%/.:]+", "", s)


def words(s):
    return re.findall(r"[a-z0-9]+", str(s).lower())


STOP = {
    "the", "a", "an", "of", "in", "on", "at", "to", "for", "from", "by", "with",
    "and", "or", "is", "was", "were", "are", "be", "been", "being", "which",
    "who", "what", "when", "where", "why", "how", "did", "does", "do", "has",
    "have", "had", "it", "its", "this", "that", "these", "those", "as", "not",
    "following", "correct", "statement", "about", "into", "during", "after",
    "before", "between", "under", "over", "india", "indian",
}


def token_set(s):
    return {w for w in words(s) if w not in STOP and len(w) > 2}


def near_duplicate(a, b):
    ta, tb = a["_tokens"], b["_tokens"]
    if not ta or not tb:
        return False
    inter = len(ta & tb)
    union = len(ta | tb)
    jacc = inter / union if union else 0.0
    same_answer = a["_ans_key"] == b["_ans_key"]
    if same_answer and jacc >= 0.72:
        return True
    if jacc >= 0.86:
        return True
    return SequenceMatcher(None, a["_norm"], b["_norm"]).ratio() >= 0.90


def difficulty(q):
    s = q["q"]["en"]
    score = 0
    if len(s) > 80:
        score += 2
    if len(s) > 120:
        score += 2
    if re.search(r"\b(1[0-9]{3}|20[0-2][0-9])\b", s):
        score += 2
    if re.search(r"\b(Article|Schedule|Amendment|Part|Section)\b", s):
        score += 2
    if s.startswith("Which of the following"):
        score += 1
    if re.search(r"\b(NOT|except|incorrect|false)\b", s):
        score += 1
    if max(len(o["en"]) for o in q["options"]) > 25:
        score += 1
    if len(s) < 45:
        score -= 2
    if all(len(o["en"]) < 12 for o in q["options"]):
        score -= 1
    return score


def classify_history(q, hint):
    text = q["q"]["en"] + " " + q["explanation"]["en"]
    med = len(STRONG_MED.findall(text))
    mod = len(STRONG_MOD.findall(text))
    if hint == "ancient" and mod:
        return "modern-india"
    if hint == "ancient" and med:
        return "medieval-india"
    if hint == "medieval" and mod:
        return "modern-india"
    if hint == "modern" and med and not mod:
        return "medieval-india"
    return {"ancient": "ancient-india", "medieval": "medieval-india", "modern": "modern-india"}[hint]


def classify_polity(q):
    text = q["q"]["en"]
    if re.search(r"\bgovernor[- ]general\b", text, re.I):
        return "modern-india"
    if re.search(r"\bpresident of (the )?indian national congress\b", text, re.I):
        return "modern-india"
    if re.search(
        r"\b(pakistan|bangladesh|sri lanka|nepal|bhutan|myanmar|china|japan|britain|united states|america)\b",
        text,
        re.I,
    ) and re.search(r"\b(prime minister|president|parliament|congress)\b", text, re.I):
        return "other"
    if PAR_STRONG.search(text):
        return "parliament-president-supreme-court"
    if CON_STRONG.search(text):
        return "indian-constitution"
    if ECO.search(text):
        return "other"
    return "other"


def tag_for(topic, text):
    for tag, pattern in TAGS.get(topic, []):
        if re.search(pattern, text, re.I):
            return tag
    return "general"


CON_URL_MARKERS = (
    "Constitution_of_India", "Fundamental_Rights", "Directive_Principles",
    "Fundamental_Duties", "Preamble_to", "Schedule_to", "List_of_amendments",
    "Article_", "Writ", "Basic_structure", "Kesavananda", "Constituent_Assembly",
    "Election_Commission", "Finance_Commission", "Comptroller",
    "Union_Public_Service", "Attorney_General",
)
PAR_URL_MARKERS = (
    "President_of_India", "Vice_President", "Prime_Minister", "Union_Council",
    "Lok_Sabha", "Rajya_Sabha", "Speaker_of", "Supreme_Court", "Chief_Justice",
    "High_Courts", "Governor_(India)", "Chief_Minister", "Election_Commission",
    "Parliament_of_India", "Attorney_General", "Finance_Commission",
    "Comptroller", "Union_Public_Service",
)


def source_for(q, topic):
    stem = q["q"]["en"]
    answer = q["options"][q["correct"]]["en"]
    explanation = q["explanation"]["en"]
    rules = SOURCE_RULES
    if topic == "indian-constitution":
        rules = [(p, u) for p, u in SOURCE_RULES if any(m in u for m in CON_URL_MARKERS)]
    elif topic == "parliament-president-supreme-court":
        rules = [(p, u) for p, u in SOURCE_RULES if any(m in u for m in PAR_URL_MARKERS)]

    def pick(text):
        matches = []
        for idx, (pattern, url) in enumerate(rules):
            m = re.search(pattern, text, re.I)
            if m:
                matches.append((len(m.group(0)), -idx, url))
        return max(matches)[2] if matches else None

    return pick(answer) or pick(stem) or pick(stem + " " + answer + " " + explanation) or DEFAULT_SOURCE[topic]


def clean_item(raw, hint, priority, path):
    if not isinstance(raw, dict):
        return None
    qd = raw.get("q")
    if not isinstance(qd, dict):
        return None
    qen = collapse(qd.get("en", ""))
    qas = collapse(qd.get("as", ""))
    if qen.endswith(":"):
        qen = qen[:-1].rstrip() + "?"
    if not qen or not qas:
        return None
    if len(qen) < 18 or len(qen) > 340:
        return None
    if not qen.endswith(("?", ":")):
        return None
    if BAD_STEM.search(qen):
        return None
    if BAD_AS.search(qas):
        return None
    opts = raw.get("options")
    if not isinstance(opts, list) or len(opts) != 4:
        return None
    clean_opts = []
    for o in opts:
        if not isinstance(o, dict):
            return None
        oe = collapse(o.get("en", ""))
        oa = collapse(o.get("as", ""))
        if not oe or not oa:
            return None
        if BAD_OPTION.search(oe):
            return None
        if len(oe) > 180:
            return None
        clean_opts.append({"en": oe, "as": oa})
    if len({norm(o["en"]) for o in clean_opts}) != 4:
        return None
    if len({norm(o["as"]) for o in clean_opts}) != 4:
        return None
    correct = raw.get("correct")
    if not isinstance(correct, int) or correct not in range(4):
        return None
    exp = raw.get("explanation")
    if not isinstance(exp, dict):
        return None
    een = collapse(exp.get("en", ""))
    eas = collapse(exp.get("as", ""))
    if not een or not eas:
        return None
    if len(een) < 12 or len(eas) < 8:
        return None
    ans = clean_opts[correct]
    if norm(ans["en"]) not in norm(een):
        een = (een.rstrip(". ") + ". Correct answer: " + ans["en"] + ".").strip()
    if norm(ans["as"]) not in norm(eas):
        eas = (eas.rstrip("। ") + "। শুদ্ধ উত্তৰ: " + ans["as"] + "।").strip()
    item = {
        "q": {"en": qen, "as": qas},
        "options": clean_opts,
        "correct": correct,
        "explanation": {"en": een, "as": eas},
    }
    if hint in ("ancient", "medieval", "modern"):
        topic = classify_history(item, hint)
    else:
        topic = classify_polity(item)
    if topic == "other":
        return None
    text = qen + " " + een
    item["_topic"] = topic
    item["_hint"] = hint
    item["_priority"] = priority
    item["_path"] = path
    item["_tag"] = tag_for(topic, text)
    item["_key"] = norm(qen)
    item["_norm"] = " ".join(words(qen))
    item["_tokens"] = token_set(qen)
    item["_ans_key"] = norm(ans["en"])
    item["_difficulty"] = difficulty(item)
    if item["_difficulty"] < 0:
        return None
    return item


def select(cands, topic, target=TARGET):
    by_tag = defaultdict(list)
    for c in cands:
        by_tag[c["_tag"]].append(c)
    for tag in by_tag:
        by_tag[tag].sort(key=lambda c: (-c["_difficulty"], c["_priority"], c["_key"]))
    selected = []
    used = set()
    ans_count = Counter()
    tag_count = Counter()
    tags = TAG_ORDER[topic]
    tag_cap = max(35, int((target / max(1, len(tags))) * 1.5) + 1)
    while len(selected) < target:
        progressed = False
        for tag in tags:
            if tag_count[tag] >= tag_cap:
                continue
            bucket = by_tag.get(tag, [])
            while bucket:
                c = bucket.pop(0)
                if c["_key"] in used:
                    continue
                if ans_count[c["_ans_key"]] >= ANSWER_CAP:
                    continue
                if any(near_duplicate(c, s) for s in selected):
                    continue
                selected.append(c)
                used.add(c["_key"])
                ans_count[c["_ans_key"]] += 1
                tag_count[tag] += 1
                progressed = True
                break
            if len(selected) >= target:
                break
        if not progressed:
            break
    if len(selected) < target:
        rest = [c for c in cands if c["_key"] not in used]
        rest.sort(key=lambda c: (-c["_difficulty"], c["_priority"], c["_key"]))
        for c in rest:
            if len(selected) >= target:
                break
            if ans_count[c["_ans_key"]] >= ANSWER_CAP:
                continue
            if any(near_duplicate(c, s) for s in selected):
                continue
            selected.append(c)
            used.add(c["_key"])
            ans_count[c["_ans_key"]] += 1
    return selected


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    ap.add_argument("--target", type=int, default=TARGET)
    args = ap.parse_args()

    candidates = defaultdict(list)
    raw_counts = Counter()
    seen = set()
    for hint, priority, rel in POOLS:
        path = ROOT / rel
        if not path.exists():
            print("missing pool:", rel)
            continue
        bank = json.loads(path.read_text(encoding="utf-8"))
        for raw in bank:
            raw_counts[hint] += 1
            item = clean_item(raw, hint, priority, rel)
            if not item:
                continue
            dedup = (item["_topic"], item["_key"])
            if dedup in seen:
                continue
            seen.add(dedup)
            candidates[item["_topic"]].append(item)

    for hint, priority, rel in FILL_POOLS:
        path = ROOT / rel
        if not path.exists():
            continue
        bank = json.loads(path.read_text(encoding="utf-8"))
        for raw in bank:
            q = json.loads(json.dumps(raw, ensure_ascii=False))
            en = collapse(q.get("q", {}).get("en", ""))
            as_ = collapse(q.get("q", {}).get("as", ""))
            if en and as_ and not en.endswith(("?", ":")):
                q["q"]["en"] = f'Which of the following correctly completes the statement: "{en} ___"?'
                q["q"]["as"] = f'তলৰ কোনটোৱে তলৰ উক্তিটো শুদ্ধভাৱে সম্পূৰ্ণ কৰে: "{as_} ___"?'
            item = clean_item(q, hint, priority, rel)
            if not item:
                continue
            dedup = (item["_topic"], item["_key"])
            if dedup in seen:
                continue
            seen.add(dedup)
            candidates[item["_topic"]].append(item)

    for path in sorted((ROOT / "data/exam-mock-sets").glob("**/*.json")):
        try:
            obj = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        questions = obj.get("questions") if isinstance(obj, dict) else None
        if not isinstance(questions, list):
            continue
        for raw in questions:
            item = clean_item(raw, "polity", 9, str(path.relative_to(ROOT)))
            if not item:
                continue
            dedup = (item["_topic"], item["_key"])
            if dedup in seen:
                continue
            seen.add(dedup)
            candidates[item["_topic"]].append(item)

    all_banks = {}
    report = {}
    for topic in TOPICS:
        cands = candidates.get(topic, [])
        selected = select(cands, topic, args.target)
        if len(selected) < 300:
            raise SystemExit(f"{topic}: only {len(selected)} usable items, need at least 300")
        selected.sort(key=lambda c: (-c["_difficulty"], TAG_ORDER[topic].index(c["_tag"]), c["_key"]))
        bank = []
        for i, c in enumerate(selected, 1):
            item = {
                "id": f"{topic}-{i:03d}",
                "q": c["q"],
                "options": c["options"],
                "correct": c["correct"],
                "explanation": c["explanation"],
                "source": source_for(c, topic),
            }
            bank.append(item)
        all_banks[topic] = bank
        keys = Counter(q["correct"] for q in bank)
        tags = Counter(c["_tag"] for c in selected)
        sources = Counter(q["source"] for q in bank)
        report[topic] = {
            "candidates": len(cands),
            "selected": len(bank),
            "keys": dict(sorted(keys.items())),
            "tags": dict(sorted(tags.items())),
            "sources": dict(sorted(sources.items())),
            "difficulty": {
                "min": min(c["_difficulty"] for c in selected),
                "max": max(c["_difficulty"] for c in selected),
                "avg": round(sum(c["_difficulty"] for c in selected) / len(selected), 2),
            },
        }
        print(f"\n{topic}: {len(bank)} selected from {len(cands)} candidates")
        print("  keys:", dict(sorted(keys.items())))
        print("  tags:", dict(sorted(tags.items())))
        print("  difficulty:", report[topic]["difficulty"])
        print("  unique sources:", len(sources))

    print("\nraw pool sizes:", dict(raw_counts))
    print(json.dumps(report, ensure_ascii=False, indent=2))

    if args.write:
        for topic, bank in all_banks.items():
            out = BASE / topic
            out.mkdir(parents=True, exist_ok=True)
            (out / "question-001.json").write_text(
                json.dumps(bank, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            (out / "index.json").write_text(
                json.dumps({"subcategory": topic, "files": ["question-001.json"]}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
        print("\nwrote five banks")


if __name__ == "__main__":
    main()

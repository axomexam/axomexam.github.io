"""Rows whose passive cannot be built from the object/agent tables."""
import re

MAN = {
 3: ('stmt', 'আমাক', 'শিক্ষকৰ', 'শিকোৱা'),
 11: ('stmt', 'তেওঁক', 'শিক্ষকৰ', 'প্ৰশংসা কৰা'),
 46: ('stmt', "ৰেডিঅ'টো", 'তেওঁৰ', 'মেৰামতি কৰা'),
 61: ('wh_what', '', 'তাইৰ', 'লিখা'),
 85: ('fixed', 'তাই সৎ বুলি বিশ্বাস কৰা হয়।'),
 87: ('fixed', 'তেওঁক যাবলৈ কোৱা হয়।'),
 88: ('fixed', 'আমাক পঢ়িবলৈ পৰামৰ্শ দিয়া হয়।'),
 89: ('fixed', "তাইক জিৰণি ল'বলৈ সোধা হয়।"),
 90: ('fixed', 'তেওঁলোকৰ দ্বাৰা সহায় পোৱাটো মই মনত ৰাখোঁ।'),
 91: ('fixed', 'তাই প্ৰশংসা পোৱাটো ভাল পায়।'),
 92: ('fixed', 'তেওঁ আমনি পোৱাটো এৰাই চলে।'),
 93: ('fixed', 'তেওঁলোকে পৰিবেশন পোৱাটো উপভোগ কৰে।'),
 94: ('fixed', 'মোক মিছা কথা কোৱাটো মই ভাল নাপাওঁ।'),
 95: ('fixed', 'তাই অৱহেলা হোৱাটো ঘৃণা কৰে।'),
 108: ('fixed', 'তাই চিঠিখন লিখিছিল।'),
 109: ('fixed', 'তেওঁ কোঠাটো পৰিষ্কাৰ কৰে।'),
 110: ('fixed', 'তেওঁলোকে দলংখন নিৰ্মাণ কৰিছিল।'),
 111: ('fixed', 'তাই ৰাতিৰ আহাৰ ৰান্ধিছে।'),
 112: ('fixed', 'তেওঁ গাড়ীখন মেৰামতি কৰিব।'),
 113: ('fixed', 'তাই সমস্যাটো সমাধান কৰিব পাৰে।'),
 114: ('fixed_s', 'তেওঁ সৎ বুলি কোৱা', 'হয়'),
 115: ('fixed_s', 'তাই পৰিশ্ৰম কৰে বুলি বিশ্বাস কৰা', 'হয়'),
 116: ('fixed_s', 'চোৰটো ধৰা পৰিছে বুলি ৰিপৰ্ট কৰা', 'হয়'),
 117: ('fixed_s', 'তেওঁ দিল্লীত থাকে বুলি ভবা', 'হয়'),
 118: ('fixed_s', 'দলটোৱে খেলখন জিকিছে বুলি কোৱা', 'হয়'),
 119: ('fixed_s', 'তাই ভালকৈ গায় বুলি জনা', 'হয়'),
}

WH = {'Who': 'wh_by', 'What': 'wh_what', 'Where': 'wh_where', 'When': 'wh_when',
      'Why': 'wh_why', 'How': 'wh_how'}

TAIL = {'here': 'ইয়াত ', 'in Assam': 'অসমত ', 'in 1900': '1900 চনত '}


def tail_as(t):
    if not t or t in ('.', '?'):
        return ''
    return TAIL.get(t.strip(' .?'), '')


def rail_of(stem, key):
    act = re.search(r'"(.+)"', stem).group(1)
    if 'Choose the active voice' in stem:
        return 'active'
    if act.startswith('Do not '):
        return 'imp_neg'
    if re.match(r'^(Close|Open|Clean|Write|Post|Turn off)\b', act):
        return 'imp_pos'
    m = re.match(r'^(Who|What|Where|When|Why|How) ', act)
    if m:
        return WH[m.group(1)]
    if act.endswith('?'):
        return 'ynq'
    if re.search(r'\b(remember|likes|avoids|enjoy|hates)\b', act) or 'do not like' in act:
        return 'gerund'
    if re.search(r'\b(expect|expects|believe|believes|ask|asks|asked|told|advise|advised)\b', act):
        return 'inf'
    if re.search(r'\b(say|says|believe|believes|report|reports|think|thinks|know|knows) that\b', act):
        return 'report'
    return 'stmt'

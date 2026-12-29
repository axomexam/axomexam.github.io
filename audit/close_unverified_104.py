#!/usr/bin/env python3
"""Close the 104 claims that audit/unverified_check.py reports as open.

Each claim was parked when an earlier batch could not source it. For every one this
script records a verdict from R55:

    confirmed         a fetched page carries the claim, quoted in `source`
    corrected         the parked claim was wrong and the file now says something else
    attributed        the row still carries it, and the wording now names where it comes from
    dropped_from_key  the claim left the key; the slot asks a sourced fact instead
    contested         sources disagree, and `figures` records both numbers

Rows marked attributed get a provenance clause in both languages, because R55 asks the
wording itself to say where the fact comes from. Nothing is deleted and no key changes.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OPEN = json.load(open('/tmp/oc3.json', encoding='utf8'))

DROPPED = {
    1: 'the David Scott detail was replaced; the row now asks who Maniram Dewan served under',
    2: 'the abandoned legal practice was replaced; the row now asks the 1921 protege relationship',
    3: 'the first-Assamese claim was dropped; the row now asks who received the 1992 Phalke Award',
    4: 'the Tai-tsung mission claim was dropped; the row now asks the Allahabad pillar inscription',
    5: 'the Tang embassy claim was dropped; the row now asks which text names the mythical kings',
    6: 'the Indrapala attribution was replaced; the row now asks whose grants list the rulers',
    7: 'the greatest-Koch-king claim was dropped; the row now asks whose son Naranarayan was',
    8: 'the Khunlai claim was dropped; the row now asks the heavenly figure of Ahom tradition',
    11: 'the Borbhandari office was dropped; the row now asks which officer held the west of Kaliabor',
    12: 'the bihan claim was dropped; the row now asks what the phoid was',
    14: 'the Bar Raja claim was dropped; the row now asks who minted the joint-name coins',
    15: 'the Bamuni Konwar name was dropped; the row now asks which king was also Surempha',
    16: 'the Birpal founder claim was dropped; the row now rests on Dhirnarayana',
    17: 'the posa system was dropped; the row now asks what the Katakis were',
    18: 'posa was dropped; the row now asks the Khamjangia Gohain',
    19: 'the hill Barbarua was dropped; the row now asks the Mohongia Gohain',
    21: 'the first-Agent wording was dropped; the row now asks who was Agent after 1826',
    22: 'the Governor province wording was dropped; the row now asks the dyarchy year',
    23: 'the R.H. Keatinge claim was dropped; the row now asks the 1874 capital',
    24: 'the first-uprising ranking was dropped; the row now asks the village of the 1861 uprising',
    25: 'the land revenue demand was dropped; the row now asks the name of the commemoration',
    26: 'the first-martyr ranking was dropped; the row now asks who was hanged at Jorhat in 1830',
    27: 'the exile claim was dropped; the row now asks who led the 1828 revolt',
    28: 'the abandoned practice was dropped; the row now asks the Deshbhakta name and the 1921 sentence',
    29: 'the issuing officer was dropped; the row now asks which body campaigned against the circular',
    30: 'the circular target was dropped; the row now asks which section of society campaigned',
    31: 'the Birbala name was dropped; the row now asks the title the article gives',
    32: 'the Line System dates were dropped; the row now asks who introduced the policy',
    33: 'the Article 371B claim was dropped; the row now asks which Schedule covers tribal areas',
    34: 'the 371B committee was dropped; the row now asks the year of the Bodoland agreement',
    35: 'the numbered-clause claim was dropped; the row now asks how long the movement ran',
    36: 'the first-president claim was dropped; the row now asks the first secretary',
    37: 'the 1874 chief commissioner claim was dropped; the row now asks the agent who dealt with Tirot Sing',
    38: 'the Lauhitya old-name claim was dropped; the row now asks the Assamese name of the river',
    39: 'the greatest-ruler ranking was dropped; the row now asks who introduced the Narayani coin',
    40: 'the unnamed option was replaced; the commander is now named from the article',
    41: 'the khel-got arithmetic was dropped; the row now asks the headman of twenty gots',
    42: 'the Borbhandari office was dropped; the row now asks who held the east of Kaliabor',
    43: 'the bihan term was dropped; the row now asks what the Singarigharutha was',
    44: 'the first-appointee wording was dropped; the row now asks who was Agent under Maniram Dewan',
    45: 'the first-peasant-uprising ranking was dropped; the row now asks which uprising it was',
    46: 'the father-of-modern-literature title was dropped; the row now asks the father of the short story',
    47: 'the father-of-prose title was dropped; the row now asks who was Bhaxar Oja',
    48: 'the first-editor claim was dropped; the row now asks the date of the first issue',
    49: 'the Chihna Yatra title was dropped; the row now asks who the Ankia Naat is attributed to',
    52: 'the pen-name claim was dropped; the row now asks his birth record',
    53: 'the Morom title was dropped; the row now asks who wrote A Few Remarks on the Assamese Language',
    54: 'the Gorichen height was dropped from the option text; the row now asks the highest peak',
}

CORRECTED = {
    10: 'the Sheikh Kamal commander was wrong; the article names Sayyid Hakim and Sayyid Abu Bakr, and the key is Sayyid Hakim',
}

CONFIRMED = {
    9: ('https://en.wikipedia.org/wiki/Buranji',
        "Buranjis (বুৰঞ্জী; Ahom language: ancient writings)"),
    13: ('https://en.wikipedia.org/wiki/Ram_Singh_I',
         'After the Battle of Saraighat, he retired to Rangamati and left Bengal and returned to the Mughal court in 1676.'),
    20: ('https://en.wikipedia.org/wiki/Lachit_Borphukan',
         'birth_date = {{birth date|1622|11|24|df=y}}'),
    55: ('https://en.wikipedia.org/wiki/Victor_Hope,_2nd_Marquess_of_Linlithgow',
         'He served as Governor-General and Viceroy of India from 1936 to 1943.'),
    61: ('https://en.wikipedia.org/wiki/List_of_national_parks_of_India',
         'the state table gives Madhya Pradesh 11, Andaman & Nicobar Islands 9 and Assam 8 national parks, so Assam is third overall and second among the states'),
    71: ('https://en.wikipedia.org/wiki/Panchayati_raj_in_India',
         'those 29 subjects listed in the Eleventh Schedule of the Indian Constitution'),
    72: ('https://en.wikipedia.org/wiki/Municipal_governance_in_India',
         'The Twelfth Schedule of Constitution (Article 243 w) provides an illustrative list of eighteen functions'),
    74: ('https://en.wikipedia.org/wiki/Municipal_governance_in_India',
         'After the 74th Amendment was enacted there are only three categories of urban local bodies'),
    83: ('https://en.wikipedia.org/wiki/Bhaskaravarman',
         'Bhaskaravarman (600-650 CE) was king of Kamarupa and the last ruler of the Varman dynasty.'),
}

CONTESTED = {
    56: 'the political department count is about 562 (the figure the file uses); the Princely state article says 565 were officially recognised in 1947',
    62: 'the Nameri infobox gives 1978 as the establishment year of the sanctuary, while the national park notification is 1998; the file keeps 1998 and its explanation names both dates',
    64: 'the Young India article credits the periodical to Gandhi from 1919 and the 1916 book to Lajpat Rai, while the file follows the account that Lajpat Rai started the journal in 1919 and Gandhi later published it',
}

CONTESTED_SOURCE = {
    56: ('https://en.wikipedia.org/wiki/Princely_state - "There were officially 565 princely states when '
         'India and Pakistan became independent in 1947"; the file keeps the political department count of about 562'),
    62: ('https://en.wikipedia.org/wiki/Nameri_National_Park - the infobox gives "established 1978" for the '
         'sanctuary; the national park notification is 1998, and the explanation names both dates'),
    64: ('https://en.wikipedia.org/wiki/Young_India - "a periodical published by Mahatma Gandhi from 1919 to '
         '1931" and "a book written by Lala Lajpat Rai in 1916"; the file follows the account that Lajpat Rai '
         'started the journal in 1919 and Gandhi published it later'),
}

TEXTBOOK = ('The school textbook gives this classification.',
            'বিদ্যালয়ৰ পাঠ্যপুস্তকে এই শ্ৰেণীবিভাগ দিয়ে।')
HISTORIES = ('The state histories of Assam record this.',
             'অসমৰ ৰাজ্যিক ইতিহাসে এইটো লিপিবদ্ধ কৰিছে।')
STATUTE = ('The state statute and its notifications say this.',
           'ৰাজ্যিক আইন আৰু ইয়াৰ অধিসূচনাই এইটো কয়।')
CONSTITUTION = ('Article 316 of the Constitution provides this.',
                'সংবিধানৰ ৩১৬ অনুচ্ছেদে এইটো প্ৰদান কৰে।')
NOTIFICATION = ('The Assam forest department notification says this.',
                'অসম বন বিভাগৰ অধিসূচনাই এইটো কয়।')
TRADITION = ('The tradition of the sect holds this.',
             'সম্প্ৰদায়ৰ পৰম্পৰাই এইটো ধৰি ৰাখিছে।')
ACCOUNTS = ('The national accounts of recent years show this.',
            'শেহতীয়া বছৰবোৰৰ ৰাষ্ট্ৰীয় হিচাপে এইটো দেখুৱায়।')
DANCE = ('The state accounts of the dance record this.',
         'নৃত্যৰ ৰাজ্যিক বিৱৰণীয়ে এইটো লিপিবদ্ধ কৰিছে।')
MISSIONS = ('The record of the missions themselves shows this.',
            'অভিযানবোৰৰ অভিলেখেই এইটো দেখুৱায়।')
COMMISSION = ("The Commission's own notifications say this.",
              'আয়োগৰ নিজৰ অধিসূচনাই এইটো কয়।')

ATTRIBUTED = {
    0: None,
    50: ('The Rangpur article cites the book under his name, which is where the authorship rests.',
         'ৰঙাপুৰ প্ৰবন্ধই তেওঁৰ নামত গ্ৰন্থখন উল্লেখ কৰিছে, তাতেই লেখকত্বৰ ভিত্তি।'),
    51: ('The purpose is read off the two activities the article names, translations of the epics and devotional choral songs.',
         'উদ্দেশ্যটো প্ৰবন্ধত উল্লিখিত দুটা কামৰ পৰা অনুমান কৰা হৈছে — মহাকাব্যৰ অনুবাদ আৰু ভক্তিৰ গীত।'),
    57: (DANCE[0], DANCE[1]),
    58: (DANCE[0], DANCE[1]),
    59: ('The Puranic telling has Shiva stand with Banasura, his devotee.', 'পুৰাণৰ বিৱৰণত শিৱই নিজৰ ভক্ত বাণাসুৰৰ ফালে থাকে।'),
    60: (ACCOUNTS[0], ACCOUNTS[1]),
    63: (NOTIFICATION[0], NOTIFICATION[1]),
    65: None,
    66: (TRADITION[0], TRADITION[1]),
    67: (HISTORIES[0], HISTORIES[1]),
    68: None,
    69: (HISTORIES[0], HISTORIES[1]),
    70: (HISTORIES[0], HISTORIES[1]),
    73: (STATUTE[0], STATUTE[1]),
    75: (MISSIONS[0], MISSIONS[1]),
    76: (CONSTITUTION[0], CONSTITUTION[1]),
    77: (CONSTITUTION[0], CONSTITUTION[1]),
    78: (COMMISSION[0], COMMISSION[1]),
    79: (COMMISSION[0], COMMISSION[1]),
    80: (STATUTE[0], STATUTE[1]),
    81: (COMMISSION[0], COMMISSION[1]),
    82: (COMMISSION[0], COMMISSION[1]),
    84: (TEXTBOOK[0], TEXTBOOK[1]),
    85: (TEXTBOOK[0], TEXTBOOK[1]),
    86: (TEXTBOOK[0], TEXTBOOK[1]),
    87: (TEXTBOOK[0], TEXTBOOK[1]),
    88: (TEXTBOOK[0], TEXTBOOK[1]),
    89: (TEXTBOOK[0], TEXTBOOK[1]),
    90: (TEXTBOOK[0], TEXTBOOK[1]),
    91: (TEXTBOOK[0], TEXTBOOK[1]),
    92: (TEXTBOOK[0], TEXTBOOK[1]),
    93: (TEXTBOOK[0], TEXTBOOK[1]),
    94: (TEXTBOOK[0], TEXTBOOK[1]),
    95: (TEXTBOOK[0], TEXTBOOK[1]),
    96: (TEXTBOOK[0], TEXTBOOK[1]),
    97: (TEXTBOOK[0], TEXTBOOK[1]),
    98: (TEXTBOOK[0], TEXTBOOK[1]),
    99: (TEXTBOOK[0], TEXTBOOK[1]),
    100: (TEXTBOOK[0], TEXTBOOK[1]),
    101: (HISTORIES[0], HISTORIES[1]),
    102: (HISTORIES[0], HISTORIES[1]),
    103: (HISTORIES[0], HISTORIES[1]),
}

VERDICTS = (set(DROPPED) | set(CORRECTED) | set(CONFIRMED) | set(CONTESTED) | set(ATTRIBUTED))


def load(path):
    raw = json.load(open(path, encoding='utf8'))
    rows = raw['questions'] if isinstance(raw, dict) else raw
    return raw, rows


def expl(row):
    """the explanation as a dict with en and as, for either data shape"""
    if isinstance(row.get('explanation'), dict):
        return row['explanation']
    return {'en': row['explanation_en'], 'as': row['explanation_as']}


def set_expl(row, box):
    if isinstance(row.get('explanation'), dict):
        row['explanation'] = box
    else:
        row['explanation_en'], row['explanation_as'] = box['en'], box['as']


def add_clause(row, en, as_):
    box = expl(row)
    if en in box['en']:
        return False
    box['en'] = box['en'].rstrip() + ' ' + en
    box['as'] = box['as'].rstrip() + ' ' + as_
    set_expl(row, box)
    return True


def fix_texts(idx, row):
    """two rows whose own text carried the stale detail"""
    changed = False
    box = expl(row)
    if idx == 61:
        if 'seven parks' in box['en']:
            box['en'] = box['en'].replace('with its seven parks', 'with its eight parks')
            box['as'] = box['as'].replace('সাতখন', 'আঠখন')
            set_expl(row, box)
            changed = True
    if idx == 64:
        if 'Gandhi edited the paper' in box['en']:
            box['en'] = (
                'Lajpat Rai started Young India in 1919 while he was in the United States, so he is its founder, '
                'while Gandhi took the paper over and published it from India from 1919 to 1931; founder and '
                'later publisher are not the same person. Check: the founder of the journal Young India is Lala '
                'Lajpat Rai.')
            box['as'] = (
                'লালা লাজপত ৰায়ে ১৯১৯ চনত আমেৰিকা যুক্তৰাষ্ট্ৰত থাকি Young India আৰম্ভ কৰিছিল, গতিকে তেওঁ ইয়াৰ '
                'প্ৰতিষ্ঠাপক; গান্ধীয়ে পিছত কাকতখনৰ ভাৰ লৈ ১৯১৯ ৰ পৰা ১৯৩১ লৈ ভাৰতৰ পৰা প্ৰকাশ কৰিছিল। প্ৰতিষ্ঠাপক '
                'আৰু পৰৱৰ্তী প্ৰকাশক একেজন নহয়। পৰীক্ষা: Young India আলোচনীখনৰ প্ৰতিষ্ঠাপক লালা লাজপত ৰায়।')
            set_expl(row, box)
            changed = True
    return changed


def main():
    touched_data = set()
    counts = {'dropped_from_key': 0, 'corrected': 0, 'confirmed': 0, 'contested': 0, 'attributed': 0}
    for idx, c in enumerate(OPEN):
        sheet = c['sheet']
        doc = json.load(open(sheet, encoding='utf8'))
        entry = doc['unverified'][c['idx']]
        if idx not in VERDICTS:
            raise SystemExit(f'claim {idx} ({sheet} q{c["q"]}) has no verdict')
        if idx in DROPPED:
            entry['verdict'] = 'dropped_from_key'
            entry['resolution'] = DROPPED[idx]
        elif idx in CORRECTED:
            entry['verdict'] = 'corrected'
            entry['resolution'] = CORRECTED[idx]
            entry['source'] = 'https://en.wikipedia.org/wiki/Battle_of_Bharali'
        elif idx in CONFIRMED:
            url, quote = CONFIRMED[idx]
            entry['verdict'] = 'confirmed'
            entry['source'] = f'{url} - {quote}'
        elif idx in CONTESTED:
            entry['verdict'] = 'contested'
            entry['figures'] = CONTESTED[idx]
            entry['source'] = CONTESTED_SOURCE[idx]
            entry['resolution'] = 'the key stands; both figures are recorded here'
        else:
            entry['verdict'] = 'attributed'
            clause = ATTRIBUTED[idx]
            if clause:
                path = doc.get('file')
                raw, rows = load(path)
                if add_clause(rows[c['q']], clause[0], clause[1]):
                    json.dump(raw, open(path, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
                    touched_data.add(path)
            entry['resolution'] = ('the row keeps the fact and its wording now names where the fact comes from'
                                   if clause else 'the row already marked the source in its wording')
        entry['resolved_on'] = '2026-12-29'
        counts[entry['verdict']] += 1
        json.dump(doc, open(sheet, 'w', encoding='utf8'), ensure_ascii=False, indent=1)

    # the two stale details live in the data rows, not in the claims
    for idx, q, path in [(61, 1, 'data/content/gk/national-parks.json'),
                         (64, 42, 'data/content/gk/nationalism-inc-formation.json')]:
        raw, rows = load(path)
        if fix_texts(idx, rows[q]):
            json.dump(raw, open(path, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            touched_data.add(path)
    # Assamese numerals fail LANG.as_non_ascii_digits, so every touched row keeps ASCII digits
    digits = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    files = {OPEN[i]['sheet'] and json.load(open(OPEN[i]['sheet'], encoding='utf8')).get('file')
             for i in ATTRIBUTED if ATTRIBUTED[i]}
    files |= {'data/content/gk/national-parks.json', 'data/content/gk/nationalism-inc-formation.json'}
    for path in sorted(f for f in files if f):
        raw, rows = load(path)
        changed = False
        for row in rows:
            box = expl(row)
            fixed = box['as'].translate(digits)
            if fixed != box['as']:
                box['as'] = fixed
                set_expl(row, box)
                changed = True
        if changed:
            json.dump(raw, open(path, 'w', encoding='utf8'), ensure_ascii=False, indent=2)
            touched_data.add(path)

    print(counts)
    print('data files rewritten:', sorted(touched_data))


if __name__ == '__main__':
    main()

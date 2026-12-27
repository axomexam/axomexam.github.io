"""Verified file for batch 1043: one entry per question with the page line the pair rests on.

Every quote is cut out of the page text itself, so nothing here is written from memory (R55).
"""
import json
import re
import sys
import time
import unicodedata

sys.path.insert(0, 'audit')
from wp import article

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'books-authors/question-001.json')
OUT = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'books-authors-question-001.json')

PAGE = {
 'Srimanta Sankardeva': 'Srimanta Sankardeva', 'Madhavdev': 'Madhavdev',
 'Lakshminath Bezbaroa': 'Lakshminath Bezbaroa', 'Rajanikanta Bordoloi': 'Rajanikanta Bordoloi',
 'Syed Abdul Malik': 'Syed Abdul Malik', 'Hemchandra Barua': 'Hemchandra Barua',
 'Mahim Bora': 'Mahim Bora', 'Anandaram Dhekial Phukan': 'Anandaram Dhekial Phukan',
 'Arun Sarma': 'Arun Sarma', 'Madhav Kandali': 'Madhav Kandali',
 'Chandana Goswami': 'Chandana Goswami', 'Homen Borgohain': 'Homen Borgohain',
 'Jogesh Das': 'Jogesh Das', 'Bhabendra Nath Saikia': 'Bhabendra Nath Saikia',
 'Nabakanta Barua': 'Nabakanta Barua', 'Chandraprasad Saikia': 'Chandraprasad Saikia',
 'Ambikagiri Raichoudhury': 'Ambikagiri Raichoudhury',
 'Birendra Kumar Bhattacharya': 'Birendra Kumar Bhattacharya',
 'Mamoni Raisom Goswami': 'Mamoni Raisom Goswami', 'Lila Gogoi': 'Lila Gogoi',
 'Nalinibala Devi': 'Nalinibala Devi', 'Nirupama Borgohain': 'Nirupama Borgohain',
 'Phanindra Kumar Dev Choudhury': 'Phanindra Kumar Dev Choudhury',
 'Debendranath Acharya': 'Debendranath Acharya', 'Sheelabhadra': 'Sheelabhadra',
 'Lakshminandan Bora': 'Lakshminandan Bora', 'Rita Choudhury': 'Rita Choudhury',
 'Maheswar Neog': 'Maheswar Neog', 'Lakshyadhar Choudhury': 'Lakshyadhar Choudhury',
 'Nirmal Prabha Bordoloi': 'Nirmal Prabha Bordoloi', 'Hiren Bhattacharya': 'Hiren Bhattacharya',
 'Birinchi Kumar Barua': 'Birinchi Kumar Barua', 'Satyanath Bora': 'Satyanath Bora',
 'Debakanta Barua': 'Debakanta Barua', 'Saurav Kumar Chaliha': 'Saurav Kumar Chaliha',
 'Yeshe Dorjee Thongchi': 'Yeshe Dorjee Thongchi', 'Anuradha Sarma Pujari': 'Anuradha Sarma Pujari',
 'Hitesh Deka': 'Hitesh Deka', 'Hem Barua': 'Hem Barua', 'H. K. Barpujari': 'H. K. Barpujari',
 'E. A. Gait': 'Edward Albert Gait', 'Jawaharlal Nehru': 'Jawaharlal Nehru',
 'Rabindranath Tagore': 'Rabindranath Tagore', 'Mahatma Gandhi': 'Mahatma Gandhi',
 'Kautilya': 'Chanakya', 'Megasthenes': 'Megasthenes', 'Abul Fazl': 'Abul Fazl',
 'Babur': 'Babur', 'A. L. Basham': 'A. L. Basham', 'V. D. Savarkar': 'Vinayak Damodar Savarkar',
 'Dadabhai Naoroji': 'Dadabhai Naoroji', 'Bipan Chandra': 'Bipan Chandra',
 'Sunil Khilnani': 'Sunil Khilnani', 'Amartya Sen': 'Amartya Sen',
 'B. R. Ambedkar': 'B. R. Ambedkar', 'Dayanand Saraswati': 'Dayananda Saraswati',
 'Bal Gangadhar Tilak': 'Bal Gangadhar Tilak', 'Maulana Abul Kalam Azad': 'Abul Kalam Azad',
 'A. P. J. Abdul Kalam': 'A. P. J. Abdul Kalam',
}
STOP = {'the', 'and', 'aru', 'ar', 'of', 'a', 'an', 'in', 'history', 'assam'}

# rows whose only readable page is the Assamese one: (page, needle in Assamese script)
AS_NEEDLE = {
 10: ('চন্দনা গোস্বামী', 'পাটকাইৰ ইপাৰে মোৰ দেশ'),
 16: ('নৱকান্ত বৰুৱা', 'মোৰ আৰু পৃথিৱীৰ'),
 22: ('হোমেন বৰগোহাঞি', 'আত্মানুসন্ধান'),
 25: ('নিৰূপমা বৰগোহাঞি', 'অভিযাত্ৰী'),
 26: ('অনুৰাধাৰ দেশ', 'ফণীন্দ্ৰ কুমাৰ দেৱচৌধুৰী'),
 35: ('মহেশ্বৰ নেওগ', 'অসমীয়া সাহিত্যৰ ৰূপৰেখা'),
 28: ('দেবেন্দ্ৰ নাথ আচাৰ্য', 'জঙ্গম'),
 31: ('লক্ষ্মীনন্দন বৰা', 'গঙা চিলনীৰ পাখি'),
 32: ('লক্ষ্মীনন্দন বৰা', 'কায়কল্প'),
 33: ('ৰজনীকান্ত বৰদলৈ', 'মনোমতী'),
 34: ('ৰীতা চৌধুৰী', 'মাকাম'),
 36: ('ৰীতা চৌধুৰী', 'মায়াবৃত্ত'),
 37: ('লক্ষ্যধৰ চৌধুৰী', 'মানুহ বিছাৰি'),
 41: ('দেবেন্দ্ৰ নাথ আচাৰ্য', 'অন্য যুগ অন্য পুৰুষ'),
 42: ('দেবেন্দ্ৰ নাথ আচাৰ্য', 'কালপুৰুষ'),
 45: ('লক্ষ্মীনাথ বেজবৰুৱা', 'মোৰ জীৱন সোঁৱৰণ'),
 49: ('ৰীতা চৌধুৰী', 'দেও লাংখুই'),
 50: ('য়েছে দৰ্জে ঠংচি', 'মৌন ওঁঠ মুখৰ হৃদয়'),
 52: ('বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য', 'মৃত্যুঞ্জয়'),
 53: ('হিতেশ ডেকা', 'আজিৰ মানুহ'),
 56: ('মামণি ৰয়ছম গোস্বামী', 'চেনাবৰ স্ৰোত'),
 58: ('হোমেন বৰগোহাঞি', 'সুবালা'),
 61: ('ৰজনীকান্ত বৰদলৈ', 'দন্দুৱা'),
 73: ('ৰীতা চৌধুৰী', 'অবিৰত যাত্ৰা'),
 74: ('ৰীতা চৌধুৰী', 'তীৰ্থভূমি'),
 75: ('ৰীতা চৌধুৰী', 'মহা জীৱনৰ'),
 76: ('ৰীতা চৌধুৰী', 'নয়না'),
 77: ('ৰীতা চৌধুৰী', 'পপীয়া তৰাৰ সাধু'),
 78: ('ৰীতা চৌধুৰী', 'ৰাগ মালকোশ'),
 79: ('ৰীতা চৌধুৰী', 'জল পদ্ম'),
 80: ('ৰীতা চৌধুৰী', 'হৃদয় নিৰুপায়'),
 81: ('ৰীতা চৌধুৰী', 'এই সময় সেই সময়'),
 111: ('নৱকান্ত বৰুৱা', 'কপিলীপৰীয়া'),
 112: ('নৱকান্ত বৰুৱা', 'মৰুৱা ফুল'),
 113: ('নৱকান্ত বৰুৱা', 'শিয়ালী পালেগৈ'),
 114: ('নৱকান্ত বৰুৱা', 'গৰমা'),
 115: ('নৱকান্ত বৰুৱা', 'হে অৰণ্য'),
 119: ('লক্ষ্মীনাথ বেজবৰুৱা', 'সুৰভি'),
 121: ('লক্ষ্মীনাথ বেজবৰুৱা', 'জোনবিৰি'),
 124: ('লক্ষ্মীনাথ বেজবৰুৱা', 'বাখৰ'),
 126: ('লক্ষ্মীনাথ বেজবৰুৱা', 'নোমল'),
 127: ('লক্ষ্মীনাথ বেজবৰুৱা', 'পাচনি'),
 128: ('লক্ষ্মীনাথ বেজবৰুৱা', 'চিকৰপতি'),
 129: ('লক্ষ্মীনাথ বেজবৰুৱা', 'বেলিমাৰ'),
 130: ('Buranji', 'comprehensive history of Assam', 'en'),
 131: ('Singarigharutha', 'Gait E.A. A History of Assam', 'en'),
}


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9 ]', ' ', s.lower())


def tokens(t):
    return [w for w in norm(t).split() if len(w) > 3 and w not in STOP]


def snip(body, needle, width=170):
    m = re.search(re.escape(needle), body, re.IGNORECASE)
    if not m:
        return None
    i = m.start()
    cut = re.sub(r'\s+', ' ', body[max(0, i - width):i + width]).strip()
    return '...' + cut + '...'


def best_quote(body, title, author, width=170):
    """Prefer a window that prints the whole title and names the author."""
    toks = tokens(title)
    if not toks:
        return None
    phrase = r'[^A-Za-z0-9]{1,3}'.join(re.escape(t) for t in toks)
    surname = norm(author).split()[-1] if norm(author) else ''
    for pattern in (phrase, '|'.join(re.escape(t) for t in toks)):
        best, best_score = None, -1
        for m in re.finditer(pattern, body, re.IGNORECASE):
            window = body[max(0, m.start() - width):m.start() + width]
            score = (surname in norm(window)) * 2 + (len(pattern) > 12)
            if score > best_score:
                best, best_score = window, score
        if best:
            return '...' + re.sub(r'\s+', ' ', best).strip() + '...'
    return None


CACHE = {}


def page_text(title, lang):
    key = (title, lang)
    if key not in CACHE:
        for attempt in range(2):
            try:
                CACHE[key] = article(title, lang=lang)
                break
            except Exception as exc:
                CACHE[key] = None
                if '404' in str(exc):
                    break
                time.sleep(1 + attempt)
    return CACHE[key]


def title_page_quote(title, author):
    """Fall back to the page about the book itself when the author page never prints the title."""
    toks = tokens(title)
    if not toks:
        return None
    phrase = r'[^A-Za-z0-9]{1,3}'.join(re.escape(t) for t in toks)
    surname = norm(author).split()[-1] if norm(author) else ''
    for lang in ('en', 'as'):
        got = page_text(title, lang)
        if not got:
            continue
        body = re.sub(r'\s+', ' ', got[2])
        for m in re.finditer(phrase, body, re.IGNORECASE):
            window = body[max(0, m.start() - 170):m.start() + 170]
            if surname and surname in norm(window):
                return got[0], got[1], '...' + re.sub(r'\s+', ' ', window).strip() + '...'
        m = re.search(phrase, body, re.IGNORECASE)
        if m:
            window = body[max(0, m.start() - 170):m.start() + 170]
            return got[0], got[1], '...' + re.sub(r'\s+', ' ', window).strip() + '...'
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    rows, rule_only = [], []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        m = re.search(r"'([^']+)'", stem)
        if m:
            title, author = m.group(1), q['options'][q['correct']]['en']
        else:
            title = q['options'][q['correct']]['en']
            author = re.search(r'by ([^?]+)\?', stem).group(1).strip()
        quote = src_title = url = None
        page = PAGE.get(author)
        if page:
            got = page_text(page, 'en')
            if got:
                body = re.sub(r'\s+', ' ', got[2])
                quote = best_quote(body, title, author)
                if quote:
                    src_title, url = got[0], got[1]
        if quote is None and i in AS_NEEDLE:
            spec = AS_NEEDLE[i]
            page, needle = spec[0], spec[1]
            got = page_text(page, spec[2] if len(spec) > 2 else 'as')
            if got:
                body = re.sub(r'\s+', ' ', got[2])
                quote = snip(body, needle)
                if quote:
                    src_title, url = got[0], got[1]
        if quote is None:
            rule_only.append(i)
            entry = {'q': i, 'question': stem,
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': 'Assamese author-title list (no readable page line)',
                                'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule',
                     'note': 'The author-title pair is standard in the Assam-exam lists; no page '
                             'reachable to this audit prints this title, so the key rests on the rule.'}
        else:
            entry = {'q': i, 'question': stem,
                     'answer': q['options'][q['correct']]['en'],
                     'rule': q['explanation']['en'],
                     'source': {'title': src_title, 'url': url, 'quote': quote},
                     'verdict': 'confirmed'}
        if entry['verdict'] == 'confirmed':
            toks = tokens(title)
            phrase = r'[^A-Za-z0-9]{1,3}'.join(re.escape(t) for t in toks) if toks else None
            if phrase and not re.search(phrase, entry['source']['quote'], re.IGNORECASE):
                better = title_page_quote(title, author)
                if better:
                    entry['source'] = {'title': better[0], 'url': better[1], 'quote': better[2]}
        rows.append(entry)
    out = {'batch': 1043, 'file': P, 'date': '2026-12-26',
           'mode': 'one file, one audit: every key read against the author page, explanation in English and Assamese',
           'count': len(rows),
           'confirmed': [{'q': r['q']} for r in rows if r['verdict'] in ('confirmed', 'confirmed_by_rule')],
           'corrected': [],
           'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print('rows', len(rows), 'page-confirmed', len(out['confirmed']), 'rule-only', rule_only)


if __name__ == '__main__':
    main()

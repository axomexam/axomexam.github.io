"""Match every 1043 title against its author's encyclopaedia page."""
import json, re, sys, unicodedata
sys.path.insert(0, 'audit')
from wp import article

P = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'books-authors/question-001.json')
PAGE = {
 'Srimanta Sankardeva': 'Srimanta Sankardeva', 'Madhavdev': 'Madhavdev',
 'Lakshminath Bezbaroa': 'Lakshminath Bezbaroa', 'Rajanikanta Bordoloi': 'Rajanikanta Bordoloi',
 'Syed Abdul Malik': 'Syed Abdul Malik', 'Hemchandra Barua': 'Hemchandra Barua',
 'Mahim Bora': 'Mahim Bora', 'Anandaram Dhekial Phukan': 'Anandaram Dhekial Phukan',
 'Arun Sarma': 'Arun Sarma', 'Madhav Kandali': 'Madhav Kandali',
 'Chandana Goswami': 'Chandana Goswami', 'Homen Borgohain': 'Homen Borgohain',
 'Jogesh Das': 'Jogesh Das', 'Bhabendra Nath Saikia': 'Bhabendra Nath Saikia',
 'Nabakanta Barua': 'Nabakanta Barua', 'Chandraprasad Saikia': 'Chandraprasad Saikia',
 'Ambikagiri Raichoudhury': 'Ambikagiri Raichoudhury', 'Birendra Kumar Bhattacharya': 'Birendra Kumar Bhattacharya',
 'Mamoni Raisom Goswami': 'Mamoni Raisom Goswami', 'Lila Gogoi': 'Lila Gogoi',
 'Nalinibala Devi': 'Nalinibala Devi', 'Nirupama Borgohain': 'Nirupama Borgohain',
 'Phanindra Kumar Dev Choudhury': 'Phanindra Kumar Dev Choudhury', 'Debendranath Acharya': 'Debendranath Acharya',
 'Sheelabhadra': 'Sheelabhadra', 'Lakshminandan Bora': 'Lakshminandan Bora',
 'Rita Choudhury': 'Rita Choudhury', 'Maheswar Neog': 'Maheswar Neog',
 'Lakshyadhar Choudhury': 'Lakshyadhar Choudhury', 'Nirmal Prabha Bordholoi': 'Nirmal Prabha Bordoloi',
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


def norm(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode()
    return re.sub(r'[^a-z0-9 ]', ' ', s.lower())


def tokens(t):
    return [w for w in norm(t).split() if len(w) > 3 and w not in STOP]


def main():
    qs = json.load(open(P, encoding='utf8'))
    cache = {}
    miss = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        m = re.search(r"'([^']+)'", stem)
        title = m.group(1) if m else None
        author = q['options'][q['correct']]['en']
        page = PAGE.get(author)
        if title is None:
            # "Which book was written by X?" - the title is the answer
            title = author
            author = re.search(r'by ([^?]+)\?', stem).group(1).strip()
            page = PAGE.get(author)
        if page is None:
            miss.append((i, title, author, 'no page mapping')); continue
        if page not in cache:
            try:
                cache[page] = norm(article(page)[2])
            except Exception as e:
                cache[page] = ''
        body = cache[page]
        toks = tokens(title)
        hit = body and any(t in body for t in toks)
        if not hit:
            miss.append((i, title, author, 'no title token on page' if body else 'page empty'))
    print('rows', len(qs), 'unmatched', len(miss))
    for m in miss:
        print(' ', m[0], '|', m[1], '|', m[2], '|', m[3])


if __name__ == '__main__':
    main()

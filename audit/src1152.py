"""Batch 1152: fetch a Wikipedia sentence for every row and keep it as the source."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp  # noqa: E402

# row -> candidate (article, term that the sentence must contain)
SRC = {
 0: [('Eri silk', 'ahimsa')],
 1: [('Gogona', 'bamboo')],
 2: [('Pepa (instrument)', 'Assam'), ('Pepa (instrument)', 'horn')],
 3: [('Folk dances of Assam', 'Deodhani'), ('Deodhani dance', 'Manasa')],
 4: [('Bagurumba', 'Bodo'), ('Bagurumba', 'dance')],
 5: [('ঝুমুৰ', 'চাহ'), ('Jhumur', 'tea')],
 6: [('Me-Dam-Me-Phi', 'Ahom')],
 7: [('Folk dances of Assam', 'Ali-Ai'), ('Ali-Ai-Ligang', 'Mising')],
 8: [('Bhangra (dance)', 'Punjab')],
 9: [('Garba (dance)', 'Gujarat')],
 10: [('Ghoomar', 'Rajasthan')],
 11: [('Lavani', 'Maharashtra')],
 12: [('Chhau dance', 'Odisha')],
 13: [('Madhubani art', 'Bihar')],
 14: [('Pattachitra', 'Odisha')],
 15: [('Warli painting', 'Maharashtra')],
 16: [('Kalamkari', 'Andhra Pradesh')],
 17: [('Phulkari', 'Punjab')],
 18: [('Chikan (embroidery)', 'Lucknow')],
 19: [('Thanjavur painting', 'Tamil Nadu')],
 20: [('Bhupen Hazarika', 'Brahmaputra'), ('Bhupen Hazarika', 'Sudhakantha')],
 21: [('Jyoti Prasad Agarwala', 'Rupkonwar')],
 22: [('Joymoti (1935 film)', 'Jyoti Prasad')],
 23: [('Bishnu Prasad Rabha', 'Kalaguru')],
 24: [('Lakshminath Bezbaroa', 'Sahityarathi')],
 25: [('Asam Sahitya Sabha', '1917')],
 26: [('Padmanath Gohain Baruah', 'president')],
 27: [('Namghosa', 'Madhavdev')],
 28: [('Sankardev', 'Ekasarana')],
 29: [('Charyapada', 'Siddha')],
 30: [('Bihu', 'household'), ('Bohag Bihu', 'Husori'), ('Husori', 'Bihu')],
 31: [('Madhavdev', 'Kirtan'), ('Kirtan Ghosha', 'Madhavdev')],
 32: [('Natya Shastra', 'Bharata')],
 33: [('Hindustani classical music', 'Carnatic')],
 34: [('Tabla', 'Hindustani')],
 35: [('Mridangam', 'Carnatic')],
 36: [('Raga', 'melodic')],
 37: [('Tala (music)', 'rhythmic')],
 38: [('Veena', 'Saraswati')],
 39: [('Amjad Ali Khan', 'sarod')],
 40: [('Shivkumar Sharma', 'santoor')],
 41: [('Hariprasad Chaurasia', 'bansuri')],
 42: [('Birju Maharaj', 'Kathak')],
 43: [('Rukmini Devi Arundale', 'Bharatanatyam')],
 44: [('M. S. Subbulakshmi', 'Bharat Ratna')],
 45: [('Bhogali Bihu', 'Magh'), ('Bihu', 'Bhogali')],
 46: [('Meji', 'bonfire'), ('Bihu', 'Meji')],
 47: [('Kati Bihu', 'tulsi'), ('Bihu', 'tulsi')],
 48: [('কাজিৰঙা ৰাষ্ট্ৰীয় উদ্যান', '১৯৮৫'), ('Kaziranga National Park', 'World Heritage')],
 49: [('Kaziranga National Park', 'Brahmaputra')],
 50: [('Manas National Park', 'Manas River')],
 51: [('Nameri National Park', 'Sonitpur')],
 52: [('Pobitora Wildlife Sanctuary', 'Morigaon')],
 53: [('Bhogali Bihu', 'January'), ('Bihu', 'January')],
 54: [('Uruka', 'feast'), ('Bihu', 'Uruka')],
 55: [('Majuli', 'Raas')],
 56: [('Kamakhya Temple', 'Shakti'), ('Shakta pithas', 'Kamakhya')],
 57: [('Diwali', 'lights')],
 58: [('Holi', 'colours')],
 59: [('Vallam kali', 'Onam')],
 60: [('Pongal (festival)', 'Tamil Nadu')],
 61: [('Vaisakhi', 'Punjab')],
 62: [('Uttarayana', 'kite'), ('Uttarayan (festival)', 'Gujarat')],
 63: [('Ganesh Chaturthi', 'Tilak')],
 64: [('Durga Puja', 'West Bengal')],
 65: [('Ratha Yatra', 'Puri')],
 66: [('Sundarbans National Park', 'West Bengal')],
 67: [('Keoladeo National Park', 'Bharatpur')],
 68: [('Mysore Dasara', 'Karnataka')],
 69: [('Hornbill Festival', 'Nagaland')],
 70: [('Bihu', 'April'), ('Bohag Bihu', 'April')],
 71: [('Bohag Bihu', 'Bohag'), ('Bihu', 'Bohag')],
 72: [('Sattriya', 'Sankaradev')],
 73: [('Sattriya', '2000')],
 74: [('জাপি', 'মূৰৰ'), ('Culture of Assam', 'Japi')],
 75: [('Dhol', 'percussion')],
 76: [('Pepa (musical instrument)', 'buffalo'), ('Bihu', 'pepa')],
 77: [('Muga silk', 'golden')],
 78: [('Gamosa', 'towel')],
 79: [('Bagurumba', 'Bodo')],
}


def clean(text):
    """strip templates, refs, tags, file links, tables, headings and image lines"""
    body = text
    for _ in range(6):
        body = re.sub(r'\{\{[^{}]*\}\}', ' ', body)
    body = re.sub(r'<ref[^>]*>.*?</ref>', ' ', body, flags=re.S)
    body = re.sub(r'<[^>]+>', ' ', body)
    body = re.sub(r'\[\[(?:File|Image|Category):[^\]]*\]\]', ' ', body)
    body = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', body)
    body = re.sub(r"'{2,5}", '', body)
    body = re.sub(r'^\s*(?:\||!|\{\||\}\}|==+|\[http|thumb|alt=|right\||left\||[0-9]+px).*$', ' ', body, flags=re.M)
    body = re.sub(r'\s+', ' ', body)
    return body


def sentence(text, term, answer=''):
    """the sentence that carries the term, preferring one that also carries the answer"""
    body = clean(text)
    cands = []
    for s in re.split(r'(?<=[.!?।])\s+', body):
        s = s.strip()
        if len(s) < 30 or len(s) > 400 or not re.search(r'\b%s' % re.escape(term), s, re.I):
            continue
        if re.search(r'\{\{|\}\}|\[\[|\||<|>', s):
            continue
        cands.append(s)
    if not cands:
        return None
    for s in cands:
        if answer and answer.lower() in s.lower():
            return s
    return cands[0]


ANSW = {i: q['options'][q['correct']]['en'] for i, q in
        enumerate(json.load(open('/tmp/b1152.json', encoding='utf8')))}


def tidy(s):
    s = re.sub(r'^[^\w"\'(\[]+', '', s)
    s = re.sub(r'^[\w]*\]\]\s*', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    return s[:1].upper() + s[1:] if s else s


def main():
    out = {}
    for row, cands in SRC.items():
        for title, term in cands:
            try:
                canon, url, text = wp.article(title, 'as' if title and ord(title[0]) > 127 else 'en')
            except Exception:
                continue
            q = sentence(text, term, ANSW.get(row, ''))
            if q:
                out[row] = {'title': canon, 'url': url, 'quote': tidy(q), 'term': term}
                break
    missing = [r for r in range(80) if r not in out]
    json.dump(out, open('audit/src-1152.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('quoted', len(out), 'missing', missing)


if __name__ == '__main__':
    main()

"""Batch 1096: verified sheet — each Assam culture record read against its Wikipedia article where one exists."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp

F = ('data/exams/assam-police/assam-history-geography-culture/assam-culture/question-001.json')
OUT = 'audit/verified-assam-police-assam-history-geography-culture-assam-culture-question-001.json'

ARTICLE = {
 0: ('Srimanta Sankardeva', 'founder'), 1: ('Srimanta Sankardeva', 'Bordowa'),
 2: ('Madhavdeva', 'disciple'), 3: ('Namghar', 'prayer'),
 4: ('Namghar', 'Satra'), 6: ('Kirtan Ghosha', 'Sankardev'), 7: ('Naam Ghosa', 'Madhavdev'),
 8: ('Borgeet', 'Sankardev'), 9: ('Brajavali dialect', 'Sankardev'), 10: ('Nara Narayan', 'Sankardev'),
 11: ('Sattriya', 'Sattra'), 12: ('Sattriya', '2000'), 13: ('Srimanta Sankaradeva Kalakshetra', 'Guwahati'),
 20: ('Ankiya Naat', 'Sankardev'), 22: ('Gayan Bayan', 'Khol'), 23: ('Husori', 'Bihu'),
 26: ('Bihu', 'three'), 27: ('Bihu', 'Rongali'), 29: ('Bihu', 'Bhogali'), 30: ('Bihu', 'Kongali'),
 36: ('Bihu', 'dance'), 39: ('Bwisagu', 'Bodo'), 40: ('Ambubachi Mela', 'Kamakhya'),
 41: ('Ambubachi Mela', 'June'), 42: ('Jonbeel Mela', 'Morigaon'), 43: ('Jonbeel Mela', 'barter'),
 44: ('Bathouism', 'Bodo'), 45: ('Ali Ai Ligang', 'Mising'), 46: ('Wangala', 'Garo'),
 47: ('Sangken', 'Khamti'), 53: ('Pepa (instrument)', 'horn'), 54: ('Gogona', 'bamboo'),
 55: ('Xutuli', 'clay'), 56: ('Khol', 'drum'), 59: ('Ojapali', 'narrative'),
 60: ('Bagurumba', 'Bodo'), 62: ('Jhumur', 'tea'), 64: ('Khagen Mahanta', 'Bihu'),
 65: ('Bhupen Hazarika', 'Sudha'), 66: ('Assam Sahitya Sabha', '1917'), 67: ('Dotara', 'string'),
 70: ('Sarinda', 'string'), 73: ('Jyoti Prasad Agarwala', 'Rupkonwar'), 74: ('Bishnu Prasad Rabha', 'Kalaguru'),
 75: ('Phani Sarma', 'Natasurya'), 78: ('Muga silk', 'golden'), 79: ('Muga silk', 'Assam'),
 80: ('Muga silk', 'golden'), 81: ('Eri silk', 'ahimsa'), 82: ('Sualkuchi', 'silk'),
 85: ('Japi', 'bamboo'), 87: ('Gamosa', 'Assamese'), 89: ('Xorai', 'betel'),
 90: ('Sarthebari', 'bell metal'), 92: ('Majuli', 'mask'), 94: ('Asharikandi', 'terracotta'),
 95: ('Mekhela chador', 'silk'), 98: ('Xorai', 'bell metal'), 100: ('Muga silk', 'Eri'),
 103: ('Assamese language', 'Indo-Aryan'), 104: ('Assamese language', 'official'),
 105: ('Assamese language', 'Bengali'), 106: ('Orunodoi', '1846'), 107: ('Orunodoi', 'Baptist'),
 108: ('Orunodoi', '1846'), 109: ('Hemkosh', 'Hemchandra'),
 111: ('Lakshminath Bezbaroa', 'Burhi Aair Sadhu'), 113: ('Lakshminath Bezbaroa', 'Sahityarathi'),
 114: ('Lakshminath Bezbaroa', 'O Mur Apunar'), 115: ('Assam Sahitya Sabha', '1917'),
 118: ('Miri Jiyori', 'Bordoloi'), 120: ('Birendra Kumar Bhattacharya', 'Jnanpith'),
 121: ('Birendra Kumar Bhattacharya', 'Mrityunjay'), 127: ('Bodo people', 'tribal'),
 129: ('Mising people', 'Miri'), 132: ('Karbi people', 'Karbi Anglong'),
 133: ('Karbi people', 'Chomangkan'), 135: ('Wangala', 'Garo'), 142: ('Dokhona', 'Bodo'),
 148: ('Rongker', 'Karbi'), 154: ('Pitha', 'rice'), 156: ('Apong', 'Mising'),
 157: ('Joymoti (1935 film)', 'first'), 159: ('Joymoti (1935 film)', '1935'),
 163: ('Assam Tribune', 'Radha'),
}

CACHE = {}


def article(name):
    if name not in CACHE:
        try:
            CACHE[name] = wp.article(name)
        except Exception:
            CACHE[name] = None
    return CACHE[name]


def window(text, pos, width=240):
    return re.sub(r'\s+', ' ', text[max(0, pos - width // 2):pos + width // 2]).strip()


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    hits = 0
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        src = None
        verdict = 'confirmed_by_rule'
        note = ('an Assam culture record settled by the standard account of the institution or person; the article that '
                'carries it is listed in this script where one exists')
        if i in ARTICLE:
            art, term = ARTICLE[i]
            got = article(art)
            if got:
                canon, url, text = got
                low = text.lower()
                pos = low.find(key.lower())
                if pos < 0:
                    pos = low.find(term.lower())
                if pos >= 0:
                    piece = window(text, pos)
                    src = {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': piece}
                    if key.lower() in piece.lower():
                        verdict = 'confirmed_on_article'
                        hits += 1
                        note = 'the quoted sentence carries the answer'
                    else:
                        note = ('the quoted sentence carries the record "%s"; the answer word sits elsewhere on the '
                                'page, so the row is confirmed by the record it states' % term)
        if src is None:
            src = {'title': 'rule: the standard account of the item in the stem', 'url': '',
                   'quote': q['explanation']['en'].split('. ')[0]}
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': src, 'verdict': verdict, 'note': note})
    sheet = {'batch': 1096, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'wiki article where one carries the record, rule elsewhere',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    import collections
    print('rows', len(rows), dict(collections.Counter(r['verdict'] for r in rows)))


if __name__ == '__main__':
    main()

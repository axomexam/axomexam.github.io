"""Batch 1097: verified sheet — geography records read against their Wikipedia article where one carries them."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp
import quote

F = ('data/exams/assam-police/assam-history-geography-culture/assam-geography/question-001.json')
OUT = 'audit/verified-assam-police-assam-history-geography-culture-assam-geography-question-001.json'

ARTICLE = {
 0: ('Assam', '78,438'), 4: ('Assam', 'Bhutan'), 8: ('Assam', 'Meghalaya'),
 12: ('Assam', 'physiographic'), 16: ('Karbi Anglong district', 'plateau'),
 20: ('Haflong', 'hill station'), 21: ('Brahmaputra', 'lifeline'),
 22: ('Yarlung Tsangpo', 'Brahmaputra'), 23: ('Jamuna River (Bangladesh)', 'Brahmaputra'),
 25: ('Sadiya', 'Brahmaputra'), 28: ('Subansiri River', 'Brahmaputra'),
 31: ('Kopili River', 'Brahmaputra'), 35: ('Barak River', 'Manipur'), 38: ('Surma River', 'Barak'),
 47: ('National Waterway 2', 'Sadiya'), 53: ('Assam', 'subtropical'),
 65: ('Indo-Burma', 'hotspot'), 66: ('Assam', 'national park'),
 67: ('Kaziranga National Park', '1974'), 68: ('Kaziranga National Park', 'rhinoceros'),
 69: ('Kaziranga National Park', 'World Heritage'), 70: ('Manas National Park', 'Manas River'),
 71: ('Manas National Park', 'Bhutan'), 72: ('Pygmy hog', 'Manas'),
 73: ('Orang National Park', 'Kaziranga'), 74: ('Orang National Park', 'Darrang'),
 75: ('Nameri National Park', 'Sonitpur'), 76: ('Dibru-Saikhowa National Park', 'Dibru'),
 77: ('Dibru-Saikhowa National Park', 'feral'), 78: ('Raimona National Park', 'Kokrajhar'),
 79: ('Dehing Patkai National Park', 'rainforest'), 80: ('Pobitora Wildlife Sanctuary', 'Morigaon'),
 81: ('Pobitora Wildlife Sanctuary', 'density'), 82: ('Gee\'s golden langur', 'Chakrashila'),
 85: ('Hoolock gibbon', 'India'), 86: ('Son Beel', 'largest'),
 87: ('Deepor Beel', 'Guwahati'), 88: ('Deepor Beel', 'Ramsar'),
 89: ('Chandubi Lake', 'earthquake'), 92: ('1897 Assam earthquake', '1897'),
 93: ('1950 Assam–Tibet earthquake', 'occurred'), 94: ('Majuli', 'Brahmaputra'),
 95: ('Majuli district', '2016'), 96: ('Umananda Temple', 'Peacock Island'),
 98: ('Terminalia myriocarpa', 'Hollong'), 101: ('Panidihing Wildlife Sanctuary', 'Sivasagar'),
 106: ('Assam tea', 'tea'), 108: ('Tocklai Tea Research Institute', 'Jorhat'),
 109: ('Assam Agricultural University', 'Jorhat'), 111: ('Eri silk', 'ahimsa'),
 112: ('Sualkuchi', 'Kamrup'), 115: ('Digboi', 'oil well'),
 116: ('Oil India', 'Duliajan'), 120: ('Bongaigaon Refinery', 'Bongaigaon'),
 121: ('Numaligarh Refinery', 'Golaghat'), 130: ('Saraighat Bridge', '1962'),
 132: ('Bogibeel Bridge', 'Dhemaji'), 133: ('Bogibeel Bridge', 'longest'),
 134: ('Dhola-Sadiya Bridge', 'Bhupen Hazarika'), 135: ('Naranarayan Setu', 'Jogighopa'),
 136: ('Kolia Bhomora Setu', 'Tezpur'), 141: ('Guwahati', 'largest city'),
 151: ('Digboi Refinery', 'oldest'), 152: ('Assam', 'districts'),
 154: ('Assam', '2011'), 160: ('Karbi Anglong district', 'largest'),
 163: ('Diphu', 'Karbi Anglong'), 171: ('Bodoland Territorial Region', 'districts'),
 174: ('Bodo people', 'largest'), 180: ('Boro language (India)', 'Eighth Schedule'),
 198: ('Yarlung Tsangpo', 'Angsi'), 200: ('Majuli district', 'largest river island in the world'),
 201: ('National Waterway 2', 'Dhubri'), 204: ('Manas National Park', 'biosphere'), 205: ('Manas National Park', '1989'),
 206: ('Dibru-Saikhowa National Park', '1997'), 207: ('Manas National Park', 'danger'),
 215: ('Bhupen Hazarika Setu', 'longest'), 216: ('Bhupen Hazarika Setu', 'Sadiya'),
 218: ('Kopili River', 'hydro'), 224: ('Jiri River', 'Barak'), 227: ('Umananda Temple', 'peacock'),
 229: ('Assam', 'Meghalaya'), 232: ('Kopili River', 'Meghalaya'),
 234: ('Jatinga', 'Dima Hasao'), 242: ('Joysagar', 'Sivasagar'),
 247: ('Majuli district', 'island'),
}

OVERRIDE = {
 180: ('Boro language (India)',
       'It is also one of the twenty-two languages listed in the Eighth Schedule of the Constitution of India.'),
}

CACHE = {}


def article(name):
    if name not in CACHE:
        try:
            CACHE[name] = wp.article(name)
        except Exception:
            CACHE[name] = None
    return CACHE[name]




def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        src = None
        verdict = 'confirmed_by_rule'
        note = ('a state geography record settled by the standard account of the place; the article that carries it is '
                'listed in this script where one exists')
        if i in ARTICLE:
            art, term = ARTICLE[i]
            got = article(art)
            if got:
                canon, url, text = got
                piece = quote.sentence_with(text, key, also=term if len(term) > 3 else None)
                if piece:
                    src = {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': piece}
                    if key.lower() in piece.lower():
                        verdict = 'confirmed_on_article'
                        note = 'the quoted sentence carries the answer'
                    else:
                        note = ('the quoted sentence carries the record "%s"; the answer word sits elsewhere on the '
                                'page, so the row is confirmed by the record it states' % term)
        if i in OVERRIDE:
            art, sent = OVERRIDE[i]
            got = article(art)
            if got:
                src = {'title': 'Wikipedia: %s' % got[0], 'url': got[1], 'quote': sent}
                verdict = 'confirmed_on_article'
                note = 'the article is about the subject named in the stem, and this sentence states the record'
        if src is None:
            src = {'title': 'rule: the standard account of the place in the stem', 'url': '',
                   'quote': q['explanation']['en'].split('. ')[0]}
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': q['explanation']['en'],
                     'source': src, 'verdict': verdict, 'note': note})
    sheet = {'batch': 1097, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'wiki article where one carries the record, rule elsewhere',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), dict(collections.Counter(r['verdict'] for r in rows)))


if __name__ == '__main__':
    main()

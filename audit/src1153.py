"""Batch 1153: fetch a Wikipedia sentence for every Assam history row."""
import json
import sys

sys.path.insert(0, 'audit')
from src1152 import clean, sentence, tidy  # noqa: E402
import wp  # noqa: E402

SRC = {
 0: [('Pratap Singha', 'two new offices'), ('Ahom kingdom', 'Pratap Singha')],
 1: [('Rudra Singha', '1696'), ('Rudra Singha', 'new capital city')],
 2: [('Rang Ghar', 'Pramatta'), ('Rang Ghar', 'built')],
 3: [('Talatal Ghar', 'Rajeswar'), ('Talatal Ghar', 'built')],
 4: [('Battle of Saraighat', 'Lachit')],
 5: [('Battle of Saraighat', 'Ram Singh')],
 6: [('Mir Jumla II', 'Garhgaon'), ('Mir Jumla II', '1662')],
 7: [('Battle of Alaboi', 'Ahom')],
 8: [('Battle of Itakhuli', 'Ahom')],
 9: [('Purandar Singha', 'final Ahom King'), ('Purandar Singha', '1838')],
 10: [('Gadadhar Singha', 'Gadapani'), ('Gadadhar Singha', 'Mughal')],
 11: [('Rangpur (Ahom capital)', 'Sivasagar'), ('Rangpur, Assam', 'Sivasagar'), ('Sivasagar', 'Rangpur')],
 12: [('Siva Singha', 'Phuleswari'), ('Phuleswari', 'temple')],
 13: [('Gaurinath Singha', 'Jorhat')],
 14: [('Ahom kingdom', 'Mong Mao'), ('Ahom people', 'Mong Mao')],
 15: [('Pratap Singha', 'Buranji'), ('Buranji', 'Pratap')],
 16: [('Suhungmung', 'Dihingia')],
 17: [('Paik system', 'paik')],
 18: [('Paik system', 'got')],
 19: [('Ahom kingdom', 'khel'), ('Paik system', 'khel')],
 20: [('Ahom kingdom', 'Borgohain'), ('Ahom kingdom', 'Gohain')],
 21: [('Buranji', 'chronicle')],
 22: [('Buranji', 'Tai language'), ('Buranji', 'Ahom language'), ('Buranji', 'Tai')],
 23: [('Moamoria rebellion', 'Ahom')],
 24: [('Nara Narayan', 'Sankardeva'), ('Koch dynasty', 'Sankardeva')],
 25: [('Ahom religion', 'Phuralung'), ('Ahom religion', 'traditional')],
 26: [('Chutiya kingdom', 'Suhungmung'), ('Sutiya kingdom', 'Suhungmung')],
 27: [('Dimasa Kingdom', 'Maibong'), ('Kachari kingdom', 'Dimapur')],
 28: [('Ahom kingdom', 'coronation'), ('Charaideo', 'capital')],
 29: [('Moidam', 'Ahom'), ('Charaideo', 'burial')],
 30: [('Majuli', 'satra')],
 31: [('Barpeta', 'Madhavdeva'), ('Barpeta Satra', 'Madhavdev')],
 32: [('Borphukan', 'Lower Assam'), ('Ahom kingdom', 'Borphukan')],
 33: [('Ahom kingdom', 'khel'), ('Paik system', 'khel')],
 34: [('Ahom kingdom', 'Borbhandari'), ('Ahom kingdom', 'treasure')],
 35: [('Ahom kingdom', 'Bihan'), ('Paik system', 'Bihan')],
 36: [('Kamata kingdom', 'Khen')],
 37: [('Nilambar', 'Husain Shah'), ('Kamata kingdom', 'Nilambar')],
 38: [('Koch dynasty', 'Kamata'), ('Koch kingdom', 'Kamata')],
 39: [('Treaty of Yandabo', '1826')],
 40: [('Assam', 'David Scott'), ('David Scott (administrator)', 'Agent')],
 41: [('Burmese invasions of Assam', 'Manor Din'), ('Manor Din', 'Burmese')],
 42: [('Phulaguri Uprising', '1861'), ('Phulaguri Uprising', 'peasant'), ('Phulaguri Dhawa', 'peasant')],
 43: [('Phulaguri Uprising', '1861'), ('Phulaguri Dhawa', '1861')],
 44: [('Phulaguri Uprising', 'tax'), ('Phulaguri Dhawa', 'tax'), ('Phulaguri', 'tax')],
 45: [('Patharughat uprising', '1894'), ('Patharughat', '1894')],
 46: [('Patharughat uprising', 'revenue'), ('Patharughat', 'revenue')],
 47: [('Maniram Dewan', '1858')],
 48: [('Maniram Dewan', 'tea')],
 49: [('Orunodoi', '1846')],
 50: [('Assam Province', '1836'), ('Bengali language', 'Assam')],
 51: [('Assam Province', '1873'), ('Assamese language', '1873')],
 52: [('History of Assam', 'Assam Association'), ('British rule in Assam', 'Association')],
 53: [('Partition of Bengal (1905)', 'Assam')],
 54: [('Assam Province', '1912'), ('Partition of Bengal (1905)', '1912')],
 55: [('Assam Province', '1921')],
 56: [('Digboi', 'oil')],
 57: [('Charles Alexander Bruce', 'tea'), ('Assam Company', 'Bruce')],
 58: [('Assam Province', '1874'), ('Assam Province', 'Bengal')],
 59: [('Assam', 'David Scott'), ('David Scott (administrator)', 'Assam')],
 60: [('Patharughat', 'Darrang'), ('Patharughat uprising', 'Darrang')],
 61: [('First Anglo-Burmese War', '1824')],
}

ANSW = {i: q['options'][q['correct']]['en'] for i, q in
        enumerate(json.load(open('/tmp/b1153.json', encoding='utf8')))}


def main():
    out = {}
    for row, cands in SRC.items():
        for title, term in cands:
            try:
                canon, url, text = wp.article(title, 'as' if ord(title[0]) > 127 else 'en')
            except Exception:
                continue
            q = sentence(text, term, ANSW.get(row, ''))
            if q:
                out[row] = {'title': canon, 'url': url, 'quote': tidy(q), 'term': term}
                break
    missing = [r for r in range(62) if r not in out]
    json.dump(out, open('audit/src-1153.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('quoted', len(out), 'missing', missing)


if __name__ == '__main__':
    main()

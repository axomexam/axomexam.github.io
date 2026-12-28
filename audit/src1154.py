"""Batch 1154: fetch a Wikipedia sentence for every Indian history row."""
import json
import sys

sys.path.insert(0, 'audit')
from src1152 import sentence, tidy  # noqa: E402
import wp  # noqa: E402

SRC = {
 0: [('Udayin', 'Pataliputra'), ('Magadha', 'Udayin')],
 1: [('First Battle of Panipat', '1526')],
 2: [('Sati (practice)', 'Bentinck'), ('Sati (practice)', '1829')],
 3: [('Bhaskaravarman', 'Xuanzang'), ('Bhaskaravarman', 'Hiuen')],
 4: [('Nanda Empire', 'Chandragupta'), ('Chandragupta Maurya', 'Nanda')],
 5: [('Pulakeshin II', 'Narmada'), ('Pulakeshin II', 'Harsha')],
 6: [('Qutb Minar', 'Iltutmish'), ('Qutb Minar', 'completed')],
 7: [('Kanaklata Barua', 'Gohpur'), ('Kanaklata Barua', 'flag')],
 8: [('Shunga Empire', 'Brihadratha'), ('Pushyamitra Shunga', 'Brihadratha')],
 9: [('Dasharajnya', 'Rigveda'), ('Battle of the Ten Kings', 'Rigveda')],
 10: [('Brahmo Samaj', '1828')],
 11: [('Battle of Buxar', 'Mir Qasim')],
 12: [('Charaideo', 'capital')],
 13: [('Home Rule Movement', 'Tilak'), ('Indian Home Rule movement', 'Tilak')],
 14: [('Varman dynasty', 'Pushyavarman')],
 15: [('Simon Commission', 'Simon')],
 16: [('Doctrine of lapse', 'Dalhousie')],
 17: [('Lucknow Pact', 'Muslim League')],
 18: [('Faxian', 'Chandragupta'), ('Chandragupta II', 'Faxian')],
 19: [('Battle of Plassey', '1757')],
 20: [('Buddhacharita', 'Ashvaghosha'), ('Ashvaghosha', 'Buddhacharita')],
 21: [('Indus Valley Civilisation', 'Bronze Age'), ('Bronze Age', 'Indus')],
 22: [('Taj Mahal', 'Shah Jahan')],
 23: [('Gopinath Bordoloi', 'Chief Minister')],
 24: [('Megasthenes', 'Chandragupta'), ('Megasthenes', 'Seleucus')],
 25: [('Haryanka dynasty', 'Rajagriha'), ('Bimbisara', 'Rajagriha'), ('Rajgir', 'Bimbisara')],
 26: [('Ghadar Party', 'Har Dayal')],
 27: [('Iron pillar of Delhi', 'Chandragupta II'), ('Iron pillar of Delhi', 'Gupta')],
 28: [('Treaty of Yandabo', '1826')],
 29: [('Lothal', 'dock'), ('Lothal', 'dockyard')],
 30: [('Permanent Settlement', 'Cornwallis')],
 31: [('Surat Split', 'Extremists'), ('Surat Split', '1907')],
 32: [('Chauri Chaura incident', '1922')],
 33: [('Rigveda', 'oldest religious text'), ('Rigveda', 'oldest')],
 34: [('Quit India Movement', 'Bombay')],
 35: [('Muhammad bin Tughluq', 'Daulatabad')],
 36: [('Firoz Shah Tughlaq', 'canals'), ('Firuz Shah Tughlaq', 'canals')],
 37: [('Indian Rebellion of 1857', 'Governor General Canning'), ('Charles Canning, 1st Earl Canning', '1857')],
 38: [('Gayatri Mantra', 'Mandala 3'), ('Gayatri Mantra', 'Rigveda')],
 39: [('Kunwar Singh', 'Bihar')],
 40: [('Vijayanagara Empire', 'Harihara')],
 41: [('Battle of Saraighat', 'Lachit')],
 42: [('Kalidasa', 'Abhijnanashakuntalam'), ('Abhijnanashakuntalam', 'Kalidasa')],
 43: [('Harshavardhana', 'Prayag'), ('Harshavardhana', 'Hiuen'), ('Harsha', 'Xuanzang')],
 44: [('Hem Barua (Tyagbir)', 'he is called'), ('Hem Barua (Tyagbir)', 'known as')],
 45: [('Ishwar Chandra Vidyasagar', 'Widow Remarriage')],
 46: [('Swadeshi movement', 'Partition of Bengal')],
 47: [('Qutb ud-Din Aibak', 'Mamluk'), ('Mamluk dynasty (Delhi)', 'Aibak')],
 48: [('Kushal Konwar', 'Assam')],
 49: [('Harappa', 'Daya Ram Sahni')],
 50: [('Battle of Haldighati', 'Maharana Pratap')],
 51: [('Ajivika', 'Gosala'), ('Makkhali Gosala', 'Ajivika')],
 52: [('R. D. Banerji', 'discovered'), ('Mohenjo-daro', '1922'), ('Rakhal Das Banerjee', 'Mohenjo-daro')],
 53: [('Champaran Satyagraha', 'indigo')],
 54: [('Fourth Buddhist council', 'Kanishka')],
 55: [('Subsidiary alliance', 'Wellesley')],
 56: [('Sapta Sindhu', 'Punjab'), ('Rigvedic tribes', 'Sapta')],
 57: [('Assam Province', '1874')],
 58: [('Major Rock Edicts', 'Kalinga'), ('Kalinga War', 'Kalinga'), ('Edicts of Ashoka', 'Kalinga')],
 59: [('Chandragupta I', '319'), ('Gupta Empire', '319')],
 60: [('Nana Saheb Peshwa II', 'Kanpur'), ('Nana Saheb', 'Kanpur'), ('Nana Sahib', 'Kanpur')],
 61: [('Battle of Talikota', '1565')],
 62: [('Mahinda (Buddhist monk)', 'Sri Lanka'), ('Mahendra of Sri Lanka', 'Ashoka')],
 63: [('Second Battle of Panipat', 'Hemu')],
 64: [('Alauddin Khalji', 'market')],
 65: [('Brahmi script', 'Ashoka')],
 66: [('All-India Muslim League', 'Dacca'), ('All-India Muslim League', 'Dhaka')],
 67: [('Mohenjo-daro', 'Indus River'), ('Mohenjo-daro', 'Indus')],
 68: [('Lothal', 'Gujarat'), ('Lothal', 'Bhal')],
 69: [('Great Bath, Mohenjo-daro', 'Great Bath'), ('Mohenjo-daro', 'Great Bath')],
 70: [('Indus Valley Civilisation', 'cotton')],
 71: [('Rigveda', 'oldest religious text'), ('Rigveda', 'oldest')],
 72: [('Atharvaveda', 'Ayurveda')],
 73: [('Gautama Buddha', 'founder'), ('Buddhism', 'founded')],
 74: [('Sarnath', 'first sermon'), ('Dhammacakkappavattana Sutta', 'Sarnath')],
 75: [('Bodh Gaya', 'enlightenment')],
 76: [('Lumbini', 'birth')],
 77: [('Mahavira', 'Pavapuri'), ('Pawapuri', 'Mahavira')],
 78: [('Brahmi script', 'Ashoka')],
 79: [('Chandragupta Maurya', 'Maurya Empire'), ('Maurya Empire', 'Chandragupta')],
}

ANSW = {i: q['options'][q['correct']]['en'] for i, q in
        enumerate(json.load(open('/tmp/b1154.json', encoding='utf8')))}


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
    missing = [r for r in range(80) if r not in out]
    json.dump(out, open('audit/src-1154.json', 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('quoted', len(out), 'missing', missing)


if __name__ == '__main__':
    main()

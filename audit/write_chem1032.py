"""Batch 1032 (chemistry file): rewrite every explanation from its own stem and key."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/general-science/'
     'chemistry-acids-bases-metals/question-001.json')



SPELL = {
    'Ag': 'ৰূপ (Ag)', 'Au': 'সোণ (Au)', 'Co': 'ক’বাল্ট (Co)', 'Cp': 'চি পি', 'Cr': 'ক্ৰ’মিয়াম (Cr)',
    'Cu': 'কপাৰ (Cu)', 'Fe': 'লো (Fe)', 'Fr': 'ফ্ৰান্সিয়াম (Fr)', 'Gd': 'জি ডি', 'Go': 'জি অ',
    'Hg': 'পাৰা (Hg)', 'I': 'আয়’ডিন (I)', 'In': 'ইণ্ডিয়াম (In)', 'Ir': 'ইৰিডিয়াম (Ir)',
    'K': 'পটাছিয়াম (K)', 'Ld': 'এল ডি', 'Le': 'এল ই', 'Me': 'এম ই', 'Mg': 'মেগনেছিয়াম (Mg)',
    'Mr': 'এম আৰ', 'Na': 'ছ’ডিয়াম (Na)', 'P': 'ফছফৰাছ (P)', 'Pb': 'ছীছা (Pb)',
    'Po': 'পল’নিয়াম (Po)', 'Pt': 'প্লেটিনাম (Pt)', 'S': 'ছালফাৰ (S)', 'Sd': 'এছ ডি',
    'Sn': 'টিন (Sn)', 'So': 'এছ অ', 'Natrium': 'নেট্ৰিয়াম', 'Natron': 'নেট্ৰন',
    'Nitrum': 'নাইট্ৰাম', 'Sodium': 'ছ’ডিয়াম',
    'H2SO4': 'ছালফিউৰিক এছিড H2SO4', 'H₂SO₄': 'ছালফিউৰিক এছিড H2SO4',
    'H2CO3': 'কাৰ্বনিক এছিড H2CO3', 'HCl': 'হাইড্ৰ’ক্ল’ৰিক এছিড HCl',
    'HClO': 'হাইপ’ক্ল’ৰাছ এছিড HClO', 'HNO3': 'নাইট্ৰিক এছিড HNO3',
    'HNO₃': 'নাইট্ৰিক এছিড HNO3', 'HNO₂': 'নাইট্ৰাছ এছিড HNO2',
    'HSO₄': 'এছ অ’ ফ’ৰৰ টুকুৰা HSO4', 'H₂Cl': 'H2Cl, নোহোৱা সংকেত',
    'H₂S': 'হাইড্ৰ’জেন ছালফাইড H2S', 'H₂SO₃': 'ছালফিউৰাছ এছিড H2SO3',
    'H3PO4': 'ফছফৰিক এছিড H3PO4', 'CO': 'কাৰ্বন মন’ক্সাইড CO',
    'CO2': 'কাৰ্বন ডাই অক্সাইড CO2', 'CO₂': 'কাৰ্বন ডাই অক্সাইড CO2',
    'C2O': 'C2O, নোহোৱা অণু', 'C₂O': 'C2O, নোহোৱা অণু', 'CO₃': 'CO3, নোহোৱা অণু',
    'CaCO3': 'কেলছিয়াম কাৰ্বনেট CaCO3', 'CaCl₂': 'কেলছিয়াম ক্ল’ৰাইড CaCl2',
    'CaO': 'কেলছিয়াম অক্সাইড CaO',
    'CaSO4.1/2H2O': 'কেলছিয়াম ছালফেট অৰ্ধজল CaSO4·1/2H2O',
    'CaSO4.2H2O': 'জিপছাম CaSO4·2H2O', 'ClH₂': 'ClH2, নোহোৱা সংকেত',
    'Fe2O3·xH2O': 'জলযুক্ত লো(III) অক্সাইড Fe2O3·xH2O',
    'FeCl3': 'ফেৰিক ক্ল’ৰাইড FeCl3', 'FeO': 'ফেৰাছ অক্সাইড FeO',
    'FeSO4': 'ফেৰাছ ছালফেট FeSO4', 'K2Mn2O7': 'K2Mn2O7, নোহোৱা সংকেত',
    'K2MnO4': 'পটাছিয়াম মেংগানেট K2MnO4', 'KCl': 'পটাছিয়াম ক্ল’ৰাইড KCl',
    'KMnO3': 'KMnO3, নোহোৱা সংকেত', 'KMnO4': 'পটাছিয়াম পাৰমেংগানেট KMnO4',
    'Mg2Cl': 'Mg2Cl, আধান অসামঞ্জস্য', 'Mg2Cl2': 'Mg2Cl2, আধান অসামঞ্জস্য',
    'MgCl': 'MgCl, আধান অসামঞ্জস্য', 'MgCl2': 'মেগনেছিয়াম ক্ল’ৰাইড MgCl2',
    'NH₃': 'এম’নিয়া NH3', 'Na2CO3': 'ছ’ডিয়াম কাৰ্বনেট Na2CO3',
    'Na₂CO₃': 'ছ’ডিয়াম কাৰ্বনেট Na2CO3', 'NaCl': 'ছ’ডিয়াম ক্ল’ৰাইড NaCl',
    'NaHCO3': 'ছ’ডিয়াম বাইকাৰ্বনেট NaHCO3', 'NaOH': 'ছ’ডিয়াম হাইড্ৰ’ক্সাইড NaOH',
    'O2': 'অক্সিজেন O2', 'Al2O3': 'এলুমিনিয়াম অক্সাইড Al2O3',
    'Al3O2': 'Al3O2, আধান অসামঞ্জস্য', 'AlO': 'AlO, আধান অসামঞ্জস্য',
    'AlO3': 'AlO3, আধান অসামঞ্জস্য',
    '-CHO': 'এলডিহাইড গোট –CHO', '−CHO': 'এলডিহাইড গোট –CHO',
    '-CO-': 'কিট’ন গোট –CO–', '-OH': 'এলকহ’ল গোট –OH', '−OH': 'এলকহ’ল গোট –OH',
    '−NH₂': 'এমিন গোট –NH2', '-COOH': 'কাৰ্বক্সিল গোট –COOH',
    '−COOH': 'কাৰ্বক্সিল গোট –COOH', '-[H+]': '[H+] ৰ আগত ঋণ চিহ্ন, বেয়া লেখা',
    '-log[H+]': 'ঋণাত্মক লগাৰিদম –log[H+]', 'log[H+]': 'লগাৰিদম log[H+]',
    '1/[H+]': 'ঘনত্বৰ ওলোটা 1/[H+]',
    'K > Na > Ca > Mg > Al > Zn > Fe > Cu > Ag > Au':
        'পটাছিয়াম > ছ’ডিয়াম > কেলছিয়াম > মেগনেছিয়াম > এলুমিনিয়াম > জিংক > লো > কপাৰ > ৰূপ > সোণ',
    'Au > Ag > Cu > Fe > Zn > Al > Mg > Ca > Na > K':
        'সোণ > ৰূপ > কপাৰ > লো > জিংক > এলুমিনিয়াম > মেগনেছিয়াম > কেলছিয়াম > ছ’ডিয়াম > পটাছিয়াম, ওলোটা ক্ৰম',
    'Cu > Fe > Zn > Al > Mg > Na > K > Au': 'কপাৰ > লো > জিংক > এলুমিনিয়াম > মেগনেছিয়াম > ছ’ডিয়াম > পটাছিয়াম > সোণ, ভুল ক্ৰম',
    'Fe > Cu > Ag > Au > K > Na > Ca': 'লো > কপাৰ > ৰূপ > সোণ > পটাছিয়াম > ছ’ডিয়াম > কেলছিয়াম, ভুল ক্ৰম',
}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/chem1032/c0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        for o in q['options']:
            if o['en'].strip() in SPELL:
                o['as'] = SPELL[o['en'].strip()]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()

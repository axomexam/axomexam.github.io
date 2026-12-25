"""Batch 945 — Assamese literature (adre-grade-4), 355 rows.

Each row is (fact_en, fact_as, kind, source). The fact's first sentence is the
row's own statement and is reused as the "Check" line; the second sentence
elaborates. `kind` names what the four options are, so the rejection clause can
be built from the row's real distractors instead of a guess.

source is (article_title, quote) with the article's URL taken from URLS, or
('', '') where Wikipedia has no article for the claim — those rows are listed in
the verified file as confirmed_by_rule with the search recorded.
"""
import json, re

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'

URLS = {
    'Assamese literature': 'https://en.wikipedia.org/wiki/Assamese_literature',
    'Charyapada': 'https://en.wikipedia.org/wiki/Charyapada',
    'Madhava Kandali': 'https://en.wikipedia.org/wiki/Madhava_Kandali',
    'Saptakanda Ramayana': 'https://en.wikipedia.org/wiki/Saptakanda_Ramayana',
    'Hema Saraswati': 'https://en.wikipedia.org/wiki/Hema_Saraswati',
    'Harivara Vipra': 'https://en.wikipedia.org/wiki/Harivara_Vipra',
    'Sankardev': 'https://en.wikipedia.org/wiki/Sankardev',
    'Madhavdev': 'https://en.wikipedia.org/wiki/Madhavdev',
    'Naam Ghosa': 'https://en.wikipedia.org/wiki/Naam_Ghosa',
    'Kirtan Ghosha': 'https://en.wikipedia.org/wiki/Kirtan_Ghosha',
    'Bhattadeva': 'https://en.wikipedia.org/wiki/Bhattadeva',
    'Ananta Kandali': 'https://en.wikipedia.org/wiki/Ananta_Kandali',
    'Bhaona': 'https://en.wikipedia.org/wiki/Bhaona',
    'Satra (Ekasarana Dharma)': 'https://en.wikipedia.org/wiki/Satra_(Ekasarana_Dharma)',
    'Namghar': 'https://en.wikipedia.org/wiki/Namghar',
    'Buranji': 'https://en.wikipedia.org/wiki/Buranji',
    'Asam Sahitya Sabha': 'https://en.wikipedia.org/wiki/Asam_Sahitya_Sabha',
    'Asam Sahitya Sabha Patrika': 'https://en.wikipedia.org/wiki/Asam_Sahitya_Sabha_Patrika',
    'Orunodoi': 'https://en.wikipedia.org/wiki/Orunodoi',
    'Nathan Brown (missionary)': 'https://en.wikipedia.org/wiki/Nathan_Brown_(missionary)',
    'Hemchandra Barua': 'https://en.wikipedia.org/wiki/Hemchandra_Barua',
    'Hemkosh': 'https://en.wikipedia.org/wiki/Hemkosh',
    'Anandaram Dhekial Phukan': 'https://en.wikipedia.org/wiki/Anandaram_Dhekial_Phukan',
    'Gunabhiram Barua': 'https://en.wikipedia.org/wiki/Gunabhiram_Barua',
    'Jonaki (magazine)': 'https://en.wikipedia.org/wiki/Jonaki_(magazine)',
    'Chandra Kumar Agarwala': 'https://en.wikipedia.org/wiki/Chandra_Kumar_Agarwala',
    'Lakshminath Bezbarua': 'https://en.wikipedia.org/wiki/Lakshminath_Bezbarua',
    'Padmanath Gohain Baruah': 'https://en.wikipedia.org/wiki/Padmanath_Gohain_Baruah',
    'Rajanikanta Bordoloi': 'https://en.wikipedia.org/wiki/Rajanikanta_Bordoloi',
    'Miri Jiyori': 'https://en.wikipedia.org/wiki/Miri_Jiyori',
    'Raghunath Choudhary': 'https://en.wikipedia.org/wiki/Raghunath_Choudhary',
    'Kamalakanta Bhattacharya': 'https://en.wikipedia.org/wiki/Kamalakanta_Bhattacharya_(Assam)',
    'Ambikagiri Raichoudhury': 'https://en.wikipedia.org/wiki/Ambikagiri_Raichoudhury',
    'Jyoti Prasad Agarwala': 'https://en.wikipedia.org/wiki/Jyoti_Prasad_Agarwala',
    'Joymoti (1935 film)': 'https://en.wikipedia.org/wiki/Joymoti_(1935_film)',
    'Bishnu Prasad Rabha': 'https://en.wikipedia.org/wiki/Bishnu_Prasad_Rabha',
    'Nalini Bala Devi': 'https://en.wikipedia.org/wiki/Nalini_Bala_Devi',
    'Birendra Kumar Bhattacharya': 'https://en.wikipedia.org/wiki/Birendra_Kumar_Bhattacharya',
    'Mamoni Raisom Goswami': 'https://en.wikipedia.org/wiki/Mamoni_Raisom_Goswami',
    'Homen Borgohain': 'https://en.wikipedia.org/wiki/Homen_Borgohain',
    'Syed Abdul Malik': 'https://en.wikipedia.org/wiki/Syed_Abdul_Malik',
    'Saurabh Kumar Chaliha': 'https://en.wikipedia.org/wiki/Saurabh_Kumar_Chaliha',
    'Mahim Bora': 'https://en.wikipedia.org/wiki/Mahim_Bora',
    'Arupa Kalita Patangia': 'https://en.wikipedia.org/wiki/Arupa_Kalita_Patangia',
    'Anuradha Sharma Pujari': 'https://en.wikipedia.org/wiki/Anuradha_Sharma_Pujari',
    'Lakshmi Nandan Bora': 'https://en.wikipedia.org/wiki/Lakshmi_Nandan_Bora',
    'Nilmani Phookan Jr': 'https://en.wikipedia.org/wiki/Nilmani_Phookan_Jr',
    'Nabakanta Barua': 'https://en.wikipedia.org/wiki/Nabakanta_Barua',
    'Hem Barua': 'https://en.wikipedia.org/wiki/Hem_Barua',
    'Banikanta Kakati': 'https://en.wikipedia.org/wiki/Banikanta_Kakati',
    'Maheswar Neog': 'https://en.wikipedia.org/wiki/Maheswar_Neog',
    'Jnanpith Award': 'https://en.wikipedia.org/wiki/Jnanpith_Award',
    'Sahitya Akademi': 'https://en.wikipedia.org/wiki/Sahitya_Akademi',
    'Assamese Language Movement': 'https://en.wikipedia.org/wiki/Assamese_Language_Movement',
    'Assamese language': 'https://en.wikipedia.org/wiki/Assamese_language',
    'Hemchandra Goswami': 'https://en.wikipedia.org/wiki/Hemchandra_Goswami',
    'Chandraprabha Saikiani': 'https://en.wikipedia.org/wiki/Chandraprabha_Saikiani',
    'Sattriya': 'https://en.wikipedia.org/wiki/Sattriya',
    'Majuli': 'https://en.wikipedia.org/wiki/Majuli',
    'Auniati Satra': 'https://en.wikipedia.org/wiki/Auniati_Satra',
    'Dakhinpat Satra': 'https://en.wikipedia.org/wiki/Dakhinpat_Satra',
    'Barpeta Satra': 'https://en.wikipedia.org/wiki/Barpeta_Satra',
}

ROWS = {}
X = {}
C = {}


def _merge_parts():
    import glob, importlib.util, os
    here = os.path.dirname(os.path.abspath(__file__))
    for path in sorted(glob.glob(os.path.join(here, 'f945_*.py'))):
        spec = importlib.util.spec_from_file_location('p_' + os.path.basename(path)[:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ROWS.update(mod.R)
        X.update(getattr(mod, 'X', {}))
        C.update(getattr(mod, 'C', {}))


_merge_parts()


def rows():
    return ROWS

def load():
    qs = json.load(open(P, encoding='utf8'))
    return qs if isinstance(qs, list) else qs['questions']


URLS.update({
    'ডাকৰ বচন': 'https://as.wikipedia.org/wiki/%E0%A6%A1%E0%A6%BE%E0%A6%95%E0%A7%B0_%E0%A6%AC%E0%A6%9A%E0%A6%A8',
    'খনা': 'https://as.wikipedia.org/wiki/%E0%A6%96%E0%A6%A8%E0%A6%BE',
    'শংকৰদেৱ': 'https://as.wikipedia.org/wiki/%E0%A6%B6%E0%A6%82%E0%A6%95%E0%A7%B0%E0%A6%A6%E0%A7%87%E0%A7%B1',
    'মাধৱদেৱ': 'https://as.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%B1%E0%A6%A6%E0%A7%87%E0%A7%B1',
    'বৰপেটা সত্ৰ': 'https://as.wikipedia.org/wiki/%E0%A6%AC%E0%A7%B0%E0%A6%AA%E0%A7%87%E0%A6%9F%E0%A6%BE_%E0%A6%B8%E0%A6%A4%E0%A7%8D%E0%A7%B0',
    'গড়মূৰ সত্ৰ': 'https://as.wikipedia.org/wiki/%E0%A6%97%E0%A6%A1%E0%A6%BC%E0%A6%AE%E0%A7%82%E0%A7%B0_%E0%A6%B8%E0%A6%A4%E0%A7%8D%E0%A7%B0',
    'ৰাম সৰস্বতী': 'https://as.wikipedia.org/wiki/%E0%A7%B0%E0%A6%BE%E0%A6%AE_%E0%A6%B8%E0%A7%B0%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%A4%E0%A7%80',
    'গুণাভিৰাম বৰুৱা': 'https://as.wikipedia.org/wiki/%E0%A6%97%E0%A7%81%E0%A6%A3%E0%A6%BE%E0%A6%AD%E0%A6%BF%E0%A7%B0%E0%A6%BE%E0%A6%AE_%E0%A6%AC%E0%A7%B0%E0%A7%81%E0%A7%B1%E0%A6%BE',
    'অসম সাহিত্য সভা': 'https://as.wikipedia.org/wiki/%E0%A6%85%E0%A6%B8%E0%A6%AE_%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF_%E0%A6%B8%E0%A6%AD%E0%A6%BE',
    'অসমীয়া সাহিত্য': 'https://as.wikipedia.org/wiki/%E0%A6%85%E0%A6%B8%E0%A6%AE%E0%A7%80%E0%A6%AF%E0%A6%BC%E0%A6%BE_%E0%A6%B8%E0%A6%BE%E0%A6%B9%E0%A6%BF%E0%A6%A4%E0%A7%8D%E0%A6%AF',
    'বুৰঞ্জী': 'https://as.wikipedia.org/wiki/%E0%A6%AC%E0%A7%81%E0%A7%B0%E0%A6%9E%E0%A7%8D%E0%A6%9C%E0%A7%80',
    'মাধৱ কন্দলি': 'https://as.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%A7%E0%A7%B1_%E0%A6%95%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A6%B2%E0%A6%BF',
    'পদ্মাৱতী দেৱী ফুকননী': 'https://as.wikipedia.org/wiki/%E0%A6%AA%E0%A6%A6%E0%A7%8D%E0%A6%AE%E0%A6%BE%E0%A7%B1%E0%A6%A4%E0%A7%80_%E0%A6%A6%E0%A7%87%E0%A7%B1%E0%A7%80_%E0%A6%AB%E0%A7%81%E0%A6%95%E0%A6%A8%E0%A6%A8%E0%A7%80',
    'হলিৰাম ঢেকিয়াল ফুকন': 'https://as.wikipedia.org/wiki/%E0%A6%B9%E0%A6%B2%E0%A6%BF%E0%A7%B0%E0%A6%BE%E0%A6%AE_%E0%A6%A2%E0%A7%87%E0%A6%95%E0%A6%BF%E0%A6%AF%E0%A6%BC%E0%A6%BE%E0%A6%B2_%E0%A6%AB%E0%A7%81%E0%A6%95%E0%A6%A8',
    'লক্ষ্মীনাথ বেজবৰুৱা': 'https://as.wikipedia.org/wiki/%E0%A6%B2%E0%A6%95%E0%A7%8D%E0%A6%B7%E0%A7%8D%E0%A6%AE%E0%A7%80%E0%A6%A8%E0%A6%BE%E0%A6%A5_%E0%A6%AC%E0%A7%87%E0%A6%9C%E0%A6%AC%E0%A7%B0%E0%A7%81%E0%A7%B1%E0%A6%BE',
    'পদ্মনাথ গোহাঞি বৰুৱা': 'https://as.wikipedia.org/wiki/%E0%A6%AA%E0%A6%A6%E0%A7%8D%E0%A6%AE%E0%A6%A8%E0%A6%BE%E0%A6%A5_%E0%A6%97%E0%A7%8B%E0%A6%B9%E0%A6%BE%E0%A6%9E%E0%A6%BF_%E0%A6%AC%E0%A7%B0%E0%A7%81%E0%A7%B1%E0%A6%BE',
    'হোমেন বৰগোহাঞি': 'https://as.wikipedia.org/wiki/%E0%A6%B9%E0%A7%8B%E0%A6%AE%E0%A7%87%E0%A6%A8_%E0%A6%AC%E0%A7%B0%E0%A6%97%E0%A7%8B%E0%A6%B9%E0%A6%BE%E0%A6%9E%E0%A6%BF',
    'সৌৰভ কুমাৰ চলিহা': 'https://as.wikipedia.org/wiki/%E0%A6%B8%E0%A7%8C%E0%A7%B0%E0%A6%AD_%E0%A6%95%E0%A7%81%E0%A6%AE%E0%A6%BE%E0%A7%B0_%E0%A6%9A%E0%A6%B2%E0%A6%BF%E0%A6%B9%E0%A6%BE',
    'কমলাকান্ত ভট্টাচাৰ্য্য': 'https://as.wikipedia.org/wiki/%E0%A6%95%E0%A6%AE%E0%A6%B2%E0%A6%BE%E0%A6%95%E0%A6%BE%E0%A6%A8%E0%A7%8D%E0%A6%A4_%E0%A6%AD%E0%A6%9F%E0%A7%8D%E0%A6%9F%E0%A6%BE%E0%A6%9A%E0%A6%BE%E0%A7%B0%E0%A7%8D%E0%A6%AF%E0%A7%8D%E0%A6%AF',
    'অম্বিকাগিৰী ৰায়চৌধুৰী': 'https://as.wikipedia.org/wiki/%E0%A6%85%E0%A6%AE%E0%A7%8D%E0%A6%AC%E0%A6%BF%E0%A6%95%E0%A6%BE%E0%A6%97%E0%A6%BF%E0%A7%B0%E0%A7%80_%E0%A7%B0%E0%A6%BE%E0%A6%AF%E0%A6%BC%E0%A6%9A%E0%A7%8C%E0%A6%A7%E0%A7%81%E0%A7%B0%E0%A7%80',
    'ৰঘুনাথ চৌধাৰী': 'https://as.wikipedia.org/wiki/%E0%A7%B0%E0%A6%98%E0%A7%81%E0%A6%A8%E0%A6%BE%E0%A6%A5_%E0%A6%9A%E0%A7%8C%E0%A6%A7%E0%A6%BE%E0%A7%B0%E0%A7%80',
    'হেমচন্দ্ৰ বৰুৱা': 'https://as.wikipedia.org/wiki/%E0%A6%B9%E0%A7%87%E0%A6%AE%E0%A6%9A%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A7%B0_%E0%A6%AC%E0%A7%B0%E0%A7%81%E0%A7%B1%E0%A6%BE',
    'মামণি ৰয়ছম গোস্বামী': 'https://as.wikipedia.org/wiki/%E0%A6%AE%E0%A6%BE%E0%A6%AE%E0%A6%A3%E0%A6%BF_%E0%A7%B0%E0%A6%AF%E0%A6%BC%E0%A6%9B%E0%A6%AE_%E0%A6%97%E0%A7%8B%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%AE%E0%A7%80',
    'বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য': 'https://as.wikipedia.org/wiki/%E0%A6%AC%E0%A7%80%E0%A7%B0%E0%A7%87%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A7%B0_%E0%A6%95%E0%A7%81%E0%A6%AE%E0%A6%BE%E0%A7%B0_%E0%A6%AD%E0%A6%9F%E0%A7%8D%E0%A6%9F%E0%A6%BE%E0%A6%9A%E0%A6%BE%E0%A7%B0%E0%A7%8D%E0%A6%AF',
    'হেমচন্দ্ৰ গোস্বামী': 'https://as.wikipedia.org/wiki/%E0%A6%B9%E0%A7%87%E0%A6%AE%E0%A6%9A%E0%A6%A8%E0%A7%8D%E0%A6%A6%E0%A7%8D%E0%A7%B0_%E0%A6%97%E0%A7%8B%E0%A6%B8%E0%A7%8D%E0%A6%AC%E0%A6%BE%E0%A6%AE%E0%A7%80',
    'নলিনীবালা দেৱী': 'https://as.wikipedia.org/wiki/%E0%A6%A8%E0%A6%B2%E0%A6%BF%E0%A6%A8%E0%A7%80%E0%A6%AC%E0%A6%BE%E0%A6%B2%E0%A6%BE_%E0%A6%A6%E0%A7%87%E0%A7%B1%E0%A7%80',
})

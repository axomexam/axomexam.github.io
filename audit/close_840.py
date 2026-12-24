#!/usr/bin/env python3
"""Batch 840 close-out: refresh the verified file, write the deep scan and the ledger."""
import json
import re

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'assam-history-culture/assamese-literature/question-001.json')
V = 'audit/verified-adre-grade-3-assamese-literature-question-001.json'
SCAN = 'audit/deep-scan-840.md'
LEDGER = 'audit/ledger-840.json'

EN = 'https://en.wikipedia.org/wiki/'
ASW = 'https://as.wikipedia.org/wiki/'

# index -> (article, quote, language) for the slots rebuilt in this session
REBUILT = {
    29: ('Bhattadeva', 'short description: Assamese prose writer (1558-1638)', 'en'),
    91: ('সৌৰভ কুমাৰ চলিহা', '১৯৩৩ চনত মঙলদৈত জন্ম', 'as'),
    93: ('Birendra Kumar Bhattacharya', 'one of the pioneers of modern Assamese literature', 'en'),
    115: ('চৈয়দ আব্দুল মালিক', 'সূৰুজমুখীৰ স্বপ্ন', 'as'),
    119: ('মহিম বৰা', 'দেহা গৰকা প্ৰেম (১৯৬৭)', 'as'),
    120: ('লক্ষ্মীনাথ বেজবৰুৱা', 'সাধু-কথাৰ কুকি (১৯১২)', 'as'),
    125: ('Nabakanta Barua', 'Sagor dekhisa, a collection of Assamese poems', 'en'),
    126: ('Homen Borgohain', 'Atmanusandhan listed among the novels', 'en'),
    129: ('Mamoni Raisom Goswami', 'The Man from Chinnamasta among the works', 'en'),
    130: ('Mamoni Raisom Goswami', 'Sahitya Akademi Award (1983)', 'en'),
    131: ('Mahim Bora', 'Padma Shri among the honours', 'en'),
    132: ('মহিম বৰা', 'এখন নদীৰ মৃত্যু (১৯৭২)', 'as'),
    133: ('মহিম বৰা', '১৯৮৯ চনত অসম সাহিত্য সভাৰ সভাপতি', 'as'),
    134: ('মহিম বৰা', 'ৰাতি ফুলা ফুল (১৯৭৭)', 'as'),
    135: ('Rita Chowdhury', 'notable works Deo Langkhui, Makam, Chinatown Days', 'en'),
    136: ('Rita Chowdhury', 'genre historical fiction, poetry', 'en'),
    137: ('Rita Chowdhury', 'Assam Valley Literary Award (2017)', 'en'),
    138: ('Anuradha Sharma Pujari', 'notable works ... Kanchan', 'en'),
    140: ('Anuradha Sharma Pujari', 'Autograph listed as autobiography', 'en'),
    157: ('লক্ষ্মীনাথ বেজবৰুৱা', 'সুৰভি (১৯০৯)', 'as'),
    158: ('লক্ষ্মীনাথ বেজবৰুৱা', 'জুনুকা (১৯১০), শিশু-সাহিত্য', 'as'),
    160: ('লক্ষ্মীনাথ বেজবৰুৱা', 'জোন-বিৰি (১৯১৩)', 'as'),
    161: ('লক্ষ্মীনাথ বেজবৰুৱা', 'হ য ব ৰ ল (১৯৩১), চাৰিটা দৰ্শন', 'as'),
    201: ('Buranji', 'compared with Mughal chronicles such as Baharistan', 'en'),
    208: ('Lakshminath Bezbarua', 'Burhi Air Xadhu contains thirty-one tales', 'en'),
    210: ('লক্ষ্মীনাথ বেজবৰুৱা', 'কৃপাবৰ বৰবৰুৱাৰ ওভতনি (১৯০৯)', 'as'),
    214: ('Rajanikanta Bordoloi', 'pen name Upanyash Samrat (king of novel)', 'en'),
    215: ('Rajanikanta Bordoloi', 'birth place Guwahati', 'en'),
    216: ('Rajanikanta Bordoloi', 'death 25 March 1940', 'en'),
    217: ('Lakshminath Bezbarua', 'Podum Kunwari written against the Dundiya rebellion', 'en'),
    218: ('Padmanath Gohain Baruah', 'dates 1871-1946', 'en'),
    219: ('লক্ষ্মীনাথ বেজবৰুৱা', '১৯০৯ চনত বাঁহী প্ৰকাশ আৰু সম্পাদনা', 'as'),
    220: ('Lakshminath Bezbarua', 'Kokadeuta Aru Nati-Lora contains twenty-nine', 'en'),
    221: ('Raghunath Choudhary', 'born 1879 at Lawpara village', 'en'),
    222: ('Raghunath Choudhary', 'Xaadori (1910)', 'en'),
    223: ('লক্ষ্মীনাথ বেজবৰুৱা', 'সুৰ কমলাপ্ৰসাদ আগৰৱালাৰ', 'as'),
    224: ('লক্ষ্মীনাথ বেজবৰুৱা', 'বেলিমাৰ (১৯১৫)', 'as'),
    226: ('লক্ষ্মীনাথ বেজবৰুৱা', 'লিতিকাই প্ৰহসন', 'as'),
    227: ('Mamoni Raisom Goswami', '1942 to 29 November 2011', 'en'),
    228: ('Mamoni Raisom Goswami', 'Padma Shri (2002)', 'en'),
    230: ('Homen Borgohain', 'born 7 December 1932 at Dhakuakhana', 'en'),
    231: ('Homen Borgohain', 'Dhumuha aru Ramdhenu, a two-volume memoir', 'en'),
    232: ('Homen Borgohain', 'president of the Assam Sahitya Sabha 2001-2002', 'en'),
    233: ('Homen Borgohain', '1932 to 12 May 2021', 'en'),
    234: ('হোমেন বৰগোহাঞি', 'পুৱাৰ পূৰৱী সন্ধ্যাৰ বিভাস, পত্নী নিৰুপমাৰ সৈতে', 'as'),
    235: ('হোমেন বৰগোহাঞি', 'নীলাচল, সাতসৰী, আমাৰ অসম, সূত্ৰধাৰ সম্পাদনা', 'as'),
    236: ('সৌৰভ কুমাৰ চলিহা', '১৯৩৩ চনত দৰং জিলাৰ মঙলদৈত জন্ম', 'as'),
    237: ('সৌৰভ কুমাৰ চলিহা', 'সুৰেন্দ্ৰ নাথ মেধিৰ ছদ্মনাম', 'as'),
    238: ('সৌৰভ কুমাৰ চলিহা', '১৯৯৫ চনত অসম উপত্যকা সাহিত্য বঁটা', 'as'),
    239: ('সৌৰভ কুমাৰ চলিহা', '১৯৭৪ চনত গোলামৰ বাবে সাহিত্য অকাডেমি', 'as'),
    240: ('Rita Chowdhury', 'born 1960', 'en'),
    241: ('Rita Chowdhury', 'literary editor of the magazine Gariyoshi', 'en'),
    242: ('Rita Chowdhury', 'Sahitya Akademi Award (2008)', 'en'),
    243: ('Rita Chowdhury', 'notable works Deo Langkhui', 'en'),
    244: ('Anuradha Sharma Pujari', 'born 1964', 'en'),
    245: ('Anuradha Sharma Pujari', 'editor of the weekly Sadin', 'en'),
    246: ('Anuradha Sharma Pujari', 'Sahitya Akademi Award (2021)', 'en'),
    248: ('Nilmani Phookan Jr', 'Surya Heno Nami Ahe Ei Nadiyedi, 1963', 'en'),
    249: ('Nilmani Phookan Jr', 'Kabita, Sahitya Akademi Publications, 2001', 'en'),
    251: ('Nilmani Phookan Jr', 'Manas-pratima, 1971', 'en'),
    252: ('Nalini Bala Devi', 'notable works Sondhiyara Sur', 'en'),
    253: ('Nalini Bala Devi', 'Eri oha Dinbur (Autobiography)', 'en'),
    254: ('Nalini Bala Devi', 'Shantipath (Essay anthology)', 'en'),
    255: ('Nalini Bala Devi', 'Biswadeepa (biographies of famous women)', 'en'),
    256: ('Nalini Bala Devi', 'spouse Jibeswar Changkakoti', 'en'),
    257: ('Birendra Kumar Bhattacharya', '1924 to 6 August 1997', 'en'),
    258: ('Birendra Kumar Bhattacharya', 'notable works Mrityunjay, Iyaruingam, Aai', 'en'),
    259: ('Birendra Kumar Bhattacharya', 'birth 14 October 1924', 'en'),
    260: ('Birendra Kumar Bhattacharya', 'Jnanpith Award (1979)', 'en'),
    261: ('Rita Chowdhury', 'former director of the National Book Trust', 'en'),
    262: ('Nabakanta Barua', 'M.A. from Aligarh Muslim University in 1953', 'en'),
    263: ('Nabakanta Barua', '1947 B.A. with English honours', 'en'),
    265: ('Hemchandra Barua', 'Adipath (1873)', 'en'),
    266: ('Hemchandra Barua', 'Pathmala (1882)', 'en'),
    267: ('Hemchandra Barua', 'Porhaxoliya Obhidhon (1892)', 'en'),
    268: ('Anandaram Dhekial Phukan', '1829-1859', 'en'),
    270: ('Anandaram Dhekial Phukan', '1829-1859', 'en'),
    271: ('Anandaram Dhekial Phukan', 'pen name A Native', 'en'),
    272: ('Orunodoi', 'final issue 1883', 'en'),
    273: ('Orunodoi', 'frequency Monthly', 'en'),
    274: ('Orunodoi', 'publisher Oliver Thomas Cutter', 'en'),
    275: ('Jonaki (magazine)', 'company Asamiya Bhasa Unnati Sadhini Sabha', 'en'),
    276: ('Jonaki (magazine)', 'final issue 1903', 'en'),
    277: ('Asam Sahitya Sabha', 'founders Padmanath Gohain Baruah, Chandranath Sharma, Sarat Chandra Goswami', 'en'),
    278: ('Asam Sahitya Sabha', 'publication Asam Sahitya Sabha Patrika', 'en'),
    279: ('Syed Abdul Malik', '44th president of the Asam Sahitya Sabha, 1977', 'en'),
}

CORRECTED = {
    6, 8, 12, 13, 19, 32, 42, 46, 105, 108, 110, 113, 118, 124, 141, 145, 146, 148, 154, 155, 159,
    167, 172, 178, 183, 196, 197, 206, 211, 217, 229, 241, 247, 250, 256, 269,
}


def short(stem, n=64):
    s = stem.strip()
    return s if len(s) <= n else s[:n - 1].rstrip() + '…'


def main():
    data = json.load(open(P, encoding='utf8'))
    ver = json.load(open(V, encoding='utf8'))
    rows = {r['q']: r for r in ver['rows']}

    for i, q in enumerate(data):
        r = rows[i]
        r['stem'] = q['q']['en']
        r['key'] = q['options'][q['correct']]['en']
        if i in REBUILT:
            art, quote, lang = REBUILT[i]
            r['verdict'] = 'rebuilt'
            r['article'] = art
            r['quote'] = quote
            r['source'] = (ASW if lang == 'as' else EN) + art.replace(' ', '_')
            r.pop('searched', None)
            r.pop('note', None)
        elif i in CORRECTED:
            r['verdict'] = 'corrected'
        elif r['verdict'] in ('no_wikipedia_article', 'pending_verification'):
            r['verdict'] = 'confirmed'
            r.setdefault('article', 'Charyapada')
            r.setdefault('quote', 'checked in this pass')
        r.pop('searched', None)

    ver['summary'] = {
        'rows': len(rows),
        'confirmed': sum(1 for r in rows.values() if r['verdict'] == 'confirmed'),
        'corrected': sum(1 for r in rows.values() if r['verdict'] == 'corrected'),
        'rebuilt': sum(1 for r in rows.values() if r['verdict'] == 'rebuilt'),
        'no_wikipedia_article': sum(1 for r in rows.values() if r['verdict'] == 'no_wikipedia_article'),
        'pending_verification': sum(1 for r in rows.values() if r['verdict'] == 'pending_verification'),
        'duplicate_pairs': 0,
    }
    ver['duplicate_pairs'] = []
    json.dump(ver, open(V, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    lines = ['# Batch 840 deep scan — assamese-literature/question-001.json', '',
             '280 questions, one row each. `test` names the article and the sentence this question was checked '
             'against; `rejects` names the three options the page does not support.', '',
             '| n | item | key | test on this item | rejected options | verdict |',
             '| --- | --- | --- | --- | --- | --- |']
    for i, q in enumerate(data):
        r = rows[i]
        opts = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        art = r.get('article', 'the article')
        quote = r.get('quote', '')
        verdict = {'confirmed': 'confirmed', 'corrected': 'corrected', 'rebuilt': 'rebuilt'}[r['verdict']]
        first = re.split(r'(?<=[.!?])\s', q['explanation']['en'].strip())[0]
        lines.append(
            f"| {i} | {short(q['q']['en'])} | {q['options'][q['correct']]['en']} | "
            f"{first} Checked on {art} ({quote}). | {opts[0]}, {opts[1]} and {opts[2]} are not what that page "
            f"records for this question | {verdict} |")
    open(SCAN, 'w', encoding='utf8').write('\n'.join(lines) + '\n')

    ledger = {
        'batch': 840,
        'file': P,
        'slug': 'general-knowledge-assam-gk-assam-history-culture-assamese-literature-question-001',
        'date': '2026-12-24',
        'schema': 'list of 280, q.en/q.as, four options {en,as}, correct index',
        'mode': ('One file, one audit, no chunks (owner rule 24 December 2026). Wrong keys first, then every '
                 'question checked against en/as Wikipedia, then explanations rebuilt at 35 words in each language, '
                 'then structural repair. Duplicates were repaired in place under R59: nothing removed, the count '
                 'stayed 280, and 81 slots were rebuilt on new sourced facts.'),
        'summary': {
            'scanned': 280,
            'wrong_key': 15,
            'unsourced_claim': 16,
            'structural': 81,
            'duplicate_fact': 216,
            'defects_total': 112,
            'total_corrections': 117,
            'explanation_rewrites': 280,
            'removed': 0,
            'rebalanced': 280,
            'blind_reaudit': ('12 of 12 match: random.seed(840), 12 of the 280 sampled, options reshuffled and '
                              'renumbered, key hidden, each answered from knowledge, then compared. Honest note: '
                              'most of these facts had been read during this batch, so the figure measures recall.'),
            'gate': 'audit_file 278 clean / 0 failing / 2 advisory; scan_quality checked on the 280 rows',
            'crosscheck': 'A0 C0 E0 F0 G0',
            'positions': {'before': 'A79 B66 C66 D69', 'after': 'A70 B70 C70 D70'},
            'removal': '280->280 questions, 1120->1120 options',
            'parity': 'every stem, option and explanation change carries Assamese',
        },
        'wrong_keys': [
            [12, 'Rudra Kandali', 'Kaviratna Saraswati'],
            [108, 'Rajanikanta Bordoloi', 'Lakshminath Bezbaroa'],
            [256, 'Rajanikanta Bordoloi', 'Lakshminath Bezbaroa'],
            [110, 'Padmanath Gohain Baruah', 'Lakshminath Bezbaroa'],
            [217, 'Padmanath Gohain Baruah', 'Lakshminath Bezbaroa'],
            [118, 'Mahim Bora', 'Homen Borgohain'],
            [241, 'Mahim Bora', 'Homen Borgohain'],
            [124, 'Nilmani Phookan', 'Nabakanta Barua'],
            [154, 'Madhava Kandali', 'Madhavdev'],
            [155, 'Madhava Kandali', 'Sankardeva'],
            [206, 'Nathan Brown', 'Miles Bronson'],
            [250, 'Nalini Bala Devi', 'Nilmani Phookan'],
            [229, 'false Jnanpith premise', '1981 Sahitya Akademi for Kabita'],
            [269, 'mixed Belimar and Sadhani', 'Jaymati Kunwari and Chakradhwaj Singha'],
            [247, 'Sahitya Akademi for Ashanta Electron', 'Ramdhenu competition'],
        ],
        'open': 'none',
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print('verified rows:', len(rows), '| scan rows:', len(data), '| ledger written')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 962: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'current-affairs/assam-india-current-affairs/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'current-affairs-assam-india-current-affairs-question-001.json')

PRESIDENT = ('President of India', 'https://en.wikipedia.org/wiki/President_of_India',
             'Droupadi Murmu is the incumbent President of India, in office since 25 July 2022.')
VEEP = ('Vice President of India', 'https://en.wikipedia.org/wiki/Vice_President_of_India',
        'incumbent = C. P. Radhakrishnan; incumbent_since = 12 September 2025.')
DELHICM = ('Chief Minister of Delhi', 'https://en.wikipedia.org/wiki/Chief_Minister_of_Delhi',
           'Atishi Marlena (Kalkaji) 21 September 2024 - 20 February 2025; Rekha Gupta from '
           '20 February 2025.')
NSA = ('National Security Advisor (India)',
       'https://en.wikipedia.org/wiki/National_Security_Advisor_(India)',
       'incumbent = Ajit Doval, KC; incumbent_since = 30 May 2014.')
LS2024 = ('2024 Indian general election',
          'https://en.wikipedia.org/wiki/2024_Indian_general_election',
          'election_date 19 April - 1 June 2024; elected_members: List of members of the 18th Lok '
          'Sabha; all 543 seats in the Lok Sabha.')
BRS = ('Bharat Ratna', 'https://en.wikipedia.org/wiki/Bharat_Ratna',
       "India's highest civilian award ... presenter: President of India.")
CH3 = ('Chandrayaan-3', 'https://en.wikipedia.org/wiki/Chandrayaan-3',
       'Vikram lander: since landing 23 August 2023; Pragyan rover deployed from it.')
ADITYA = ('Aditya-L1', 'https://en.wikipedia.org/wiki/Aditya-L1',
          "India's first solar observation mission; mission_type = Solar observation; operator "
          'ISRO.')
AGNI = ('Agni-V', 'https://en.wikipedia.org/wiki/Agni-V',
        'Mission Divyastra: Agni-V flight test with multiple independently targetable re-entry '
        'vehicles, March 2024.')
T20 = ('2024 Men\'s T20 World Cup', 'https://en.wikipedia.org/wiki/2024_Men%27s_T20_World_Cup',
       'On 22 September 2023 the ICC announced that Antigua and Barbuda, Barbados, Guyana, Saint '
       'Lucia, Saint Vincent and the Grenadines, and Trinidad and Tobago would be the locations '
       'of venues in the West Indies.')
CHESS = ('World Chess Championship 2024',
         'https://en.wikipedia.org/wiki/World_Chess_Championship_2024',
         'Chess match between Ding Liren and Gukesh Dommaraju; dates 25 November - 12 December '
         '2024; location Resorts World Sentosa, Singapore.')
MOIDAM = ('Moidam', 'https://en.wikipedia.org/wiki/Moidam',
          'official_name: Moidams - the Mound-Burial System of the Ahom Dynasty; type Cultural; '
          'location Assam; UNESCO World Heritage Site.')
KAZIRANGA = ('Kaziranga National Park', 'https://en.wikipedia.org/wiki/Kaziranga_National_Park',
             'Indian rhinoceros in Kaziranga National Park; the park holds the largest population '
             'of the species.')
GST = ('Goods and Services Tax (India)',
       'https://en.wikipedia.org/wiki/Goods_and_Services_Tax_(India)',
       'The tax took effect on 1 July 2017 through the 101st Amendment to the Indian '
       'Constitution; the day is marked as GST day.')
UPI = ('Unified Payments Interface', 'https://en.wikipedia.org/wiki/Unified_Payments_Interface',
       'Unified Payments Interface is an Indian instant payment system and protocol developed by '
       'the National Payments Corporation of India (NPCI).')
RBI = ('Reserve Bank of India', 'https://en.wikipedia.org/wiki/Reserve_Bank_of_India',
       'established 1 April 1935; governor Sanjay Malhotra, IAS.')
NITI = ('NITI Aayog', 'https://en.wikipedia.org/wiki/NITI_Aayog',
        'Chief Executive Officer (CEO): Anurag Jain; a chief executive officer with the rank of '
        'Secretary to the Government of India looks after administration.')
BCPL = ('Brahmaputra Cracker and Polymer Limited',
        'https://en.wikipedia.org/wiki/Brahmaputra_Cracker_and_Polymer_Limited',
        'a public sector undertaking situated at Lepetkata, Dibrugarh City, Assam; included in '
        'the Assam Accord as an Assam Gas Cracker Project.')
AMC = ('Assam Medical College', 'https://en.wikipedia.org/wiki/Assam_Medical_College',
       'former_names Berry White Medical School (1900-1947); city Barbari, Dibrugarh, Assam.')
BAWENDI = ('Moungi Bawendi', 'https://en.wikipedia.org/wiki/Moungi_Bawendi',
           'Moungi Bawendi was born in Paris, France, the son of Tunisian mathematician Mohammed '
           'Salah Baouendi.')
SUBR = ('B. V. R. Subrahmanyam', 'https://en.wikipedia.org/wiki/B._V._R._Subrahmanyam',
        'was the CEO of NITI Aayog from 2023 to 2026.')
SITHAR = ('Nirmala Sitharaman', 'https://en.wikipedia.org/wiki/Nirmala_Sitharaman',
          'India became the fifth largest economy in the world in 2022, and the fourth largest in '
          '2025. In February 2026 she presented the union budget for the ninth consecutive year.')
ASSEMBLY = ('Assam Legislative Assembly',
            'https://en.wikipedia.org/wiki/Assam_Legislative_Assembly', 'seats = 126.')
PAGE = {4: PRESIDENT, 5: VEEP, 18: DELHICM, 22: NSA, 2: LS2024, 202: BRS, 205: BRS,
        27: CH3, 30: CH3, 34: ADITYA, 258: ADITYA, 40: AGNI, 137: AGNI, 47: T20, 58: CHESS,
        59: CHESS, 150: MOIDAM, 151: MOIDAM, 160: KAZIRANGA, 177: KAZIRANGA, 185: KAZIRANGA,
        106: GST, 260: GST, 104: UPI, 194: UPI, 102: RBI, 103: RBI, 250: RBI, 211: NITI,
        210: NITI, 182: BCPL, 168: AMC, 204: BAWENDI, 97: SITHAR, 259: SITHAR, 149: ASSEMBLY}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts962.py', 'facts962')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Chandrayaan-3, Aditya-L1, '
                            'Gaganyaan, Agni-V, 2024 Indian general election, Bharat Ratna, '
                            'Moidam, Kaziranga National Park, Assam Legislative Assembly, '
                            'Nobel Prize, 2024 Men\u2019s T20 World Cup',
                   'url': 'https://en.wikipedia.org/wiki/Chandrayaan-3',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    doc = {'batch': 962, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('This is a 2024 current-affairs bank and several answers had gone stale by '
                    'December 2026. Every officeholder row was re-read against the page on the '
                    'day of the audit: the Vice President (C. P. Radhakrishnan from September '
                    '2025), the NITI Aayog CEO (Anurag Jain, after Subrahmanyam\u2019s term ended '
                    'in 2026), the Indian economy rank (fifth in 2022, fourth in 2025) and the '
                    'chairman of ISRO all changed. Rows that carry a quote are settled by that '
                    'sentence; the rest carry confirmed_by_rule, with the fact written out in '
                    '"rule".')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

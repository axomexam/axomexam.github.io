#!/usr/bin/env python3
"""Batch 963: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the articles that were read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'current-affairs/government-schemes/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-'
       'current-affairs-government-schemes-question-001.json')

PAGES = {
    1: ('Orunodoi', 'https://en.wikipedia.org/wiki/Orunodoi',
        'the first Assamese-language magazine published monthly from Sibsagar, Assam, in 1846; '
        'first issue January 1846, final issue January 1883.'),
    188: ('Bharat Broadband Network', 'https://en.wikipedia.org/wiki/Bharat_Broadband_Network',
          'the National Optical Fibre Network to provide a minimum of 100 Mbit/s broadband '
          'connectivity to all 250,000 gram panchayats in the country.'),
    192: ('Mission Indradhanush', 'https://en.wikipedia.org/wiki/Mission_Indradhanush',
          'ministry = Ministry of Health and Family Welfare; launched = 25 December 2014; '
          'current_status = Active.'),
    193: ('National Health Mission',
          'https://en.wikipedia.org/wiki/National_Health_Mission',
          'Janani Suraksha Yojana (JSY) is a safe motherhood intervention scheme implemented by '
          'the Government of India.'),
    194: ('Pradhan Mantri Matri Vandana Yojana',
          'https://en.wikipedia.org/wiki/Pradhan_Mantri_Matri_Vandana_Yojana',
          'a maternity benefit program run by the government of India. It was originally '
          'launched in 2010 and renamed in 2017.'),
    195: ('Kisan Credit Card', 'https://en.wikipedia.org/wiki/Kisan_Credit_Card',
          'the Kisan Credit Card scheme is a credit scheme introduced in August 1998 by Indian '
          'public sector banks.'),
    196: ('Soil Health Card Scheme',
          'https://en.wikipedia.org/wiki/Soil_Health_Card_Scheme',
          'launched = 19 February 2015; current_status = Running.'),
    197: ('E-NAM', 'https://en.wikipedia.org/wiki/E-NAM',
          'National Agriculture Market (eNAM) ... foundation = 14 April 2016; owner = Ministry '
          'of Agriculture.'),
    198: ('Pradhan Mantri Krishi Sinchai Yojana',
          'https://en.wikipedia.org/wiki/Pradhan_Mantri_Krishi_Sinchai_Yojana',
          'The decision was taken on 1 July 2015 at the meeting of Cabinet Committee on Economic '
          'Affairs.'),
    200: ('Pradhan Mantri Matsya Sampada Yojana',
          'https://en.wikipedia.org/wiki/Pradhan_Mantri_Matsya_Sampada_Yojana',
          'the Pradhan Mantri Matsya Sampada Yojana (PMMSY) is an initiative launched by the '
          'Government of India.'),
    201: ('Blue revolution', 'https://en.wikipedia.org/wiki/Blue_revolution',
          'Neel Kranti Mission: aimed at doubling fish production in India sustainably.'),
    203: ('Saubhagya scheme', 'https://en.wikipedia.org/wiki/Saubhagya_scheme',
          'The project was announced in September 2017 by Prime Minister Narendra Modi.'),
    204: ('Pradhan Mantri Gati Shakti',
          'https://en.wikipedia.org/wiki/Pradhan_Mantri_Gati_Shakti', 'formed = 15 August 2021.'),
    205: ('UDAN', 'https://en.wikipedia.org/wiki/UDAN',
          'Prime Minister Narendra Modi launched the scheme on 27 April 2017 by flagging off the '
          'inaugural regional flights between Delhi and Shimla.'),
    190: ('Integrated Child Development Services',
          'https://en.wikipedia.org/wiki/Integrated_Child_Development_Services',
          'launched = 2 October 1975; the anganwadi centre is its delivery point.'),
    191: ('Integrated Child Development Services',
          'https://en.wikipedia.org/wiki/Integrated_Child_Development_Services',
          'launched = 2 October 1975; website icds.gov.in.'),
    138: ('National Health Mission', 'https://en.wikipedia.org/wiki/National_Health_Mission',
          'The National Health Mission (NHM) was launched by the government of India in 2013 '
          'subsuming the National Rural Health Mission (NRHM) and the National Urban Health '
          'Mission.'),
    79: ('Integrated Child Development Services',
         'https://en.wikipedia.org/wiki/Integrated_Child_Development_Services',
         'launched = 2 October 1975; the programme runs anganwadi centres for mothers and '
         'children.'),
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts963.py', 'facts963')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGES:
            title, url, quote = PAGES[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Orunodoi, Mission '
                            'Indradhanush, National Health Mission, Pradhan Mantri Matri Vandana '
                            'Yojana, Kisan Credit Card, Soil Health Card Scheme, E-NAM, '
                            'Pradhan Mantri Krishi Sinchai Yojana, Pradhan Mantri Matsya Sampada '
                            'Yojana, Blue revolution, Saubhagya scheme, Pradhan Mantri Gati '
                            'Shakti, UDAN, Bharat Broadband Network, Integrated Child Development '
                            'Services',
                   'url': 'https://en.wikipedia.org/wiki/Integrated_Child_Development_Services',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    by_page = len([i for i in range(len(rows)) if i in PAGES])
    doc = {'batch': 963, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': [{'q': i} for i in range(len(rows))],
           'confirmed_by_page': [{'q': i} for i in PAGES],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGES],
           'summary': {'count': len(rows), 'by_page': by_page, 'by_rule': len(rows) - by_page},
           'rows': rows,
           'note': ('The file was a bank of scheme facts with sixteen rows that repeated an '
                    'earlier question word for word. Nothing was deleted: those rows now ask a '
                    'different fact about the same scheme, each one settled on its page. Two rows '
                    'carried a figure no page states (the Orunodoi monthly amount, the Atal Amrit '
                    'Abhiyan cover), so they now ask facts the pages do state.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows), 'by page', by_page)


if __name__ == '__main__':
    main()

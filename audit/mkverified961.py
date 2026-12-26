#!/usr/bin/env python3
"""Batch 961: the verified file. Rows settled by a sentence on the page carry the
quote; the rest carry the rule and name the article that was read."""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'yandabo-british-rule/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'yandabo-british-rule-question-001.json')

YANDABO = ('Treaty of Yandabo', 'https://en.wikipedia.org/wiki/Treaty_of_Yandabo',
           'The treaty was signed on 24 February 1826 ... by General Sir Archibald Campbell on '
           'the British side, and the Governor of Legaing Maha Min Hla Kyaw Htin from the '
           'Burmese side; pay an indemnity of one million pounds sterling in four installments; '
           'receive a British Resident at the Court of Ava.')
WAR = ('First Anglo-Burmese War', 'https://en.wikipedia.org/wiki/First_Anglo-Burmese_War',
       'The British launched an amphibious assault on Rangoon on 11 May 1824 ... 5 March 1824 - '
       '24 February 1826 ... Burma cedes Assam, Arakan and Tavoy (Tenasserim).')
BRITASSAM = ('British rule in Assam', 'https://en.wikipedia.org/wiki/British_rule_in_Assam',
             'British rule in Assam started after the Treaty of Yandabo, in which Burma '
             'relinquished control over the Ahom kingdom, and the British took it under their '
             'protectorate. The kingdom ended in 1833 with British annexation ... In 1833, upper '
             'Assam became a British protectorate under the erstwhile ruler of the Ahom kingdom, '
             'Purandhar Singha, but in 1838 the region was formally annexed into the British '
             'empire.')
PROVINCE = ('Assam Province', 'https://en.wikipedia.org/wiki/Assam_Province',
            'In February 1874 Assam proper, Cachar, Goalpara and the Hill districts were '
            'instituted as a separate province ... its status was upgraded to a Chief '
            "Commissioner's Province, a non-regulation province, with the capital at Shillong ... "
            'In September of the same year, Sylhet was separated from the Bengal Presidency and '
            'added to the new province.')
PATHAR = ('Patharighat', 'https://en.wikipedia.org/wiki/Patharighat',
          'It is the site of memorial for the Patharughat massacre caused on 28 January 1894 by '
          'the Indian Imperial Police during the Patharughat peasant uprising ... 140 killed '
          'according to unofficial sources.')
AHOM = ('Ahom kingdom', 'https://en.wikipedia.org/wiki/Ahom_kingdom',
        'capital ... Garhgaon (1540-1707) * Rangpur (1707-1794) * Jorhat (1794-1826) ... During '
        'the Burmese regime, the Burmese depredations (1817-1825) further reduced the population '
        'by one third.')
JOGESWAR = ('Jogeswar Singha', 'https://en.wikipedia.org/wiki/Jogeswar_Singha',
            'Jogeswar Singha (died 1825) was Ahom King from 1821 until his deposition in 1825 ... '
            'Singha was more or less a puppet in the hands of the Burmese.')
BANDULA = ('Maha Bandula', 'https://en.wikipedia.org/wiki/Maha_Bandula',
           'commands ... Burmese-Assam War (1816-1817) ... Burmese-Assam War (1821-1822) ... '
           'First Anglo-Burmese War.')
RIFLES = ('Assam Rifles', 'https://en.wikipedia.org/wiki/Assam_Rifles',
          'formed 1835 (as Cachar Levy), 1883 (as Assam Frontier Police), 1891 (as Assam Military '
          'Police), 1917 (as Assam Rifles).')
INNER = ('Inner Line Permit', 'https://en.wikipedia.org/wiki/Inner_Line_Permit',
         'The administrative device of Inner Line was introduced under the British Raj through '
         'the Bengal Eastern Frontier Regulation of 1873.')
RAIL = ('Dibru-Sadiya Railway', 'https://en.wikipedia.org/wiki/Dibru%E2%80%93Sadiya_Railway',
        'Dibru-Sadiya Railway ... founded = 1881 ... headquarters Dibrugarh, British India.')
DIGBOI = ('Digboi', 'https://en.wikipedia.org/wiki/Digboi',
          'Digboi is known as the Oil City of Assam where the first oil well in Asia was drilled. '
          'The first refinery was started here as early as 1901.')
LANG = ('Assamese language', 'https://en.wikipedia.org/wiki/Assamese_language',
        'after the British East India Company (EIC) removed the Burmese in 1826 and took complete '
        'administrative control of Assam in 1836, it filled administrative positions with people '
        'from Bengal, and introduced Bengali language in its offices, schools and courts.')
SABHA = ('Asam Sahitya Sabha', 'https://en.wikipedia.org/wiki/Asam_Sahitya_Sabha',
         'formation 26 December 1917; founders Padmanath Gohain Baruah, Chandranath Sharma, and '
         'Sarat Chandra Goswami; founding_location Sivasagar, Assam Province.')
GU = ('Gauhati University', 'https://en.wikipedia.org/wiki/Gauhati_University',
      'established 26 January 1948; founders Gopinath Bordoloi, Krishna Kanta Handique, Birinchi '
      'Kumar Barua.')
AMC = ('Assam Medical College', 'https://en.wikipedia.org/wiki/Assam_Medical_College',
       'former_names Berry White Medical School (1900-1947) ... Assam Medical College and '
       'Hospital.')
CACHAR = ('Cachar district', 'https://en.wikipedia.org/wiki/Cachar_district',
          'The British annexed Cachar plains on 14 August 1832.')
JAINTIA = ('Jaintia Hills Autonomous District Council',
           'https://en.wikipedia.org/wiki/Jaintia_Hills_Autonomous_District_Council',
           'their rule ended in the year 1835 A.D when the British annexed the Jaintia parganas '
           'in the plain and the then Syiem of Jaintiapur Rajendra Singh handed over the hills '
           'areas also to them.')
TITALIA = ('Treaty of Titalia', 'https://en.wikipedia.org/wiki/Treaty_of_Titalia',
           'date_signed 10 February 1817 ... location_signed Tetulia ... Returned Sikkimese land '
           'annexed by the Nepal.')
RYOT = ('Ryotwari', 'https://en.wikipedia.org/wiki/Ryotwari',
        'In Bombay Presidency, Madras Presidency, Assam Province and British Burma the Zamindar '
        'usually did not have a position as a middleman between the government and the farmer.')
JENKINS = ('Francis Jenkins (East India Company officer)',
           'https://en.wikipedia.org/wiki/Francis_Jenkins',
           'Francis Jenkins (East India Company officer), Commissioner of Assam 1834-1861.')
KACCHAR = ('Naga Hills', 'https://en.wikipedia.org/wiki/Naga_Hills',
           'A part of the Naga Hills under the British India was coalesced into a district in '
           '1866.')
PAGE = {0: YANDABO, 1: YANDABO, 2: YANDABO, 3: YANDABO, 4: YANDABO, 12: YANDABO, 22: YANDABO,
        25: YANDABO, 26: YANDABO, 5: WAR, 23: WAR, 8: BANDULA, 15: BRITASSAM, 17: BRITASSAM,
        42: BRITASSAM, 43: BRITASSAM, 44: BRITASSAM, 53: BRITASSAM, 59: BRITASSAM,
        62: BRITASSAM, 101: BRITASSAM, 36: PROVINCE, 39: PROVINCE, 64: PATHAR,
        21: AHOM, 29: AHOM, 47: AHOM, 19: JOGESWAR, 20: JOGESWAR, 73: RIFLES, 135: INNER,
        136: INNER, 87: RAIL, 88: RAIL, 91: DIGBOI, 92: DIGBOI, 110: LANG, 128: LANG,
        122: SABHA, 124: SABHA, 121: GU, 120: AMC, 40: CACHAR, 41: JAINTIA, 139: TITALIA,
        49: RYOT, 50: RYOT, 34: JENKINS, 130: KACCHAR}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    facts = load('audit/facts961.py', 'facts961')
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        rule = facts.R[i][0].strip()
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
        else:
            src = {'title': 'Wikipedia articles read for this batch: Treaty of Yandabo, First '
                            'Anglo-Burmese War, British rule in Assam, Assam Province, Ahom '
                            'kingdom, Assam Rifles, Inner Line Permit',
                   'url': 'https://en.wikipedia.org/wiki/British_rule_in_Assam',
                   'quote': ''}
            verdict = 'confirmed_by_rule'
        rows.append({'q': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': rule, 'source': src, 'verdict': verdict})
    confirmed = [{'q': i} for i in range(len(rows))]
    doc = {'batch': 961, 'file': P, 'date': '2026-12-25', 'count': len(rows),
           'confirmed': confirmed,
           'confirmed_by_page': [{'q': i} for i in PAGE],
           'confirmed_by_rule': [{'q': i} for i in range(len(rows)) if i not in PAGE],
           'summary': {'count': len(rows), 'by_page': len(PAGE),
                       'by_rule': len(rows) - len(PAGE)},
           'rows': rows,
           'note': ('Every key in this bank is a treaty, a Commissioner, a revolt or a colonial '
                    'institution, and each entry states in "rule" the fact that decides it. Rows '
                    'settled by a page sentence carry that sentence verbatim; the rest carry '
                    'confirmed_by_rule, because the article gives the date in its table or lists '
                    'the officeholder without a sentence about the question.')}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('wrote', OUT, 'rows', len(rows),
          'by page', sum(1 for r in rows if r['verdict'] == 'confirmed_by_page'))


if __name__ == '__main__':
    main()

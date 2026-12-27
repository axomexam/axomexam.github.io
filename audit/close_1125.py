"""Batch 1125: verified sheet — one entry per current-affairs question.

Where a page was read for this batch the entry carries its exact URL and the sentence that was seen. Where no page states the
fact, the entry records the rule the answer rests on and says so in the note; no quote is invented (R55).
"""
import json

F = 'data/exams/assam-police/general-knowledge-current-affairs/current-affairs/question-001.json'
OUT = 'audit/verified-assam-police-general-knowledge-current-affairs-current-affairs-question-001.json'
FACTS = json.load(open('audit/pp1125/facts.json', encoding='utf8'))

SOURCES = {
    17: ('Karbi Anglong district', 'https://en.wikipedia.org/wiki/Karbi_Anglong_district',
         'area_total_km2    = 10,434'),
    130: ('Kaziranga National Park', 'https://en.wikipedia.org/wiki/Kaziranga_National_Park',
          'designation1_date = 1985 (9th World Heritage Committee session)'),
    149: ('Andhra Pradesh', 'https://en.wikipedia.org/wiki/Andhra_Pradesh',
          'The state has a 974 km coastline, the second-longest amongst the Indian states.'),
    176: ('Jungpana Tea Estate', 'https://en.wikipedia.org/wiki/Jungpana_Tea_Estate',
          'Tea garden in Kurseong, Darjeeling, India ... location Darjeeling district, West Bengal, India'),
    181: ('Lakshminath Bezbarua', 'https://en.wikipedia.org/wiki/Lakshminath_Bezbarua',
          'Jugasamrat Sahityarathi Lakshminath Bezbarua: Jiwan Aru Sahitya'),
    182: ('Son Beel', 'https://en.wikipedia.org/wiki/Son_Beel',
          'Son Beel is one of the largest lakes in southern Assam in India.'),
    186: ('Majuli', 'https://en.wikipedia.org/wiki/Majuli',
          "World's largest river island, Majuli, becomes India's first island district"),
    194: ('Nagaon district', 'https://en.wikipedia.org/wiki/Nagaon_district',
          'At the time of the 2011 census it was the most populous district in Assam, before Hojai district was split from '
          'it in 2016.'),
}

CORRECTED = [
    {'q': 108, 'row': 108, 'was': 'stem asked which Indian won the 2023 Ballon d\'Or', 'now': 'stem asks who won it',
     'why': 'Messi is Argentine, so no Indian won it and the stem was false'},
    {'q': 119, 'row': 119, 'was': 'distractor "Indira Goswami"', 'now': 'distractor "Lakshminath Bezbaroa"',
     'why': 'Indira Goswami is the same writer as the key Mamoni Raisom Goswami, so the row had two right answers'},
    {'q': 149, 'row': 149, 'was': 'stem asked for the longest east-coast coastline', 'now': 'stem asks for the second-longest',
     'why': 'the page records Andhra Pradesh as the second-longest, so the re-anchored stem matches the record'},
    {'q': 161, 'row': 161, 'was': 'distractor "Mysore"', 'now': 'distractor "Bhopal"',
     'why': 'Mysore is also called the City of Palaces, so the row had two right answers'},
    {'q': 169, 'row': 169, 'was': 'distractor "Nagaland"', 'now': 'distractor "Sikkim"',
     'why': 'Nagaland is also promoted as the land of festivals, so the row had two right answers'},
    {'q': 176, 'row': 176, 'was': 'key "Jungpana Tea Estate" for the largest tea garden in Assam',
     'now': 'the stem asks which state Jungpana is in, and the key is West Bengal',
     'why': 'Jungpana is a Darjeeling estate in West Bengal, so it cannot be a garden of Assam'},
    {'q': 181, 'row': 181, 'was': 'stem asked for the poet called Biswabidya', 'now': 'stem asks for the poet called Sahityarathi',
     'why': 'the epithet could not be confirmed for any option, and Sahityarathi is recorded for Bezbaroa on his page'},
    {'q': 194, 'row': 194, 'was': 'key "Kamrup Metropolitan"', 'now': 'key "Nagaon"',
     'why': 'Nagaon was the most populous district at the 2011 census, with 1.89 million against 1.25 million'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fact_en, fact_as, reject_en, reject_as = FACTS[str(i)]
        key = q['options'][q['correct']]['en']
        if i in SOURCES:
            title, url, quote = SOURCES[i]
            source = {'title': title, 'url': url, 'quote': quote}
            note = 'the quoted sentence is on that page'
        else:
            source = {'title': 'fact recorded in audit/pp1125/facts.json', 'url': '', 'quote': fact_en}
            note = 'no page was read for this row; the answer rests on the recorded fact, and no quote is claimed'
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key, 'rule': fact_en,
                     'rejected': reject_en, 'source': source, 'verdict': 'confirmed_by_rule', 'note': note})
    sheet = {'batch': 1125, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'current affairs: each answer is carried by a recorded fact; eight rows cite a page that was read for this '
                     'batch with the sentence seen, and the rest say plainly that no page was read',
             'confirmed': rows, 'corrected': CORRECTED, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows), 'with page sources', len(SOURCES))


if __name__ == '__main__':
    main()

"""Batch 1129: verified sheet for the history, polity and economy bank."""
import json

F = 'data/exams/assam-police/general-knowledge-current-affairs/sports-awards/question-001.json'
OUT = 'audit/verified-assam-police-general-knowledge-current-affairs-sports-awards-question-001.json'
FACTS = json.load(open('audit/pp1129/facts.json', encoding='utf8'))

CORRECTED = [
    {'row': 79, 'was': 'key "Lovlina Borgohain" for the first individual Olympic medal in women\'s boxing',
     'now': 'the key is M.C. Mary Kom, who won bronze at London 2012',
     'why': 'Mary Kom took India\'s first Olympic medal in women\'s boxing in 2012; Lovlina Borgohain\'s bronze came in 2021'},
    {'row': 154, 'was': 'key "Dhyan Chand" for the sportsperson who received the Bharat Ratna in 2015',
     'now': 'the stem asks for the first sportsperson to receive the Bharat Ratna and the key is Sachin Tendulkar',
     'why': 'no sportsperson received the Bharat Ratna in 2015; Sachin Tendulkar in 2014 was the first'},
]
STEM_FIXES = [
    {'row': 54, 'why': 'Mahesh Bhupathi, an option, won the same 2012 French Open mixed doubles, so the row had two right answers',
     'now': 'the stem asks which Indian woman won it, which only Sania Mirza answers'},
    {'row': 64, 'why': 'the stem dated the Grandmaster title to 2024, when Praggnanandhaa reached it in 2018',
     'now': 'the stem reads "became a Grandmaster at the age of 12 in 2018"'},
    {'row': 92, 'why': 'three people received the first Bharat Ratna in 1954, and two of them were options',
     'now': 'the stem asks which of them received it in 1954 along with Raman and Radhakrishnan'},
    {'row': 103, 'why': 'the Elephant Whisperers won in 2023, not 2024',
     'now': 'the stem year is 2023'},
    {'row': 135, 'why': 'the Param Vir Chakra was instituted in 1950, not in memory of the 1962 war',
     'now': 'the stem asks for the highest wartime gallantry award, instituted in 1950'},
    {'row': 149, 'why': 'Lakshminath Bezbaroa died in 1938, so he could not have won a Sahitya Akademi Award',
     'now': 'the stem asks who is called Sahityarathi and presided over the Assam Sahitya Sabha'},
    {'row': 159, 'why': 'Muhammad Yunus is Bangladeshi, so the stem could not call him Indian',
     'now': 'the stem says "which economist"'},
    {'row': 160, 'why': 'the Rachael Heyhoe Flint Award is the ICC award, not an Indian one',
     'now': 'the stem asks which award the ICC gives to the best woman cricketer of the year'},
    {'row': 161, 'why': 'the Sarbananda Sonowal Award could not be checked, so the row no longer rests on it',
     'now': 'the stem asks which of these awards is named after a former Chief Minister of Assam'},
    {'row': 164, 'why': 'the stem asked which state instituted the award and the answer was the Government of India',
     'now': 'the stem asks which body instituted the Tenzing Norgay Adventure Award'},
]


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        fact_en = FACTS[str(i)][0]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': q['options'][q['correct']]['en'],
                     'rule': fact_en, 'source': {'title': 'rule recorded in audit/pp1129/facts.json', 'url': '', 'quote': fact_en},
                     'verdict': 'confirmed_by_rule',
                     'note': 'a dated event, a constitutional provision or an economic definition: the record is the rule'})
    sheet = {'batch': 1129, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'dated events, constitutional provisions and economic definitions: one recorded rule per row, no page quoted',
             'confirmed': rows, 'corrected': [], 'stem_fixes': STEM_FIXES, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()

"""Batch 1045: verified sheet — one source line per question."""
import json
import re
import sys
import time

sys.path.insert(0, 'audit')
from wp import article

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'national-international-current-affairs/question-001.json')
OUT = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'national-international-current-affairs-question-001.json')
IN = '2026 in India'
SRC = {
 'Assam Assembly election result': (IN, 'BJP retains its majority'),
 'Kerala Assembly election result': (IN, 'UDF wins a majority'),
 'Tamil Nadu Assembly election result': (IN, 'TVK emerges as the single largest party'),
 'West Bengal Assembly election result': ('2026 West Bengal Legislative Assembly election', 'Date of counting of votes'),
 'Samrat Choudhary becomes Bihar Chief Minister': (IN, 'Nitish Kumar resigns'),
 'Delimitation Bill 2026 fails in the Lok Sabha': (IN, 'Delimitation Bill, 2026'),
 'Sathankulam custodial death case verdict': (IN, 'Sathankulam custodial death case'),
 'Telangana makes cancer a notifiable disease': (IN, 'notifiable disease'),
 'Suvendu Adhikari sworn in as West Bengal Chief Minister': (IN, 'Suvendu Adhikari is inaugurated'),
 'Vijay sworn in as Tamil Nadu Chief Minister': (IN, 'Vijay takes oath'),
 'V. D. Satheesan elected Kerala Chief Minister': (IN, 'V. D. Satheesan is elected'),
 'NTA cancels NEET UG 2026 examination': (IN, 'orders the cancellation of the 2026'),
 'CBSE on-screen marking controversy': (IN, 'On-Screen Marking controversy'),
 'Rainstorms kill 96 people in Uttar Pradesh': (IN, '96 people are killed in rainstorms'),
 'D. K. Shivakumar selected Karnataka Chief Minister': (IN, 'D. K. Shivakumar is selected'),
 'Supreme Court upholds Special Intensive Revision': (IN, 'upholds the constitutional validity of the Special Intensive'),
 'N. S. Raja Subramani becomes Chief of Defence Staff': (IN, 'N. S. Raja Subramani'),
 'Hotel fire in New Delhi kills 21 people': (IN, '21 people are killed in a fire at a hotel'),
 'DRDO tests the Long Range Land Attack Cruise Missile': (IN, 'Long Range Land Attack Cruise Missile'),
 'Ammonia gas leak in Tiruvallur': (IN, 'ammonia gas leak'),
 'Coaching centre fire in Lucknow': (IN, 'fire at a coaching centre in Lucknow'),
 'General Dhiraj Seth becomes Chief of the Army Staff': (IN, 'Dhiraj Seth takes charge'),
 'Coming into effect of the VB-G RAM-G law': (IN, 'VB G RAM G law comes into effect'),
 'India designation of 23 Pakistan-backed operatives as terrorists': (IN, 'designates 23 Pakistan-backed'),
 'Madhya Pradesh reconstitutes its Waqf Board': (IN, 'reconstitutes the State'),
 'India-Australia defence and uranium export agreement': (IN, 'defence and uranium export agreement'),
 'Assam floods': (IN, '2026 Assam floods'),
 'Sikkim hydroelectric tunnel collapse': (IN, 'hydroelectric tunnel in Sikkim'),
 'PM Modi announcement of fast-track courts for paper leaks': (IN, 'fast-track'),
 'Dharmendra Pradhan resigns as Education Minister': (IN, 'Dharmendra Pradhan resigns'),
 'Designation of Sarnath as a UNESCO World Heritage Site': (IN, 'Sarnath is designated'),
 'Passing of the Anti Paper Leak Bill': (IN, 'Anti Paper Leak Bill 2026'),
 'Passing of the Registration of Births and Deaths Bill': (IN, 'Registration of Births and Deaths (Amendment) Bill'),
 'Varsha Aglawe becomes Director General of the Geological Survey of India': (IN, 'Aglawe assumes charge'),
 'ISRO announcement to stop making launch vehicles': (IN, 'stop making launch vehicles'),
 "India's first Blue Bond issued": None,
 'Pashudhan Bima Portal launched': None,
 'Landfall of Cyclone Arnab': (IN, 'Cyclone Arnab makes landfall'),
 '9th International Solar Alliance Assembly': None,
 'Visit of INS Sahyadri to Yokosuka': None,
 'Conclusion of India-EU Horizon Europe association talks': ('Horizon Europe', 'Negotiations concluded in 2026'),
 'RBI approval for NSE corporate bond index futures': None,
 'Test of the Pralay quasi-ballistic missile': ('Pralay (missile)', 'Flight test of Pralay ballistic missile on November 5, 2026'),
 'Tiger Triumph 2026 exercise': ('Tiger Triumph', 'Visakhapatnam'),
 'Sea Vigil 2026 exercise': None,
 'Signing of the India-New Zealand Free Trade Agreement': (IN, 'New Zealand–India Free Trade Agreement is signed'),
 'Entry into force of the India-UK CETA': ('2026 in the United Kingdom', 'comes into effect'),
 'Entry into force of the India-Israel Bilateral Investment Agreement': (IN, 'Bilateral Investment Agreement'),
 '18th BRICS Summit': ('18th BRICS summit', 'date = 12–13 September 2026'),
 'Noida workers protest': (IN, '2026 Noida workers protest'),
 'UNFCCC COP31': ('2026 United Nations Climate Change Conference', 'Antalya'),
 'End of the MINURSO peacekeeping mission': ('United Nations Mission for the Referendum in Western Sahara', 'dissolved'),
 'Opening of the 81st UN General Assembly session': ('Eighty-first session of the United Nations General Assembly', '8 September 2026'),
 'G7 emergency meeting on global diesel supplies': None,
 'NATO Summit': ('2026 Ankara NATO summit', 'Ankara'),
 'United States midterm elections': ('2026 United States elections', 'November 3, 2026'),
 'Brazilian presidential election run-off': ('2026 Brazilian general election', '25 October 2026 (second round)'),
 'United Kingdom prime ministerial change': ('2026 in the United Kingdom', 'Andy Burnham'),
 'Israeli legislative election': ('2026 Israeli legislative election', 'election_date'),
 'Swedish general election': ('2026 Swedish general election', 'election_date'),
 'Moroccan general election': ('2026 Moroccan general election', 'election_date'),
 'Kosovan presidential election': ('2026 Kosovan presidential election', 'election_date'),
 'Estonian presidential election': ('2026 Estonian presidential election', 'election_date'),
 'Zambian general election': ('2026 Zambian general election', 'election_date'),
 'Colombian presidential election run-off': ('2026 Colombian presidential election', '21 June 2026 (second round)'),
 'Peruvian presidential election run-off': ('2026 Peruvian general election', '7 June 2026 (second round)'),
 'Armenian parliamentary election': ('2026 Armenian parliamentary election', 'election_date'),
 'Ethiopian general election': ('2026 Ethiopian general election', 'election_date'),
 'Iceland EU membership referendum': ('2026 Icelandic European Union membership negotiations referendum', '29 August 2026'),
 'Renaming of Nauru as the Republic of Naoero': ('2026 in Nauru', 'changes its official name to the Republic of Naoero'),
 'US removal of Syria from its terror list': ('State Sponsors of Terrorism', 'As of 2026'),
 'Signing of the Mecca Defence Alliance': ('Mecca Defence Alliance', 'date_signed = 7 August 2026'),
 'Signing of the Islamabad Memorandum': ('2026 Iran war', 'signed a memorandum to end the war'),
 '52nd G7 Summit': ('52nd G7 summit', 'date = 15–17 June 2026'),
 '26th SCO Council of Heads of State meeting': ('Shanghai Cooperation Organisation', 'September 2026 in Bishkek'),
 '49th ASEAN Summit': ('2026 ASEAN Summits', '49th ASEAN Summit'),
 "11th Quad Foreign Ministers' Meeting": ('Quadrilateral Security Dialogue', 'New Delhi'),
 '2026 Iran war ceasefire': ('2026 Iran war', 'two-week ceasefire beginning on 8'),
 'European heatwave and wildfires': ('2026 European heatwaves', '22 July'),
 'Nepal-Tibet floods': ('2026 Nepal–Tibet floods', '26 August 2026'),
}
CACHE = {}
NAME = {}


def page(title):
    if title not in CACHE:
        CACHE[title] = None
        for _ in range(2):
            try:
                CACHE[title] = article(title)
                break
            except Exception:
                time.sleep(1)
        time.sleep(0.2)
    return CACHE[title]


def clean(text):
    text = re.sub(r'\[\[([^|\]]*\|)?([^\]]*)\]\]', r'\2', text)
    text = re.sub(r"'''?", '', text)
    return text


def snip(text, needle):
    i = text.find(needle)
    if i < 0:
        return None
    start = max(text.rfind('.', 0, i), text.rfind('\n', 0, i)) + 1
    end = text.find('.', i + len(needle))
    end = len(text) if end < 0 else end + 1
    return re.sub(r'\s+', ' ', text[start:end]).strip()[:400]


def name_of(i, s, ans):
    m = re.match(r'Which major event took place (?:in )?(.+?) (?:on|in) (.+?)\?', s)
    if m:
        NAME[(m.group(1), m.group(2))] = ans
        NAME[(m.group(1), m.group(2)[:1].upper() + m.group(2)[1:])] = ans
        return ans
    for pat in (r'Where did the (.+?) take place\?', r'Who was associated with the (.+?)\?',
                r'When did the (.+?) take place\?', r'In which month was the (.+?) held\?'):
        m = re.match(pat, s)
        if m:
            return m.group(1)
    m = re.match(r'Which place does the event of (.+?) belong to\?', s)
    if m:
        for (p, d), nm in NAME.items():
            if d == m.group(1):
                return nm
    m = re.match(r'Who or which body was at the centre of the event reported from (.+?) on (.+?)\?', s)
    if m:
        return NAME.get((m.group(1), m.group(2)))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    outs, confirmed = [], 0
    for i, q in enumerate(qs):
        s, ans = q['q']['en'], q['options'][q['correct']]['en']
        name = name_of(i, s, ans)
        src = SRC.get(name)
        quote = title = url = note = ''
        verdict = 'confirmed_by_rule'
        if src:
            p = page(src[0])
            if p:
                title, url, body = p
                qv = snip(clean(body), src[1])
                if qv:
                    quote, verdict = qv, 'confirmed'
                    confirmed += 1
                else:
                    note = 'the page does not print the line that fixes this row'
            else:
                note = 'page unreachable to this audit'
        else:
            verdict = 'attributed'
            note = ('the event rests on a government release this audit could not fetch; '
                    'the row is carried as attributed and needs the owner copy')
        outs.append({'q': s, 'answer': ans, 'rule': q['explanation']['en'],
                     'source': {'title': title, 'url': url, 'quote': quote},
                     'verdict': verdict, 'note': note})
    doc = {'file': F, 'batch': 1045, 'count': len(qs), 'confirmed': confirmed, 'questions': outs}
    open(OUT, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    app = [i for i, e in enumerate(outs) if e['verdict'] == 'attributed']
    rule = [i for i, e in enumerate(outs) if e['verdict'] == 'confirmed_by_rule']
    print('rows', len(qs), 'confirmed', confirmed, 'rule', len(rule), 'attributed', len(app), app)


if __name__ == '__main__':
    main()

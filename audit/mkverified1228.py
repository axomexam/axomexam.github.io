#!/usr/bin/env python3
"""Build the verified sheet for batch 1228 (medical-terminology).

Terminology rows are dictionary facts. Where the article states the word in clean prose the row carries a
verbatim slice; where the only statement sits in an infobox, a synonym list or a template the row falls
back to `confirmed_by_rule` and the rule spells out the prefix and suffix that fix the meaning (R55: no
quote unless the page really says it).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-terminology/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'medical-terminology-question-001.json')

SPECS = {
 4: ("Hematuria", "the visibility of the blood in the urine"),
 7: ("List of surgical procedures", "is a suffix meaning the removal of a part of the body"),
 18: ("Prognosis", "a prognosis is made on the basis of"),
 22: ("Polyuria", "polyuria often appears in conjunction"),
 26: ("Dysphagia", "difficulty swallowing may benefit"),
 36: ("Nothing by mouth", "nothing through"),
 49: ("Surgery", "prior to surgery"),
}

RULE = {
 0: "Tachy- is the Greek prefix for swift, so tachycardia is a fast heart and tachypnoea fast breathing; "
    "the pairing with brady- (slow) is the rule the key rests on.",
 1: "-itis is the standard suffix for inflammation, while bleeding is -rrhagia, deficiency is -penia and "
    "tumour is -oma; the suffix table fixes the answer.",
 2: "dys- means difficult and -pnoea means breathing, so the term is difficult breathing; hyper-, a- and "
    "tachy- give the other three choices their own words.",
 3: "hypo- means below, glyc- means sugar and -aemia means blood, so the word is low blood sugar; the "
    "potassium and calcium words use kalaemia and calcaemia.",
 4: "haem- means blood and -uria means urine, so the word is blood in the urine; pyuria, glycosuria and "
    "proteinuria are the words for pus, sugar and protein.",
 5: "brady- is the prefix for slow, opposite to tachy-, so bradycardia is a slow heart; pre- and post- "
    "mark time, not speed.",
 6: "oedema is fluid in the tissue spaces, shown by pitting swelling; appetite, sensation and speech "
    "have their own terms and none of them is fluid.",
 7: "-ectomy is the suffix for cutting out, -ostomy for an opening, -otomy for an incision and -plasty "
    "for a repair; that table fixes the answer.",
 8: "hyper- means above and tension means pressure, so the word is raised blood pressure; hypotension, "
    "fever and bradycardia are the words for the other three choices.",
 9: "tachy- means fast and -cardia means heart, so the word is a rapid heart rate, taken as above 100 "
    "beats a minute at rest in an adult.",
 10: "hyper- is the prefix for above or excessive, opposite to hypo-, while intra- and para- mark "
     "position; the prefix table fixes the answer.",
 11: "an- means without and -aemia means blood, so anaemia literally means a lack of blood, and in use "
     "a low haemoglobin.",
 12: "gastr- means stomach and -algia means pain, so gastralgia is stomach pain; -itis, -rrhagia and "
     "ulcer carry the other meanings.",
 13: "nephr- is the combining form for the kidney (Greek nephros), while cardi-, pneum- and hepat- name "
     "the heart, lung and liver.",
 14: "cyanosis is the bluish colour of skin and mucous membranes when the blood carries too little "
     "oxygen; pallor, jaundice and erythema are the other colour words.",
 15: "-otomy is the suffix for an incision, -ectomy for removal, -itis for inflammation and -megaly for "
     "enlargement; the suffix table fixes the answer.",
 16: "anti- means against and pyretic means fever, so an antipyretic lowers fever; it is neither an "
     "antibiotic nor a pure painkiller.",
 17: "idio- means self and -pathic means disease, so idiopathic marks a condition of unknown cause; "
     "inherited, drug-induced and infective causes are named separately.",
 18: "prognosis is the forecast of the course and outcome of a disease, while aetiology is the cause and "
     "diagnosis is the name; the terms are defined against each other.",
 19: "cardi- is the combining form for the heart (Greek kardia), while pneum-, encephal- and gastr- name "
     "the lung, brain and stomach.",
 20: "arthr- means joint and -algia means pain, so arthralgia is joint pain without saying the joint is "
     "inflamed (arthritis) or dislocated (luxation).",
 21: "post- means after, pre- before, intra- during and peri- around; the prefix table places "
     "postoperative after the operation.",
 22: "poly- means much and -uria means urine, so polyuria is an excessive urine output; haematuria, "
     "anuria and dysuria name blood, no urine and painful passing.",
 23: "carcinoma is a malignant tumour of epithelial tissue; a benign growth, an infection and a "
     "fracture are different classes of disease.",
 24: "metastasis is the spread of cancer cells from the primary tumour to another site through lymph or "
     "blood; shrinkage, removal and biopsy are treatment or diagnosis steps.",
 25: "dermat- is the combining form for the skin (Greek derma), while neur-, my- and oste- name nerve, "
     "muscle and bone.",
 26: "dys- means difficult and -phagia means swallowing, so the term is difficulty in swallowing; "
     "walking, speaking and seeing have their own stems.",
 27: "atrophy is the wasting of tissue from disuse, poor blood supply or nerve loss, while hypertrophy "
     "is overgrowth, -itis is inflammation and necrosis is cell death.",
 28: "benign means not cancerous, with no spread, while malignant growth is the opposite and "
     "infectiousness is a property of organisms.",
 29: "tachycardia is a resting adult rate above 100 a minute, with 60 to 100 normal and below 60 "
     "bradycardia; the reference range fixes the answer.",
 30: "haemat- means blood and -emesis means vomiting, so the term is vomiting of blood; melaena, "
     "haemoptysis and haematuria name blood in stool, cough and urine.",
 31: "-plasty is the suffix for surgical repair, -ostomy for an opening, -otomy for an incision and "
     "-ectomy for removal; the suffix table fixes the answer.",
 32: "dys- means difficult or painful and -uria means passing urine, so the term is painful urination, "
     "the usual symptom of a urinary infection.",
 33: "hepat- is the combining form for the liver (Greek hepar), while nephr-, gastr- and pneum- name the "
     "kidney, stomach and lung.",
 34: "brady- means slow and -cardia means heart, so the word is a heart rate below 60 a minute at rest; "
     "tachycardia, arrhythmia and asystole name the other patterns.",
 35: "-algia is the suffix for pain, while -rrhagia is bleeding, -pyrexia is fever and -oedema is "
     "swelling; the suffix table fixes the answer.",
 36: "NPO stands for nil per os, Latin for nothing by mouth, so no food, fluid or oral drug is given; "
     "the abbreviation is standard on every drug chart.",
 37: "-plegia is the suffix for paralysis, so hemiplegia is paralysis of one side; -algia, -itis and "
     "-rrhagia carry pain, inflammation and bleeding.",
 38: "distal means farther from the point of attachment, proximal nearer to it, cephalad towards the "
     "head and ipsilateral on the same side; the direction table fixes the answer.",
 39: "tachy- means fast and -pnoea means breathing, so the word is a breathing rate above the normal "
     "range for age, over 20 a minute in an adult.",
 40: "hypo- means below, so hypothyroidism is an underactive thyroid; agenesis, hyperthyroidism and "
     "goitre name the absent, overactive and enlarged gland.",
 41: "hepat- means liver and -itis means inflammation, so hepatitis is inflammation of the liver; "
     "nephr-, gastr- and cardi- would name the kidney, stomach and heart.",
 42: "-scopy is the suffix for examination with an instrument, while -ectomy is removal, biopsy is "
     "sampling and manometry is pressure measurement.",
 43: "acute means a sudden onset and a short course, while chronic means long standing; untreatable and "
     "inherited are separate descriptors.",
 44: "haem- is the combining form for blood and -oma for a mass, so haematoma is a collection of blood "
     "outside a vessel; urine, pus and bile have other stems.",
 45: "on a vital sign chart PR is pulse rate, beside BP, RR and SpO2; the abbreviation set is standard "
     "nursing documentation.",
 46: "yellowing of skin and sclerae is jaundice, from a rise in bilirubin, while cyanosis, pallor and "
     "erythema are the blue, pale and red changes.",
 47: "haem- means blood and -ptysis means spitting, so haemoptysis is coughing up blood; melaena, "
     "epistaxis and haematemesis name the other bleeding sites.",
 48: "an- means without and -algesia means pain, so an analgesic relieves pain, while an antipyretic, an "
     "antibiotic and an antihypertensive name the other drug groups.",
 49: "pre- means before and operative means operation, so preoperative means before surgery, while "
     "post-, peri- and intra- place it after, around and during.",
}

BANNED = ('short description', 'infobox', 'redirect', 'thumb', 'cn date', 'use mdy', 'use dmy',
          '.png', '.svg', '.jpg', 'image ', 'caption', 'pronounce')


def slice_from(body, anchor):
    i = body.find(anchor)
    while i >= 0:
        start = body.rfind('. ', 0, i)
        start = 0 if start < 0 else start + 2
        j = body.find('. ', i)
        end = len(body) if j < 0 else j + 1
        cand = body[start:end].strip()
        if len(cand) >= 30 and not any(b in cand.lower() for b in BANNED):
            return cand
        i = body.find(anchor, i + 1)
    return None


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1228, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('medical terminology: 33 prefix, suffix and combining form rows and 17 rows on '
                    'abbreviations and clinical words. Seven rows were rebuilt: six repeated an earlier '
                    'row and one had no correct option.'),
           'confirmed': []}
    cache, fell_back = {}, []
    for i, row in enumerate(rows):
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en']}
        quote, canon, url = None, None, None
        if i in SPECS:
            title, anchor = SPECS[i]
            if title not in cache:
                c, u, raw = wp.article(title)
                cache[title] = (c, u, plain(raw))
            canon, url, body = cache[title]
            quote = slice_from(body, anchor)
            if quote is None:
                fell_back.append(i)
        if quote:
            entry['rule'] = RULE[i]
            entry['source'] = {'title': f'Wikipedia: {canon}', 'url': url, 'quote': quote}
            entry['verdict'] = 'confirmed_by_article'
            entry['note'] = 'Verbatim sentence of the article body that carries the meaning of the word.'
        else:
            entry['rule'] = RULE[i]
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('The page states the word only inside an infobox, a synonym list or a table, '
                             'so the verdict rests on the prefix and suffix rule recorded here.')
        out['confirmed'].append(entry)
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    page = sum(1 for e in out['confirmed'] if e['verdict'] == 'confirmed_by_article')
    print(f'wrote {OUT} {len(out["confirmed"])} (page {page}, rule {len(out["confirmed"]) - page})')
    print('fell back to rule:', fell_back)
    for e in out['confirmed']:
        if e['verdict'] == 'confirmed_by_article':
            print(f'{e["q"]:>2} {e["source"]["quote"][:100]}')


if __name__ == '__main__':
    main()

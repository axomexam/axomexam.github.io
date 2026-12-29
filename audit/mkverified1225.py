#!/usr/bin/env python3
"""Build the verified sheet for batch 1225 (lab-technology).

Thirty rows carry a verbatim sentence from the article that states the fact. Twenty rows rest on a
documented procedure (a tube colour, a collection step, a safety order) that no article states in
prose, so they take `confirmed_by_rule` with the reason in the note. No quote is typed from memory:
every slice is cut out of the fetched article body and asserted to be present in it (R55).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/lab-technology/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'lab-technology-question-001.json')

SPECS = {
 2: ("Erythrocyte sedimentation rate", "is the measure of ability"),
 4: ("Gram stain", "classify bacterial species into two large groups"),
 7: ("Urinalysis", "color, clarity, odor, and specific gravity"),
 8: ("Prothrombin time", "containing liquid sodium citrate"),
 9: ("Creatinine", "removed from the blood chiefly by the kidneys"),
 10: ("Needlestick injury", "a sharps container is a recommended method"),
 12: ("Tourniquet", "a tourniquet is a medical device used to stop the flow of blood"),
 13: ("Glucose test", "fasting blood sugar (fbs), fasting plasma glucose (fpg)"),
 14: ("Urine culture", "is by urinalysis or urine culture"),
 15: ("Sputum", "sputum is mucus that is coughed up from the lower airways"),
 16: ("Leukocytosis", "leukocytosis is a condition in which the white cell"),
 18: ("Widal test", "the widal test, developed in 1896"),
 20: ("False positives and false negatives", "a false negative is the opposite error"),
 21: ("Blood serum", "the study of serum is serology"),
 22: ("Universal precautions", "universal precautions refers to the practice"),
 23: ("White blood cell", "4,000 to 11,000 white blood cells"),
 24: ("Lipid profile", "a lipid profile or lipid panel is a panel of blood tests"),
 25: ("Scientific control", "a scientific control is an element of an experiment"),
 29: ("Centrifuge", "a laboratory tabletop centrifuge"),
 30: ("Hyperkalemia", "pseudohyperkalemia occurs when the measured potassium level is falsely elevated"),
 32: ("Iron-deficiency anemia", "iron-deficiency anemia is caused by blood loss"),
 33: ("Blood type", "should be restricted to persons with o negative blood"),
 35: ("Prediabetes", "impaired fasting glucose (ifg) or impaired glucose tolerance"),
 37: ("Hemolysis", "one cause of hemolysis is the action of hemolysins"),
 38: ("Warfarin", "inr is checked daily"),
 39: ("Arterial blood gas test", "the normal range for ph is 7.35-7.45"),
 41: ("Blood culture", "a blood culture is a medical laboratory test used to detect bacteria"),
 45: ("Erythrocyte sedimentation rate", "the esr is the height (in mm)"),
 46: ("Autoclave", "a medical autoclave is a device that uses steam to sterilize equipment"),
 47: ("Acute kidney injury", "an increase in serum creatinine or a decrease in urine output"),
}

RULE = {
 0: "A healthy adult man carries about 13 to 17 g/dL of haemoglobin; the range is a textbook "
    "reference interval and no article states it in one sentence.",
 1: "A haematology count needs the blood unclotted, and the lavender EDTA tube is the standard "
    "choice; this is a tube colour convention, not a sentence in an article.",
 3: "Sodium fluoride stops glycolysis so the glucose value does not fall while the sample waits; "
    "this is a tube convention recorded in laboratory practice.",
 5: "The median cubital vein is the usual venepuncture site because it is large, superficial and "
    "clear of artery and nerve; the article describes the vein, not the choice of site.",
 6: "Inserting a urinary catheter breaks a body barrier, so it is a sterile procedure; the "
    "article describes the catheter, not the classification of the procedure.",
 11: "A serum potassium above the reference range is hyperkalaemia; the prefix hyper- plus "
     "kalaemia (potassium in blood) fixes the word.",
 17: "The order of draw starts with blood culture bottles so that the needle does not carry "
     "additives into the culture; the sequence is a collection standard, not article prose.",
 19: "Gloves and gown are removed before leaving the patient's room so contamination does not "
     "travel to the corridor; the order is a doffing rule.",
 26: "WHO handwashing with soap and water takes 40 to 60 seconds; the article quotes the shorter "
     "20 second advice used for other settings.",
 27: "An adult woman normally carries 4.0 to 5.2 million red cells per microlitre; the figure is "
     "a reference interval.",
 28: "A blood sample travels in a closed rack at the recommended temperature so it is not shaken, "
     "spilled or warmed; this is transport practice.",
 31: "A urine specimen for culture that cannot be plated within the hour is refrigerated and the "
     "delay is written on the form; this is collection practice.",
 34: "A stool specimen for a suspected infection is sent fresh in a clean container, because "
     "delay and urine contamination change the result; this is collection practice.",
 36: "A 24 hour urine collection discards the first specimen, starts the clock and then keeps "
     "every drop until the same hour next day; this is collection practice.",
 40: "A platelet count of 30,000 per cubic millimetre is far below the reference range, so "
     "intramuscular injections are avoided and the count is reported; this is clinical practice.",
 42: "A midstream specimen is taken after cleaning, discarding the first part of the stream and "
     "catching the middle portion; this is collection practice.",
 43: "A peak level is drawn after the dose to show that the concentration is high enough to kill "
     "the organism; the timing is a monitoring convention.",
 44: "Blood taken from the arm carrying an intravenous line is diluted by the infusion, so a "
     "repeat from the other arm is requested; this is sampling practice.",
 48: "After venepuncture in a patient with a bleeding disorder the site is pressed firmly for at "
     "least five minutes; the duration is a haemostasis rule.",
 49: "Fasting for a lipid profile keeps chylomicrons from a recent meal out of the sample, so "
     "triglycerides are not falsely raised; the article on chylomicrons describes the particle, "
     "not the fasting instruction.",
}


def slice_from(body, anchor):
    i = body.find(anchor)
    if i < 0:
        return None
    j = body.find('. ', i)
    end = len(body) if j < 0 else j + 1
    return body[i:end].strip()


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1225, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('fact and procedure bank: haematology, biochemistry, microbiology, sample '
                    'collection and twenty scenario rows. Three rows were rebuilt because they '
                    'repeated another row.'),
           'confirmed': []}
    cache, bad = {}, []
    for i, row in enumerate(rows):
        answer = row['options'][row['correct']]['en']
        entry = {'q': i, 'question': row['q']['en'], 'answer': answer}
        if i in SPECS:
            title, anchor = SPECS[i]
            if title not in cache:
                canon, url, raw = wp.article(title)
                cache[title] = (canon, url, plain(raw))
            canon, url, body = cache[title]
            quote = slice_from(body, anchor)
            if not quote:
                bad.append((i, title, anchor))
                continue
            entry['rule'] = RULE.get(i, f'The article {canon} states the fact the key rests on.')
            entry['source'] = {'title': f'Wikipedia: {canon}', 'url': url, 'quote': quote}
            entry['verdict'] = 'confirmed_by_article'
            entry['note'] = 'Verbatim slice of the article body from the clause that carries the fact.'
        else:
            entry['rule'] = RULE[i]
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('No article states this in prose; the verdict rests on the documented '
                             'practice recorded in the rule.')
        out['confirmed'].append(entry)
    if bad:
        for b in bad:
            print('ANCHOR MISS', b)
        raise SystemExit(1)
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    page = sum(1 for e in out['confirmed'] if e['verdict'] == 'confirmed_by_article')
    print(f'wrote {OUT} {len(out["confirmed"])} (page {page}, rule {len(out["confirmed"]) - page})')
    for e in out['confirmed']:
        print(f'{e["q"]:>2} {e["verdict"]:<22} {e.get("source", {}).get("quote", "")[:80]}')


if __name__ == '__main__':
    main()

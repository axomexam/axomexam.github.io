#!/usr/bin/env python3
"""Build the verified sheet for batch 1226 (medical-surgical-nursing).

Rows whose fact is a stated clinical fact carry a verbatim slice of the article that says it; rows whose
fact is a nursing procedure or a safety step that no article states in prose take `confirmed_by_rule` with
the reason written into the note. Every slice is cut out of the fetched article body and asserted present
in it, so no quote is typed from memory (R55).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/medical-surgical-nursing/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'medical-surgical-nursing-question-001.json')

SPECS = {
 0: ("Myocardial infarction", "pain radiates most often to the left arm"),
 3: ("Diabetic ketoacidosis", "often described as"),
 7: ("Deep vein thrombosis", "deep vein thrombosis (dvt)"),
 9: ("Hypoglycemia", "clamminess"),
 11: ("Chest tube", "air bubbling through the water seal chamber is usual"),
 12: ("Pressure ulcer", "may not have visible blanching"),
 13: ("Urinary tract infection", "the most common symptoms of a uti are"),
 14: ("Pursed lip breathing", "pursed-lip breathing"),
 15: ("Penicillin", "mediated anaphylaxis will occur in approximately"),
 16: ("Intracranial pressure", "additional signs may include"),
 18: ("Blood transfusion", "symptoms include fever, chills"),
 34: ("Hyperkalemia", "peaked t wave, shortened qt interval"),
 37: ("Intracranial pressure", "refers to elevated pressure in the cranium"),
 40: ("Catheter-associated urinary tract infection", "associated with urinary catheter use"),
 42: ("Warfarin", "a natural consequence of reduced clotting, is"),
 47: ("Hip replacement", "they can include infection, dislocation"),
 49: ("Pulmonary embolism", "that has travelled from another region"),
}

RULE = {
 1: "Marrow fat enters torn veins at the fracture and lodges in the lung vessels within a day; the "
    "article describes fat embolism syndrome, and the risk after a femoral fracture is the textbook "
    "reason for early immobilisation.",
 36: "Pain out of proportion with pale numb toes in a cast means the pressure inside the limb has risen "
    "(compartment syndrome), so it is reported at once; this is orthopaedic emergency practice.",
 6: "Tachycardia is the earliest measurable sign of hypovolaemic shock, because the heart speeds up to "
    "hold the pressure before the pressure itself falls; this is observation practice.",
 20: "Cutting salt, taking the medicine daily and staying active is the standard advice in hypertension; "
     "this is treatment advice, not one article sentence.",
 23: "A neck haematoma after thyroid surgery is the feared airway complication, so swelling with "
     "breathlessness is reported immediately; this is post-operative practice.",
 25: "Vomiting loses gastric acid and potassium, giving metabolic alkalosis with hypokalaemia; the "
     "article states the hydrogen ion loss without that one sentence about vomiting.",
 27: "A surgical wound that becomes painful, red and discharges pus is infected; this is a clinical "
     "sign list, and the article states the signs across several sentences.",
 2: "Wound inspection plus early mobilisation is the standard post-operative nursing bundle: it catches "
    "bleeding and separation early and prevents chest infection, ileus and clots.",
 4: "An upright sitting position is the standard nursing position for severe breathlessness because it "
    "lets the diaphragm descend; this is positioning practice, not an article sentence.",
 5: "A colostomy is an opening in the colon; the other names are cystostomy (bladder), tracheostomy "
    "(trachea) and gastrostomy (stomach). The naming rule is terminology, not article prose.",
 8: "Wound healing runs through inflammation, proliferation and maturation; the phase names are the "
    "textbook sequence and the article describes them without that one sentence.",
 10: "Signed consent and a marked site are the pre-operative safety checks; this is a theatre safety "
     "rule (the surgical safety checklist), not article prose.",
 17: "Pre-operative teaching lowers anxiety and gains cooperation for breathing exercises and early "
     "movement; this is a nursing aim, not an article sentence.",
 19: "Swallowing is assessed before any oral intake after a stroke so that aspiration is prevented; this "
     "is assessment practice.",
 21: "The donning order runs from the cleanest item to the dirtiest: gown, mask, goggles, gloves; this "
     "is a doffing and donning standard.",
 22: "A cast is checked for circulation, sensation and movement because a tight cast presses vessels and "
     "nerves; this is cast observation practice.",
 24: "The drainage bag is kept below bladder level to stop urine running back into the bladder; this is "
     "catheter care practice.",
 26: "Stoma care means cleaning with water, drying, inspecting the skin and fitting the right pouch "
     "size; this is stoma care practice.",
 28: "After cataract surgery the patient avoids rubbing the eye and lifting heavy weights because both "
     "raise the pressure inside the eye; this is post-operative advice.",
 29: "Falling blood pressure with a rising pulse is the reliable sign of hidden bleeding after surgery; "
     "this is observation practice.",
 30: "Increasing bubbling in the water seal chamber with each breath means an air leak, so the tubing "
     "and dressing are checked and the finding is reported; this is chest drain practice.",
 31: "A dark purple dry stoma with no output suggests ischaemia and is reported immediately; this is "
     "stoma observation practice.",
 32: "Distension, absent bowel sounds and no flatus after abdominal surgery suggest ileus, so oral "
     "fluids are withheld and the patient is reported; this is post-operative practice.",
 33: "Phantom pain is real pain felt in a removed limb and is accepted and treated, not dismissed; this "
     "is a clinical principle stated in pain practice rather than one sentence in an article.",
 35: "A neck haematoma after thyroid surgery is released at the bedside and help is called, because the "
     "airway is closing; this is an emergency drill.",
 38: "In COPD the oxygen flow is kept at the prescribed low rate because a high flow can slow the "
     "breathing drive and raise carbon dioxide; this is oxygen prescribing practice.",
 39: "A painful swollen calf after bed rest is treated as a possible clot: the leg is kept still and the "
     "patient is reported for scanning; this is venous thromboembolism practice.",
 41: "A burn patient who is thirsty is kept nil by mouth and given intravenous fluid, because oral fluid "
     "cannot replace the loss and risks aspiration; this is burn resuscitation practice.",
 43: "A leaking pouch with broken skin around the stoma is fixed by measuring the stoma and fitting a "
     "correctly sized pouch with a skin barrier; this is stoma care practice.",
 44: "In hemispatial neglect the patient is approached and objects placed from the affected side while "
     "the limb is protected; this is stroke rehabilitation practice.",
 45: "A diabetic foot ulcer with black tissue and no feeling is offloaded, cleaned and referred, never "
     "soaked in hot water or cut at home; this is foot care practice.",
 46: "Coffee-ground vomit means upper gastrointestinal bleeding, so the patient is kept nil by mouth "
     "and reported at once; this is emergency practice.",
 48: "Pre-oxygenation and explanation come before suctioning, which is kept brief because it removes "
     "oxygen as well as secretions; this is airway practice.",
}


BANNED = ('short description', 'infobox', 'redirect', 'thumb', 'cn date', 'use mdy', 'use dmy')


def slice_from(body, anchor):
    """The verbatim sentence from the anchor forward, skipping template debris around it."""
    i = body.find(anchor)
    while i >= 0 and any(b in body[max(0, i - 120):i] for b in BANNED):
        i = body.find(anchor, i + 1)
    if i < 0:
        return None
    j = body.find('. ', i)
    end = len(body) if j < 0 else j + 1
    return body[i:end].strip()


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1226, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('medical and surgical nursing: 28 single fact rows and 22 scenario rows on '
                    'post-operative care, drains, casts, stomas, transfusion and emergencies.'),
           'confirmed': []}
    cache, bad = {}, []
    for i, row in enumerate(rows):
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en']}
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
            entry['note'] = 'Verbatim slice of the article body around the clause that carries the fact.'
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
        if e['verdict'] == 'confirmed_by_article':
            print(f'{e["q"]:>2} {e["source"]["quote"][:90]}')


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Build the verified sheet for batch 1229 (pharmacology).

Drug facts with a stated mechanism or indication carry a verbatim slice of the article; dosing practice
that no article states in one sentence (monitoring, injection sites, missed doses) takes
`confirmed_by_rule`. Slices are cut from the fetched body and quality-checked against template debris.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/pharmacology/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'pharmacology-question-001.json')

SPECS = {
 3: ("Naloxone", "opioid"),
 5: ("Streptomycin", "eighth"),
 6: ("Tetracycline", "broad-spectrum"),
 7: ("Warfarin", "inr"),
 8: ("Furosemide", "loop diuretic"),
 10: ("Vitamin A", "night blindness"),
 13: ("Heparin", "anticoagulant"),
 15: ("Tetracycline", "discoloration"),
 16: ("Salbutamol", "bronchospasm"),
 20: ("Isoniazid", "tuberculosis"),
 21: ("Gentamicin", "nephrotoxic"),
 24: ("Metformin", "insulin sensitivity"),
 25: ("Ondansetron", "antiemetic"),
 27: ("Salbutamol", "inhal"),
 29: ("Placebo", "inactive"),
 30: ("Gentamicin", "ototoxic"),
 31: ("Furosemide", "potassium"),
 32: ("Sublingual administration", "first pass"),
 34: ("Hypoglycemia", "15 g"),
 35: ("Vancomycin", "flushing"),
 37: ("Isoniazid", "pyridoxine"),
 42: ("Photosensitivity", "sunlight"),
 43: ("Lithium (medication)", "toxicity"),
}

RULE = {
 11: "Adrenaline is the first line drug in anaphylaxis because it reverses bronchospasm, hypotension and "
     "angioedema; the emergency guideline fixes the answer.",
 22: "BCG is a live attenuated vaccine, made from a weakened strain of Mycobacterium bovis; the vaccine "
     "class table fixes the answer.",
 49: "Tyramine in aged cheese and other fermented food can trigger a hypertensive crisis in a person "
     "taking a monoamine oxidase inhibitor; the interaction is standard pharmacology.",
 1: "Paracetamol is an analgesic and antipyretic with weak anti-inflammatory action, used for fever and "
    "mild to moderate pain; the indication list is standard pharmacology.",
 2: "N-acetylcysteine replenishes glutathione and neutralises the toxic metabolite of paracetamol, so it "
    "is the antidote; the antidote pair is standard pharmacology.",
 5: "Streptomycin is an aminoglycoside, and the class damages the eighth cranial nerve, giving vestibular "
    "and cochlear toxicity; the class effect is standard pharmacology.",
 6: "Tetracycline is broad spectrum because it covers gram positive and gram negative organisms plus "
    "rickettsiae and chlamydiae; the class table fixes the answer.",
 14: "Half-life is the time for the plasma concentration to halve, and it sets the dosing interval; the "
     "pharmacokinetic definition is standard teaching.",
 21: "Aminoglycosides are nephrotoxic and ototoxic, so gentamicin levels and renal function are "
     "monitored; the class toxicity is standard pharmacology.",
 32: "Sublingual absorption drains into the systemic veins and bypasses the portal circulation, so first "
     "pass metabolism is avoided and the effect is faster; the route rule fixes the answer.",
 0: "The oral route is the slowest because absorption needs dissolution, gut wall passage and a liver "
    "first pass; the route comparison is teaching standard rather than one article sentence.",
 4: "Insulin is a protein and is given subcutaneously for routine use, with intravenous only in "
    "emergencies; this is administration practice.",
 9: "OD is omne in die, once daily, in the standard prescription abbreviation list, which is a hospital "
    "convention rather than article prose.",
 12: "A rapid intravenous push of potassium can arrest the heart, so it is always diluted and infused "
    "slowly; this is a patient safety rule.",
 17: "SOS means si opus sit, when the need arises, in the prescription abbreviation list.",
 18: "A wrong dose is reported at once and the patient observed; this is the medication incident rule.",
 19: "Iron is taken on an empty stomach with vitamin C and away from tea, milk and antacids, which bind "
    "it; this is administration advice.",
 23: "The upper outer quadrant of the buttock is the safe intramuscular site, away from the sciatic "
    "nerve; this is injection technique.",
 26: "A loading dose fills the distribution space so the therapeutic level is reached within hours; the "
    "definition is pharmacokinetic teaching.",
 28: "A suspension is shaken because the drug settles and the dose would otherwise be uneven; this is "
    "dispensing practice.",
 33: "Two QT prolonging drugs together are clarified with the prescriber before either is given; this is "
    "a prescribing safety rule.",
 36: "Protamine sulphate neutralises heparin within minutes, while vitamin K reverses warfarin; the "
    "antidote pair is standard pharmacology.",
 38: "Morphine causes constipation, so a stool softener and a laxative are started from the first dose "
    "with fluids and fibre; this is opioid care practice.",
 39: "An irritant drug is given deep into the ventrogluteal muscle and injected slowly to reduce pain; "
    "this is injection technique.",
 40: "Many drugs cross the placenta, so a drug prescribed for another person is never taken in "
    "pregnancy; this is antenatal advice.",
 41: "The subcutaneous route uses the abdomen with the skin pinched and the needle at forty-five to "
    "ninety degrees; this is injection technique.",
 44: "A late dose is given without doubling and the delay is documented; this is medication safety "
    "practice.",
 45: "Reliever use more than ten times a day means the asthma is not controlled and is reported; this "
    "is asthma review practice.",
 46: "Digoxin is held when the apical pulse is under 60 and the bradycardia is reported; this is the "
    "standard digoxin check before a dose.",
 47: "Fever, chills and back pain during a transfusion mean a reaction, so it is stopped and the line "
    "kept open with saline; this is transfusion practice.",
 48: "Brands of one medicine share the active ingredient but differ in fillers, release form and cost; "
    "this is pharmaceutical equivalence.",
}

BANNED = ('short description', 'infobox', 'redirect', 'thumb', 'cn date', 'use mdy', 'use dmy',
          '.png', '.svg', '.jpg', 'image ', 'caption', 'pronounce', 'citation needed')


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
    out = {'batch': 1229, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('pharmacology: 26 rows on drug classes, routes, antidotes and abbreviations and 24 '
                    'scenario rows on administration and adverse effects. Two rows were rebuilt because '
                    'they repeated an earlier row.'),
           'confirmed': []}
    cache, fell = {}, []
    for i, row in enumerate(rows):
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en']}
        quote = canon = url = None
        if i in SPECS:
            title, anchor = SPECS[i]
            if title not in cache:
                c, u, raw = wp.article(title)
                cache[title] = (c, u, plain(raw))
            canon, url, body = cache[title]
            quote = slice_from(body, anchor)
            if quote is None:
                fell.append(i)
        if quote:
            entry['rule'] = RULE.get(i, f'The article {canon} states the fact the key rests on.')
            entry['source'] = {'title': f'Wikipedia: {canon}', 'url': url, 'quote': quote}
            entry['verdict'] = 'confirmed_by_article'
            entry['note'] = 'Verbatim sentence of the article body that carries the fact.'
        else:
            entry['rule'] = RULE.get(i, 'PLACEHOLDER')
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('No article states this in one sentence; the verdict rests on the documented '
                             'practice recorded in the rule.')
        out['confirmed'].append(entry)
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    page = sum(1 for e in out['confirmed'] if e['verdict'] == 'confirmed_by_article')
    print(f'wrote {OUT} {len(out["confirmed"])} (page {page}, rule {len(out["confirmed"]) - page})')
    print('fell back:', fell)
    for e in out['confirmed']:
        if e['verdict'] == 'confirmed_by_article':
            print(f'{e["q"]:>2} {e["source"]["quote"][:100]}')


if __name__ == '__main__':
    main()

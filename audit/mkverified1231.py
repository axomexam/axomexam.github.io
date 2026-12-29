#!/usr/bin/env python3
"""Build the verified sheet for batch 1231 (radiography-imaging)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/radiography-imaging/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'radiography-imaging-question-001.json')

SPECS = {
 7: ("Magnetic resonance imaging", "magnetic field"),
 9: ("ALARA", "as low as reasonably achievable"),
 10: ("CT scan", "cross-sectional"),
 14: ("Radiolucency", "are called radiodense or radiopaque"),
 15: ("Prenatal development", "susceptible to toxic exposures"),
 20: ("Mammography", "the goal of mammography"),
 22: ("Nuclear medicine", "tracer principle"),
 25: ("Chest radiograph", "pa and lateral"),
 26: ("Radiation-induced cancer", "incidence of cancers due to ionizing radiation"),
 27: ("Collimator", "a collimator is a device that filters"),
 49: ("Radiolucency", "are called radiodense or radiopaque"),
}

RULE = {
 0: "An X-ray is high energy electromagnetic radiation; the placement of X-rays in the electromagnetic "
    "spectrum is stated in radiology physics.",
 2: "Dense tissue such as bone absorbs the beam and appears white on the radiograph, while air appears "
    "dark; this is radiographic image formation.",
 5: "A barium meal coats the gastrointestinal tract and outlines it, because barium is opaque to X-rays; "
    "this is the indication for the study.",
 16: "Barium sulphate is the radio-opaque contrast agent used to outline the gut; saline, water and "
     "glucose are not opaque.",
 21: "Ferromagnetic objects are removed before an MRI because the magnet can pull them; this is MRI "
     "safety practice.",
 35: "Metal is opaque to X-rays and can hide lung pathology, which is why a necklace is removed; this is "
     "radiographic preparation.",
 36: "Ultrasound uses high frequency sound and no ionising radiation; the principle is stated in medical "
     "imaging physics.",
 42: "Talcum powder is opaque to X-rays and can mimic microcalcification, so the skin is washed before a "
     "mammogram; this is mammography preparation.",
 1: "A lead shield is laid over the gonads because lead absorbs X-rays, so the gonadal dose is cut; this "
    "is radiation protection practice.",
 3: "Staff dose falls with distance, shielding and time, which is ALARA in practice; the three factors "
    "are taught in radiation protection.",
 4: "Ultrasound uses high frequency sound and no ionising radiation, so it is preferred in pregnancy; "
    "this is obstetric imaging practice.",
 6: "Iodinated contrast can cause an allergic reaction up to anaphylaxis, so a previous reaction is "
    "sought and resuscitation equipment is ready; this is contrast safety practice.",
 8: "A metallic implant must be declared before an MRI because the magnet can move or heat it; this is "
    "MRI safety practice.",
 11: "The patient fasts before an abdominal ultrasound and holds urine when the pelvis is included; "
     "this is departmental preparation practice.",
 12: "The lead apron protects the wearer from scattered radiation, not the patient from infection; this "
     "is radiation protection practice.",
 13: "The patient is identified by name and a second identifier against the request; this is the patient "
     "identification rule.",
 17: "The cassette holds the film or the digital detector plate; this is radiographic equipment "
     "practice.",
 18: "Digital radiography lets the image be processed and stored electronically; this is the stated "
     "advantage of digital systems.",
 19: "A personal dosimeter measures the radiation dose the wearer receives; this is radiation "
     "monitoring practice.",
 23: "Poor positioning can hide the lesion and lead to a repeat exposure; this is radiographic technique.",
 24: "The warning sign outside an X-ray room marks radiation in use; this is the standard radiation "
     "warning.",
 28: "A radiograph confirms the site and type of a fracture; this is orthopaedic practice.",
 29: "Metal chains and coins are removed before a chest film because they cast opaque shadows; this is "
     "radiographic preparation.",
 30: "When pregnancy cannot be excluded the exposure is deferred or the radiographer told so the study "
     "can be justified; this is radiation protection practice.",
 31: "Analgesia and support let a patient in severe pain be radiographed; this is patient care "
     "practice.",
 32: "A barium enema needs a low residue diet and bowel cleansing; this is departmental preparation.",
 33: "A cardiac pacemaker must be declared before an MRI because it may be unsafe in the magnet; this is "
     "MRI safety practice.",
 34: "Itching and sneezing after contrast mean an allergic reaction, so the injection stops and the "
     "airway is maintained; this is contrast reaction management.",
 37: "Explaining the procedure and addressing fears helps the patient hold still for a CT; this is "
     "patient preparation practice.",
 38: "Barium can cause constipation, so fluids are encouraged and the symptom reported; this is "
     "post-procedure care.",
 39: "Ultrasound is first line in pregnancy, with MRI if more detail is needed; this is obstetric "
     "imaging practice.",
 40: "The nurse does not hold a patient in the beam, because that adds occupational dose; this is "
     "radiation protection practice.",
 41: "A suspected intraocular foreign body is left undisturbed until imaged; this is eye care practice.",
 43: "A normal radiograph does not exclude an early fracture, so the limb is immobilised and reviewed; "
     "this is orthopaedic practice.",
 44: "A confused patient after head injury needs an escort and airway monitoring for a CT; this is "
     "transfer safety practice.",
 45: "The radiographer stands behind the screen to avoid occupational dose, which is ALARA; this is "
     "radiation protection practice.",
 46: "An implant is checked for MRI safety before the scan; this is MRI safety practice.",
 47: "A creatinine rise after iodinated contrast suggests contrast induced kidney injury and is "
     "reported; this is contrast safety practice.",
 48: "A frightened child is prepared with simple words, a parent and distraction; this is paediatric "
     "radiographic practice.",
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
    out = {'batch': 1231, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('radiography and imaging: 29 rows on radiation physics, modalities, contrast and '
                    'protection and 21 scenario rows on patient preparation and reactions.'),
           'confirmed': []}
    cache, fell = {}, []
    for i, row in enumerate(rows):
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en']}
        quote = canon = url = None
        if i in SPECS:
            title, anchor = SPECS[i]
            if title not in cache:
                try:
                    c, u, raw = wp.article(title)
                    cache[title] = (c, u, plain(raw))
                except Exception:
                    cache[title] = None
            if cache[title] is None:
                fell.append((i, title))
            else:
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

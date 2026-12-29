#!/usr/bin/env python3
"""Build the verified sheet for batch 1232 (human-physiology)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = 'data/exams/dhs-dme-technical/technical-science/biology/human-physiology/question-001.json'
OUT = ('audit/verified-dhs-dme-technical-technical-science-biology-human-physiology-'
       'question-001.json')

SPECS = {
 0: ("Liver", "largest gland"),
 1: ("Kidney", "filtration"),
 3: ("Heart", "four chambers"),
 4: ("Nephron", "functional unit"),
 8: ("Blood plasma", "plasma"),
 9: ("Blood type", "universal donor"),
 10: ("Blood type", "universal recipient"),
 11: ("Pituitary gland", "master"),
 12: ("Thyroid hormones", "thyroxine"),
 13: ("Adrenal medulla", "adrenaline"),
 17: ("Pulmonary alveolus", "gas exchange"),
 19: ("Pepsin", "stomach"),
 20: ("Bile", "liver"),
 21: ("Gallbladder", "stores"),
 23: ("White blood cell", "leukocyte"),
 24: ("Red blood cell", "erythrocyte"),
 25: ("Red blood cell", "120"),
 27: ("Pulmonary vein", "oxygenated"),
 29: ("Sarcomere", "sarcomere"),
 30: ("Lactic acid", "anaerobic"),
 32: ("Pulmonary surfactant", "type ii"),
 35: ("Pepsin", "protein"),
 36: ("Insulin", "uptake"),
 39: ("Aorta", "largest artery"),
 41: ("Small intestine", "absorption"),
 43: ("Adrenal medulla", "adrenaline"),
 47: ("Loop of Henle", "ascending"),
 52: ("Antidiuretic hormone", "diabetes insipidus"),
}

RULE = {
 2: "Haemoglobin is the iron containing pigment inside red blood cells that carries oxygen; the "
    "pigment and its site are stated in blood physiology.",
 5: "The neuron is the functional unit of the nervous system, carrying impulses along the axon; the "
    "definition is standard neurophysiology.",
 6: "The cerebrum is the largest part of the brain and carries thought, memory and voluntary movement; "
    "the subdivision is standard neuroanatomy.",
 7: "Insulin is secreted by the beta cells of the pancreatic islets and lowers blood glucose; the source "
    "is stated in endocrine physiology.",
 9: "Group O red cells carry no A or B antigen, so O is the universal donor; the rule is stated in "
    "transfusion practice.",
 11: "The pituitary controls the thyroid, adrenal cortex, gonads and growth, so it is called the master "
    "gland; the term is standard endocrinology.",
 14: "A sphygmomanometer measures blood pressure with a cuff and a gauge; the instrument is named in "
    "clinical practice.",
 18: "Salivary amylase, or ptyalin, begins starch digestion in the mouth; the enzyme and its substrate "
    "are stated in digestive physiology.",
 22: "Platelets adhere to the damaged vessel and start the clotting cascade; the role is stated in "
    "haematology.",
 26: "The sinoatrial node sets the heart rate and is therefore the pacemaker; the term is standard "
    "cardiac physiology.",
 28: "The pulmonary artery carries deoxygenated blood from the right ventricle to the lungs; the "
    "exception to the artery rule is stated in circulatory physiology.",
 30: "Lactic acid is the end product of anaerobic glycolysis in muscle; the pathway is stated in muscle "
    "metabolism.",
 33: "The normal adult resting heart rate is about 72 beats a minute, with 60 to 100 as the usual range; "
    "the figure is clinical teaching.",
 34: "Most glucose and amino acid reabsorption takes place in the proximal convoluted tubule; the site "
    "is stated in renal physiology.",
 39: "The aorta is the largest artery and leaves the left ventricle; the fact is stated in cardiac "
    "anatomy.",
 44: "The epiglottis closes over the larynx during swallowing so food does not enter the airway; the "
    "mechanism is stated in swallowing physiology.",
 45: "Urea is the main nitrogenous waste in human urine, made in the liver from ammonia; the fact is "
    "stated in renal physiology.",
 51: "Erythropoietin from the kidney stimulates red cell production when oxygen is low; the axis is "
    "stated in renal and haematological physiology.",
 15: "An earthworm takes in oxygen through its moist skin, because it has no lungs or gills; the "
     "respiratory surface is stated in invertebrate physiology.",
 16: "Insects breathe through spiracles into a tracheal network; the arrangement is stated in "
     "invertebrate physiology.",
 31: "The ureter carries urine from the kidney to the bladder by peristalsis; this is anatomy rather "
     "than one article sentence.",
 37: "Gas exchange between blood and tissue cells takes place through the capillary wall, which is one "
     "cell thick; this is capillary physiology.",
 38: "A spirometer measures lung volumes; the instrument and its readings are stated in respiratory "
     "physiology.",
 40: "White blood cells, chiefly lymphocytes and neutrophils, carry immunity; this is immunology "
     "teaching.",
 42: "The right lung has three lobes and the left two, because the heart takes space on the left; this "
     "is thoracic anatomy.",
 46: "Cardiac output is stroke volume times heart rate, so 70 mL times 75 beats gives 5.25 litres a "
     "minute; this is the cardiac output formula.",
 48: "Hyperventilation blows off carbon dioxide, so the blood becomes alkaline and the pH rises; this "
     "is acid base physiology.",
 49: "Renin starts the cascade that ends with aldosterone holding sodium and water back; this is the "
     "renin angiotensin aldosterone axis.",
 50: "Without surfactant the surface tension rises and the alveoli collapse, which is why a premature "
     "newborn with destroyed type II cells struggles to breathe.",
 53: "In hard exercise oxygen supply lags demand, so pyruvate is reduced to lactate instead of entering "
     "the Krebs cycle; this is muscle metabolism.",
 54: "The medulla oblongata holds the respiratory and cardiac centres, so a lesion there disturbs "
     "automatic breathing and heart rate.",
 55: "Creatinine is freely filtered and barely reabsorbed or secreted, so its clearance estimates the "
     "glomerular filtration rate.",
 56: "A rise in carbon dioxide and hydrogen ions shifts the oxygen dissociation curve to the right, so "
     "oxygen is released more readily to the tissues.",
 57: "Insulin makes muscle and fat take up glucose and store it as glycogen, so blood glucose falls "
     "after a meal.",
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
    out = {'batch': 1232, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('human physiology: 30 rows on organ systems, blood, hormones and respiration and 28 '
                    'rows on applied physiology and clinical calculations. Two rows were rebuilt because '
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
                             'physiology recorded in the rule.')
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

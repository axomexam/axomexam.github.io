#!/usr/bin/env python3
"""Build the verified sheet for batch 1227 (maternal-child-health).

Eighteen rows carry a verbatim slice of the article that states the fact; the other thirty-two rest on a
documented obstetric or paediatric practice that no article states in one sentence, and take
`confirmed_by_rule` with the reason in the note. Every slice is cut from the fetched body (R55).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/maternal-child-health/'
        'question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'maternal-child-health-question-001.json')

SPECS = {
 0: ("Childbirth", "during the first stage"),
 3: ("Breastfeeding", "recommend exclusively breastfeeding for six months"),
 4: ("Postpartum bleeding", "blood loss in excess of 500 ml"),
 5: ("Apgar score", "at one and five minutes after birth"),
 9: ("Childbirth", "third stage"),
 10: ("BCG vaccine", "bcg was given at birth"),
 11: ("Postpartum bleeding", "uterine atony 70%"),
 13: ("Combined oral contraceptive pill", "eliminate ovulation"),
 14: ("Pre-eclampsia", "severe headaches as a sign of pre-eclampsia"),
 16: ("Sudden infant death syndrome", "sleeping position to supine"),
 18: ("Umbilical cord", "normally contains two arteries"),
 20: ("Breastfeeding", "breastfeeding begin within the first hour"),
 21: ("Pre-eclampsia", "protein in the urine"),
 23: ("Apgar score", "pulse (heart rate)"),
 27: ("Neonatal jaundice", "appears after the first 24 hours"),
 28: ("Intrauterine device", "does not protect against sexually transmitted"),
 29: ("Fontanelle", "fontanelle indicates dehydration"),
 47: ("Placenta praevia", "painless, bright red vaginal bleeding"),
}

RULE = {
 1: "A term fetus keeps a baseline heart rate of 120 to 160 beats per minute; the range is a monitoring "
    "standard printed on every cardiotocograph, not one sentence in the article.",
 2: "Colostrum carries immunoglobulin A and white cells, which is why it protects the newborn gut; the "
    "article describes the milk without that one sentence about antibodies.",
 6: "Vaginal bleeding at any stage of pregnancy is a danger sign that is reported the same day; this is "
    "antenatal danger-sign teaching.",
 7: "A newborn is kept warm to prevent hypothermia, which costs glucose and oxygen and can kill; this is "
    "newborn care practice.",
 8: "Vitamin K at birth prevents haemorrhagic disease of the newborn, because stores are low and the "
    "clotting factors are not yet made; this is newborn prophylaxis.",
 12: "A birth weight under 2500 grams is low birth weight whatever the gestation; the cut-off is a WHO "
    "definition used in every growth chart.",
 15: "Weight gain of about 11 to 12 kilograms is expected in pregnancy at a normal body mass index; the "
    "figure is an antenatal reference interval.",
 17: "Gestational diabetes is glucose intolerance first recognised in pregnancy; the definition is "
    "clinical and the article gives it in the infobox rather than in prose.",
 19: "True labour means regular contractions that grow stronger and are not relieved by rest, with "
    "progressive dilatation; this is the clinical definition of labour.",
 22: "Antiretroviral treatment for mother and baby is the measure that cuts mother-to-child HIV "
    "transmission below two per cent; this is programme practice.",
 24: "Complementary feeding begins at six months with mashed family food and a little added oil; this "
    "is infant feeding guidance.",
 25: "Cytotoxic drugs enter breast milk and stop breast feeding; a cold, prematurity and anaemia do not; "
    "this is a drug safety rule.",
 26: "Skilled attendance at every birth with emergency obstetric care is the measure that lowers "
    "maternal mortality most; this is health system evidence, not one article sentence.",
 30: "A gush of watery fluid before labour means the membranes may have ruptured, so the woman is "
    "admitted for a sterile speculum check and monitoring; this is obstetric practice.",
 31: "The Apgar score is built from five signs each scored zero to two, so the arithmetic gives four "
    "for a heart rate of 90 with slow breathing, some flexion, a grimace and a blue body.",
 32: "A boggy uterus with heavy bleeding after delivery is atony, so the uterus is massaged and a "
    "uterotonic is given at once; this is the first step in postpartum haemorrhage care.",
 33: "A pressure of 150 by 100 with proteinuria and a severe headache at 34 weeks is severe "
    "pre-eclampsia and is reported at once; this is obstetric emergency practice.",
 34: "A small term baby who feeds poorly is at risk of hypoglycaemia, so feeds are early and frequent "
    "and the blood glucose is checked; this is newborn care practice.",
 35: "A fetal heart rate falling to 90 after each contraction means distress, so the mother is turned "
    "to the left, given oxygen and the finding is reported; this is intrapartum monitoring practice.",
 36: "The cord stump is kept clean and dry and separates in one to two weeks; pulling, oiling or "
    "covering it tightly invites infection; this is newborn cord care.",
 37: "At 4 cm with contractions every three minutes in a primigravida, labour is established and "
    "delivery is expected within hours; this is progress assessment.",
 38: "Colostrum is already present from mid pregnancy, so the newborn is fed at once rather than "
    "waiting for the breast to feel full; this is lactation physiology applied to advice.",
 39: "A combined pill missed by twelve hours is taken as soon as remembered and the pack continues, "
    "because the pill free interval is what matters; this is contraceptive advice.",
 40: "A child who missed doses resumes the schedule where it stopped, with no restart and no repeat of "
    "doses already given; this is immunisation practice.",
 41: "Reduced fetal movements are assessed the same day with a heart rate check, because they can be "
    "the first sign of fetal compromise; this is antenatal practice.",
 42: "Jaundice in the first day of life is always pathological and is reported at once; this is newborn "
    "assessment practice.",
 43: "Two hours of pushing with no descent means progress has stopped, so the obstetrician is informed; "
    "this is second stage practice.",
 44: "A birth interval of at least 24 months protects maternal iron stores and lowers preterm birth "
    "risk; this is family planning guidance.",
 45: "Severe vomiting with weight loss in early pregnancy needs hydration and electrolyte assessment "
    "before any antiemetic; this is hyperemesis care.",
 46: "Thick meconium is suctioned under direct vision before stimulation, because the first breath can "
    "draw it into the lungs; this is newborn resuscitation practice.",
 48: "Breast feeding is started within the first hour, so the mother is helped to feed before she is "
    "moved rather than given formula or glucose water; this is newborn feeding practice.",
 49: "A breast fed infant who feeds well and passes urine may go several days without stool, so the "
    "mother is reassured; this is normal newborn behaviour.",
}

BANNED = ('short description', 'infobox', 'redirect', 'thumb', 'cn date', 'use mdy', 'use dmy')


def slice_from(body, anchor):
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
    out = {'batch': 1227, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('maternal and child health: 26 single fact rows on labour, the newborn, feeding and '
                    'contraception, and 24 scenario rows. Two rows were rebuilt because the six month '
                    'fact was asked three times.'),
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
            entry['note'] = 'Verbatim slice of the article body from the clause that carries the fact.'
        else:
            entry['rule'] = RULE[i]
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('No article states this in one sentence; the verdict rests on the '
                             'documented practice recorded in the rule.')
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
            print(f'{e["q"]:>2} {e["source"]["quote"][:95]}')


if __name__ == '__main__':
    main()

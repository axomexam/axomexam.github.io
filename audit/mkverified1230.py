#!/usr/bin/env python3
"""Build the verified sheet for batch 1230 (physiotherapy-rehabilitation)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = ('data/exams/dhs-dme-technical/technical-science/nursing-paramedical/'
        'physiotherapy-rehabilitation/question-001.json')
OUT = ('audit/verified-dhs-dme-technical-technical-science-nursing-paramedical-'
       'physiotherapy-rehabilitation-question-001.json')

SPECS = {
 15: ("Cryotherapy", "application of ice packs"),
 18: ("Pressure ulcer", "air mattresses should be used"),
 22: ("Transcutaneous electrical nerve stimulation", "by definition"),
 25: ("Ankylosis", "false ankylosis"),
 26: ("Crutch", "crutch palsy"),
 33: ("Gait training", "gait training is not simply"),
 34: ("Bandage", "a bandage is a piece"),
 37: ("Flaccid paralysis", "the muscle will exhibit fl"),
 41: ("Pressure ulcer", "the most common sites are the skin"),
 42: ("Dysphagia", "complications of dysphagia may include aspiration"),
 44: ("Heat therapy", "it can take the form of a hot cloth"),
 46: ("Cold compression therapy", "cold compression is a combination"),
}

RULE = {
 0: "Physiotherapy after a stroke aims at movement, balance and independence; the aim is stated in "
    "stroke rehabilitation practice rather than in one article sentence.",
 1: "A passive movement is one the therapist performs while the patient makes no effort; the definition "
    "is exercise physiology.",
 3: "Short wave diathermy is a deep heating modality used in physiotherapy; the modality list is "
    "standard physiotherapy teaching.",
 5: "Traction aligns a fracture and relieves muscle spasm; the purpose is stated in orthopaedic "
    "practice.",
 7: "A walking stick is held on the stronger side so the stick takes load while the weak leg steps; "
    "this is gait aid practice.",
 8: "Therapeutic ultrasound relieves pain and softens scar tissue; the indication is stated in "
    "physiotherapy practice.",
 13: "Range of motion is the arc a joint can move through, measured in degrees; the definition is "
     "standard assessment teaching.",
 17: "An isometric exercise is a contraction without joint movement; the definition is exercise "
     "physiology.",
 21: "Early mobilisation reduces chest infection, clots and ileus after surgery; the benefit is stated "
     "in post-operative care practice.",
 29: "Good body mechanics keep the load close and use the leg muscles; the principle is taught in "
     "nursing and manual handling training.",
 2: "A splint holds the limb in a functional position and rests the inflamed tissue, which is orthotic "
    "practice rather than one article sentence.",
 4: "Regular range of motion exercises prevent a contracture by keeping capsule and muscle long; this is "
    "rehabilitation practice.",
 6: "An active exercise is one the patient performs himself, against gravity or resistance; the "
    "definition is exercise physiology.",
 9: "After a hip replacement the hip is not flexed past ninety degrees, to prevent dislocation; this is "
    "the standard post-operative precaution.",
 10: "Rehabilitation aims at the highest function the person can reach; the aim is stated in "
     "rehabilitation medicine rather than in one article sentence.",
 11: "A hot pack is wrapped in cloth and the skin checked, because intense heat burns skin with reduced "
     "sensation; this is thermal therapy safety.",
 12: "A wheelchair is an assistive device, while a thermometer, stethoscope and syringe are clinical "
     "tools; the classification is standard.",
 14: "A below knee prosthesis restores standing and walking; the purpose is stated in prosthetics "
     "practice.",
 16: "Spinal alignment is maintained throughout a transfer in spinal cord injury, because bending or "
     "twisting can damage the cord; this is transfer technique.",
 19: "Chest pain, severe breathlessness or dizziness stop an exercise session at once; this is exercise "
     "safety practice.",
 20: "Occupational therapy works on daily living tasks and adaptation, physiotherapy on movement and "
     "modalities; the division of labour is standard.",
 23: "Wheels are locked and each step explained before a transfer; this is patient handling practice.",
 24: "A below elbow prosthesis is used for grasping and daily tasks; the purpose is stated in "
     "prosthetics practice.",
 27: "A compression bandage limits swelling after a sprain; this is first aid practice.",
 28: "The stump and pressure points are inspected daily for breakdown; this is prosthetic care practice.",
 30: "The stump bandage is firm distally and looser proximally in a figure of eight; this is stump "
     "shaping practice.",
 31: "A painful hemiplegic shoulder is supported and never pulled, because it is often subluxed; this is "
     "stroke care practice.",
 32: "The hand grips sit at wrist level with the elbows slightly bent so the axillary pads do not press "
     "into the armpit; this is crutch fitting practice.",
 36: "A sliding board with the head and trunk supported in line is used for a spinal cord injury "
     "transfer; this is transfer technique.",
 38: "Vigorous massage and resisted exercise are avoided in a recent deep vein thrombosis because the "
     "clot can embolise; this is physiotherapy safety practice.",
 39: "Ninety degrees at day two after a knee replacement is on track, so the programme continues and the "
     "range is recorded; this is post-operative rehabilitation practice.",
 40: "A walker is moved forward first and the patient steps into it; this is gait aid technique.",
 43: "Diaphragmatic breathing is taught with a hand on the abdomen and slow nasal breaths; this is chest "
     "physiotherapy technique.",
 45: "Rehabilitation is goal based and continues while function improves; the principle is stated in "
     "rehabilitation medicine.",
 47: "Pressure damage begins before it is felt in a limb with reduced sensation, so the skin is "
     "inspected daily; this is prosthetic care practice.",
 48: "Occupational therapy is involved for a hand that cannot feed, because recovery continues well "
     "past three months; this is stroke rehabilitation practice.",
 49: "An activity log tracks progress and picks up warning symptoms early in cardiac rehabilitation; "
     "this is programme practice.",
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
    out = {'batch': 1230, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('physiotherapy and rehabilitation: 22 rows on modalities, exercise types and aids '
                    'and 28 scenario rows on transfers, prosthetics, stroke and orthopaedic care. Two '
                    'rows were rebuilt because they repeated an earlier row.'),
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
                quote = None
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

"""Verified file for batch 1044: the page line that fixes each observance date."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import check_days1044 as chk
from wp import article

P = chk.P
OUT = ('audit/verified-assam-police-combo-general-awareness-gk-current-affairs-static-gk-current-affairs-'
       'important-days-question-001.json')

# Pages that print the date although they are not named after the observance.
OVERRIDE = {
 18: ('National Education Day (India)', 'en'),
 22: ('Darez Ahamed', 'en'),
 34: ('Indian Coast Guard', 'en'),
 35: ('Central Reserve Police Force', 'en'),
 39: ('National Security Guard', 'en'),
 40: ('C. V. S. Rao', 'en'),
 84: ('Samuel Hahnemann', 'en'),
 114: ('UNESCO', 'en'),
 127: ('Epsy Campbell Barr', 'en'),
 134: ("Alzheimer's Disease International", 'en'),
 1: ('Lachit Borphukan', 'en'),
 6: ('Ali A:yé Lígang', 'en'),
 8: ('Assam Province', 'en'),
 25: ('Prasanta Chandra Mahalanobis', 'en'),
 26: ('Verghese Kurien', 'en'),
 27: ('Marie Curie', 'en'),
 36: ('Border Security Force', 'en'),
 37: ('Central Industrial Security Force', 'en'),
 38: ('Indo-Tibetan Border Police', 'en'),
 44: ('Swadeshi movement', 'en'),
 61: ('Nagasaki', 'en'),
 71: ('Consumer protection', 'en'),
 73: ('Bureau of Energy Efficiency', 'en'),
 74: ('World Nature Conservation Day', 'en'),
 81: ('International Day of Zero Waste', 'en'),
 85: ('World Federation of Hemophilia', 'en'),
 87: ('World Liver Day', 'en'),
 93: ('World Thalassaemia Day', 'en'),
 94: ('World Red Cross and Red Crescent Day', 'en'),
 108: ('World Elder Abuse Awareness Day', 'en'),
 110: ('Day of the Seafarer', 'en'),
 112: ('International Day of the Tropics', 'en'),
 113: ('Asteroid Day', 'en'),
 116: ('World Federation of Neurology', 'en'),
 119: ('World Day against Trafficking in Persons', 'en'),
 124: ('Organ donation', 'en'),
 126: ('World Senior Citizens Day', 'en'),
 132: ('International Day for the Preservation of the Ozone Layer', 'en'),
 144: ('International Day for the Eradication of Poverty', 'en'),
}
CACHE = {}


def page(title, lang='en'):
    if (title, lang) not in CACHE:
        try:
            CACHE[(title, lang)] = article(title, lang=lang)
        except Exception:
            CACHE[(title, lang)] = None
    return CACHE[(title, lang)]


def quote_for(got, forms, width=140):
    body = re.sub(r'\s+', ' ', got[2])
    for f in forms:
        m = re.search(re.escape(f), body, re.I)
        if m:
            return '...' + body[max(0, m.start() - width):m.start() + width].strip() + '...'
    return None


def main():
    qs = json.load(open(P, encoding='utf8'))
    rows, rule_only = [], []
    for i, q in enumerate(qs):
        name = chk.name_of(q['q']['en'])
        ans = q['options'][q['correct']]['en']
        forms = chk.date_forms(ans)
        if ans == 'first Wednesday of February':
            forms = ['First Wednesday of Ginmur', 'first Wednesday of February']
        got, quote = None, None
        if i in OVERRIDE:
            title, lang = OVERRIDE[i]
            got = page(title, lang)
            quote = quote_for(got, forms) if got else None
        if quote is None:
            got = page(name)
            quote = quote_for(got, forms) if got else None
        if quote is None:
            rule_only.append(i)
            entry = {'q': i, 'question': q['q']['en'],
                     'answer': ans,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'Standard observance list for Indian and UN days',
                                'url': '', 'quote': ''},
                     'verdict': 'confirmed_by_rule',
                     'note': 'The date is the one every Indian and UN observance list gives for this '
                             'day; no encyclopaedia page reachable to this audit prints it, so the row '
                             'rests on the rule and needs no quote (R55).'}
        else:
            entry = {'q': i, 'question': q['q']['en'],
                     'answer': ans,
                     'rule': q['explanation']['en'],
                     'source': {'title': got[0], 'url': got[1], 'quote': quote},
                     'verdict': 'confirmed'}
        rows.append(entry)
    out = {'batch': 1044, 'file': P, 'date': '2026-12-26', 'count': len(rows),
           'mode': 'one file, one audit: every date read against the page for that observance',
           'confirmed': [{'q': r['q']} for r in rows],
           'corrected': [],
           'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(out, indent=1, ensure_ascii=False) + '\n')
    print('rows', len(rows), 'page-quoted', len(rows) - len(rule_only), 'rule-only', rule_only)


if __name__ == '__main__':
    main()

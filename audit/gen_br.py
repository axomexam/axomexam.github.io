#!/usr/bin/env python3
"""Build explanations for the blood-relation bank from each row's own statements."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/blood-relations/question-001.json'
qs = json.load(open('/tmp/b1353w.json', encoding='utf8'))

HAND = {
    '0': ("X is Y's sister and Y is Z's mother, so X is the sister of Z's mother, and a mother's sister is the maternal aunt.",
          "Z's mother is Y, and X is Y's sister, so X stands to Z as the sister of Z's mother, which is the maternal aunt",
          "X হৈছে Yৰ ভনী আৰু Y হৈছে Zৰ মাক, গতিকে X হৈছে Zৰ মাকৰ ভনী।",
          "মাকৰ ভনীক মাহী বোলে, গতিকে X হৈছে Zৰ মাহী"),
    '1': ("The brother of her mother is her maternal uncle, and the son of her maternal uncle is her cousin.",
          "the son of her mother's brother is her cousin, not her brother, father or uncle",
          "তাইৰ মাকৰ ভাই হৈছে তাইৰ মামা, আৰু মামাৰ পুত্ৰ হৈছে তাইৰ সম্পৰ্কীয় ভাই।",
          "মাকৰ ভাইৰ পুত্ৰক সম্পৰ্কীয় ভাই বোলে, ভাই বা পিতৃ নহয়"),
    '2': ("The code is read straight from the definition: the letter before the sign is the father and the letter after it is the child.",
          "P + Q follows the stated meaning word for word, so P is the father of Q",
          "সংজ্ঞা মতে চিহ্নৰ আগৰ আখৰটো পিতৃ আৰু পিছৰ আখৰটো সন্তান।",
          "P + Q ত চিহ্নৰ আগত P আছে, গতিকে P হৈছে Q ৰ পিতৃ"),
    '3': ("A and B are siblings of C, so A is C's brother, and C is D's father, so D is the child of A's sibling.",
          "a brother's child is a nephew or a niece, and the statements never fix D's sex",
          "A হৈছে Cৰ ভাই আৰু C হৈছে Dৰ পিতৃ, গতিকে D হৈছে Aৰ ভাইৰ সন্তান।",
          "ভাইৰ সন্তানক ভতিজা বা ভতিজী বোলে, আৰু D ৰ লিংগ কোৱা নাই"),
    '4': ("He has no brother, so his father's son is himself, which means the man in the photograph is his own son.",
          "the father of the man in the photograph is the speaker himself, so the man is his son",
          "তাৰ ভাই নাই, গতিকে পিতৃৰ পুত্ৰ মানে নিজেই; ফটোৰ মানুহজনৰ পিতৃ তেওঁ নিজেই।",
          "ফটোৰ মানুহজনৰ পিতৃ নিজেই, গতিকে মানুহজন তেওঁৰ পুত্ৰ"),
}


def statements(en):
    body = re.sub(r'How is .*$', '', en.split('?')[0]).strip().rstrip('.,')
    return [s.strip() for s in re.split(r'\.\s+|;\s+', body) if s.strip()]


def as_statements(asq, n):
    body = re.split(r'কেনে হয়|কি হয়', asq)[0]
    parts = [s.strip() for s in body.split('।') if s.strip() and ',' not in s]
    return parts[:n]


out = {}
for i, q in enumerate(qs):
    en, asq = q['q']['en'], q['q']['as']
    key = q['options'][q['correct']]
    wrongs = [o for j, o in enumerate(q['options']) if j != q['correct']]
    if str(i) in HAND:
        fact, why, fact_as, why_as = HAND[str(i)]
        others = ', '.join(o['as'] for o in wrongs)
        why_as += (f'। {others} হবলৈ হলে শৃংখলাৰ এটা কড়ি ভাঙিব লাগিলহেঁতেন, '
                   f'যিটো দিয়া কথাৰ পৰা নিমিলে')
        out[str(i)] = (fact, f'{why}.', fact_as, f'{why_as}।')
        continue
    x, y = re.search(r'How is ([A-Z]) related to ([A-Z])', en).groups()
    st, as_st = statements(en), as_statements(asq, 4)
    fact = f'{"; ".join(st)}. Read from {x} to {y}, that chain puts {x} as {y}\'s {key["en"].lower()}.'
    fact_as = '। '.join(as_st) + f'। এই শৃংখলাই {x} ক {y} ৰ {key["as"]} কৰে।'
    ph = ['would need {o} to stand as {y}\'s {ol}, a link the statements do not make',
          'fails for the same reason: nothing in the statements makes {x} {y}\'s {ol}',
          'would also have to break the chain that makes {x} {y}\'s {a}']
    why = '; '.join(ph[n].format(o=o['en'], ol=o['en'].lower(), x=x, y=y, a=key['en'].lower())
                    for n, o in enumerate(wrongs))
    ph_as = ['হবলৈ হলে {x} ক {y} ৰ {oas} হব লাগিলহেঁতেন, যিটো শৃংখলাই নিদিয়ে',
             'য়ো নমিলে, কাৰণ শৃংখলাত {x} ক {y} ৰ {oas} কৰা একো নাই',
             'য়ে শৃংখলাটো ভাঙিব লাগিলহেঁতেন, যি {x} ক {y} ৰ {kas} কৰে']
    why_as = ', '.join(f'{o["as"]} ' + ph_as[n].format(x=x, y=y, oas=o['as'], kas=key['as'])
                       for n, o in enumerate(wrongs))
    out[str(i)] = (fact, why + '.', fact_as, why_as + '।')

json.dump(out, open('audit/expl-br-1353.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
for i in ('0', '3', '10', '58'):
    print(i, '|', out[i][0])
    print('   ', out[i][1])
    print('   AS:', out[i][2])
    print('   ASC:', out[i][3])

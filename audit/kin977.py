#!/usr/bin/env python3
"""Batch 977: blood relations. Each row is solved by walking the chain the clue states, one link at a
time, and naming the relation the walk lands on."""
import json

import render

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/blood-relations/question-001.json'

GLOSS = [
 "the sister of B's father stands to B exactly as an aunt stands to her brother's child",
 "the brother of B's mother is the uncle, because he is her mother's brother",
 "her mother's only son is her own brother, and a brother's son is her nephew",
 "B and C are sister and brother, so A, who is B's brother, is C's brother and D's uncle",
 "the brother of B's husband is her brother-in-law, not her own brother",
 "Q and R are brother and sister, so their children P and S are cousins to each other",
 "A is B's father and B is C's brother, so A is C's father as well",
 "C's father's wife is C's mother, and her brother is C's uncle",
 "with no brothers or sisters his father's son is himself, so the man he points at is his son",
 "C is B's father, and the father of A's son is A's mother's husband",
 "A is B's daughter and B is C's mother, so A and C are sister and brother",
 "A is B's brother and B is C's mother, so A is C's uncle",
 "P and R are both Q's siblings, so P, a male, is R's brother",
 "C is B's father and A is B's son, so A is C's grandson",
 "C is B's mother, and the father of C's child is her husband",
 "M and P are the parents of the same children, so M, a man, is P's husband",
 "A is B's uncle and B is C's sister, so A is C's uncle as well",
 "A's son is D's brother, so D and C are A's daughters and B is their uncle",
 "B is C's brother and C is D's mother, so B is D's uncle",
 "B's children are D and his brother A plus the only daughter C, so C is A's sister",
 "D is B's mother and A is the father of B and C, so D is C's mother",
 "R is P's mother and therefore Q's mother, and R's brother S is Q's uncle",
 "P is Q's father and Q is R's mother, so P is R's grandfather",
 "M is N's brother and N is O's husband, so M is O's brother-in-law",
 "P is Q's mother and Q is R's son, so P is R's wife",
 "X is Y's mother and Y is Z's father, so X is Z's grandmother",
 "M is N's brother and N is O's sister, so M is O's brother",
 "B is A's father and B and D are both C's children, so A is D's niece",
 "D is C's father and C is B's brother, so D is the husband of B's mother A",
 "her father is B's son, so she is B's granddaughter",
 "the sister of B's father is B's aunt",
 "B is C's son and A is B's daughter, so A is C's granddaughter",
 "both are B's children, so A, a male, is C's brother",
 "the daughter of B's brother is B's niece",
 "the son of B's sister is B's nephew",
 "the mother of B's father is B's grandmother",
 "the mother of B's mother is B's grandmother",
 "the mother of B's husband is B's mother-in-law",
 "the brother of B's wife is B's brother-in-law",
 "the wife of B's brother is B's sister-in-law",
 "the husband of B's sister is B's brother-in-law",
 "my mother's only daughter is my sister, and my sister's daughter is my niece",
 "the son of her mother's brother is her cousin",
 "C is A's sister and D is C's husband, so D is the son-in-law of their mother B",
 "C is A's wife and D is A's brother, so D is C's brother-in-law",
 "C is the mother of A and B and D is C's sister, so D is B's aunt",
 "the son of B's only daughter is B's grandson",
 "D is the son of C's brother B, so D is C's nephew",
]


def build(i, q):
    key = q['options'][q['correct']]['en']
    wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    stem = q['q']['en'].replace('?', '').strip()
    en = ("The clue has to be walked one link at a time: %s. %s, %s and %s each name a relation one "
          "step away from that walk, either the wrong side of the family or the wrong generation. "
          "Check: '%s so the answer is %s.'" % (GLOSS[i], wrong[0], wrong[1], wrong[2], stem, key))
    asm = ("সূত্ৰটো এটা এটা খোপকৈ ভাঙি চাব লাগে। এই শৃংখলাই দেখুৱায় %s। %s, %s আৰু %s — এইবোৰ খোপ এটা "
           "আঁতৰত ৰোৱা সম্পৰ্ক, হয় পৰিয়ালৰ ভুল ফাল, নহয় ভুল পুৰুষ। পৰীক্ষা: '%s'ৰ উত্তৰ %s।"
           % (GLOSS[i].replace("'", ''), wrong[0], wrong[1], wrong[2], stem, key))
    return en, asm


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        en, asm = build(i, q)
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    print('wrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()

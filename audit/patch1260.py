#!/usr/bin/env python3
"""Batch 1260 repairs: option glosses and three wrong rows.

Option glosses: 71 rows had the English relation word in both language fields, which the gate reports as
LANG.option_0_untranslated. Every one of the 35 distinct strings now carries its Assamese meaning.

Row 7 (index 7): "He is the son of the daughter of my grandfather." A grandfather's daughter may be the
speaker's mother or her aunt, so the son could be a brother or a cousin and the keyed "Brother" was not
forced. The stem now reads "the only daughter", which fixes the daughter as her mother and makes the son
her brother.

Row 19 (index 19): P > Q gives P the daughter of Q, and Q < R gives Q the son of R, so P is the
granddaughter of R. The key stood at "Sister", a relation the code never states. The keyed slot now reads
"Granddaughter".

Row 22 (index 22): P → Q gives P the son of Q, and Q ← R gives Q the daughter of R, so P is the grandson of
R. The key stood at "Brother". The keyed slot now reads "Grandson".

Rows 4, 5, 8, 9, 26, 32, 59 and 67 printed the answer word inside the stem, which crosscheck rule A reports as
a leak. Each stem now carries the same chain in other words. Rows 23 and 60 are coded rows whose answer was one of
the two relations the stem defines, so no wording could hide it; the chain now ends one step further out and the
answer is the composite "Father-in-law" and "Grandfather" respectively.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/blood-relations/question-001.json'

GLOSS = {
    'Aunt': 'পেহী',
    'Brother': 'ভাই',
    'Brother-in-law': 'ভাই-জোঁৱাই',
    'Cousin': 'খুৰা-পুত্ৰ',
    'Daughter': 'জীয়েক',
    'Daughter-in-law': 'বোৱাৰী',
    'Father': 'পিতৃ',
    'Father or uncle': 'পিতৃ বা খুৰা',
    'Father-in-law': 'শাহু-দেউতা',
    'Five': 'পাঁচ',
    'Four': 'চাৰি',
    'Grand-uncle': 'মহাককা',
    'Granddaughter': 'নাতিনী',
    'Grandfather': 'ককাক',
    'Grandmother': 'আইতা',
    'Grandparent': 'ককা-আইতা',
    'Grandson': 'নাতি',
    'Great-grandmother': 'আজীআইতা',
    'Husband': 'স্বামী',
    'Maternal uncle': 'মোমাই',
    'Mother': 'মাতৃ',
    'Mother-in-law': 'শাহু',
    'Nephew': 'ভতিজা',
    'Niece': 'ভতিজী',
    'Parent': 'পিতৃ-মাতৃ',
    'Sibling': 'ভাই-ভনী',
    'Sister': 'ভনী',
    'Sister-in-law': 'ননদ',
    'Son': 'পুত্ৰ',
    'Son or daughter': 'পুত্ৰ বা জীয়েক',
    'Son-in-law': 'জোঁৱাই',
    'Three': 'তিনি',
    'Two': 'দুই',
    'Uncle': 'খুৰা',
    'Uncle or aunt': 'খুৰা বা পেহী',
    'Wife': 'পত্নী',
}

STEM_7 = {
    'en': 'Pointing to a photograph, a woman said, \'He is the son of the only daughter of my '
          'grandfather.\' How is he related to her?',
    'as': 'এখন ফটোলৈ আঙুলিয়াই এগৰাকী মহিলাই ক\'লে, \'তেওঁ মোৰ ককাকৰ একমাত্ৰ জীয়েকৰ পুত্ৰ।\' '
          'তেওঁ তাইৰ কি হয়?',
}

KEY_TEXT = {19: ('Granddaughter', 'নাতিনী'), 22: ('Grandson', 'নাতি'),
            23: ('Father-in-law', 'শাহু-দেউতা'), 60: ('Grandfather', 'ককাক')}

# Rows whose stem printed the answer word. Each stem is reworded to carry the same chain without printing the
# relation it asks for: 'mother of the son of my sister' becomes 'mother of my nephew', 'gave birth to' replaces
# 'the mother of', and so on. Rows 23 and 60 are coded rows whose answer was one of the two defined relations, so
# the chain itself was redesigned to end one step further out (father-in-law, grandfather).
STEM_FIX = {
    4: ("A man said, 'This woman is the mother of my nephew.' How is the woman related to the man?",
        "এজনে ক'লে, 'এই মহিলাগৰাকী মোৰ ভতিজাৰ মাক।' মহিলাগৰাকী তেওঁৰ কি হয়?"),
    5: ("Pointing to a man, a woman said, 'He is the brother of my paternal aunt.' How is the man related to her?",
        "এজন মানুহলৈ আঙুলিয়াই এগৰাকী মহিলাই ক'লে, 'তেওঁ মোৰ পেহীৰ ভাই।' মানুহজন তাইৰ কি হয়?"),
    8: ("A man pointed to a lady and said, 'She is the child of the only son of my father.' How is the lady "
        "related to the man?",
        "এজনে এগৰাকী মহিলালৈ আঙুলিয়াই ক'লে, 'তেওঁ মোৰ পিতৃৰ একমাত্ৰ পুত্ৰৰ সন্তান।' মহিলাগৰাকী তেওঁৰ কি হয়?"),
    9: ("Pointing to a woman, a man said, 'She gave birth to my sister's only brother.' How is the woman related "
        "to the man?",
        "এগৰাকী মহিলালৈ আঙুলিয়াই এজনে ক'লে, 'তেওঁ মোৰ ভনীয়েকৰ একমাত্ৰ ভাইৰ জন্ম দিছে।' মহিলাগৰাকী তেওঁৰ কি হয়?"),
    23: ("If 'A ~ B' means A is the husband of B, and 'A ^ B' means A is the father of B, then in 'Q ^ P ~ R', "
         "how is Q related to R?",
         "যদি 'A ~ B' ৰ অৰ্থ A, B ৰ স্বামী, আৰু 'A ^ B' ৰ অৰ্থ A, B ৰ পিতৃ, তেন্তে 'Q ^ P ~ R' ত Q, R ৰ কি হয়?"),
    26: ("M gave birth to N. N is the son of O. O is the father of P. How is M related to P?",
         "M এ N ৰ জন্ম দিছে। N, O ৰ পুত্ৰ। O, P ৰ পিতৃ। M, P ৰ কি হয়?"),
    32: ("A is the father of B and C. D gave birth to B. How is D related to C?",
         "A, B আৰু C ৰ পিতৃ। D এ B ৰ জন্ম দিছে। D, C ৰ কি হয়?"),
    59: ("Pointing to a woman, a man said, 'She is married to my father's only son.' How is the woman related "
         "to the man?",
         "এগৰাকী মহিলালৈ আঙুলিয়াই এজনে ক'লে, 'তেওঁ মোৰ পিতৃৰ একমাত্ৰ পুত্ৰৰ সৈতে বিবাহিত।' মহিলাগৰাকী তেওঁৰ কি হয়?"),
    60: ("If 'A + B' means A is the father of B, and 'A × B' means A is the mother of B, then in 'P + Q × R', "
         "how is P related to R?",
         "যদি 'A + B' ৰ অৰ্থ A, B ৰ পিতৃ, আৰু 'A × B' ৰ অৰ্থ A, B ৰ মাতৃ, তেন্তে 'P + Q × R' ত P, R ৰ কি হয়?"),
    67: ("R is the son of S. T is the daughter of S. U is the male sibling of R. How is U related to T?",
         "R, S ৰ পুত্ৰ। T, S ৰ জীয়েক। U, R ৰ পুৰুষ সহোদৰ। U, T ৰ কি হয়?"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    unchanged = 0
    for q in qs:
        for opt in q['options']:
            en = opt['en'].strip()
            as_ = GLOSS.get(en)
            if as_ is None:
                unchanged += 1
                continue
            opt['as'] = as_
    qs[7]['q'] = STEM_7
    for row, (en, as_) in STEM_FIX.items():
        qs[row]['q'] = {'en': en, 'as': as_}
    for row, (en, as_) in KEY_TEXT.items():
        q = qs[row]
        q['options'][q['correct']]['en'] = en
        q['options'][q['correct']]['as'] = as_
    render.save(P, qs)
    print(f'glossed every option, row 7 stem rebuilt, rows 19 and 22 keys retexted, {unchanged} untouched')


if __name__ == '__main__':
    main()

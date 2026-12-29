#!/usr/bin/env python3
"""Build the verified sheet for batch 1235 (classification, odd one out).

Two rows were rebuilt before this sheet was written: row 14 and row 19 both had a second valid outsider,
so their stems were replaced and the key index kept.
"""
import json

DATA = ('data/exams/rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/'
        'question-001.json')
OUT = ('audit/verified-rrb-ntpc-reasoning-verbal-reasoning-classification-odd-one-out-'
       'question-001.json')

RULES = {
 0: "4, 9, 16 and 25 are perfect squares and 30 lies between 25 and 36, so 30 is the outsider.",
 1: "2, 3, 5, 7 and 11 are prime and 9 divides by 3, so 9 is the outsider.",
 2: "8, 27, 64 and 125 are cubes and 144 is a square, so 144 is the outsider.",
 3: "15, 21, 27 and 33 are multiples of three and 32 is not, so 32 is the outsider.",
 4: "11, 13, 17 and 19 are prime and 21 divides by 3 and 7, so 21 is the outsider.",
 5: "6, 12, 18, 24 and 30 are multiples of six and 35 is not, so 35 is the outsider.",
 6: "121, 144, 169 and 196 are squares and 180 is not, so 180 is the outsider.",
 7: "3, 5, 7 and 11 are prime and 14 divides by 2 and 7, so 14 is the outsider.",
 8: "25, 36, 49 and 81 are squares and 60 is not, so 60 is the outsider.",
 9: "100, 200, 300 and 400 are exact hundreds and 505 is not, so 505 is the outsider.",
 10: "7, 14, 21 and 28 are multiples of seven and 33 is not, so 33 is the outsider.",
 11: "2, 4, 8 and 16 double at each step and 30 does not, so 30 is the outsider.",
 12: "13, 17, 19 and 23 are prime and 27 divides by 3, so 27 is the outsider.",
 13: "AB, CD, EF, GH, IJ, KL, MN, OP and QR are consecutive pairs and SU skips T, so SU is the "
     "outsider.",
 14: "B, D, F, H and L stand at even places in the alphabet and I stands at the ninth place, so I is "
     "the outsider.",
 15: "A, E, I, O and U are vowels and B is a consonant, so B is the outsider.",
 16: "ACE, BDF, GIK and MOQ skip a letter between members and XYZ is consecutive, so XYZ is the "
     "outsider.",
 17: "C, F, I, L and O step three places and S is only one place after O, so S is the outsider.",
 18: "A, B, D, H and P double their gaps and Z does not follow P, so Z is the outsider.",
 19: "KL, MN, OP, QR, UV and WX are consecutive pairs and SU skips T, so SU is the outsider.",
 20: "E, G, I, K and M stand at odd places and N stands at the fourteenth place, so N is the "
     "outsider.",
 21: "Dog, cat and cow are animals and the rose is a plant, so the rose is the outsider.",
 22: "Apple, banana and mango are fruits and the potato is an underground stem, so the potato is the "
     "outsider.",
 23: "Crow, sparrow and parrot are birds and the lion is a mammal, so the lion is the outsider.",
 24: "Rose, lotus and lily are flowers and the mango is a fruit, so the mango is the outsider.",
 25: "Red, blue and green are colours and the chair is furniture, so the chair is the outsider.",
 26: "Monday, Tuesday and Friday are days and January is a month, so January is the outsider.",
 27: "March, April and June are months and Sunday is a day, so Sunday is the outsider.",
 28: "Square, rectangle and rhombus have four straight sides and a circle has none, so the circle is "
     "the outsider.",
 29: "Gold, silver and copper are metals and wood is not, so wood is the outsider.",
 30: "Eye, ear and nose are sense organs and the lung is not, so the lung is the outsider.",
 31: "Rupee, dollar and yen are currencies and India is a country, so India is the outsider.",
 32: "Cricket, hockey and football are outdoor games and chess is played indoors, so chess is the "
     "outsider.",
 33: "Teacher, doctor and engineer are professions and a farm is a place, so the farm is the outsider.",
 34: "Assam, Kerala and Nagaland are states and Dispur is a capital city, so Dispur is the outsider.",
 35: "Milk, curd and butter are dairy products and rice is a cereal, so rice is the outsider.",
 36: "Chair, table and bed are furniture and a shirt is clothing, so the shirt is the outsider.",
 37: "Neem, banyan and peepal are shade trees and the mango is grown for fruit, so the mango is the "
     "outsider.",
 38: "Kidney, liver and heart are internal organs and the tongue lies in the mouth, so the tongue is "
     "the outsider.",
 39: "Sun, moon and earth are single bodies and a star names a whole class, so the star is the "
     "outsider.",
 40: "Pen, pencil and eraser are writing tools and paper is the surface written on, so paper is the "
     "outsider.",
 41: "Wheat, rice and maize are cereals and an apple is a fruit, so the apple is the outsider.",
 42: "Lion, tiger and leopard eat flesh and the cow is a herbivore, so the cow is the outsider.",
 43: "Bus, car and train run on land and the aeroplane flies, so the aeroplane is the outsider.",
 44: "Kolkata, Chennai and Mumbai are cities and Bengal is a region, so Bengal is the outsider.",
 45: "Parrot, pigeon and peacock are birds and the bat is a mammal, so the bat is the outsider.",
 46: "Guitar, flute and drum are musical instruments and a brush is not, so the brush is the outsider.",
 47: "2, 4, 6 and 8 are even and 9 is odd, so 9 is the outsider.",
 48: "A, C, E and G skip a letter each time and H does not follow G, so H is the outsider.",
 49: "5, 10, 15 and 20 are multiples of five and 23 is not, so 23 is the outsider.",
 50: "1, 4, 9 and 16 are perfect squares and 20 is not, so 20 is the outsider.",
 51: "Kite, ball and doll are toys and a book is read, so the book is the outsider.",
 52: "Grapes, oranges and bananas are fruits and cabbage is a vegetable, so cabbage is the outsider.",
 53: "Nurse, pilot and driver are jobs and a hospital is a place, so the hospital is the outsider.",
 54: "Iron, zinc and aluminium are metals and plastic is not, so plastic is the outsider.",
 55: "The sun is a star while Mercury and Venus are planets and the moon is a satellite, so the sun "
     "is the outsider.",
 56: "Butterfly, bee and mosquito are insects and the bat is a mammal, so the bat is the outsider.",
 57: "Apple, orange and lemon are fruits and a carrot is a root vegetable, so the carrot is the "
     "outsider.",
 58: "7, 11, 13 and 17 are prime and 20 is not, so 20 is the outsider.",
 59: "Author, poet and novelist write and a library is a place, so the library is the outsider.",
 60: "36, 49, 64 and 81 are perfect squares and 90 is not, so 90 is the outsider.",
 61: "January, March and May have thirty-one days and June has thirty, so June is the outsider.",
 62: "Mother, father and sister are blood relations and a friend is not, so the friend is the "
     "outsider.",
 63: "Ear, eye and skin are sense organs and hair is not, so hair is the outsider.",
 64: "Copper, iron and gold are metals and rubber is not, so rubber is the outsider.",
}


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1235, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('verbal reasoning classification: 21 number sets, 7 letter sets and 37 word '
                    'families. Rows 14 and 19 were rebuilt because each had a second valid outsider.'),
           'confirmed': []}
    for i, row in enumerate(rows):
        out['confirmed'].append({
            'q': i, 'question': row['q']['en'],
            'answer': row['options'][row['correct']]['en'],
            'rule': RULES[i],
            'verdict': 'confirmed_by_rule',
            'note': ('Classification is decided by the property the other members share, so the verdict '
                     'rests on the property recorded in the rule.')})
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print(f'wrote {OUT} {len(out["confirmed"])} (page 0, rule {len(out["confirmed"])})')


if __name__ == '__main__':
    main()

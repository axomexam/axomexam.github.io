"""Batch 945 stem and option repairs (R54: fix in the row's own slot).

Rows 5, 21, 23, 32 and 69 carried a claim the sources do not support, or a
distractor that was also true. Each is reworded to the fact its article carries;
no question and no option is removed and the key position is unchanged.
"""
import json, sys
sys.path.insert(0, 'audit')
import render

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'

STEM = {
    5: ("The sayings of Daka, the Dakar Bachan, are specimens of:",
        "ডাকৰ বচন (ডাকপুৰুষৰ বচন) কিৰূপ নিদৰ্শন?"),
    21: ("The lost Adi and Uttara kandas of which poet's Ramayana were added again in the 16th century?",
         "কোন কবিৰ ৰামায়ণৰ হেৰাই যোৱা আদি আৰু উত্তৰা কাণ্ড ষোড়শ শতিকাত পুনৰ যোগ কৰা হৈছিল?"),
    23: ("Which of the following works is a prose 'Katha' rendering of the Bhagavata in the Vaishnavite tradition?",
         "তলৰ কোনখন ৰচনা বৈষ্ণৱ পৰম্পৰাৰ ভাগৱতৰ গদ্য 'কথা' ৰূপ?"),
    32: ("The 'Dakar Bachan' is a collection of the sayings of:",
         "'ডাকৰ বচন' কাৰ বচনৰ সংকলন?"),
    192: ("Raghunath Choudhury's first poetry collection is:",
          "ৰঘুনাথ চৌধাৰীৰ প্ৰথম কবিতা-সংকলন:"),
    334: ("The 'Assam Buranji' written by Haliram Dhekial Phukan was one of the earliest:",
          "হলিৰাম ঢেকিয়াল ফুকনৰ 'অসম বুৰঞ্জী' আটাইতকৈ পুৰণি কোনটোৰ ভিতৰত:"),
    79: ("Which Assamese work is a prose translation of the Bhagavata?",
         "কোনখন অসমীয়া ৰচনা ভাগৱতৰ গদ্য অনুবাদ?"),
    171: ("Who wrote the drama 'Kaniyar Kirtan'?",
          "কনিয়ৰ কৃতি নাটক কোনে লিখিছিল?"),
    172: ("'Kaniyar Kirtan' is an Assamese:",
          "কনিয়ৰ কৃতি এখন অসমীয়া:"),
    69: ("Which of the following Satras was established by Banamali Dev Goswami in 1654?",
         "তলৰ কোনখন সত্ৰ বানমালী দেৱ গোস্বামীয়ে 1654 চনত প্ৰতিষ্ঠা কৰিছিল?"),
}
OPTION = {
    (69, 1): ('Garamur Satra', 'গড়মূৰ সত্ৰ'),
    (192, 0): ('Sadari', 'সাদৰী'),
    (291, 0): ('Sadari - Nalini Bala Devi', 'সাদৰী - নলিনীবালা দেৱী'),
    (291, 1): ('Sadari - Ambikagiri Raichoudhury', 'সাদৰী - অম্বিকাগিৰি ৰায়চৌধুৰী'),
    (291, 2): ('Sadari - Raghunath Choudhury', 'সাদৰী - ৰঘুনাথ চৌধাৰী'),
    (291, 3): ('Sadari - Lakshminath Bezbaroa', 'সাদৰী - লক্ষ্মীনাথ বেজবৰুৱা'),
    (334, 2): ('Historical works on Assam', 'অসমৰ ঐতিহাসিক গ্ৰন্থ'),
}

doc = json.load(open(P, encoding='utf8'))
qs = doc if isinstance(doc, list) else doc['questions']
for i, (en, asm) in STEM.items():
    print(i, 'stem was:', qs[i]['q']['en'])
    qs[i]['q']['en'], qs[i]['q']['as'] = en, asm
for (i, j), (en, asm) in OPTION.items():
    print(i, j, 'option was:', qs[i]['options'][j]['en'])
    qs[i]['options'][j]['en'], qs[i]['options'][j]['as'] = en, asm
    if qs[i].get('answer_en'):
        pass
render.save(P, doc)

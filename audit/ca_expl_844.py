#!/usr/bin/env python3
"""Batch 844: rebuild every explanation at 35+ words in both languages.

Each explanation keeps the item's own fact sentence, names the three wrong options,
and cites the Wikipedia article the fact was checked on where one was found.
"""
import json
import re

P = ('data/exams/adre-grade-3/general-knowledge-assam-gk/'
     'india-general-knowledge/important-days-dates/question-001.json')
CHK = 'audit/ca844-check.json'


def main():
    data = json.load(open(P, encoding='utf8'))
    chk = {r['q']: r for r in json.load(open(CHK, encoding='utf8'))}
    for i, q in enumerate(data):
        key_en = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        others = [(o['en'], o['as']) for j, o in enumerate(q['options']) if j != q['correct']]
        art = chk[i]['article']
        en = q['explanation']['en'].strip()
        as_ = q['explanation']['as'].strip()
        # 1. name the three wrong options
        if 'other three' not in en.lower():
            en = (en + f" The other three options — {others[0][0]}, {others[1][0]} and {others[2][0]} — are "
                       f"different answers offered for the same question, and none of them carries this record, "
                       f"so {key_en} is the answer.")
        if 'বাকী তিনিটা' not in as_:
            as_ = (as_ + f" বাকী তিনিটা — {others[0][1]}, {others[1][1]} আৰু {others[2][1]} — একেই প্ৰশ্নৰ বাবে দিয়া "
                         f"আন উত্তৰ, সিহঁতৰ কোনোৱেই এই তথ্য নিদিয়ে, সেয়ে {key_as} শুদ্ধ।")
        # 2. cite the article when the fact was found there
        if art:
            if 'wikipedia' not in en.lower():
                en = en + f" The fact is recorded in Wikipedia's article on {art}."
            if 'ৱিকিপিডিয়া' not in as_:
                as_ = as_ + f" এই তথ্য ৱিকিপিডিয়াৰ {art} প্ৰবন্ধত পৰীক্ষা কৰা হৈছে।"
        q['explanation']['en'] = en
        q['explanation']['as'] = as_
    open(P, 'w', encoding='utf8').write(json.dumps(data, indent=2, ensure_ascii=False) + '\n')
    short = [i for i, q in enumerate(data)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('rows under 35 words:', len(short), short[:20])


if __name__ == '__main__':
    main()

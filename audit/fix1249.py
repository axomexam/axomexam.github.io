#!/usr/bin/env python3
"""Batch 1249, DHS/DME synonyms: 215 rows glossed and explained.

Every row gives one word and four choices. The first fourteen rows already carried Assamese
glosses; the other two hundred had the bare English word in both language fields, which is
what LANG.option_0_untranslated reports. Each option now carries the Assamese meaning of the
word, and each explanation says what the stem means, why the key is its synonym, and what
each of the three wrong options means instead.

One row was repaired: at 'cruel' the option 'severe' is itself a fair synonym of cruel, so it
was replaced with 'gentle', which cannot be read that way.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render
from synonyms_pool_1249 import GLOSS

P = 'data/exams/dhs-dme-technical/general-english/vocabulary/synonyms/question-001.json'

SWAP = {37: ('severe', 'gentle')}

# 'hard' carries two senses in this file: difficult, and firm enough not to break
SENSE = {
    (81, 'hard'): ('দৃঢ়', 'firm and difficult to break'),
    (210, 'hard'): ('দৃঢ়', 'firm and difficult to break'),
}


def meaning(word, row=None):
    key = word.strip().lower()
    if (row, key) in SENSE:
        return SENSE[(row, key)]
    if key not in GLOSS:
        raise SystemExit(f'no gloss for {word!r}')
    return GLOSS[key]


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (old, new) in SWAP.items():
        opts = qs[i]['options']
        hit = [o for o in opts if o['en'].strip().lower() == old]
        if not hit:
            if any(o['en'].strip().lower() == new for o in opts):
                continue
            raise SystemExit(f'row {i}: option {old!r} not found')
        hit[0]['en'] = new

    digits = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    for i, q in enumerate(qs):
        stem = re.search(r"'([^']+)'", q['q']['en']).group(1)
        s_as, s_en = meaning(stem, i)
        for o in q['options']:
            o['as'] = meaning(o['en'], i)[0]
        key = q['options'][q['correct']]['en'].strip()
        k_as, k_en = meaning(key, i)
        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        parts_en, parts_as = [], []
        for w in wrong:
            w_as, w_en = meaning(w, i)
            parts_en.append(f"'{w}' means {w_en}")
            parts_as.append(f"'{w}' মানে {w_as}")
        en_join = ', '.join(parts_en[:-1]) + ' and ' + parts_en[-1]
        as_join = ', '.join(parts_as[:-1]) + ' আৰু ' + parts_as[-1]
        en = (f"'{stem}' means {s_en}. '{key}' means {k_en}, which is the same sense, so '{key}' is the "
              f"synonym the question asks for. The other three options mean something else: {en_join}. "
              f"None of those three carries the sense of '{stem}'. "
              f"Check: '{key}' is the synonym of '{stem}'.")
        as_ = (f"'{stem}' ({s_as}) অৰ্থৰ শব্দৰ সমাৰ্থক হৈছে '{key}'। '{key}' ৰ অৰ্থ {k_as}, অৰ্থাৎ একেই ভাৱ। "
               f"বাকী তিনিওটা বিকল্পই বেলেগ অৰ্থৰ: {as_join}। সেয়া '{stem}' ৰ অৰ্থ নহয়। "
               f"পৰীক্ষা: '{stem}' ৰ সমাৰ্থক '{key}'।").translate(digits)
        q['explanation'] = {'en': en, 'as': as_}
    render.save(P, qs)
    print(f'glossed and rewrote {len(qs)} rows, replaced {len(SWAP)} option')


if __name__ == '__main__':
    main()

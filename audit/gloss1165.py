"""Batch 1165: the Assamese of every non-finite form that appears as an option."""
import json
import re

import gloss1163 as OLD
import verb1165 as VB

FORMS = {}


def _build():
    for base, (meaning, third, past, pp, ing) in VB.V.items():
        FORMS.setdefault(base, meaning + ' (মূল ৰূপ)')
        FORMS[third] = meaning + ' (একবচন বৰ্তমান)'
        FORMS[past] = meaning + ' (অতীত ৰূপ)'
        FORMS.setdefault(pp, meaning + ' (পূৰ্ণ কৃদন্ত)')
        FORMS[ing] = meaning + ' (বৰ্তমান কৃদন্ত / ক্ৰিয়া-বিশেষ্য)'
        FORMS['to ' + base] = meaning + ' (to + মূল ৰূপ: সমাপিকা নহয়)'
        FORMS['having ' + pp] = meaning + ' (Having + পূৰ্ণ কৃদন্ত: আগতে হোৱা কাম)'
        FORMS['being ' + pp] = meaning + ' (being + পূৰ্ণ কৃদন্ত: নিষ্ক্ৰিয়)'
        FORMS['to be ' + pp] = meaning + ' (to be + পূৰ্ণ কৃদন্ত: নিষ্ক্ৰিয়)'
        FORMS[ing.capitalize()] = meaning + ' (ক্ৰিয়া-বিশেষ্য, কৰ্তা হিচাপে)'
        FORMS['to ' + ing] = 'ভুল ৰূপ (to ৰ পিছত -ing নালাগে)'


_build()


def gloss(text):
    if text in FORMS:
        return FORMS[text]
    low = text[0].lower() + text[1:] if text else text
    if low in FORMS:
        return FORMS[low]
    if re.fullmatch(r'[Tt]o \w+ing', text):
        return 'ভুল ৰূপ (to ৰ পিছত -ing নালাগে)'
    if text == 'seted':
        return 'ভুল ৰূপ (set ৰ অতীত ৰূপ set)'
    return OLD.gloss(text)


def main():
    qs = json.load(open('/tmp/b1165.json', encoding='utf8'))
    words = sorted({o['en'] for q in qs for o in q['options']})
    missing = [w for w in words if gloss(w) is None]
    print('distinct', len(words), 'missing', len(missing))
    for w in missing:
        print(' ', w)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Batch 951: write the idiom explanations into the data file."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/idioms-phrases/'
     'question-001.json')
FACTS = 'audit/facts951.py'

REJECT_EN = [
    'The other three — {a}, {b} and {c} — describe something else and do not carry this image.',
    '{a}, {b} and {c} are meanings of other phrases, not of this one.',
    'None of {a}, {b} and {c} belongs to this phrase; each names a different idea.',
]
REJECT_AS = [
    'বাকী তিনিটা — {a}, {b} আৰু {c} — অন্য কথা বুজায় আৰু এই ৰূপটো সিহঁতৰ নহয়।',
    '{a}, {b} আৰু {c} অন্য বাক্যাংশৰ অৰ্থ, এইটোৰ নহয়।',
    '{a}, {b} আৰু {c} ৰ এটাও এই বাক্যাংশৰ নহয়; প্ৰতিটোৱে বেলেগ কথা কয়।',
]


def load(path):
    spec = importlib.util.spec_from_file_location('m', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def idiom_of(q):
    m = re.search(r"'([^']+)'", q['q']['en'])
    return m.group(1) if m else q['q']['en']


def compose(i, q, row, facts):
    f_en, f_as = row[0], row[1]
    key = q['options'][q['correct']]
    wrong = [q['options'][j]['en'] for j in range(len(q['options'])) if j != q['correct']]
    rej_en = REJECT_EN[i % 3].format(a=wrong[0], b=wrong[1], c=wrong[2])
    rej_as = REJECT_AS[i % 3].format(a=wrong[0], b=wrong[1], c=wrong[2])
    idiom = idiom_of(q)
    en = ' '.join([f_en.strip(), rej_en, "Check: '%s means %s'." % (idiom, key['en'])])
    asm = ' '.join([f_as.strip(), rej_as, "পৰীক্ষা: '%s মানে %s'।" % (idiom, key['as'])])
    return en, asm, row[3] if len(row) > 3 else ('', '')


def main():
    dry = '--dry' in sys.argv
    facts = load(FACTS)
    qs = json.load(open(P, encoding='utf8'))
    missing = []
    for i, q in enumerate(qs):
        row = facts.ROWS.get(i)
        if not row:
            missing.append(i)
            continue
        en, asm, _ = compose(i, q, row, facts)
        q['explanation']['en'] = en
        q['explanation']['as'] = asm
    print('rows written:', len(qs) - len(missing), 'missing:', missing)
    if not dry:
        render.save(P, qs)
        print('written to', P)
    else:
        for i in (0, 1):
            print('\n[%d]\nEN: %s\nAS: %s' % (i, qs[i]['explanation']['en'], qs[i]['explanation']['as']))


if __name__ == '__main__':
    main()

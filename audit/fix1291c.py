#!/usr/bin/env python3
"""Rebuild the polity rows that used the pooled distractor line.

For each row with a hand-written contrast, the explanation becomes the fact, the
contrast that names that row's own wrong options, and a Check line that repeats the
finished statement of the fact. Rows still without a contrast keep their old text.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1291
import facts1291b
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def clause(text):
    first = text.split('. ')[0]
    head = first.split(', ')[0]
    if len(head) >= 25:
        return head
    return first


def main():
    qs = json.load(open(P, encoding='utf8'))
    done = 0
    for i, (en, as_) in sorted(facts1291b.CONTRAST.items()):
        fact_en, fact_as = facts1291b.OVERRIDE.get(i, facts1291.ROWS[i][:2])
        qs[i]['explanation'] = {
            'en': f'{fact_en.rstrip(".")}. {en}. Check: {clause(fact_en)}.',
            'as': f'{fact_as.rstrip("।")}। {as_}। পৰীক্ষা: {clause(fact_as)}।'.translate(ASSAMESE_DIGITS),
        }
        done += 1
    render.save(P, qs)
    print('rewrote', done, 'rows')


if __name__ == '__main__':
    main()

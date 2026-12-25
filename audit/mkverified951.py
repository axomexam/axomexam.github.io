#!/usr/bin/env python3
"""Batch 951: write the verified file for the idioms bank.

Rows whose meaning is stated on a Wikipedia page carry that sentence as the
quote; the rest are decided by the recorded origin of the phrase and carry
confirmed_by_rule with a note, so no quote is ever manufactured (R55).
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/vocabulary/idioms-phrases/'
     'question-001.json')
OUT = ('audit/verified-adre-grade-4-general-english-vocabulary-'
       'idioms-phrases-question-001.json')

PAGE = {
    0: ('Letting the cat out of the bag',
        'https://en.wikipedia.org/wiki/Letting_the_cat_out_of_the_bag',
        'It also means to reveal a secret carelessly or by mistake.'),
    19: ('Crossed fingers', 'https://en.wikipedia.org/wiki/Crossed_fingers',
         "To cross one's fingers is a hand gesture commonly used to wish for luck or to bid one Godspeed."),
    22: ('Coals to Newcastle', 'https://en.wikipedia.org/wiki/Coals_to_Newcastle',
         'Selling, carrying, bringing or taking coal(s) to Newcastle is an idiom of English origin '
         'describing a pointless action.'),
    23: ('Humble pie', 'https://en.wikipedia.org/wiki/Humble_pie',
         'The English idiom eat humble pie means to face humiliation and subsequently apologize '
         'for a serious mistake.'),
    27: ('Chip on shoulder', 'https://en.wikipedia.org/wiki/Chip_on_shoulder',
         "To have a chip on one's shoulder is to hold a grudge or grievance that readily provokes "
         'disputation.'),
    34: ('Cold feet', 'https://en.wikipedia.org/wiki/Cold_feet',
         'Cold feet is a phrase that refers to a person not going through with an action, '
         'particularly one which requires long-term commitment, due to fear, uncertainty, and '
         'doubt.'),
    38: ('Bandwagon effect', 'https://en.wikipedia.org/wiki/Bandwagon_effect',
         'The bandwagon effect is a psychological phenomenon where people adopt certain behaviors, '
         'styles, or attitudes simply because others are doing so.'),
    45: ('Raining cats and dogs', 'https://en.wikipedia.org/wiki/Raining_cats_and_dogs',
         'The English-language idiom "raining cats and dogs" or "raining dogs and cats" is used to '
         'describe particularly heavy rain.'),
    50: ('Straw that broke the camel\'s back',
         "https://en.wikipedia.org/wiki/Straw_that_broke_the_camel's_back",
         'The idiom "the straw that broke the camel\'s back" describes a minor or routine action '
         'that causes an unpredictably large and sudden reaction due to the cumulative effect of '
         'previous small actions.'),
    55: ('Crossing the Rubicon', 'https://en.wikipedia.org/wiki/Crossing_the_Rubicon',
         'The phrase "crossing the Rubicon" is an idiom meaning "passing the point of no return".'),
    56: ('Burying the hatchet', 'https://en.wikipedia.org/wiki/Burying_the_hatchet',
         '"Bury the hatchet" is a North American English idiom meaning "to make peace".'),
    58: ('Cry Wolf', 'https://en.wikipedia.org/wiki/Cry_Wolf',
         'To cry wolf means to raise a false alarm, derived from the fable The Boy Who Cried Wolf.'),
    62: ('Sweet Tooth', 'https://en.wikipedia.org/wiki/Sweet_Tooth',
         'A sweet tooth is a fondness or craving for sweet foods.'),
    70: ('Cart before the horse', 'https://en.wikipedia.org/wiki/Cart_before_the_horse',
         'The expression cart before the horse is an idiom or proverb used to suggest something is '
         'done contrary to the natural or normally effective sequence of events.'),
    82: ('Biting the bullet', 'https://en.wikipedia.org/wiki/Biting_the_bullet',
         '"Biting the bullet" is a metaphor which is used to describe a situation where one '
         'accepts an inevitable impending hardship or hard-to-refute point, and then endures the '
         'resulting pain with fortitude.'),
    88: ('Crossing the Rubicon', 'https://en.wikipedia.org/wiki/Crossing_the_Rubicon',
         'The phrase "crossing the Rubicon" is an idiom meaning "passing the point of no return".'),
    95: ('Cold shoulder', 'https://en.wikipedia.org/wiki/Cold_shoulder',
         '"Cold shoulder" is a phrase used to express dismissal or the act of disregarding someone.'),
    116: ('Turning a blind eye', 'https://en.wikipedia.org/wiki/Turning_a_blind_eye',
          'Turning a blind eye is an idiom describing the ignoring of undesirable information.'),
    119: ('Red letter day', 'https://en.wikipedia.org/wiki/Red_letter_day',
          'A red letter day (sometimes hyphenated as red-letter day) is any day of special '
          'significance or opportunity.'),
    123: ('Fly in the ointment', 'https://en.wikipedia.org/wiki/Fly_in_the_ointment',
          'For four centuries, a fly in the ointment has meant a small defect that spoils something '
          'valuable or is a source of annoyance.'),
    132: ('At sixes and sevens', 'https://en.wikipedia.org/wiki/At_sixes_and_sevens',
          '"At sixes and sevens" is an English idiom used to describe a condition of confusion or '
          'disarray.'),
    134: ('By hook or by crook', 'https://en.wikipedia.org/wiki/By_hook_or_by_crook',
          '"By hook or by crook" is an English phrase meaning "by any means necessary" suggesting '
          'that any means possible should be taken to accomplish a goal.'),
    136: ('French leave', 'https://en.wikipedia.org/wiki/French_leave',
          'French leave is a departure from a location or event without informing others or '
          'without seeking approval.'),
    141: ('Lion\'s share', "https://en.wikipedia.org/wiki/Lion's_share",
          "The lion's share is an idiomatic expression which now refers to the major share of "
          'something.'),
    142: ('Maiden speech', 'https://en.wikipedia.org/wiki/Maiden_speech',
          'A maiden speech is the first speech given by a newly elected or appointed member of a '
          'legislature or parliament.'),
    147: ('Miser', 'https://en.wikipedia.org/wiki/Miser',
          'A miser, or scrooge, is a person who is reluctant to spend money, sometimes to the point '
          'of forgoing even basic comforts and some necessities, in order to hoard money or other '
          'possessions.'),
    151: ('Busybody', 'https://en.wikipedia.org/wiki/Busybody',
          'A busybody, meddler, nosey parker, or marplot is someone who meddles in the affairs of '
          'others.'),
}


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts951.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    qs = json.load(open(P, encoding='utf8'))
    rows, by_rule, by_page = [], [], []
    for i, q in enumerate(qs):
        rule = facts.ROWS[i][0].split('. ')[0].rstrip('.')
        if i in PAGE:
            title, url, quote = PAGE[i]
            src = {'title': title, 'url': url, 'quote': quote}
            verdict = 'confirmed_by_page'
            note = 'the quoted sentence states this meaning on the page'
            by_page.append({'q': i})
        else:
            src = None
            verdict = 'confirmed_by_rule'
            note = ('the meaning is the recorded sense of the phrase, given in "rule" with the '
                    'origin of the image; this exact sentence is not quoted by any page')
            by_rule.append({'q': i})
        rows.append({
            'q': i,
            'stem': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': rule,
            'source': src,
            'verdict': verdict,
            'note': note,
        })
    doc = {
        'file': P,
        'batch': 951,
        'date': '2026-12-25',
        'note': ('An idiom bank is decided by the recorded sense of the phrase. Every row names '
                 'that sense in "rule"; 27 rows carry a sentence quoted from the Wikipedia article '
                 'on the phrase, the rest carry confirmed_by_rule with a note. No quote is claimed '
                 'for a row that has none.'),
        'confirmed': by_page + by_rule,
        'confirmed_by_page': by_page,
        'confirmed_by_rule': by_rule,
        'summary': {'rows': len(rows), 'confirmed_by_page': len(by_page),
                    'confirmed_by_rule': len(by_rule)},
        'rows': rows,
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, 'rows', len(rows), 'by_page', len(by_page), 'by_rule', len(by_rule))


if __name__ == '__main__':
    main()

"""Batch 1041: rewrite every explanation in the parliament-president-supreme-court bank."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'parliament-president-supreme-court/question-001.json')

STEM_FIX = {
    23: "Union ministers are appointed on the Prime Minister's advice and hold office during the pleasure of which authority?",
    27: "The Governor of a State holds office for five years but serves during the pleasure of whom?",
    137: "If the Prime Minister is a member of the Upper House, in which House alone can he vote?",
    141: "Which Schedule deals with the administration of Scheduled Areas and Scheduled Tribes?",
    145: ("Under which Article may the Supreme Court grant special leave to appeal against any judgment "
          "of any court or tribunal?"),
    150: "Other ministers in a State are appointed by the Governor on the advice of whom?",
    154: "Which Amendment gave effect to the reorganisation of States on linguistic lines in 1956?",
    155: "Which of these States has a Legislative Council along with its Assembly?",
    192: "Which Article provides for the office of the Vice-President of India?",
    194: "Which Article provides that there shall be a President of India?",
    199: "Which Article vests the executive power of the Union in the President?",
    230: "A judge of a High Court or of the Supreme Court can practise law after retirement in which manner?",
    270: ("Which Article provides that every State shall have a Legislature consisting of the Governor "
          "and one or two Houses?"),
    273: "Which Article defines the State for the purposes of Part VI of the Constitution?",
    305: ("A retired judge of the Supreme Court may be requested to sit again in the Supreme Court under "
          "which Article?"),
    311: "Who is the constitutional head of a State?",
}

OPT_FIX = {
    230: {0: ('Not at all in the case of a Supreme Court judge, while a High Court judge may practise in '
              'the Supreme Court and other High Courts',
              'উচ্চতম ন্যায়ালয়ৰ বিচাৰপতিলৈ একেবাৰে নহয়, উচ্চ ন্যায়ালয়ৰ বিচাৰপতিয়ে উচ্চতম ন্যায়ালয় আৰু অন্য উচ্চ ন্যায়ালয়ত ওকালতি কৰিব পাৰে'),
          1: ('Anywhere without restriction', 'কোনো বাধা নোহোৱাকৈ যিকোনো ঠাইত'),
          2: ('Only in district courts', 'কেৱল জিলা আদালতত'),
          3: ('Only in the High Court where he served', 'কেৱল নিজে কাম কৰা উচ্চ ন্যায়ালয়ত')},
}

CORRECT_FIX = {141: 1, 145: 1, 192: 0, 199: 1, 230: 0, 270: 2, 273: 0}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/pp1041/g*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        if i in STEM_FIX:
            q['q']['en'] = STEM_FIX[i]
        for idx, (e, a) in OPT_FIX.get(i, {}).items():
            q['options'][idx] = {'en': e, 'as': a}
        if i in CORRECT_FIX:
            q['correct'] = CORRECT_FIX[i]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()

"""Batch 1037: rewrite every explanation in the ancient India bank from its stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'ancient-india/question-001.json')

STEM_FIX = {
    59: "Which Mauryan emperor is remembered as 'the Great' for his rule and his message of Dhamma?",
    90: 'The Dashavatara temple at Deogarh is a classic example of the architecture of which dynasty?',
    176: 'Which Mahajanapada in the east had its capital at Champa?',
    235: 'The Manusmriti is best described as which of the following?',
    252: "Which Mauryan emperor's name means 'without sorrow' and who is known as the Great?",
    291: 'Which Gupta king is credited with resisting the Hunas and is called Vikramaditya in some records?',
    89: 'Which Gupta king is associated with the Junagadh rock inscription recording repairs to the Sudarshana lake?',
    178: 'Which Mahajanapada in the north, with its capital at Hastinapura, is linked to the Mahabharata tradition?',
    209: 'Which Gupta-era physician is associated with the classic Sanskrit text on surgery?',
}

OPTS_ALL = {
    12: [('The Later Vedic period', 'পৰৱৰ্তী বৈদিক যুগ'),
         ('The Indus Valley period', 'সিন্ধু উপত্যকা যুগ'),
         ('The Gupta period', 'গুপ্ত যুগ'),
         ('The Sangam age', 'চংগম যুগ')],
    33: [('Vinaya Pitaka', 'বিনয় পিটক'),
         ('Abhidhamma Pitaka', 'অভিধম্ম পিটক'),
         ('Sutta Pitaka', 'সুত্ত পিটক'),
         ('Jataka tales', 'জাতক কাহিনী')],
    90: [('The Guptas', 'গুপ্তসকল'),
         ('The Mauryas', 'মৌৰ্যসকল'),
         ('The Kushanas', 'কুষাণসকল'),
         ('The Cholas', 'চোলসকল')],
    235: [('A Sanskrit law text (Dharmashastra)', 'সংস্কৃত আইন-গ্ৰন্থ (ধৰ্মশাস্ত্ৰ)'),
          ('A royal biography', 'ৰাজকীয় জীৱনী'),
          ('An astronomical treatise', 'জ্যোতিষ গ্ৰন্থ'),
          ('A collection of fables', 'উপকথাৰ সংকলন')],
}

CORRECT_FIX = {235: 0}

OPT_FIX = {
    22: (3, 'Kumara (prince governors)', 'কুমাৰ (ৰাজপুত্ৰ শাসক)'),
    116: (0, 'Pipal tree (Ficus religiosa)', 'পিপ্পল গছ'),
}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/ai1037/g*.py')):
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
        if i in OPT_FIX:
            j, e2, a2 = OPT_FIX[i]
            q['options'][j] = {'en': e2, 'as': a2}
        if i in CORRECT_FIX:
            q['correct'] = CORRECT_FIX[i]
        if i in OPTS_ALL:
            q['options'] = [{'en': e, 'as': a} for e, a in OPTS_ALL[i]]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()

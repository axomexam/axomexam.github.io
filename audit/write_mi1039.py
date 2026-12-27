"""Batch 1039: rewrite every explanation in the medieval India bank from its stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'medieval-india/question-001.json')

STEM_FIX = {
    12: ("Which Mughal emperor's reign saw the Persian translation of the Upanishads, prepared with "
         "the help of Dara Shikoh?"),
    34: "Which Sultan created a spy system and a separate intelligence department to watch over his nobles?",
    72: "Which battle of 1576 was fought by Akbar's army against Maharana Pratap?",
    85: "Which Maratha commander led the Maratha army at the Third Battle of Panipat in 1761?",
    97: "Which dynasty's ruler Mihira Bhoja extended his power over the upper Ganga valley in the ninth century?",
    110: "Which Chola ruler, born Arulmozhivarman, completed the conquest of northern Sri Lanka?",
    130: "Which two artists of Akbar's court are celebrated for the illustrations of the 'Akbarnama'?",
    138: "How did the Mughal emperors keep their provincial governors under control?",
    145: "What role did the council of ministers play in Mughal rule?",
    156: "Which group formed the bulk of the population in Mughal India?",
    166: "Which Mughal province broke away under Murshid Quli Khan to become an independent kingdom after 1717?",
}

OPT_FIX = {
    12: {1: ('Shah Jahan', 'শ্বাহ জাহান')},
    138: {2: ('Through spies, inspection and frequent transfers',
              'গুপ্তচৰ, পৰিদৰ্শন আৰু সঘন বদলিৰ জৰিয়তে')},
    145: {1: ('It advised the emperor, who took the final decision',
              'সেয়া সম্ৰাটক পৰামৰ্শ দিছিল, চূড়ান্ত সিদ্ধান্ত সম্ৰাটে লৈছিল')},
    156: {1: ('The peasants who tilled the land', 'মাটি চহা কৃষকসকল')},
}

CORRECT_FIX = {130: 2}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/mi1039/g*.py')):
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

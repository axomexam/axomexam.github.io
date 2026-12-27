"""Batch 1073: write the analogy explanations from the relation the first pair shows."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1073')
import an
import render

F = 'data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/analogy/question-001.json'
AS_KIND = {'synonym': 'সমাৰ্থক শব্দ', 'antonym': 'বিপৰীত শব্দ', 'part of a whole': 'অংশ আৰু সমগ্ৰ',
           'worker and tool': 'শ্ৰমিক আৰু সঁজুলি', 'animal and its young': 'প্ৰাণী আৰু পোৱালি',
           'masculine and feminine': 'পুংলিঙ্গ আৰু স্ত্ৰীলিঙ্গ', 'country and capital': 'দেশ আৰু ৰাজধানী',
           'category and member': 'শ্ৰেণী আৰু উদাহৰণ', 'square': 'বৰ্গ', 'cube': 'ঘন',
           'letter step': 'আখৰৰ ব্যৱধান'}


def others(q, key):
    return [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]


def explain_en(kind, a, b, c, key, rest):
    o = ', '.join("'%s'" % w for w in rest)
    if kind == 'synonym':
        return ("The first pair holds two words of the same meaning: '%s' and '%s' say the same thing. The second pair "
                "must keep that relation, so the missing word has to mean the same as '%s'. '%s' carries that meaning, "
                "while %s do not. Check: \"%s means the same as %s\"." % (a, b, c, key, o, c, key))
    if kind == 'antonym':
        return ("The first pair holds two opposite words: '%s' and '%s' pull against each other. The second pair must "
                "keep that relation, so the missing word has to be the opposite of '%s'. '%s' is that opposite, while "
                "%s are not. Check: \"%s is the opposite of %s\"." % (a, b, c, key, o, c, key))
    if kind == 'part of a whole':
        return ("In the first pair the first word names a part and the second the whole it belongs to: a %s is part of "
                "a %s. The second pair must run the same way, so the answer has to be the whole that a %s belongs to. "
                "That whole is '%s', while %s are not wholes of a %s. Check: \"a %s is part of a %s\"."
                % (a, b, c, key, o, c, c, key))
    if kind == 'worker and tool':
        return ("In the first pair the first word names a worker and the second the tool that worker uses: a %s works "
                "with a %s. The second pair must run the same way, so the answer has to be the tool a %s works with. "
                "That tool is '%s', while %s are not the tools of that trade. Check: \"a %s works with a %s\"."
                % (a, b, c, key, o, c, key))
    if kind == 'animal and its young':
        return ("The first pair names an animal and its young: the young of a %s is called a %s. The second pair must "
                "run the same way, so the missing word must name the young of a %s. That word is '%s', while %s name "
                "the young of other animals. Check: \"the young of a %s is a %s\"." % (a, b, c, key, o, c, key))
    if kind == 'masculine and feminine':
        return ("The first pair gives the masculine word and its feminine form: the feminine of '%s' is '%s'. The "
                "second pair must run the same way, so the missing word must be the feminine form of '%s'. That form is '%s', "
                "while %s are different words altogether. Check: \"the feminine of %s is %s\"." % (a, b, c, key, o, c, key))
    if kind == 'country and capital':
        return ("The first pair gives a country and its capital: the capital of %s is %s. The second pair must run the "
                "same way, so the missing word must be the capital of %s. That capital is %s, while %s are cities but not its "
                "capital. Check: \"the capital of %s is %s\"." % (a, b, c, key, o, c, key))
    if kind == 'category and member':
        return ("The first pair gives a class and one thing inside it: a %s is one %s. The second pair must run the "
                "same way, so the answer must be a member of the class '%s'. '%s' is such a member, while %s belong to "
                "other classes. Check: \"a %s is a %s\"." % (b, a, c, key, o, key, c))
    if kind in ('square', 'cube'):
        verb = 'squared' if kind == 'square' else 'multiplied by itself twice'
        return ("The first pair raises the number to the second power: %s %s gives %s. The second pair must do the same "
                "to %s, and %s %s gives %s, while %s are other products. Check: \"%s %s is %s\"."
                % (a, verb, b, c, c, verb, key, o, c, verb, key))
    if kind == 'letter step':
        step = ord(b.upper()) - ord(a.upper())
        way = 'forward' if step > 0 else 'back'
        return ("The two letters of the first pair sit a fixed distance apart in the alphabet: from %s the count moves "
                "%d places %s to reach %s. The same step must be taken from %s, which lands on %s, while %s are other "
                "letters. Check: \"%s moved %d places %s is %s\"."
                % (a, abs(step), way, b, c, key, o, c, abs(step), way, key))
    return None


def explain_as(kind, a, b, c, key, rest):
    o = ', '.join("'%s'" % w for w in rest)
    k = AS_KIND.get(kind, kind)
    if kind == 'synonym':
        return ("প্ৰথম যোৰত দুটা সমাৰ্থক শব্দ আছে: '%s' আৰু '%s' এটা অৰ্থ দিয়ে। দ্বিতীয় যোৰতো সেই সম্পৰ্ক ৰাখিব "
                "লাগে, সেয়ে খালী শব্দটোৱে '%s' ৰ সৈতে একে অৰ্থ দিব লাগে। '%s' এয়ে সেই অৰ্থ দিয়ে, %s নিদিয়ে। "
                "পৰীক্ষা: \"%s ৰ অৰ্থ %s\"।" % (a, b, c, key, o, c, key))
    if kind == 'antonym':
        return ("প্ৰথম যোৰত দুটা বিপৰীত শব্দ আছে: '%s' আৰু '%s' এটাই আনটোৰ বিপৰীত। দ্বিতীয় যোৰতো সেই সম্পৰ্ক ৰাখিব "
                "লাগে, সেয়ে খালী শব্দটো '%s' ৰ বিপৰীত হ'ব লাগে। '%s' এয়ে বিপৰীত, %s নহয়। পৰীক্ষা: \"%s ৰ "
                "বিপৰীত %s\"।" % (a, b, c, key, o, c, key))
    if kind == 'part of a whole':
        return ("প্ৰথম যোৰত প্ৰথম শব্দটো এটা অংশ আৰু দ্বিতীয়টো সেই অংশ থকা সমগ্ৰ: %s এটা %s ৰ অংশ। দ্বিতীয় যোৰতো "
                "একেই ধৰণে চলিব লাগে, সেয়ে উত্তৰটো হ'ব %s যি সমগ্ৰৰ অংশ। সেই সমগ্ৰ '%s', %s নহয়। পৰীক্ষা: "
                "\"%s এটা %s ৰ অংশ\"।" % (a, b, c, key, o, c, key))
    if kind == 'worker and tool':
        return ("প্ৰথম যোৰত প্ৰথম শব্দ এজন শ্ৰমিক আৰু দ্বিতীয়টো তেওঁৰ সঁজুলি: %s এ %s ৰে কাম কৰে। দ্বিতীয় যোৰতো "
                "একেই ধৰণে চলিব লাগে, সেয়ে উত্তৰটো হ'ব %s ৰ সঁজুলি। সেই সঁজুলি '%s', %s নহয়। পৰীক্ষা: "
                "\"%s এ %s ৰে কাম কৰে\"।" % (a, b, c, key, o, c, key))
    if kind == 'animal and its young':
        return ("প্ৰথম যোৰত এটা প্ৰাণী আৰু তাৰ পোৱালি: %s ৰ পোৱালিক %s বোলে। দ্বিতীয় যোৰতো একেই ধৰণে চলিব লাগে, "
                "সেয়ে উত্তৰটো %s ৰ পোৱালিৰ নাম। সেই নাম '%s', %s আন প্ৰাণীৰ পোৱালি। পৰীক্ষা: \"%s ৰ পোৱালি "
                "%s\"।" % (a, b, c, key, o, c, key))
    if kind == 'masculine and feminine':
        return ("প্ৰথম যোৰত পুংলিঙ্গ আৰু তাৰ স্ত্ৰীলিঙ্গ ৰূপ: '%s' ৰ স্ত্ৰীলিঙ্গ '%s'। দ্বিতীয় যোৰতো একেই ধৰণে "
                "চলিব লাগে, সেয়ে উত্তৰটো '%s' ৰ স্ত্ৰীলিঙ্গ। সেই ৰূপ '%s', %s বেলেগ শব্দ। পৰীক্ষা: \"%s ৰ "
                "স্ত্ৰীলিঙ্গ %s\"।" % (a, b, c, key, o, c, key))
    if kind == 'country and capital':
        return ("প্ৰথম যোৰত এখন দেশ আৰু তাৰ ৰাজধানী: %s ৰ ৰাজধানী %s। দ্বিতীয় যোৰতো একেই ধৰণে চলিব লাগে, সেয়ে "
                "উত্তৰটো %s ৰ ৰাজধানী। সেই ৰাজধানী %s, %s চহৰ কিন্তু ৰাজধানী নহয়। পৰীক্ষা: \"%s ৰ ৰাজধানী "
                "%s\"।" % (a, b, c, key, o, c, key))
    if kind == 'category and member':
        return ("প্ৰথম যোৰত এটা শ্ৰেণী আৰু তাৰ ভিতৰৰ এটা বস্তু: %s এটা %s। দ্বিতীয় যোৰতো একেই ধৰণে চলিব লাগে, সেয়ে "
                "উত্তৰটো '%s' শ্ৰেণীৰ সদস্য হ'ব লাগে। '%s' এনে সদস্য, %s আন শ্ৰেণীৰ। পৰীক্ষা: \"%s এটা %s\"।"
                % (b, a, c, key, o, key, c))
    if kind in ('square', 'cube'):
        verb = 'বৰ্গ' if kind == 'square' else 'ঘন'
        return ("প্ৰথম যোৰত সংখ্যাটোৰ %s কৰা হৈছে: %s ৰ %s %s। দ্বিতীয় যোৰতো %s ৰ %s কৰিলে %s পোৱা যায়, %s "
                "আন পূৰণফল। পৰীক্ষা: \"%s ৰ %s %s\"।" % (verb, a, verb, b, c, verb, key, o, c, verb, key))
    if kind == 'letter step':
        step = ord(b.upper()) - ord(a.upper())
        way = 'আগলৈ' if step > 0 else 'পিছলৈ'
        return ("প্ৰথম যোৰৰ দুয়োটা আখৰ বৰ্ণমালাত এটা নিৰ্দিষ্ট দূৰত্বত আছে: %s ৰ পৰা %d স্থান %s গ'লে %s পোৱা যায়। "
                "একেই ব্যৱধান %s ৰ পৰাও ল'ব লাগে, তেতিয়া %s পোৱা যায়, %s আন আখৰ। পৰীক্ষা: \"%s ৰ পৰা %d "
                "স্থান %s গ'লে %s\"।" % (a, abs(step), way, b, c, key, o, c, abs(step), way, key))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        p = an.parse(q)
        a, b, c = p
        kind, hits = an.solve(q)
        key = q['options'][q['correct']]['en']
        rest = others(q, key)
        en = explain_en(kind, a, b, c, key, rest)
        as_ = explain_as(kind, a, b, c, key, rest)
        assert en and as_, (i, kind)
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    bad = [(i, an.solve(q)[1]) for i, q in enumerate(qs) if an.solve(q)[1] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', bad)


if __name__ == '__main__':
    main()

#!/usr/bin/env python3
"""Build four Assam Police Combo analytical-reasoning banks.

100 bilingual items per leaf, ten question types per leaf.  Answers are
computed from the stored rule tags and re-checked by
verify-combo-analytical-4.py.
"""

import itertools
import random
import re

from combo_verbal_bank import add as _add, as_num, word_opt, write_bank

def _fix_as(text):
    # Attach the genitive ৰ to the preceding word, but never eat the space
    # before a name that itself starts with ৰ (for example ৰবি).
    return re.sub(r"(?<=[A-Za-z\u0980-\u09FF]) ৰ(?=\s|।|,|$)", "ৰ", str(text))


def add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, verify):
    _add(
        rows, q_en, _fix_as(q_as),
        (correct[0], _fix_as(correct[1])),
        [(w[0], _fix_as(w[1])) for w in wrongs],
        exp_en, _fix_as(exp_as), verify,
    )


# ---------------------------------------------------------------------------
# Shared vocabulary
# ---------------------------------------------------------------------------

TERMS = [
    ("roses", "গোলাপ", "flower", "ফুল"),
    ("flowers", "ফুল", "plant", "উদ্ভিদ"),
    ("plants", "উদ্ভিদ", "living thing", "জীৱ"),
    ("dogs", "কুকুৰ", "mammal", "স্তন্যপায়ী"),
    ("mammals", "স্তন্যপায়ী", "animal", "প্ৰাণী"),
    ("animals", "প্ৰাণী", "living thing", "জীৱ"),
    ("cars", "গাড়ী", "vehicle", "বাহন"),
    ("vehicles", "বাহন", "machine", "যন্ত্ৰ"),
    ("machines", "যন্ত্ৰ", "object", "বস্তু"),
    ("teachers", "শিক্ষক", "graduate", "স্নাতক"),
    ("graduates", "স্নাতক", "professional", "পেছাদাৰী"),
    ("professionals", "পেছাদাৰী", "person", "ব্যক্তি"),
    ("doctors", "চিকিৎসক", "man", "পুৰুষ"),
    ("men", "পুৰুষ", "human", "মানুহ"),
    ("humans", "মানুহ", "person", "ব্যক্তি"),
    ("pens", "কলম", "stationery", "লিখনসামগ্ৰী"),
    ("stationery", "লিখনসামগ্ৰী", "object", "বস্তু"),
    ("objects", "বস্তু", "thing", "বস্তু"),
    ("mangoes", "আম", "fruit", "ফল"),
    ("fruits", "ফল", "food", "খাদ্য"),
    ("foods", "খাদ্য", "substance", "পদাৰ্থ"),
    ("singers", "গায়ক", "artist", "শিল্পী"),
    ("artists", "শিল্পী", "performer", "পৰিবেশক"),
    ("performers", "পৰিবেশক", "person", "ব্যক্তি"),
    ("lawyers", "অধিবক্তা", "graduate", "স্নাতক"),
    ("citizens", "নাগৰিক", "person", "ব্যক্তি"),
    ("sparrows", "চৰাই", "bird", "পক্ষী"),
    ("birds", "পক্ষী", "animal", "প্ৰাণী"),
]

# Ten term triples, each (A, B, C) with English and Assamese forms.
TRIPLES = [
    (("roses", "গোলাপ"), ("flowers", "ফুল"), ("plants", "উদ্ভিদ")),
    (("dogs", "কুকুৰ"), ("mammals", "স্তন্যপায়ী"), ("animals", "প্ৰাণী")),
    (("cars", "গাড়ী"), ("vehicles", "বাহন"), ("machines", "যন্ত্ৰ")),
    (("teachers", "শিক্ষক"), ("graduates", "স্নাতক"), ("professionals", "পেছাদাৰী")),
    (("doctors", "চিকিৎসক"), ("men", "পুৰুষ"), ("humans", "মানুহ")),
    (("pens", "কলম"), ("stationery", "লিখনসামগ্ৰী"), ("objects", "বস্তু")),
    (("mangoes", "আম"), ("fruits", "ফল"), ("foods", "খাদ্য")),
    (("singers", "গায়ক"), ("artists", "শিল্পী"), ("performers", "পৰিবেশক")),
    (("lawyers", "অধিবক্তা"), ("graduates", "স্নাতক"), ("citizens", "নাগৰিক")),
    (("sparrows", "চৰাই"), ("birds", "পক্ষী"), ("animals", "প্ৰাণী")),
]

NAMES = [
    ("Ravi", "ৰবি"), ("Sita", "সীতা"), ("Amit", "অমিত"), ("Meena", "মীনা"),
    ("Raj", "ৰাজ"), ("Kavita", "কবিতা"), ("Sunil", "সুনিল"), ("Anita", "অনিতা"),
    ("Vikram", "বিক্ৰম"), ("Priya", "প্ৰিয়া"),
]


def nm(i):
    return NAMES[i % len(NAMES)]


# ---------------------------------------------------------------------------
# Syllogism
# ---------------------------------------------------------------------------

# Statement forms are: all, no, some, some_not.  A term is (English, Assamese).
def stmt_en(kind, x, y):
    if kind == "all":
        return f"All {x} are {y}."
    if kind == "no":
        return f"No {x} are {y}."
    if kind == "some":
        return f"Some {x} are {y}."
    if kind == "some_not":
        return f"Some {x} are not {y}."
    raise ValueError(kind)


def stmt_as(kind, x, y):
    if kind == "all":
        return f"সকলো {x} {y}।"
    if kind == "no":
        return f"কোনো {x} {y} নহয়।"
    if kind == "some":
        return f"কিছু {x} {y}।"
    if kind == "some_not":
        return f"কিছু {x} {y} নহয়।"
    raise ValueError(kind)


def holds(kind, xmask, ymask):
    if kind == "all":
        return (xmask & ~ymask) == 0
    if kind == "no":
        return (xmask & ymask) == 0
    if kind == "some":
        return (xmask & ymask) != 0
    if kind == "some_not":
        return (xmask & ~ymask) != 0
    raise ValueError(kind)


def entails(premises, conclusion, domain=3):
    """Finite set-model check for three terms over a small domain."""
    terms = sorted({t for s in premises for t in s[1:]} | {t for t in conclusion[1:]})
    n = len(terms)
    full = (1 << domain) - 1
    for masks in itertools.product(range(full + 1), repeat=n):
        m = dict(zip(terms, masks))
        if all(holds(k, m[a], m[b]) for k, a, b in premises):
            if not holds(conclusion[0], m[conclusion[1]], m[conclusion[2]]):
                return False
    return True


SYL_MOODS = [
    # (premises, valid conclusion, explanation pattern)
    ([("all", "A", "B"), ("all", "B", "C")], ("all", "A", "C"),
     "All A are B and all B are C, so the group of A is inside the group of C."),
    ([("no", "A", "B"), ("all", "C", "A")], ("no", "C", "B"),
     "No A are B and all C are A, so the group of C is inside A, which is separate from B."),
    ([("all", "A", "B"), ("some", "C", "A")], ("some", "C", "B"),
     "All A are B and some C are A, so the members of C that are A are also B."),
    ([("no", "A", "B"), ("some", "C", "A")], ("some_not", "C", "B"),
     "No A are B and some C are A, so the members of C that are A are not B."),
    ([("no", "A", "B"), ("all", "C", "B")], ("no", "C", "A"),
     "No A are B and all C are B, so the group of C is separate from A."),
    ([("all", "A", "B"), ("no", "C", "B")], ("no", "C", "A"),
     "All A are B and no C are B, so the group of C is separate from A."),
    ([("some", "A", "B"), ("all", "A", "C")], ("some", "C", "B"),
     "Some A are B and all A are C, so the members of A are in both C and B; hence some C are B."),
    ([("all", "A", "B"), ("some", "A", "C")], ("some", "C", "B"),
     "All A are B and some A are C, so the members of A that are C are also B; hence some C are B."),
    ([("some_not", "A", "B"), ("all", "A", "C")], ("some_not", "C", "B"),
     "Some A are not B and all A are C, so the members of A that are not B are in C."),
    ([("no", "A", "B"), ("some", "A", "C")], ("some_not", "C", "B"),
     "No A are B and some A are C, so the members of C that are A are not B."),
]

SYL_CANDIDATES = []
for k in ["all", "no", "some", "some_not"]:
    for x in ["A", "B", "C"]:
        for y in ["A", "B", "C"]:
            if x != y:
                SYL_CANDIDATES.append((k, x, y))


def syl_apply(concl, triple):
    """Map A/B/C in a conclusion to the actual terms."""
    m = {"A": triple[0], "B": triple[1], "C": triple[2]}
    return concl[0], m[concl[1]], m[concl[2]]


def concrete(stmt, triple):
    m = {"A": triple[0], "B": triple[1], "C": triple[2]}
    return stmt[0], m[stmt[1]], m[stmt[2]]


def gen_syllogism():
    rows = []
    for mood_i, (prem, valid, why) in enumerate(SYL_MOODS):
        for triple in TRIPLES:
            wrong = []
            for cand in SYL_CANDIDATES:
                if cand == valid:
                    continue
                if entails(prem, cand):
                    continue
                wrong.append(cand)
                if len(wrong) == 3:
                    break
            assert len(wrong) == 3, (mood_i, triple, wrong)

            p_en = " ".join(stmt_en(concrete(st, triple)[0], concrete(st, triple)[1][0], concrete(st, triple)[2][0]) for st in prem)
            p_as = " ".join(stmt_as(concrete(st, triple)[0], concrete(st, triple)[1][1], concrete(st, triple)[2][1]) for st in prem)
            ck, cx, cy = concrete(valid, triple)
            c_en = stmt_en(ck, cx[0], cy[0])
            c_as = stmt_as(ck, cx[1], cy[1])
            w_en, w_as = [], []
            for w in wrong:
                wk, wx, wy = concrete(w, triple)
                w_en.append(stmt_en(wk, wx[0], wy[0]))
                w_as.append(stmt_as(wk, wx[1], wy[1]))
            q_en = f"Statements: {p_en} Which conclusion follows?"
            q_as = f"বিবৃতি: {p_as} কোনটো সিদ্ধান্ত অনুসৰণ কৰে?"
            exp_en = re.sub(r"\bA\b", triple[0][0], why)
            exp_en = re.sub(r"\bB\b", triple[1][0], exp_en)
            exp_en = re.sub(r"\bC\b", triple[2][0], exp_en)
            exp_as = f"প্ৰদত্ত বিবৃতিবোৰৰ পৰা “{c_as}” নিশ্চিতভাৱে অনুসৰণ কৰে; আনবোৰ নিশ্চিত নহয়।"
            add(rows, q_en, q_as, word_opt(c_en, c_as),
                [word_opt(a, b) for a, b in zip(w_en, w_as)],
                exp_en, exp_as, ("syl", {"mood": mood_i}))
    return rows


# ---------------------------------------------------------------------------
# Statement and conclusion
# ---------------------------------------------------------------------------

SC_OPTIONS = [
    ("Only conclusion I follows.", "কেৱল সিদ্ধান্ত I অনুসৰণ কৰে।", "I"),
    ("Only conclusion II follows.", "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।", "II"),
    ("Both conclusions I and II follow.", "সিদ্ধান্ত I আৰু II দুয়োটা অনুসৰণ কৰে।", "both"),
    ("Neither conclusion I nor II follows.", "সিদ্ধান্ত I আৰু II কোনোটোৱেই অনুসৰণ নকৰে।", "none"),
]

CONDITIONS = [
    ("it rains", "the ground gets wet", "বৰষুণ দিয়ে", "মাটি তিতি যায়"),
    ("the switch is on", "the lamp glows", "স্বিচ অন থাকে", "চাকি জ্বলে"),
    ("a number is divisible by 4", "it is even", "এটা সংখ্যা ৪ৰে বিভাজ্য", "সেইটো যুগ্ম"),
    ("a student studies regularly", "the student passes", "এজন ছাত্ৰে নিয়মিত পঢ়ে", "ছাত্ৰজনে পাছ কৰে"),
    ("the door is locked", "the room is safe", "দুৱাৰ বন্ধ থাকে", "কোঠাটো সুৰক্ষিত থাকে"),
    ("water is heated to 100°C", "it boils", "পানী ১০০°C লৈ গৰম কৰা হয়", "পানী উতলি যায়"),
    ("a person is a doctor", "the person has a medical degree", "এজন ব্যক্তি চিকিৎসক", "ব্যক্তিজনৰ চিকিৎসা ডিগ্ৰী আছে"),
    ("the train is late", "the meeting is delayed", "ৰে'ল পলম হয়", "সভা পলম হয়"),
    ("a plant gets sunlight", "it grows", "এটা উদ্ভিদে সূৰ্যৰ পোহৰ পায়", "সেইটো বাঢ়ে"),
    ("a shape is a square", "it has four equal sides", "এটা আকৃতি বৰ্গ", "ইয়াৰ চাৰিটা সমান বাহু থাকে"),
]


def gen_statement():
    rows = []

    def add_sc(typ, q_en, q_as, c1_en, c1_as, c2_en, c2_as, key, exp_en, exp_as):
        q_en = "Read the following statements carefully. " + q_en
        q_as = "তলৰ বিবৃতিবোৰ মনোযোগেৰে পঢ়ক। " + q_as
        correct = next(o for o in SC_OPTIONS if o[2] == key)
        wrongs = [o for o in SC_OPTIONS if o[2] != key]
        add(rows, q_en, q_as, word_opt(correct[0], correct[1]),
            [word_opt(o[0], o[1]) for o in wrongs],
            exp_en, exp_as, ("sc", {"t": typ}))

    def ing(name, term):
        return f"{name} is in the group of {term[0]}."

    def ing_as(name, term):
        return f"{name} {term[1]} ৰ দলত আছে।"

    def not_ing(name, term):
        return f"{name} is not in the group of {term[0]}."

    def not_ing_as(name, term):
        return f"{name} {term[1]} ৰ দলত নাই।"

    for i, triple in enumerate(TRIPLES):
        a, b, c = triple
        x, x_as = nm(i)

        # 1. All A are B; X in A. -> only I
        add_sc("all_x_a",
               f"Statements: All {a[0]} are {b[0]}. {ing(x, a)} Conclusions: I. {ing(x, b)} II. {not_ing(x, b)} Which of the following is correct?",
               f"বিবৃতি: সকলো {a[1]} {b[1]}। {ing_as(x_as, a)} সিদ্ধান্ত: I. {ing_as(x_as, b)} II. {not_ing_as(x_as, b)} তলৰ কোনটো শুদ্ধ?",
               ing(x, b), ing_as(x_as, b), not_ing(x, b), not_ing_as(x_as, b), "I",
               f"All {a[0]} are {b[0]}; {x} is in the group of {a[0]}, so {x} must be in the group of {b[0]}. The negative conclusion is false.",
               f"সকলো {a[1]} {b[1]}; {x_as} {a[1]} ৰ দলত, সেয়ে {x_as} {b[1]} ৰ দলত থাকিবই। ঋণাত্মক সিদ্ধান্তটো মিছা।")

        # 2. All A are B; X not in B. -> only II
        add_sc("all_x_not_b",
               f"Statements: All {a[0]} are {b[0]}. {not_ing(x, b)} Conclusions: I. {ing(x, a)} II. {not_ing(x, a)} Which of the following is correct?",
               f"বিবৃতি: সকলো {a[1]} {b[1]}। {not_ing_as(x_as, b)} সিদ্ধান্ত: I. {ing_as(x_as, a)} II. {not_ing_as(x_as, a)} তলৰ কোনটো শুদ্ধ?",
               ing(x, a), ing_as(x_as, a), not_ing(x, a), not_ing_as(x_as, a), "II",
               f"If {x} were in the group of {a[0]}, {x} would have to be in the group of {b[0]}. But {x} is not in {b[0]}, so {x} cannot be in {a[0]}. Only II follows.",
               f"যদি {x_as} {a[1]} ৰ দলত হয়, তেন্তে {x_as} {b[1]} ৰ দলত হ'ব লাগিছিল। কিন্তু {x_as} {b[1]} ৰ দলত নাই, সেয়ে {x_as} {a[1]} ৰ দলত নহয়। কেৱল II অনুসৰণ কৰে।")

        # 3. No A is B; X in A. -> only I
        add_sc("no_x_a",
               f"Statements: No {a[0]} are {b[0]}. {ing(x, a)} Conclusions: I. {not_ing(x, b)} II. {ing(x, b)} Which of the following is correct?",
               f"বিবৃতি: কোনো {a[1]} {b[1]} নহয়। {ing_as(x_as, a)} সিদ্ধান্ত: I. {not_ing_as(x_as, b)} II. {ing_as(x_as, b)} তলৰ কোনটো শুদ্ধ?",
               not_ing(x, b), not_ing_as(x_as, b), ing(x, b), ing_as(x_as, b), "I",
               f"No {a[0]} are {b[0]} and {x} is in {a[0]}, so {x} cannot be in {b[0]}. Only I follows.",
               f"কোনো {a[1]} {b[1]} নহয় আৰু {x_as} {a[1]} ৰ দলত, সেয়ে {x_as} {b[1]} ৰ দলত নহয়। কেৱল I অনুসৰণ কৰে।")

        # 4. Some A are B; All B are C. -> both
        add_sc("some_all",
               f"Statements: Some {a[0]} are {b[0]}. All {b[0]} are {c[0]}. Conclusions: I. Some {a[0]} are {c[0]}. II. Some {c[0]} are {a[0]}. Which of the following is correct?",
               f"বিবৃতি: কিছু {a[1]} {b[1]}। সকলো {b[1]} {c[1]}। সিদ্ধান্ত: I. কিছু {a[1]} {c[1]}। II. কিছু {c[1]} {a[1]}। তলৰ কোনটো শুদ্ধ?",
               f"Some {a[0]} are {c[0]}.", f"কিছু {a[1]} {c[1]}।",
               f"Some {c[0]} are {a[0]}.", f"কিছু {c[1]} {a[1]}।", "both",
               f"Some {a[0]} are {b[0]}, and all {b[0]} are {c[0]}; those {a[0]} are therefore {c[0]}. So some {a[0]} are {c[0]}, and by conversion some {c[0]} are {a[0]}.",
               f"কিছু {a[1]} {b[1]}, আৰু সকলো {b[1]} {c[1]}; সেই {a[1]} {c[1]}। সেয়ে কিছু {a[1]} {c[1]}, আৰু পৰিবৰ্তনত কিছু {c[1]} {a[1]}।")

        # 5. All A are B; Some C are A. -> both
        add_sc("all_some",
               f"Statements: All {a[0]} are {b[0]}. Some {c[0]} are {a[0]}. Conclusions: I. Some {c[0]} are {b[0]}. II. Some {b[0]} are {c[0]}. Which of the following is correct?",
               f"বিবৃতি: সকলো {a[1]} {b[1]}। কিছু {c[1]} {a[1]}। সিদ্ধান্ত: I. কিছু {c[1]} {b[1]}। II. কিছু {b[1]} {c[1]}। তলৰ কোনটো শুদ্ধ?",
               f"Some {c[0]} are {b[0]}.", f"কিছু {c[1]} {b[1]}।",
               f"Some {b[0]} are {c[0]}.", f"কিছু {b[1]} {c[1]}।", "both",
               f"All {a[0]} are {b[0]} and some {c[0]} are {a[0]}, so those {c[0]} are {b[0]}. Hence some {c[0]} are {b[0]} and some {b[0]} are {c[0]}.",
               f"সকলো {a[1]} {b[1]} আৰু কিছু {c[1]} {a[1]}, সেয়ে সেই {c[1]} {b[1]}। সেয়ে কিছু {c[1]} {b[1]} আৰু কিছু {b[1]} {c[1]}।")

        # 6. All A are B; X in B. -> neither
        add_sc("all_x_b",
               f"Statements: All {a[0]} are {b[0]}. {ing(x, b)} Conclusions: I. {ing(x, a)} II. {not_ing(x, a)} Which of the following is correct?",
               f"বিবৃতি: সকলো {a[1]} {b[1]}। {ing_as(x_as, b)} সিদ্ধান্ত: I. {ing_as(x_as, a)} II. {not_ing_as(x_as, a)} তলৰ কোনটো শুদ্ধ?",
               ing(x, a), ing_as(x_as, a), not_ing(x, a), not_ing_as(x_as, a), "none",
               f"All {a[0]} are {b[0]}, but not every {b[0]} is {a[0]}. {x} is in {b[0]} and may or may not be in {a[0]}; neither conclusion is guaranteed.",
               f"সকলো {a[1]} {b[1]}, কিন্তু সকলো {b[1]} {a[1]} নহয়। {x_as} {b[1]} ৰ দলত আৰু {a[1]} ৰ দলত থাকিবও পাৰে, নাথাকিবও পাৰে; কোনোটো সিদ্ধান্ত নিশ্চিত নহয়।")

        # 7. Some A are B; X in A. -> neither
        add_sc("some_x_a",
               f"Statements: Some {a[0]} are {b[0]}. {ing(x, a)} Conclusions: I. {ing(x, b)} II. {not_ing(x, b)} Which of the following is correct?",
               f"বিবৃতি: কিছু {a[1]} {b[1]}। {ing_as(x_as, a)} সিদ্ধান্ত: I. {ing_as(x_as, b)} II. {not_ing_as(x_as, b)} তলৰ কোনটো শুদ্ধ?",
               ing(x, b), ing_as(x_as, b), not_ing(x, b), not_ing_as(x_as, b), "none",
               f"Only some {a[0]} are {b[0]}; {x} is in {a[0]}, but {x} may or may not be one of those {b[0]}. Neither conclusion follows.",
               f"কেৱল কিছু {a[1]} {b[1]}; {x_as} {a[1]} ৰ দলত, কিন্তু {x_as} সেই {b[1]} ৰ দলত থাকিবও পাৰে, নাথাকিবও পাৰে। কোনোটো সিদ্ধান্ত অনুসৰণ নকৰে।")

        # 8. No A is B; X in A. -> only II
        add_sc("no_x_a_rev",
               f"Statements: No {a[0]} are {b[0]}. {ing(x, a)} Conclusions: I. {ing(x, b)} II. {not_ing(x, b)} Which of the following is correct?",
               f"বিবৃতি: কোনো {a[1]} {b[1]} নহয়। {ing_as(x_as, a)} সিদ্ধান্ত: I. {ing_as(x_as, b)} II. {not_ing_as(x_as, b)} তলৰ কোনটো শুদ্ধ?",
               ing(x, b), ing_as(x_as, b), not_ing(x, b), not_ing_as(x_as, b), "II",
               f"No {a[0]} are {b[0]} and {x} is in {a[0]}, so {x} is not in {b[0]}. Only II follows.",
               f"কোনো {a[1]} {b[1]} নহয় আৰু {x_as} {a[1]} ৰ দলত, সেয়ে {x_as} {b[1]} ৰ দলত নহয়। কেৱল II অনুসৰণ কৰে।")

    for i, (p_en, q_en, p_as, q_as) in enumerate(CONDITIONS):
        # 9. If P then Q; P. -> only I
        add_sc("if_p_then_q_p",
               f"Statements: If {p_en}, then {q_en}. {p_en.capitalize()}. Conclusions: I. The stated result occurs. II. The stated result does not occur. Which of the following is correct?",
               f"বিবৃতি: যদি {p_as}, তেন্তে {q_as}। {p_as}। সিদ্ধান্ত: I. উল্লিখিত ফলাফল ঘটে। II. উল্লিখিত ফলাফল নঘটে। তলৰ কোনটো শুদ্ধ?",
               "The stated result occurs.", "উল্লিখিত ফলাফল ঘটে।",
               "The stated result does not occur.", "উল্লিখিত ফলাফল নঘটে।", "I",
               f"The statement says {p_en} is sufficient for {q_en}. Since {p_en} happened, {q_en} must follow; the negative conclusion is false.",
               f"বিবৃতিটোৱে কয় {p_as} হ'লে {q_as}। {p_as} ঘটিছে, সেয়ে {q_as} হ'বই; ঋণাত্মক সিদ্ধান্তটো মিছা।")

        # 10. If P then Q; Q. -> neither
        add_sc("if_p_then_q_q",
               f"Statements: If {p_en}, then {q_en}. {q_en.capitalize()}. Conclusions: I. The stated condition occurs. II. The stated condition does not occur. Which of the following is correct?",
               f"বিবৃতি: যদি {p_as}, তেন্তে {q_as}। {q_as}। সিদ্ধান্ত: I. উল্লিখিত চৰ্ত পূৰণ হয়। II. উল্লিখিত চৰ্ত পূৰণ নহয়। তলৰ কোনটো শুদ্ধ?",
               "The stated condition occurs.", "উল্লিখিত চৰ্ত পূৰণ হয়।",
               "The stated condition does not occur.", "উল্লিখিত চৰ্ত পূৰণ নহয়।", "none",
               f"If {p_en} then {q_en}, but {q_en} can happen for other reasons too. {q_en} alone does not prove {p_en}, so neither conclusion follows.",
               f"{p_as} হ'লে {q_as}, কিন্তু {q_as} আন কাৰণতো হ'ব পাৰে। কেৱল {q_as} দেখিয়েই {p_as} প্ৰমাণ নহয়, সেয়ে কোনোটো সিদ্ধান্ত অনুসৰণ নকৰে।")

    return rows

# ---------------------------------------------------------------------------
# Venn diagrams
# ---------------------------------------------------------------------------

CAT = {
    "Cats": "মেকুৰী", "Dogs": "কুকুৰ", "Cows": "গৰু",
    "Roses": "গোলাপ", "Lotuses": "পদুম", "Lilies": "লিলি",
    "Cars": "গাড়ী", "Buses": "বাছ", "Trains": "ৰে'ল",
    "Pens": "কলম", "Pencils": "পেঞ্চিল", "Erasers": "ৰবৰ",
    "Mangoes": "আম", "Apples": "আপেল", "Bananas": "কল",
    "Tables": "মেজ", "Chairs": "চকী", "Beds": "খাট",
    "Cricket": "ক্ৰিকেট", "Football": "ফুটবল", "Hockey": "হকী",
    "Assam": "অসম", "Bihar": "বিহাৰ", "Kerala": "কেৰালা",
    "Gold": "সোণ", "Silver": "ৰূপ", "Copper": "তাম",
    "Flowers": "ফুল", "Plants": "উদ্ভিদ", "Foods": "খাদ্য",
    "Vehicles": "বাহন", "Machines": "যন্ত্ৰ", "Fruits": "ফল",
    "Graduates": "স্নাতক", "Humans": "মানুহ",
    "Squares": "বৰ্গ", "Rectangles": "আয়ত", "Quadrilaterals": "চতুৰ্ভুজ",
    "Sparrows": "চৰাই", "Birds": "পক্ষী", "Animals": "প্ৰাণী",
    "Teachers": "শিক্ষক", "Novels": "উপন্যাস", "Books": "কিতাপ",
    "Printed materials": "মুদ্ৰিত সামগ্ৰী", "Buildings": "অট্টালিকা",
    "Stones": "শিল", "Rocks": "শিলা", "Circles": "বৃত্ত", "Fish": "মাছ",
    "Furniture": "আচবাব", "Objects": "বস্তু",
    "Red things": "ৰঙা বস্তু", "Yellow things": "হালধীয়া বস্তু",
    "Small things": "সৰু বস্তু", "Women": "মহিলা",
    "Long things": "দীঘল বস্তু", "Wooden things": "কাঠৰ বস্তু",
    "Metal things": "ধাতুৰ বস্তু", "Stationery": "লিখনসামগ্ৰী",
    "Indian states": "ভাৰতৰ ৰাজ্য", "Metals": "ধাতু", "Crows": "কাউৰী",
    "Singers": "গায়ক", "Artists": "শিল্পী", "Engineers": "অভিযন্তা",
    "Nurses": "নাৰ্ছ", "Workers": "কৰ্মী", "Players": "খেলুৱৈ",
    "Boys": "ল'ৰা", "Poets": "কবি", "Writers": "লেখক",
    "Farmers": "কৃষক", "Scientists": "বিজ্ঞানী", "Researchers": "গৱেষক",
    "Lawyers": "অধিবক্তা", "Men": "পুৰুষ", "Indians": "ভাৰতীয়",
    "Doctors": "চিকিৎসক", "Performers": "পৰিবেশক",
    "Girls": "ছোৱালী", "Students": "ছাত্ৰ", "People": "মানুহ",
    "Schools": "বিদ্যালয়", "Rooms": "কোঠা", "Water bodies": "জলাশয়",
    "Maps": "মানচিত্ৰ", "Trees": "গছ", "Hospitals": "চিকিৎসালয়",
    "Gardens": "বাগান", "Roads": "পথ", "Markets": "বজাৰ",
    "Libraries": "পুথিভঁৰাল", "Forests": "অৰণ্য", "Rivers": "নদী",
    "Sports": "খেল", "Coins": "মুদ্ৰা", "Money": "ধন",
    "Polluted things": "প্ৰদূষিত বস্তু", "Green things": "সেউজীয়া বস্তু",
    "Patients": "ৰোগী", "Pink things": "গোলাপী বস্তু", "Blue things": "নীলা বস্তু",
    "Sweet things": "মিঠা বস্তু", "Brown things": "বাদামী বস্তু",
}

VENN_PATTERNS = [
    {
        "en": "Three separate circles", "as": "তিনিটা পৃথক বৃত্ত",
        "why_en": "The groups {A}, {B} and {C} are mutually disjoint, so they are shown as three separate circles.",
        "why_as": "গোট {A}, {B} আৰু {C} পৰস্পৰ পৃথক, সেয়ে তিনিটা পৃথক বৃত্তৰে দেখুওৱা হয়।",
        "triples": [
            ("Cats", "Dogs", "Cows"), ("Roses", "Lotuses", "Lilies"),
            ("Cars", "Buses", "Trains"), ("Pens", "Pencils", "Erasers"),
            ("Mangoes", "Apples", "Bananas"), ("Tables", "Chairs", "Beds"),
            ("Cricket", "Football", "Hockey"), ("Assam", "Bihar", "Kerala"),
            ("Gold", "Silver", "Copper"), ("Sparrows", "Crows", "Fish"),
        ],
    },
    {
        "en": "Three circles one inside another", "as": "এটাৰ ভিতৰত আনটো এনেদৰে তিনিটা বৃত্ত",
        "why_en": "The group {A} is inside {B}, and {B} is inside {C}, so the three circles are nested.",
        "why_as": "গোট {A} {B} ৰ ভিতৰত, আৰু {B} {C} ৰ ভিতৰত, সেয়ে তিনিটা বৃত্ত এটাৰ ভিতৰত আনটো হৈ থাকে।",
        "triples": [
            ("Roses", "Flowers", "Plants"), ("Cars", "Vehicles", "Machines"),
            ("Mangoes", "Fruits", "Foods"), ("Squares", "Rectangles", "Quadrilaterals"),
            ("Sparrows", "Birds", "Animals"), ("Teachers", "Graduates", "Humans"),
            ("Novels", "Books", "Printed materials"), ("Apples", "Fruits", "Foods"),
            ("Chairs", "Furniture", "Objects"), ("Tables", "Furniture", "Objects"),
        ],
    },
    {
        "en": "One circle inside another, and the third separate", "as": "এটা বৃত্ত আনটোৰ ভিতৰত, আৰু তৃতীয়টো পৃথক",
        "why_en": "The group {A} is inside {B}, while {C} is separate from both, so one circle is inside another and the third is separate.",
        "why_as": "গোট {A} {B} ৰ ভিতৰত, আনহাতে {C} দুয়োটাৰ পৰা পৃথক, সেয়ে এটা বৃত্ত আনটোৰ ভিতৰত আৰু তৃতীয়টো পৃথক।",
        "triples": [
            ("Roses", "Flowers", "Cars"), ("Cars", "Vehicles", "Buildings"),
            ("Mangoes", "Fruits", "Stones"), ("Squares", "Rectangles", "Circles"),
            ("Sparrows", "Birds", "Fish"), ("Teachers", "Graduates", "Cars"),
            ("Novels", "Books", "Pens"), ("Apples", "Fruits", "Rocks"),
            ("Chairs", "Furniture", "Trees"), ("Coins", "Money", "Trees"),
        ],
    },
    {
        "en": "One circle inside another, and the third overlaps the outer circle", "as": "এটা বৃত্ত আনটোৰ ভিতৰত, তৃতীয়টো বাহিৰৰ বৃত্তটোৰ সৈতে কটাকটি কৰে",
        "why_en": "The group {A} is inside {B}; {C} overlaps {B} but is not inside it, so the third circle overlaps the outer circle.",
        "why_as": "গোট {A} {B} ৰ ভিতৰত; {C} এ {B} ৰ সৈতে কটাকটি কৰে কিন্তু তাৰ ভিতৰত নাই, সেয়ে তৃতীয় বৃত্তে বাহিৰৰ বৃত্তটোৰ সৈতে কটাকটি কৰে।",
        "triples": [
            ("Flowers", "Plants", "Red things"), ("Cars", "Vehicles", "Red things"),
            ("Fruits", "Foods", "Yellow things"), ("Books", "Printed materials", "Red things"),
            ("Birds", "Animals", "Small things"), ("Students", "People", "Women"),
            ("Chairs", "Furniture", "Wooden things"), ("Rivers", "Water bodies", "Polluted things"),
            ("Trees", "Plants", "Green things"), ("Doctors", "Humans", "Patients"),
        ],
    },
    {
        "en": "One circle inside another, and the third overlaps the inner circle", "as": "এটা বৃত্ত আনটোৰ ভিতৰত, তৃতীয়টো ভিতৰৰ বৃত্তটোৰ সৈতে কটাকটি কৰে",
        "why_en": "The group {A} is inside {B}; {C} overlaps {A} (the inner circle) and extends outside {B}, so the third circle overlaps the inner circle.",
        "why_as": "গোট {A} {B} ৰ ভিতৰত; {C} এ {A} (ভিতৰৰ বৃত্ত) ৰ সৈতে কটাকটি কৰে আৰু {B} ৰ বাহিৰলৈকে যায়, সেয়ে তৃতীয় বৃত্তে ভিতৰৰ বৃত্তটোৰ সৈতে কটাকটি কৰে।",
        "triples": [
            ("Roses", "Flowers", "Pink things"), ("Cars", "Vehicles", "Blue things"),
            ("Mangoes", "Fruits", "Sweet things"), ("Squares", "Rectangles", "Blue things"),
            ("Sparrows", "Birds", "Brown things"), ("Teachers", "Graduates", "Women"),
            ("Novels", "Books", "Long things"), ("Apples", "Fruits", "Green things"),
            ("Tables", "Furniture", "Wooden things"), ("Coins", "Money", "Metal things"),
        ],
    },
    {
        "en": "Two separate circles inside a third circle", "as": "তৃতীয় এটা বৃত্তৰ ভিতৰত দুটা পৃথক বৃত্ত",
        "why_en": "The groups {A} and {B} are separate and both are inside {C}, so two separate circles lie inside a third circle.",
        "why_as": "গোট {A} আৰু {B} পৃথক আৰু দুয়োটা {C} ৰ ভিতৰত, সেয়ে তৃতীয় বৃত্তৰ ভিতৰত দুটা পৃথক বৃত্ত থাকে।",
        "triples": [
            ("Cats", "Dogs", "Animals"), ("Roses", "Lotuses", "Flowers"),
            ("Cars", "Buses", "Vehicles"), ("Pens", "Pencils", "Stationery"),
            ("Mangoes", "Apples", "Fruits"), ("Tables", "Chairs", "Furniture"),
            ("Cricket", "Football", "Sports"), ("Assam", "Bihar", "Indian states"),
            ("Gold", "Silver", "Metals"), ("Sparrows", "Crows", "Birds"),
        ],
    },
    {
        "en": "Two overlapping circles inside a third circle", "as": "তৃতীয় এটা বৃত্তৰ ভিতৰত দুটা কটাকটি কৰা বৃত্ত",
        "why_en": "The groups {A} and {B} overlap and both are inside {C}, so two overlapping circles lie inside a third circle.",
        "why_as": "গোট {A} আৰু {B} কটাকটি কৰে আৰু দুয়োটা {C} ৰ ভিতৰত, সেয়ে তৃতীয় বৃত্তৰ ভিতৰত দুটা কটাকটি কৰা বৃত্ত থাকে।",
        "triples": [
            ("Doctors", "Men", "Humans"), ("Singers", "Artists", "People"),
            ("Engineers", "Men", "Graduates"), ("Nurses", "Women", "Workers"),
            ("Players", "Students", "People"), ("Writers", "Poets", "Artists"),
            ("Farmers", "Men", "Workers"), ("Scientists", "Women", "Researchers"),
            ("Lawyers", "Men", "Graduates"), ("Singers", "Women", "Artists"),
        ],
    },
    {
        "en": "Two overlapping circles and one separate", "as": "দুটো কটাকটি কৰা বৃত্ত আৰু এটা পৃথক",
        "why_en": "The groups {A} and {B} overlap, while {C} is separate from both, so two circles overlap and the third is separate.",
        "why_as": "গোট {A} আৰু {B} কটাকটি কৰে, আনহাতে {C} দুয়োটাৰ পৰা পৃথক, সেয়ে দুটা বৃত্ত কটাকটি কৰে আৰু তৃতীয়টো পৃথক।",
        "triples": [
            ("Doctors", "Men", "Cars"), ("Singers", "Artists", "Stones"),
            ("Teachers", "Women", "Cars"), ("Engineers", "Men", "Trees"),
            ("Nurses", "Women", "Rocks"), ("Players", "Students", "Pens"),
            ("Writers", "Poets", "Buildings"), ("Farmers", "Men", "Rivers"),
            ("Scientists", "Women", "Chairs"), ("Lawyers", "Men", "Buses"),
        ],
    },
    {
        "en": "Three mutually overlapping circles", "as": "তিনিওটা পৰস্পৰ কটাকটি কৰা বৃত্ত",
        "why_en": "Each pair among {A}, {B} and {C} can overlap, so the three circles overlap one another.",
        "why_as": "{A}, {B} আৰু {C} ৰ প্ৰতিটো যোৰে কটাকটি কৰিব পাৰে, সেয়ে তিনিওটা বৃত্ত পৰস্পৰ কটাকটি কৰে।",
        "triples": [
            ("Doctors", "Men", "Indians"), ("Singers", "Women", "Performers"),
            ("Teachers", "Women", "Workers"), ("Engineers", "Men", "Indians"),
            ("Players", "Students", "Boys"), ("Writers", "Women", "Artists"),
            ("Farmers", "Men", "Indians"), ("Doctors", "Women", "Researchers"),
            ("Lawyers", "Men", "Indians"), ("Engineers", "Women", "Workers"),
        ],
    },
    {
        "en": "One circle overlaps each of two separate circles", "as": "এটা বৃত্তই দুটা পৃথক বৃত্তৰ প্ৰতিটোৰ সৈতে কটাকটি কৰে",
        "why_en": "The group {A} overlaps both {B} and {C}, while {B} and {C} are separate, so one circle overlaps each of two separate circles.",
        "why_as": "গোট {A} এ {B} আৰু {C} দুয়োটাৰ সৈতে কটাকটি কৰে, আনহাতে {B} আৰু {C} পৃথক, সেয়ে এটা বৃত্তই দুটা পৃথক বৃত্তৰ প্ৰতিটোৰ সৈতে কটাকটি কৰে।",
        "triples": [
            ("Doctors", "Men", "Women"), ("Teachers", "Men", "Women"),
            ("Engineers", "Men", "Women"), ("Players", "Boys", "Girls"),
            ("Writers", "Men", "Women"), ("Farmers", "Men", "Women"),
            ("Scientists", "Men", "Women"), ("Lawyers", "Men", "Women"),
            ("Nurses", "Men", "Women"), ("Singers", "Boys", "Girls"),
        ],
    },
]


def venn_options(pattern_i):
    # Correct option first, then three different wrong arrangement descriptions.
    idxs = [pattern_i, (pattern_i + 1) % 10, (pattern_i + 3) % 10, (pattern_i + 6) % 10]
    return [(VENN_PATTERNS[i]["en"], VENN_PATTERNS[i]["as"]) for i in idxs]


def gen_venn():
    rows = []
    for pi, pat in enumerate(VENN_PATTERNS):
        for triple in pat["triples"]:
            a, b, c = triple
            q_en = f"Which relationship best represents {a}, {b} and {c}?"
            q_as = f"{CAT[a]}, {CAT[b]} আৰু {CAT[c]} ৰ মাজৰ সম্পৰ্ক কোনটোৱে সঠিকভাৱে দেখুৱায়?"
            opts = venn_options(pi)
            exp_en = pat["why_en"].format(A=a, B=b, C=c)
            exp_as = pat["why_as"].format(A=CAT[a], B=CAT[b], C=CAT[c])
            add(rows, q_en, q_as, word_opt(*opts[0]),
                [word_opt(*o) for o in opts[1:]], exp_en, exp_as,
                ("venn", {"pattern": pi, "triple": list(triple)}))
    return rows


# ---------------------------------------------------------------------------
# Seating arrangement (linear row, left to right)
# ---------------------------------------------------------------------------

PEOPLE = ["A", "B", "C", "D", "E", "F"]


def ord_en(n):
    return {1: "1st", 2: "2nd", 3: "3rd", 4: "4th", 5: "5th", 6: "6th"}[n]


def ord_as(n):
    return {1: "১ম", 2: "২য়", 3: "৩য়", 4: "৪ৰ্থ", 5: "৫ম", 6: "৬ষ্ঠ"}[n]


def clue_true(c, perm):
    k = c[0]
    pos = {p: i for i, p in enumerate(perm)}
    if k == "endL":
        return pos[c[1]] == 0
    if k == "endR":
        return pos[c[1]] == len(perm) - 1
    if k == "immL":
        return pos[c[1]] + 1 == pos[c[2]]
    if k == "immR":
        return pos[c[1]] == pos[c[2]] + 1
    if k == "secL":
        return pos[c[1]] + 2 == pos[c[2]]
    if k == "secR":
        return pos[c[1]] == pos[c[2]] + 2
    if k == "between":
        a, b, c2 = pos[c[1]], pos[c[2]], pos[c[3]]
        return min(b, c2) < a < max(b, c2)
    if k == "notEnd":
        return pos[c[1]] not in (0, len(perm) - 1)
    if k == "leftOf":
        return pos[c[1]] < pos[c[2]]
    if k == "rightOf":
        return pos[c[1]] > pos[c[2]]
    if k == "position":
        return pos[c[1]] == c[2] - 1
    if k == "notAdj":
        return abs(pos[c[1]] - pos[c[2]]) > 1
    raise ValueError(k)


def clue_text(c):
    k = c[0]
    if k == "endL":
        return f"{c[1]} sits at the extreme left.", f"{c[1]} একেবাৰে বাওঁফালে বহে।"
    if k == "endR":
        return f"{c[1]} sits at the extreme right.", f"{c[1]} একেবাৰে সোঁফালে বহে।"
    if k == "immL":
        return f"{c[1]} sits immediately to the left of {c[2]}.", f"{c[1]} এ {c[2]} ৰ ঠিক বাওঁফালে বহে।"
    if k == "immR":
        return f"{c[1]} sits immediately to the right of {c[2]}.", f"{c[1]} এ {c[2]} ৰ ঠিক সোঁফালে বহে।"
    if k == "secL":
        return f"{c[1]} sits second to the left of {c[2]}.", f"{c[1]} এ {c[2]} ৰ বাওঁফালে দ্বিতীয় স্থানত বহে।"
    if k == "secR":
        return f"{c[1]} sits second to the right of {c[2]}.", f"{c[1]} এ {c[2]} ৰ সোঁফালে দ্বিতীয় স্থানত বহে।"
    if k == "between":
        return f"{c[1]} sits somewhere between {c[2]} and {c[3]}.", f"{c[1]} এ {c[2]} আৰু {c[3]} ৰ মাজত ক'ৰবাত বহে।"
    if k == "notEnd":
        return f"{c[1]} does not sit at either end.", f"{c[1]} কোনো মূৰত বহা নাই।"
    if k == "leftOf":
        return f"{c[1]} sits to the left of {c[2]}.", f"{c[1]} এ {c[2]} ৰ বাওঁফালে বহে।"
    if k == "rightOf":
        return f"{c[1]} sits to the right of {c[2]}.", f"{c[1]} এ {c[2]} ৰ সোঁফালে বহে।"
    if k == "position":
        return f"{c[1]} sits at position {ord_en(c[2])} from the left.", f"{c[1]} বাওঁফালৰ পৰা {ord_as(c[2])} স্থানত বহে।"
    if k == "notAdj":
        return f"{c[1]} and {c[2]} are not adjacent.", f"{c[1]} আৰু {c[2]} ওচৰা-ওচৰি নহয়।"
    raise ValueError(k)


def all_clues(perm):
    n = len(perm)
    out = []
    out.append(("endL", perm[0]))
    out.append(("endR", perm[-1]))
    for i, p in enumerate(perm):
        out.append(("position", p, i + 1))
        if i not in (0, n - 1):
            out.append(("notEnd", p))
    for i in range(n):
        for j in range(n):
            if i == j:
                continue
            if i + 1 == j:
                out.append(("immL", perm[i], perm[j]))
                out.append(("immR", perm[j], perm[i]))
            if i + 2 == j:
                out.append(("secL", perm[i], perm[j]))
                out.append(("secR", perm[j], perm[i]))
            if i < j:
                out.append(("leftOf", perm[i], perm[j]))
                out.append(("rightOf", perm[j], perm[i]))
            if abs(i - j) > 1:
                out.append(("notAdj", perm[i], perm[j]))
    for i in range(n):
        for j in range(n):
            for k in range(n):
                if len({i, j, k}) == 3 and min(j, k) < i < max(j, k):
                    out.append(("between", perm[i], perm[j], perm[k]))
    return out


def solve(clues, n):
    out = []
    for perm in itertools.permutations(PEOPLE[:n], n):
        if all(clue_true(c, perm) for c in clues):
            out.append(perm)
    return out


def make_seating(qtype, n, rng, need):
    """Return one (perm, clues, q_en, q_as, correct, wrongs, exp_en, exp_as)."""
    for _ in range(800):
        perm = list(PEOPLE[:n])
        rng.shuffle(perm)
        pool = all_clues(perm)
        rng.shuffle(pool)
        # Keep the clue set short but sufficient.
        for size in range(3, min(7, len(pool)) + 1):
            clues = pool[:size]
            sols = solve(clues, n)
            if len(sols) != 1:
                continue
            # Build the requested question and answer.
            if qtype == 1:
                q_en, q_as = "Who sits in the middle?", "মাজত কোন বহে?"
                ans = perm[n // 2]
                wrong = [p for p in PEOPLE[:n] if p != ans]
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. Therefore {ans} sits in the middle."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। সেয়ে মাজত {ans} বহে।"
            elif qtype in (2, 3):
                ans = perm[0] if qtype == 2 else perm[-1]
                side_en = "extreme left" if qtype == 2 else "extreme right"
                side_as = "একেবাৰে বাওঁফালে" if qtype == 2 else "একেবাৰে সোঁফালে"
                q_en = f"Who sits at the {side_en}?"
                q_as = f"{side_as} কোন বহে?"
                wrong = [p for p in PEOPLE[:n] if p != ans]
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. Therefore {ans} sits at the {side_en}."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। সেয়ে {side_as} {ans} বহে।"
            elif qtype in (4, 5):
                # Pick a person with the required neighbour.
                idxs = list(range(1, n - 1))
                rng.shuffle(idxs)
                x = None
                for idx in idxs:
                    if qtype == 4 and idx + 1 < n:
                        x = perm[idx]
                        ans = perm[idx + 1]
                        break
                    if qtype == 5 and idx - 1 >= 0:
                        x = perm[idx]
                        ans = perm[idx - 1]
                        break
                if x is None:
                    continue
                side_en = "right" if qtype == 4 else "left"
                side_as = "সোঁফালে" if qtype == 4 else "বাওঁফালে"
                q_en = f"Who sits immediately to the {side_en} of {x}?"
                q_as = f"{x} ৰ ঠিক {side_as} কোন বহে?"
                wrong = [p for p in PEOPLE[:n] if p != ans]
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. Immediately to the {side_en} of {x} is {ans}."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। {x} ৰ ঠিক {side_as} {ans} বহে।"
            elif qtype in (6, 7):
                if n < 4:
                    continue
                idxs = list(range(n))
                rng.shuffle(idxs)
                x = None
                for idx in idxs:
                    if qtype == 6 and idx + 2 < n:
                        x = perm[idx]
                        ans = perm[idx + 2]
                        break
                    if qtype == 7 and idx - 2 >= 0:
                        x = perm[idx]
                        ans = perm[idx - 2]
                        break
                if x is None:
                    continue
                side_en = "right" if qtype == 6 else "left"
                side_as = "সোঁফালে" if qtype == 6 else "বাওঁফালে"
                q_en = f"Who sits second to the {side_en} of {x}?"
                q_as = f"{x} ৰ {side_as} দ্বিতীয় স্থানত কোন বহে?"
                wrong = [p for p in PEOPLE[:n] if p != ans]
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. Second to the {side_en} of {x} is {ans}."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। {x} ৰ {side_as} দ্বিতীয় স্থানত {ans} বহে।"
            elif qtype == 8:
                pairs = [(perm[i], perm[i + 2]) for i in range(n - 2)]
                rng.shuffle(pairs)
                if not pairs:
                    continue
                x, y = pairs[0]
                ans = perm[perm.index(x) + 1]
                q_en = f"Who sits between {x} and {y}?"
                q_as = f"{x} আৰু {y} ৰ মাজত কোন বহে?"
                wrong = [p for p in PEOPLE[:n] if p != ans]
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. Between {x} and {y} sits {ans}."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। {x} আৰু {y} ৰ মাজত {ans} বহে।"
            elif qtype == 9:
                x = rng.choice(perm)
                k = perm.index(x) + 1
                ans = f"{ord_en(k)} from the left"
                ans_as = f"বাওঁফালৰ পৰা {ord_as(k)}"
                q_en = f"What is {x}'s position from the left?"
                q_as = f"বাওঁফালৰ পৰা {x} ৰ স্থান কি?"
                wrong = []
                for j in range(1, n + 1):
                    if j == k:
                        continue
                    wrong.append((f"{ord_en(j)} from the left", f"বাওঁফালৰ পৰা {ord_as(j)}"))
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. So {x} is at position {ord_en(k)} from the left."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। সেয়ে বাওঁফালৰ পৰা {x} ৰ স্থান {ord_as(k)}।"
            elif qtype == 10:
                ends = (perm[0], perm[-1])
                ans = f"{ends[0]} and {ends[1]}"
                ans_as = f"{ends[0]} আৰু {ends[1]}"
                q_en = "Which pair sits at the two ends?"
                q_as = "দুয়ো মূৰত কোন দুজন বহে?"
                wrong = []
                for a in PEOPLE[:n]:
                    for b in PEOPLE[:n]:
                        if a >= b:
                            continue
                        if (a, b) == tuple(sorted(ends)):
                            continue
                        wrong.append((f"{a} and {b}", f"{a} আৰু {b}"))
                exp_en = f"The only order satisfying all the clues is {', '.join(perm)} from left to right. The two ends are {ends[0]} and {ends[1]}."
                exp_as = f"সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ {', '.join(perm)}। দুয়ো মূৰত {ends[0]} আৰু {ends[1]} বহে।"
            else:
                raise ValueError(qtype)

            if qtype == 9:
                correct_opt = (ans, ans_as)
                wrong_opts = wrong[:3]
            elif qtype == 10:
                correct_opt = (ans, ans_as)
                wrong_opts = wrong[:3]
            else:
                correct_opt = (ans, ans)
                wrong_opts = [(p, p) for p in wrong[:3]]
            if len(wrong_opts) < 3:
                continue
            return perm, clues, q_en, q_as, correct_opt, wrong_opts, exp_en, exp_as
    raise RuntimeError(f"could not build seating qtype {qtype}")


def gen_seating():
    rows = []
    rng = random.Random(20261129)
    for qtype in range(1, 11):
        n = 5 if qtype in (1, 2, 3, 4, 5, 8, 10) else 6
        made = 0
        tries = 0
        while made < 10 and tries < 5000:
            tries += 1
            try:
                perm, clues, q_en, q_as, correct, wrongs, exp_en, exp_as = make_seating(qtype, n, rng, made)
            except RuntimeError:
                break
            clue_en = " ".join(clue_text(c)[0] for c in clues)
            clue_as = " ".join(clue_text(c)[1] for c in clues)
            full_q_en = f"Five people sit in a row facing north. {clue_en} {q_en}" if n == 5 else f"Six people sit in a row facing north. {clue_en} {q_en}"
            full_q_as = f"পাঁচজন লোকে উত্তৰমুখী হৈ এশাৰীত বহে। {clue_as} {q_as}" if n == 5 else f"ছয়জন লোকে উত্তৰমুখী হৈ এশাৰীত বহে। {clue_as} {q_as}"
            try:
                add(rows, full_q_en, full_q_as, word_opt(*correct),
                    [word_opt(*w) for w in wrongs], exp_en, exp_as,
                    ("seat", {"type": qtype, "n": n, "clues": [list(c) for c in clues], "perm": perm}))
            except ValueError:
                continue
            made += 1
        print(f"seating type {qtype}: {made}")
        if made < 10:
            raise RuntimeError(f"seating type {qtype} only {made}")
    return rows


# ---------------------------------------------------------------------------
# Puzzles: ordering puzzles over five people
# ---------------------------------------------------------------------------

PUZZLE_PEOPLE = ["A", "B", "C", "D", "E"]

PUZZLE_TYPES = [
    ("height", "tallest"), ("height", "shortest"), ("height", "second_tallest"),
    ("weight", "heaviest"), ("weight", "lightest"),
    ("age", "oldest"), ("age", "youngest"),
    ("floor", "top"), ("floor", "bottom"), ("floor", "third"),
]

PUZZLE_ASK = {
    "tallest": ("Who is the tallest?", "আটাইতকৈ ওখ কোন?", -1),
    "shortest": ("Who is the shortest?", "আটাইতকৈ চাপ কোন?", 0),
    "second_tallest": ("Who is the second tallest?", "দ্বিতীয় আটাইতকৈ ওখ কোন?", -2),
    "heaviest": ("Who is the heaviest?", "আটাইতকৈ গধুৰ কোন?", -1),
    "lightest": ("Who is the lightest?", "আটাইতকৈ লঘু কোন?", 0),
    "oldest": ("Who is the oldest?", "আটাইতকৈ ডাঙৰ কোন?", -1),
    "youngest": ("Who is the youngest?", "আটাইতকৈ সৰু কোন?", 0),
    "top": ("Who lives on the top floor?", "আটাইতকৈ ওপৰৰ মজিয়াত কোন থাকে?", -1),
    "bottom": ("Who lives on the bottom floor?", "আটাইতকৈ তলৰ মজিয়াত কোন থাকে?", 0),
    "third": ("Who lives on the third floor?", "তৃতীয় মজিয়াত কোন থাকে?", 2),
}


def puzzle_clue_text(kind, a, b):
    if kind == "height":
        return f"{a} is shorter than {b}.", f"{a} {b} তকৈ চাপ।"
    if kind == "weight":
        return f"{a} is lighter than {b}.", f"{a} {b} তকৈ লঘু।"
    if kind == "age":
        return f"{a} is younger than {b}.", f"{a} {b} তকৈ সৰু।"
    return f"{a} lives on a lower floor than {b}.", f"{a} {b} তকৈ তলৰ মজিয়াত থাকে।"


def puzzle_solve(clues):
    out = []
    for perm in itertools.permutations(PUZZLE_PEOPLE):
        pos = {p: i for i, p in enumerate(perm)}
        if all(pos[a] < pos[b] for a, b in clues):
            out.append(perm)
    return out


def puzzle_order(kind, rng):
    for _ in range(400):
        order = list(PUZZLE_PEOPLE)
        rng.shuffle(order)
        pairs = [(order[i], order[j]) for i in range(5) for j in range(i + 1, 5)]
        rng.shuffle(pairs)
        for size in range(4, 7):
            clues = pairs[:size]
            if len(puzzle_solve(clues)) == 1:
                return order, clues
    raise RuntimeError("could not build puzzle order")


def puzzle_explanation(kind, order, answer, ask):
    order_en = ", ".join(order)
    if kind == "height":
        order_line_en = f"The only order from shortest to tallest is {order_en}."
        order_line_as = f"একমাত্ৰ ক্ৰম চাপৰৰ পৰা ওখলৈ {order_en}।"
        answer_en = f"Therefore {answer} is the {ask.replace('_', ' ')}."
        answer_as = f"সেয়ে {answer} আটাইতকৈ {('ওখ' if ask == 'tallest' else 'চাপ')}।" if ask in ("tallest", "shortest") else f"সেয়ে {answer} দ্বিতীয় আটাইতকৈ ওখ।"
    elif kind == "weight":
        order_line_en = f"The only order from lightest to heaviest is {order_en}."
        order_line_as = f"একমাত্ৰ ক্ৰম লঘুৰ পৰা গধুৰলৈ {order_en}।"
        answer_en = f"Therefore {answer} is the {ask}."
        answer_as = f"সেয়ে {answer} আটাইতকৈ {('গধুৰ' if ask == 'heaviest' else 'লঘু')}।"
    elif kind == "age":
        order_line_en = f"The only order from youngest to oldest is {order_en}."
        order_line_as = f"একমাত্ৰ ক্ৰম সৰুৰ পৰা ডাঙৰলৈ {order_en}।"
        answer_en = f"Therefore {answer} is the {ask}."
        answer_as = f"সেয়ে {answer} আটাইতকৈ {('ডাঙৰ' if ask == 'oldest' else 'সৰু')}।"
    else:
        order_line_en = f"The only order from floor 1 to floor 5 is {order_en}."
        order_line_as = f"একমাত্ৰ ক্ৰম ১ম মজিয়াৰ পৰা ৫ম মজিয়ালৈ {order_en}।"
        if ask == "top":
            answer_en = f"Therefore {answer} lives on the top floor."
            answer_as = f"সেয়ে আটাইতকৈ ওপৰৰ মজিয়াত {answer} থাকে।"
        elif ask == "bottom":
            answer_en = f"Therefore {answer} lives on the bottom floor."
            answer_as = f"সেয়ে আটাইতকৈ তলৰ মজিয়াত {answer} থাকে।"
        else:
            answer_en = f"Therefore {answer} lives on the third floor."
            answer_as = f"সেয়ে তৃতীয় মজিয়াত {answer} থাকে।"
    return f"{order_line_en} {answer_en}", f"{order_line_as} {answer_as}"


def gen_puzzles():
    rows = []
    rng = random.Random(20261130)
    for kind, ask in PUZZLE_TYPES:
        made = 0
        tries = 0
        while made < 10 and tries < 3000:
            tries += 1
            order, clues = puzzle_order(kind, rng)
            q_en, q_as, idx = PUZZLE_ASK[ask]
            ans = order[idx]
            wrong = [p for p in PUZZLE_PEOPLE if p != ans]
            rng.shuffle(wrong)
            wrong = wrong[:3]
            clue_en = " ".join(puzzle_clue_text(kind, a, b)[0] for a, b in clues)
            clue_as = " ".join(puzzle_clue_text(kind, a, b)[1] for a, b in clues)
            exp_en, exp_as = puzzle_explanation(kind, order, ans, ask)
            try:
                add(rows, f"{clue_en} {q_en}", f"{clue_as} {q_as}",
                    word_opt(ans, ans), [word_opt(p, p) for p in wrong],
                    exp_en, exp_as,
                    ("puzzle", {"kind": kind, "ask": ask, "order": order, "clues": [list(c) for c in clues]}))
            except ValueError:
                continue
            made += 1
        print(f"puzzles {kind}/{ask}: {made}")
        if made < 10:
            raise RuntimeError(f"puzzles {kind}/{ask} only {made}")
    return rows


# ---------------------------------------------------------------------------
# Arithmetic reasoning: ten everyday-arithmetic patterns
# ---------------------------------------------------------------------------

ARITH_ITEMS = [
    ("pens", "pen", "কলম"), ("pencils", "pencil", "পেঞ্চিল"),
    ("books", "book", "কিতাপ"), ("notebooks", "notebook", "নোটবুক"),
    ("bananas", "banana", "কল"), ("mangoes", "mango", "আম"),
    ("eggs", "egg", "কণী"), ("chairs", "chair", "চকী"),
]


def wrong_ints(ans, rng):
    out = []
    deltas = [1, -1, 2, -2, 3, -3, 5, -5, 10, -10, max(1, ans // 10), -max(1, ans // 10), ans, -ans]
    for d in deltas:
        v = ans + d
        if v > 0 and v != ans and v not in out:
            out.append(v)
        if len(out) == 3:
            return out
    v = ans + 4
    while len(out) < 3:
        if v not in out and v != ans:
            out.append(v)
        v += 1
    return out


def pick_wrongs(ans, candidates):
    out = []
    for v in candidates:
        if v > 0 and v != ans and v not in out:
            out.append(v)
        if len(out) == 3:
            return out
    v = ans + 1
    while len(out) < 3:
        if v not in out and v != ans:
            out.append(v)
        v += 1
    return out


def gen_arithmetic():
    rows = []
    seen = set()
    rng = random.Random(20261131)
    for typ in range(1, 11):
        made = 0
        tries = 0
        while made < 10 and tries < 4000:
            tries += 1
            if typ == 1:
                a = rng.choice([4, 5, 6, 8, 10, 12, 15, 20])
                unit = rng.randint(3, 40)
                c = a * unit
                b = rng.choice([v for v in range(2, 3 * a + 1) if v != a])
                ans = b * unit
                plural, singular, item_as = rng.choice(ARITH_ITEMS)
                q_en = f"If {a} {plural} cost Rs {c}, what do {b} {plural} cost?"
                q_as = f"যদি {as_num(a)} টা {item_as}ৰ দাম {as_num(c)} টকা, তেন্তে {as_num(b)} টা {item_as}ৰ দাম কিমান?"
                exp_en = f"One {singular} costs {c} / {a} = Rs {unit}, so {b} {plural} cost {b} x {unit} = Rs {ans}."
                exp_as = f"এটা {item_as}ৰ দাম {as_num(c)} / {as_num(a)} = {as_num(unit)} টকা, সেয়ে {as_num(b)} টাৰ দাম {as_num(b)} x {as_num(unit)} = {as_num(ans)} টকা।"
                correct = word_opt(f"Rs {ans}", f"{as_num(ans)} টকা")
                wrongs = [word_opt(f"Rs {v}", f"{as_num(v)} টকা") for v in pick_wrongs(ans, [unit*(b+1), unit*(b-1), c, unit*(b+2)])]
                params = {"a": a, "unit": unit, "c": c, "b": b}
                unit_kind = "money"
            elif typ == 2:
                a, b, c = rng.sample([1, 2, 3, 4, 5], 3)
                k = rng.randint(10, 90)
                total = (a + b + c) * k
                ans = a * k
                q_en = f"Rs {total} is divided among A, B and C in the ratio {a}:{b}:{c}. What is A's share?"
                q_as = f"{as_num(total)} টকা A, B আৰু C ৰ মাজত {as_num(a)}:{as_num(b)}:{as_num(c)} অনুপাতত ভাগ কৰা হয়। A ৰ অংশ কিমান?"
                exp_en = f"The total ratio parts are {a}+{b}+{c} = {a+b+c}, so one part is {total}/{a+b+c} = Rs {k} and A gets {a} x {k} = Rs {ans}."
                exp_as = f"মুঠ অনুপাতৰ অংশ {as_num(a)}+{as_num(b)}+{as_num(c)} = {as_num(a+b+c)}, সেয়ে এটা অংশ {as_num(total)}/{as_num(a+b+c)} = {as_num(k)} টকা আৰু A ৰ অংশ {as_num(a)} x {as_num(k)} = {as_num(ans)} টকা।"
                correct = word_opt(f"Rs {ans}", f"{as_num(ans)} টকা")
                wrongs = [word_opt(f"Rs {v}", f"{as_num(v)} টকা") for v in pick_wrongs(ans, [b*k, c*k, total, (a+b)*k])]
                params = {"a": a, "b": b, "c": c, "k": k, "total": total}
                unit_kind = "money"
            elif typ == 3:
                avg = rng.randint(25, 80)
                nums = [avg + rng.randint(-12, 12) for _ in range(4)]
                ans = 5 * avg - sum(nums)
                if ans <= 0 or ans > 250:
                    continue
                q_en = f"The average of five numbers is {avg}. Four of them are {nums[0]}, {nums[1]}, {nums[2]} and {nums[3]}. What is the fifth number?"
                q_as = f"পাঁচটা সংখ্যাৰ গড় {as_num(avg)}। তাৰ চাৰিটা হৈছে {as_num(nums[0])}, {as_num(nums[1])}, {as_num(nums[2])} আৰু {as_num(nums[3])}। পঞ্চমটো সংখ্যা কিমান?"
                exp_en = f"The total of five numbers is 5 x {avg} = {5*avg}. The four given numbers add to {sum(nums)}, so the fifth is {5*avg} - {sum(nums)} = {ans}."
                exp_as = f"পাঁচটা সংখ্যাৰ মুঠ {as_num(5)} x {as_num(avg)} = {as_num(5*avg)}। দিয়া চাৰিটা সংখ্যাৰ যোগফল {as_num(sum(nums))}, সেয়ে পঞ্চমটো {as_num(5*avg)} - {as_num(sum(nums))} = {as_num(ans)}।"
                correct = word_opt(str(ans), as_num(ans))
                wrongs = [word_opt(str(v), as_num(v)) for v in pick_wrongs(ans, [ans+5, ans-5, ans+10, ans-10])]
                params = {"avg": avg, "nums": nums}
                unit_kind = "number"
            elif typ == 4:
                N = rng.choice([200, 300, 400, 500, 600, 800, 1200, 1500])
                p = rng.choice([5, 10, 12, 15, 20, 25, 30, 40])
                ans = N * p // 100
                q_en = f"What is {p}% of {N}?"
                q_as = f"{as_num(N)} ৰ {as_num(p)}% কিমান?"
                exp_en = f"{p}% of {N} = {N} x {p}/100 = {ans}."
                exp_as = f"{as_num(N)} ৰ {as_num(p)}% = {as_num(N)} x {as_num(p)}/১০০ = {as_num(ans)}।"
                correct = word_opt(str(ans), as_num(ans))
                wrongs = [word_opt(str(v), as_num(v)) for v in pick_wrongs(ans, [N*p//10, N*p//1000, N*(p+5)//100, N*(p-5)//100])]
                params = {"N": N, "p": p}
                unit_kind = "number"
            elif typ == 5:
                x, y, ans = rng.choice([(6, 12, 4), (10, 15, 6), (12, 24, 8), (20, 30, 12), (8, 24, 6), (15, 10, 6), (18, 9, 6), (30, 20, 12), (40, 60, 24), (5, 20, 4)])
                q_en = f"A can do a piece of work in {x} days and B can do it in {y} days. Working together, in how many days will they finish it?"
                q_as = f"A এ এটা কাম {as_num(x)} দিনত আৰু B এ {as_num(y)} দিনত কৰিব পাৰে। একেলগে কাম কৰিলে কিমান দিনত শেষ কৰিব?"
                exp_en = f"In one day A does 1/{x} and B does 1/{y} of the work. Together they do 1/{x} + 1/{y} = {x+y}/{x*y}, so the time is {x*y}/{x+y} = {ans} days."
                exp_as = f"এদিনত A এ ১/{as_num(x)} আৰু B এ ১/{as_num(y)} অংশ কৰে। একেলগে ১/{as_num(x)} + ১/{as_num(y)} = {as_num(x+y)}/{as_num(x*y)}, সেয়ে সময় {as_num(x*y)}/{as_num(x+y)} = {as_num(ans)} দিন।"
                correct = word_opt(f"{ans} days", f"{as_num(ans)} দিন")
                wrongs = [word_opt(f"{v} days", f"{as_num(v)} দিন") for v in pick_wrongs(ans, [x+y, abs(x-y), x, y])]
                params = {"x": x, "y": y}
                unit_kind = "days"
            elif typ == 6:
                s = rng.choice([30, 40, 45, 50, 60, 72, 80])
                t = rng.choice([2, 3, 4, 5, 6])
                ans = s * t
                q_en = f"A car travels at a speed of {s} km/h for {t} hours. What distance does it cover?"
                q_as = f"এখন গাড়ীয়ে {as_num(s)} কিমি/ঘণ্টা বেগেৰে {as_num(t)} ঘণ্টা ভ্ৰমণ কৰে। ই কিমান দূৰত্ব অতিক্ৰম কৰে?"
                exp_en = f"Distance = speed x time = {s} x {t} = {ans} km."
                exp_as = f"দূৰত্ব = গতি x সময় = {as_num(s)} x {as_num(t)} = {as_num(ans)} কিমি।"
                correct = word_opt(f"{ans} km", f"{as_num(ans)} কিমি")
                wrongs = [word_opt(f"{v} km", f"{as_num(v)} কিমি") for v in pick_wrongs(ans, [s*(t+1), s*(t-1), (s+10)*t, (s-10)*t])]
                params = {"s": s, "t": t}
                unit_kind = "km"
            elif typ == 7:
                P = rng.choice([1000, 1200, 1500, 2000, 2500, 3000, 4000, 5000])
                R = rng.choice([5, 6, 8, 10, 12])
                T = rng.choice([2, 3, 4, 5])
                ans = P * R * T // 100
                q_en = f"Find the simple interest on Rs {P} at {R}% per annum for {T} years."
                q_as = f"{as_num(P)} টকাৰ ওপৰত বছৰি {as_num(R)}% হাৰত {as_num(T)} বছৰৰ সৰল সুত নিৰ্ণয় কৰা।"
                exp_en = f"Simple interest = P x R x T / 100 = {P} x {R} x {T} / 100 = Rs {ans}."
                exp_as = f"সৰল সুত = P x R x T / ১০০ = {as_num(P)} x {as_num(R)} x {as_num(T)} / ১০০ = {as_num(ans)} টকা।"
                correct = word_opt(f"Rs {ans}", f"{as_num(ans)} টকা")
                wrongs = [word_opt(f"Rs {v}", f"{as_num(v)} টকা") for v in pick_wrongs(ans, [P*R*T//1000, P*R//100, P*T, P*R*T//10])]
                params = {"P": P, "R": R, "T": T}
                unit_kind = "money"
            elif typ == 8:
                CP = rng.choice([200, 400, 500, 800, 1000, 1200, 1500])
                p = rng.choice([5, 10, 15, 20, 25])
                ans = CP * (100 + p) // 100
                q_en = f"An article bought for Rs {CP} is sold at a profit of {p}%. What is the selling price?"
                q_as = f"{as_num(CP)} টকাত কিনা এটা বস্তু {as_num(p)}% লাভত বিক্ৰী কৰা হয়। বিক্ৰী মূল্য কিমান?"
                exp_en = f"Selling price = cost price x (100 + profit%)/100 = {CP} x {100+p}/100 = Rs {ans}."
                exp_as = f"বিক্ৰী মূল্য = ক্ৰয় মূল্য x (১০০ + লাভ%)/১০০ = {as_num(CP)} x {as_num(100+p)}/১০০ = {as_num(ans)} টকা।"
                correct = word_opt(f"Rs {ans}", f"{as_num(ans)} টকা")
                wrongs = [word_opt(f"Rs {v}", f"{as_num(v)} টকা") for v in pick_wrongs(ans, [CP*(100-p)//100, CP+p, CP*(100+p)//100+10, CP*(100+p)//100-10])]
                params = {"CP": CP, "p": p}
                unit_kind = "money"
            elif typ == 9:
                k, m, n = rng.choice([(3, 2, 8), (3, 2, 10), (3, 2, 12), (3, 2, 15), (3, 2, 20), (4, 3, 5), (4, 3, 8), (4, 3, 10), (5, 3, 5), (5, 3, 10)])
                ans = n * (m - 1) // (k - m)
                q_en = f"A father is {k} times as old as his son. After {n} years, he will be {m} times as old as his son. What is the son's present age?"
                q_as = f"এজন পিতৃৰ বয়স তেওঁৰ পুত্ৰৰ {as_num(k)} গুণ। {as_num(n)} বছৰৰ পিছত তেওঁ পুত্ৰৰ {as_num(m)} গুণ হ'ব। পুত্ৰৰ বৰ্তমান বয়স কিমান?"
                exp_en = f"Let the son be x. Then {k}x + {n} = {m}(x + {n}), so {k}x + {n} = {m}x + {m*n}, giving x = {ans}. The son is {ans} years old."
                exp_as = f"পুত্ৰৰ বয়স x ধৰা হওক। তেন্তে {as_num(k)}x + {as_num(n)} = {as_num(m)}(x + {as_num(n)}), সেয়ে x = {as_num(ans)}। পুত্ৰৰ বয়স {as_num(ans)} বছৰ।"
                correct = word_opt(f"{ans} years", f"{as_num(ans)} বছৰ")
                wrongs = [word_opt(f"{v} years", f"{as_num(v)} বছৰ") for v in pick_wrongs(ans, [ans+2, ans-2, ans+5, ans-5])]
                params = {"k": k, "m": m, "n": n}
                unit_kind = "years"
            else:
                a, b = rng.choice([(1, 4), (1, 3), (2, 5), (3, 5), (1, 5), (2, 3), (3, 8), (5, 8)])
                C = b * rng.choice([10, 12, 15, 20])
                added = C * (b - a) // b
                ans = C
                q_en = f"A tank is {a}/{b} full. Adding {added} litres fills it completely. What is the capacity of the tank?"
                q_as = f"এটা টেংক {as_num(a)}/{as_num(b)} অংশ পূৰ্ণ। {as_num(added)} লিটাৰ যোগ কৰিলে ই সম্পূৰ্ণৰূপে পূৰ হয়। টেংকটোৰ ধাৰণক্ষমতা কিমান?"
                exp_en = f"The empty part is {b-a}/{b} of the capacity. So {b-a}/{b} of C = {added}, giving C = {added} x {b}/{b-a} = {ans} litres."
                exp_as = f"খালী অংশ ধাৰণক্ষমতাৰ {as_num(b-a)}/{as_num(b)}। সেয়ে C ৰ {as_num(b-a)}/{as_num(b)} = {as_num(added)}, সেয়ে C = {as_num(added)} x {as_num(b)}/{as_num(b-a)} = {as_num(ans)} লিটাৰ।"
                correct = word_opt(f"{ans} litres", f"{as_num(ans)} লিটাৰ")
                wrongs = [word_opt(f"{v} litres", f"{as_num(v)} লিটাৰ") for v in pick_wrongs(ans, [added*b//a, added*b//(b-a), C+added, C-added])]
                params = {"a": a, "b": b, "C": C, "added": added}
                unit_kind = "litres"
            if q_en in seen:
                continue
            try:
                add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as,
                    ("arith", {"type": typ, "params": params, "answer": ans, "unit": unit_kind}))
            except ValueError:
                continue
            seen.add(q_en)
            made += 1
        print(f"arithmetic type {typ}: {made}")
        if made < 10:
            raise RuntimeError(f"arithmetic type {typ} only {made}")
    return rows



if __name__ == "__main__":
    write_bank("syllogism", gen_syllogism())
    write_bank("statement-conclusion", gen_statement())
    write_bank("venn-diagrams", gen_venn())
    write_bank("seating-arrangement", gen_seating())
    write_bank("puzzles", gen_puzzles())
    write_bank("arithmetic-reasoning", gen_arithmetic())

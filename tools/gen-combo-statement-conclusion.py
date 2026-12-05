#!/usr/bin/env python3
"""Statement and conclusion: 20 formal patterns x 6 hard bilingual questions."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_reasoning_bank import add_bi, write_bank

TERMS = [
    (("roses", "flowers", "plants"), ("গোলাপ", "ফুল", "উদ্ভিদ")),
    (("dogs", "mammals", "animals"), ("কুকুৰ", "স্তন্যপায়ী", "প্ৰাণী")),
    (("cars", "vehicles", "machines"), ("গাড়ী", "বাহন", "যন্ত্ৰ")),
    (("teachers", "graduates", "citizens"), ("শিক্ষক", "স্নাতক", "নাগৰিক")),
    (("pens", "stationery", "tools"), ("কলম", "লিখনসামগ্ৰী", "সঁজুলি")),
    (("mangoes", "fruits", "foods"), ("আম", "ফল", "খাদ্য")),
    (("singers", "artists", "performers"), ("গায়ক", "শিল্পী", "পৰিবেশক")),
    (("lawyers", "graduates", "professionals"), ("অধিবক্তা", "স্নাতক", "পেছাদাৰী")),
    (("doctors", "graduates", "professionals"), ("চিকিৎসক", "স্নাতক", "পেছাদাৰী")),
    (("engineers", "graduates", "citizens"), ("অভিযন্তা", "স্নাতক", "নাগৰিক")),
    (("birds", "animals", "living beings"), ("চৰাই", "প্ৰাণী", "জীৱ")),
    (("chairs", "furniture", "household items"), ("চকী", "আচবাব", "ঘৰুৱা সামগ্ৰী")),
    (("novels", "books", "printed works"), ("উপন্যাস", "কিতাপ", "মুদ্ৰিত কৰ্ম")),
    (("rivers", "water bodies", "natural resources"), ("নদী", "জলাশয়", "প্ৰাকৃতিক সম্পদ")),
    (("gold ornaments", "metal objects", "valuable items"), ("সোণৰ অলংকাৰ", "ধাতুৰ বস্তু", "মূল্যবান সামগ্ৰী")),
    (("rice plants", "cereals", "crops"), ("ধান গছ", "শস্য", "ফচল")),
    (("tigers", "animals", "predators"), ("বাঘ", "প্ৰাণী", "চিকাৰী")),
    (("clouds", "vapours", "formations"), ("ডাৱৰ", "বাষ্প", "গঠন")),
    (("stars", "celestial bodies", "objects"), ("তৰা", "মহাকাশীয় বস্তু", "বস্তু")),
    (("islands", "land masses", "geographical features"), ("দ্বীপ", "ভূখণ্ড", "ভৌগোলিক বৈশিষ্ট্য")),
]

COND = [
    ("it rains", "the ground gets wet", "বৰষুণ হয়", "মাটি তিতি যায়", "বৰষুণ নহয়", "মাটি তিতা নহয়"),
    ("water is heated to 100°C", "it boils", "পানী 100°C লৈ গৰম কৰা হয়", "পানী উতলি যায়", "পানী 100°C লৈ গৰম কৰা নহয়", "পানী উতলি নাযায়"),
    ("a number is divisible by 6", "it is divisible by 3", "সংখ্যাটো 6 ৰে বিভাজ্য", "সংখ্যাটো 3 ৰে বিভাজ্য", "সংখ্যাটো 6 ৰে বিভাজ্য নহয়", "সংখ্যাটো 3 ৰে বিভাজ্য নহয়"),
    ("a figure is a square", "it has four equal sides", "আকৃতিটো বৰ্গ", "আকৃতিৰ চাৰিটা সমান বাহু থাকে", "আকৃতিটো বৰ্গ নহয়", "আকৃতিৰ চাৰিটা সমান বাহু নাথাকে"),
    ("a student studies regularly", "the student passes", "ছাত্ৰজনে নিয়মিত পঢ়ে", "ছাত্ৰজন উত্তীৰ্ণ হয়", "ছাত্ৰজনে নিয়মিত নপঢ়ে", "ছাত্ৰজন উত্তীৰ্ণ নহয়"),
    ("the switch is on", "the lamp glows", "সুইচ অন থাকে", "চাকিটি জ্বলে", "সুইচ অন নাথাকে", "চাকিটি নাজ্বলে"),
]
NAMES = [("Ravi", "ৰবি"), ("Sita", "সীতা"), ("Meena", "মীনা"), ("Vikram", "বিক্ৰম"), ("Rahul", "ৰাহুল"), ("Anjali", "অঞ্জলী")]
OPT = [
    ("Only conclusion I follows.", "কেৱল সিদ্ধান্ত I অনুসৰণ কৰে।"),
    ("Only conclusion II follows.", "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে।"),
    ("Both conclusions I and II follow.", "সিদ্ধান্ত I আৰু II দুয়োটাই অনুসৰণ কৰে।"),
    ("Neither conclusion I nor II follows.", "সিদ্ধান্ত I বা II কোনোৱেই অনুসৰণ নকৰে।"),
]
SRC = "https://en.wikipedia.org/wiki/Syllogism"


def sent(x):
    return x[0].upper() + x[1:]


def all_(a, b):
    return f"All {a} are {b}.", f"সকলো {a} {b}।"


def no_(a, b):
    return f"No {a} are {b}.", f"কোনো {a} {b} নহয়।"


def some_(a, b):
    return f"Some {a} are {b}.", f"কিছু {a} {b}।"


def some_not(a, b):
    return f"Some {a} are not {b}.", f"কিছু {a} {b} নহয়।"


def build(kind, p, terms, cond, name, answer, exp_en, exp_as):
    """p is a list of premise pairs; each conclusion is (en,as) pairs."""
    prem_en = " ".join(x[0] for x in p)
    prem_as = " ".join(x[1] for x in p)
    c1_en, c1_as = kind[1]
    c2_en, c2_as = kind[2]
    q_en = f"Read the statements carefully. Statements: {prem_en} Conclusions: I. {c1_en} II. {c2_en} Which conclusion follows?"
    q_as = f"বিবৃতিসমূহ মনোযোগে পঢ়া। বিবৃতি: {prem_as} সিদ্ধান্ত: I. {c1_as} II. {c2_as} কোনটো সিদ্ধান্ত অনুসৰণ কৰে?"
    right = OPT[answer]
    wrongs = [o for i, o in enumerate(OPT) if i != answer]
    add_bi(rows, q_en, q_as, right, wrongs,
           f"{exp_en} Hence {right[0].lower()}",
           f"{exp_as} সেয়ে {right[1]}",
           kind[0], [prem_en, c1_en, c2_en], SRC)


rows = []

# Each entry: kind, function(terms, cond, name) -> (premises, c1, c2, answer, exp_en, exp_as)
def P_all_all_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), all_(B, C)], (f"All {A} are {C}.", f"সকলো {a} {c}।"),
            (f"No {A} are {C}.", f"কোনো {a} {c} নহয়।"), 0,
            f"All {A} are {B}, and all {B} are {C}; therefore all {A} are {C}. II contradicts this.",
            f"{a} {b} ৰ ভিতৰত আৰু {b} {c} ৰ ভিতৰত, সেয়ে প্ৰতিটো {a} {c}; II ইয়াৰ বিপৰীত।")


def P_all_all_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), all_(B, C)], (f"No {C} are {A}.", f"কোনো {c} {a} নহয়।"),
            (f"All {A} are {C}.", f"সকলো {a} {c}।"), 1,
            f"All {A} are {C}; the claim that no {C} are {A} is unsupported.",
            f"প্ৰতিটো {a} {c}; কোনো {c} {a} নহয় বুলি কোৱাৰ সমৰ্থন নাই।")


def P_all_no_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), no_(B, C)], (f"No {A} are {C}.", f"কোনো {a} {c} নহয়।"),
            (f"Some {A} are {C}.", f"কিছু {a} {c}।"), 0,
            f"All {A} are {B}, and no {B} are {C}; therefore no {A} are {C}.",
            f"সকলো {a} {b}, আৰু কোনো {b} {c} নহয়; সেয়ে কোনো {a} {c} নহয়।")


def P_all_no_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), no_(B, C)], (f"Some {A} are {C}.", f"কিছু {a} {c}।"),
            (f"No {A} are {C}.", f"কোনো {a} {c} নহয়।"), 1,
            f"No {A} can be {C}; the claim that some {A} are {C} is false.",
            f"কোনো {a} {c} হ'ব নোৱাৰে; কিছু {a} {c} বুলি কোৱাটো অসত্য।")


def P_no_all_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([no_(A, B), all_(C, A)], (f"No {C} are {B}.", f"কোনো {c} {b} নহয়।"),
            (f"Some {C} are {B}.", f"কিছু {c} {b}।"), 0,
            f"All {C} are {A}, and no {A} are {B}; therefore no {C} are {B}.",
            f"প্ৰতিটো {c} {a}, আৰু কোনো {a} {b} নহয়; সেয়ে কোনো {c} {b} নহয়।")


def P_no_all_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([no_(A, B), all_(C, A)], (f"Some {C} are {B}.", f"কিছু {c} {b}।"),
            (f"No {C} are {B}.", f"কোনো {c} {b} নহয়।"), 1,
            f"No {C} can be {B}; the claim that some {C} are {B} is false.",
            f"কোনো {c} {b} হ'ব নোৱাৰে; কিছু {c} {b} বুলি কোৱাটো অসত্য।")


def P_some_all_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([some_(A, B), all_(B, C)], (f"Some {A} are {C}.", f"কিছু {a} {c}।"),
            (f"All {A} are {C}.", f"সকলো {a} {c}।"), 0,
            f"The {A} that are {B} are also {C}; only some {A} are guaranteed to be {C}.",
            f"যিবোৰ {a} {b}, সেইবোৰ {c}ও; কেৱল কিছু {a} {c} নিশ্চিত।")


def P_some_all_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([some_(A, B), all_(B, C)], (f"All {A} are {C}.", f"সকলো {a} {c}।"),
            (f"Some {A} are {C}.", f"কিছু {a} {c}।"), 1,
            f"All {A} are not guaranteed to be {C}; only the {A} that are {B} are {C}.",
            f"সকলো {a} {c} নিশ্চিত নহয়; কেৱল যিবোৰ {a} {b} সেইবোৰ {c}।")


def P_all_some_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), some_(C, A)], (f"Some {C} are {B}.", f"কিছু {c} {b}।"),
            (f"All {C} are {B}.", f"সকলো {c} {b}।"), 0,
            f"The {C} that are {A} are also {B}; only some {C} are guaranteed to be {B}.",
            f"যিবোৰ {c} {a}, সেইবোৰ {b}ও; কেৱল কিছু {c} {b} নিশ্চিত।")


def P_all_some_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), some_(C, A)], (f"All {C} are {B}.", f"সকলো {c} {b}।"),
            (f"Some {C} are {B}.", f"কিছু {c} {b}।"), 1,
            f"Only the {C} that are {A} must be {B}; not every {C} is guaranteed to be {B}.",
            f"কেৱল যিবোৰ {c} {a} সেইবোৰ {b}; প্ৰতিটো {c} {b} নিশ্চিত নহয়।")


def P_some_not_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([some_not(A, B), all_(A, C)], (f"Some {C} are not {B}.", f"কিছু {c} {b} নহয়।"),
            (f"No {C} are {B}.", f"কোনো {c} {b} নহয়।"), 0,
            f"The {A} that are not {B} are {C}, so some {C} are not {B}; II is too strong.",
            f"যিবোৰ {a} {b} নহয় সেইবোৰ {c}, সেয়ে কিছু {c} {b} নহয়; II অতি শক্তিশালী।")


def P_some_not_only_ii(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([some_not(A, B), all_(A, C)], (f"No {C} are {B}.", f"কোনো {c} {b} নহয়।"),
            (f"Some {C} are not {B}.", f"কিছু {c} {b} নহয়।"), 1,
            f"Some {C} are certainly not {B}; the sweeping claim that no {C} is {B} does not follow.",
            f"কিছু {c} নিশ্চিতভাৱে {b} নহয়; কোনো {c} {b} নহয় বুলি কোৱাটো অনুসৰণ নকৰে।")


def P_no_converse_only_i(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([no_(A, B)], (f"No {B} are {A}.", f"কোনো {b} {a} নহয়।"),
            (f"Some {B} are {A}.", f"কিছু {b} {a}।"), 0,
            f"No {A} are {B}, so no {B} can be {A}; II contradicts the premise.",
            f"কোনো {a} {b} নহয়, সেয়ে কোনো {b} {a} নহয়; II ইয়াৰ বিপৰীত।")


def P_conditional_mt(t, c, n):
    p, q, pa, qa, npa, nqa = c
    return ([("If " + p + ", then " + q + ".", "যদি " + pa + ", তেন্তে " + qa + "।"),
             ("It is not true that " + q + ".", nqa + "।")],
            ("It is not true that " + p + ".", npa + "।"), (sent(p) + ".", pa + "।"), 0,
            f"Denying the consequent ({q}) forces the antecedent ({p}) to be false; affirming it is invalid.",
            f"পৰিণতি ({qa}) অস্বীকাৰ কৰিলে কাৰণ ({pa}) অসত্য হয়; ইয়াক সত্য বুলি কোৱাটো অশুদ্ধ।")


def P_some_neither(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([some_(A, B)], (f"All {B} are {A}.", f"সকলো {b} {a}।"),
            (f"No {B} are {A}.", f"কোনো {b} {a} নহয়।"), 3,
            f"Some {A} are {B} only says part of {B} overlaps {A}; it proves neither that all {B} are {A} nor that none are.",
            f"কিছু {a} {b} ৰ অৰ্থ কেৱল {b} ৰ এটা অংশ {a} ৰ সৈতে মিলে; সেয়ে সকলো {b} {a} বা কোনো {b} {a} নহয়—দুটাই প্ৰমাণিত নহয়।")


def P_both(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), no_(B, C)], (f"No {A} are {C}.", f"কোনো {a} {c} নহয়।"),
            (f"No {C} are {A}.", f"কোনো {c} {a} নহয়।"), 2,
            f"No {A} are {C}, and the negative relation converts: no {C} are {A}. Both follow.",
            f"কোনো {a} {c} নহয়, আৰু এই নঞৰ্থক সম্পৰ্ক ওলোটা হয়: কোনো {c} {a} নহয়। দুয়োটাই অনুসৰণ কৰে।")


def P_neither(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    return ([all_(A, B), some_(C, B)], (f"Some {C} are {A}.", f"কিছু {c} {a}।"),
            (f"No {C} are {A}.", f"কোনো {c} {a} নহয়।"), 3,
            f"The {C} that are {B} need not be {A}; neither an overlap nor a total separation is proved.",
            f"যিবোৰ {c} {b}, সেইবোৰ {a} নহ'বও পাৰে; মিলন বা সম্পূৰ্ণ পৃথকত্ব—কোনোটোই প্ৰমাণিত নহয়।")


def P_person_mp(t, c, n):
    en, as_ = t
    A, B, C = en; a, b, c = as_
    name, name_as = n
    return ([all_(A, B), (f"{name} is in the group of {A}.", f"{name_as} {a} ৰ গোটত আছে।")],
            (f"{name} is in the group of {B}.", f"{name_as} {b} ৰ গোটত আছে।"), (f"{name} is not in the group of {B}.", f"{name_as} {b} ৰ গোটত নাই।"), 0,
            f"{name} is in the group of {A}, and all {A} are {B}; therefore {name} is in the group of {B}.",
            f"{name_as} {a} ৰ গোটত আছে, আৰু প্ৰতিটো {a} {b}; সেয়ে {name_as} {b} ৰ গোটত আছে।")


def P_conditional_mp(t, c, n):
    p, q, pa, qa, npa, nqa = c
    return ([("If " + p + ", then " + q + ".", "যদি " + pa + ", তেন্তে " + qa + "।"),
             (sent(p) + ".", pa + "।")],
            (sent(q) + ".", qa + "।"), ("It is not true that " + q + ".", nqa + "।"), 0,
            f"Affirming the antecedent ({p}) makes the consequent ({q}) follow; its negation does not.",
            f"কাৰণ ({pa}) সত্য হ'লে পৰিণতি ({qa}) অনুসৰণ কৰে; ইয়াৰ অস্বীকাৰ অনুসৰণ নকৰে।")


def P_conditional_inverse(t, c, n):
    p, q, pa, qa, npa, nqa = c
    return ([("If " + p + ", then " + q + ".", "যদি " + pa + ", তেন্তে " + qa + "।"),
             ("It is not true that " + p + ".", npa + "।")],
            ("It is not true that " + q + ".", nqa + "।"), (sent(q) + ".", qa + "।"), 3,
            f"Denying the antecedent ({p}) does not decide the consequent ({q}); either result remains possible.",
            f"কাৰণ ({pa}) অসত্য হ'লে পৰিণতি ({qa}) ৰ বিষয়ে একো নিশ্চিত নহয়; দুয়ো ফল সম্ভৱ।")


PATTERNS = [
    P_all_all_only_i, P_all_all_only_ii, P_all_no_only_i, P_all_no_only_ii,
    P_no_all_only_i, P_no_all_only_ii, P_some_all_only_i, P_some_all_only_ii,
    P_all_some_only_i, P_all_some_only_ii, P_some_not_only_i, P_some_not_only_ii,
    P_no_converse_only_i, P_conditional_mt, P_some_neither, P_both, P_neither,
    P_person_mp, P_conditional_mp, P_conditional_inverse,
]
KINDS = [
    "sc_all_all_only_i", "sc_all_all_only_ii", "sc_all_no_only_i", "sc_all_no_only_ii",
    "sc_no_all_only_i", "sc_no_all_only_ii", "sc_some_all_only_i", "sc_some_all_only_ii",
    "sc_all_some_only_i", "sc_all_some_only_ii", "sc_some_not_only_i", "sc_some_not_only_ii",
    "sc_no_converse_only_i", "sc_conditional_mt", "sc_some_neither", "sc_both",
    "sc_neither", "sc_person_mp", "sc_conditional_mp", "sc_conditional_inverse",
]

for pi, (fn, kind) in enumerate(zip(PATTERNS, KINDS)):
    for i in range(6):
        terms = TERMS[(pi * 3 + i) % len(TERMS)]
        cond = COND[i % len(COND)]
        name = NAMES[i % len(NAMES)]
        p, c1, c2, ans, exp_en, exp_as = fn(terms, cond, name)
        # Build directly so the conclusion text pairs are preserved.
        prem_en = " ".join(x[0] for x in p)
        prem_as = " ".join(x[1] for x in p)
        for en_term, as_term in zip(terms[0], terms[1]):
            prem_as = prem_as.replace(en_term, as_term)
        q_en = f"Read the statements carefully. Statements: {prem_en} Conclusions: I. {c1[0]} II. {c2[0]} Which conclusion follows?"
        q_as = f"বিবৃতিসমূহ মনোযোগে পঢ়া। বিবৃতি: {prem_as} সিদ্ধান্ত: I. {c1[1]} II. {c2[1]} কোনটো সিদ্ধান্ত অনুসৰণ কৰে?"
        right = OPT[ans]
        wrongs = [o for j, o in enumerate(OPT) if j != ans]
        source = SRC
        if kind == "sc_conditional_mt":
            source = "https://en.wikipedia.org/wiki/Modus_tollens"
        elif kind == "sc_conditional_mp":
            source = "https://en.wikipedia.org/wiki/Modus_ponens"
        elif kind == "sc_conditional_inverse":
            source = "https://en.wikipedia.org/wiki/Denying_the_antecedent"
        add_bi(rows, q_en, q_as, right, wrongs,
               f"{exp_en} Hence: {right[0]}",
               f"{exp_as} সেয়ে: {right[1]}",
               kind, [prem_en, c1[0], c2[0]], source)

write_bank("statement-conclusion", rows)

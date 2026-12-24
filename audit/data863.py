"""Terms and shapes for the batch 863 rebuild.

Every row is a two-premise syllogism over three terms, so the answer can be computed exactly instead of judged.
The convention is stated in every explanation: "All A are B" says nothing about whether any A exists, so a
conclusion that needs an example ("Some B are A") does not follow from it.
"""

# (english singular, english plural, assamese)
TERMS = [
    ('rose', 'roses', 'গোলাপ'), ('flower', 'flowers', 'ফুল'), ('plant', 'plants', 'উদ্ভিদ'),
    ('mango', 'mangoes', 'আম'), ('fruit', 'fruits', 'ফল'), ('tree', 'trees', 'গছ'),
    ('sparrow', 'sparrows', 'চৰাই'), ('bird', 'birds', 'পক্ষী'), ('animal', 'animals', 'জন্তু'),
    ('cat', 'cats', 'মেকুৰী'), ('pet', 'pets', 'পোহনীয়া জন্তু'), ('mammal', 'mammals', 'স্তন্যপায়ী'),
    ('pen', 'pens', 'কলম'), ('pencil', 'pencils', 'পেঞ্চিল'), ('wooden thing', 'wooden things', 'কাঠৰ বস্তু'),
    ('metal', 'metals', 'ধাতু'), ('heavy thing', 'heavy things', 'গধুৰ বস্তু'), ('iron thing', 'iron things', 'লোৰ বস্তু'),
    ('student', 'students', 'শিক্ষাৰ্থী'), ('honest person', 'honest people', 'সৎ লোক'),
    ('graduate', 'graduates', 'স্নাতক'), ('doctor', 'doctors', 'চিকিৎসক'), ('clever person', 'clever people', 'বুদ্ধিমান লোক'),
    ('teacher', 'teachers', 'শিক্ষক'), ('reader', 'readers', 'পাঠক'), ('book', 'books', 'কিতাপ'),
    ('river', 'rivers', 'নদী'), ('water body', 'water bodies', 'জলাশয়'), ('sea', 'seas', 'সাগৰ'),
    ('judge', 'judges', 'বিচাৰক'), ('lawyer', 'lawyers', 'অধিবক্তা'), ('rich person', 'rich people', 'ধনী লোক'),
    ('lamp', 'lamps', 'চাকি'), ('source of light', 'sources of light', 'পোহৰৰ উৎস'), ('bright thing', 'bright things', 'উজ্জ্বল বস্তু'),
    ('cup', 'cups', 'কাপ'), ('container', 'containers', 'পাত্ৰ'), ('steel thing', 'steel things', 'ইস্পাতৰ বস্তু'),
    ('clock', 'clocks', 'ঘড়ী'), ('machine', 'machines', 'যন্ত্ৰ'), ('costly thing', 'costly things', 'দামী বস্তু'),
    ('window', 'windows', 'খিৰিকী'), ('glass thing', 'glass things', 'কাচৰ বস্তু'), ('fragile thing', 'fragile things', 'ভঙা সহজ বস্তু'),
    ('athlete', 'athletes', 'ক্ৰীড়াবিদ'), ('fit person', 'fit people', 'সুস্থ-সবল লোক'), ('runner', 'runners', 'দৌৰবিদ'),
    ('engineer', 'engineers', 'অভিযন্তা'), ('trained person', 'trained people', 'প্ৰশিক্ষিত লোক'), ('problem solver', 'problem solvers', 'সমস্যা সমাধানকাৰী'),
    ('stone', 'stones', 'শিল'), ('fish', 'fish', 'মাছ'), ('liquid', 'liquids', 'তৰল'), ('solid', 'solids', 'কঠিন পদাৰ্থ'),
]

# each shape: (premise1, premise2, conclusionI, conclusionII) as functions of (A, B, C) with (sing, plur) forms
SHAPES = [
    # A ⊆ B, B ⊆ C  ->  I: A ⊆ C follows, II: C ⊆ A does not
    ('allAB', 'allBC', 'allAC', 'allCA'),
    # A ⊆ B, A ∩ C ≠ ∅  ->  I: some C are A, II: some C are B, both follow
    ('allAB', 'someAC', 'someCA', 'someCB'),
    # A ⊆ B, B ∩ C = ∅  ->  I: no A is C, II: no C is A, both follow
    ('allAB', 'noBC', 'noAC', 'noCA'),
    # A ∩ B = ∅, C ⊆ A  ->  I: no C is B, II: some B are C (no)
    ('noAB', 'allCA', 'noCB', 'someBC'),
    # A ⊆ B, some C are B  ->  I: some A are C (no), II: some C are B (premise) -> use all C are A (no)
    ('allAB', 'someCB', 'someAC', 'allCA'),
    # some A are B, all B are C -> I: some A are C, II: some C are B, both follow
    ('someAB', 'allBC', 'someAC', 'someCB'),
    # all A are B, all C are B -> I: all C are A (no), II: all B are C (no) -> neither
    ('allAB', 'allCB', 'allCA', 'allBC'),
    # some A are B, some B are C -> I: some A are C (no), II: no A is C (no) -> neither
    ('someAB', 'someBC', 'someAC', 'noAC'),
    # no A is B, some C are A -> I: some C are not B, II: some C are B (no) -> only I
    ('noAB', 'someCA', 'someCnotB', 'someCB'),
    # all A are B, some B are C -> I: some A are C (no), II: some C are B (yes) -> only II
    ('allAB', 'someBC', 'someAC', 'someCB'),
    # no A is B, all B are C -> I: no A is B (premise) -> use some A are C (no), II: some C are not A (no)
    ('noAB', 'allBC', 'someAC', 'someCnotA'),
    # some A are not B, all A are C -> I: some C are not B, II: all C are A (no)
    ('someAnotB', 'allAC', 'someCnotB', 'allCA'),
]


WHY = [
    ("all {A} lie inside {B} and {B} lie inside {C}, so all {A} are {C}",
     "nothing says that every {c} is a {b} or an {a}, so the chain cannot be read backwards",
     "সকলো {A} {B}ৰ ভিতৰত আৰু {B} {C}ৰ ভিতৰত, গতিকে সকলো {A} {C}",
     "{C}ৰ প্ৰতিটো {B} বা {A} বুলি ক'তো নাই, গতিকে শৃংখলাটো ওলোটাই পঢ়িব নোৱাৰি"),
    ("the {C} that are {A} are also {B}, so some {C} are {A}",
     "those same {C} are {B} as well, so some {C} are {B}",
     "যিবোৰ {C} {A}, সেইবোৰ {B}ও, গতিকে কিছু {C} {A}",
     "সেই একেই {C}বোৰ {B}ও, গতিকে কিছু {C} {B}"),
    ("all {A} are {B} and none of the {B} is a {c}, so none of the {A} is a {c}",
     "'none of the {A} is a {c}' is the same exclusion seen from the other side",
     "সকলো {A} {B} আৰু কোনো {B} {C} নহয়, গতিকে কোনো {A}ও {C} নহয়",
     "'কোনো {A} {C} নহয়' সেই একেই বাদ আনফালৰ পৰা চোৱা"),
    ("all {C} are {A} and none of the {A} is a {b}, so none of the {C} is a {b}",
     "the premises never say that any {b} exists, let alone that one of them is a {c}",
     "সকলো {C} {A} আৰু কোনো {A} {B} নহয়, গতিকে কোনো {C}ও {B} নহয়",
     "কোনো {B} আছে বুলিয়েই ভিত্তিয়ে নকয়, তাৰ এটা {C} হোৱাৰ কথা তো দূৰৈৰ"),
    ("the {C} that are {B} need not be among the {A}; they can sit inside {B} but outside {A}",
     "'some {C} are {B}' does not make every {c} an {a}",
     "যিবোৰ {C} {B}, সেইবোৰ {A}ৰ ভিতৰত নাথাকিবও পাৰে; {B}ৰ ভিতৰত কিন্তু {A}ৰ বাহিৰত থাকিব পাৰে",
     "'কিছু {C} {B}'য়ে প্ৰতিটো {C}ক {A} নকৰে"),
    ("the {A} that are {B} are also {C}, so some {A} are {C}",
     "those same {B} are {C}, so some {C} are {B}",
     "যিবোৰ {A} {B}, সেইবোৰ {C}ও, গতিকে কিছু {A} {C}",
     "সেই একেই {B}বোৰ {C}, গতিকে কিছু {C} {B}"),
    ("both {A} and {C} sit inside {B}, which does not put {C} inside {A}",
     "nothing says that every {b} is a {c}",
     "{A} আৰু {C} দুয়োটা {B}ৰ ভিতৰত, ইয়াৰ পৰা {C} {A}ৰ ভিতৰত নপৰে",
     "প্ৰতিটো {B} {C} বুলি ক'তো নাই"),
    ("the {B} that are {A} and the {B} that are {C} may be two different things",
     "the same gap means no exclusion between {A} and {C} is proved",
     "যিবোৰ {B} {A} আৰু যিবোৰ {B} {C}, সেইবোৰ সুকীয়া হ'ব পাৰে",
     "সেই একেই ব্যৱধানৰ অৰ্থ {A} আৰু {C}ৰ মাজত বাদ প্ৰমাণিত নহয়"),
    ("those {C} are {A}, and none of the {A} is a {b}, so those {C} are not {B}",
     "the premises give no {c} that is also a {b}",
     "সেই {C}বোৰ {A}, আৰু কোনো {A} {B} নহয়, গতিকে সেইবোৰ {B} নহয়",
     "ভিত্তিয়ে {B}ও হোৱা কোনো {C} নিদিয়ে"),
    ("the {B} that are {C} may all lie outside {A}",
     "'some {B} are {C}' is the same statement read from the other side",
     "যিবোৰ {B} {C}, সেইবোৰ আটাইবোৰ {A}ৰ বাহিৰত থাকিব পাৰে",
     "'কিছু {B} {C}' সেই একেই কথা আনফালৰ পৰা পঢ়া"),
    ("none of the {A} is a {b}, so none of them can be a {c} either",
     "the {C} that are {B} are certainly not {A}, but nothing shows that any {c} exists",
     "কোনো {A} {B} নহয়, গতিকে তাৰ এটাও {C} হ'ব নোৱাৰে",
     "যিবোৰ {C} {B}, সেইবোৰ নিশ্চিতভাৱে {A} নহয়, কিন্তু কোনো {C} আছে বুলি নেদেখুৱায়"),
    ("the {A} that are not {B} are {C}, so some {C} are not {B}",
     "'some {A} are not {B}' says nothing about the {C} outside {A}",
     "যিবোৰ {A} {B} নহয়, সেইবোৰ {C}, গতিকে কিছু {C} {B} নহয়",
     "'কিছু {A} {B} নহয়'য়ে {A}ৰ বাহিৰৰ {C}ৰ বিষয়ে একো নকয়"),
    ("none of the {A} is a {b}, and the {C} we are told about are {B}, so those {C} are certainly not {A}",
     "'some {C} are {B}' is the same statement as 'some {B} are {C}'",
     "কোনো {A} {B} নহয়, আৰু যিবোৰ {C}ৰ কথা কোৱা হৈছে সেইবোৰ {B}, গতিকে সেই {C}বোৰ নিশ্চিতভাৱে {A} নহয়",
     "'কিছু {C} {B}' আৰু 'কিছু {B} {C}' একেই কথা"),
    ("all {B} are {A}, and some {B} are {C}, so those {C} are {A} as well",
     "the same {C} are {A}, which is what the second conclusion says",
     "সকলো {B} {A}, আৰু কিছু {B} {C}, গতিকে সেই {C}বোৰো {A}",
     "সেই একেই {C}বোৰ {A}, দ্বিতীয় সিদ্ধান্তই যি কয়"),
]

CONVENTION_EN = ("Nothing here assumes that a group is non-empty, so a conclusion that needs an example is not "
                 "taken as following.")
CONVENTION_AS = ("ইয়াত কোনো সমষ্টি ৰিক্ত নহয় বুলি ধৰি লোৱা নাই, গতিকে উদাহৰণ বিচৰা সিদ্ধান্ত গ্ৰহণযোগ্য বুলি "
                 "লোৱা নহয়।")


# coherent triples (index into TERMS): A, B, C in a sensible chain
TRIPLES = [
    (0, 1, 2),    # rose, flower, plant
    (3, 4, 5),    # mango, fruit, tree
    (6, 7, 8),    # sparrow, bird, animal
    (9, 10, 11),  # cat, pet, mammal
    (12, 14, 40), # pen, wooden thing, costly thing
    (16, 15, 17), # metal, heavy thing, iron
    (18, 19, 20), # student, honest person, graduate
    (21, 22, 18), # doctor, clever person, student
    (23, 24, 25), # teacher, reader, book
    (26, 27, 28), # river, water body, sea
    (29, 30, 31), # judge, lawyer, rich person
    (32, 33, 34), # lamp, source of light, bright thing
    (35, 36, 37), # cup, container, steel thing
    (38, 39, 40), # clock, machine, costly thing
    (41, 42, 43), # window, glass thing, fragile thing
    (44, 45, 46), # athlete, fit person, runner
    (47, 48, 49), # engineer, trained person, problem solver
    (1, 2, 4),    # flower, plant, fruit
    (7, 8, 10),   # bird, animal, pet
    (19, 20, 48), # honest person, graduate, trained person
]


# triples that read sensibly when a "No ..." premise is used (an exclusion that is true or at least plausible)
EXCL_TRIPLES = [
    (0, 8, 11),    # rose, animal, mammal      -> No rose is an animal
    (2, 8, 11),    # plant, animal, mammal
    (50, 2, 5),    # stone, plant, tree
    (51, 7, 8),    # fish, bird, animal
    (16, 53, 17),  # metal, solid, iron
    (52, 53, 16),  # liquid, solid, metal
    (12, 13, 14),  # pen, pencil, wooden thing
    (5, 2, 0),     # tree, plant, rose
]


# a "No ..." premise must read as true or at least sensible: living things are never stones, pens are never fish
LIVING = {0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 18, 19, 20, 21, 22, 23, 24, 29, 30, 31, 44, 45, 46, 47, 48, 49, 51}
NONLIVING = {12, 13, 14, 15, 16, 17, 25, 26, 27, 28, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 50, 52, 53}


def exclusion_ok(i, j):
    return (i in LIVING and j in NONLIVING) or (j in LIVING and i in NONLIVING) or (i, j) in {(12, 13), (13, 12)}

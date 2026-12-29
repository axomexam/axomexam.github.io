"""Reasoning for rows 24-47 of batch 1260, blood relations."""

ROWS = {}

ROWS[24] = (
    'A is the brother of B and B the sister of C, so A is the brother of C, which makes him the uncle of D.',
    'A, B ৰ ভাই; B, C ৰ ভগ্নী; গতিকে A, C ৰ ভাই আৰু D ৰ খুৰা।',
    {'Father': ('D\'s father is C, who is named in the stem',
                'D ৰ পিতৃ C'),
     'Brother': ('a brother of D would share D\'s parents',
                 'ভাই D ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: brother of the father = uncle.', 'পৰীক্ষা: পিতৃৰ ভাই = খুৰা।')

ROWS[25] = (
    'Q is the sister of R, so P is the father of R, which makes P the grandfather of S.',
    'Q, R ৰ ভগ্নী; গতিকে P, R ৰ পিতৃ আৰু S ৰ ককাক।',
    {'Father': ('a father of S is not named, and P is one step higher',
                'S ৰ পিতৃ উল্লেখ নাই, P এখোপ ওপৰত'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Brother': ('a brother of S would share S\'s parents',
                 'ভাই S ৰ একেই পিতৃ-মাতৃ')},
    'Check: father of the mother = grandfather.', 'পৰীক্ষা: মাকৰ পিতৃ = ককাক।')

ROWS[26] = (
    'M is the mother of N and O is the father of N, so M and O are the parents of N, and M is the mother of P as well.',
    'M, N ৰ মাতৃ; O, N ৰ পিতৃ; গতিকে M আৰু O দুয়োৰে সন্তান P, M তাৰ মাতৃ।',
    {'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of P would share P\'s parents',
                'ভনী P ৰ একেই পিতৃ-মাতৃ'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: mother of N and father of N belong to the same couple.',
    'পৰীক্ষা: N ৰ মাক আৰু পিতৃ একেই দম্পতী।')

ROWS[27] = (
    'Y is the son of W through Z, so X, the wife of Y, is the daughter-in-law of W.',
    'Y, W ৰ সন্তান (Z ৰ জৰিয়তে); গতিকে Y ৰ পত্নী X, W ৰ বোৱাৰী।',
    {'Daughter': ('a daughter would be born to W, and X married in',
                  'জীয়েক জন্মগত, X বিয়াহৈ আহিছে'),
     'Sister': ('a sister of W would share W\'s parents',
                'ভনী W ৰ একেই পিতৃ-মাতৃ'),
     'Mother': ('a mother of W is also one step up, but X is the wife of W\'s son',
                'মাকো ওপৰত, কিন্তু X W ৰ পুত্ৰৰ পত্নী')},
    'Check: wife of the son = daughter-in-law.', 'পৰীক্ষা: পুত্ৰৰ পত্নী = বোৱাৰী।')

ROWS[28] = (
    'B is the sister of C, so A is the son of C\'s sister, and C is the son of D, which makes A the grandson of D.',
    'B, C ৰ ভগ্নী; A B ৰ পুত্ৰ; C, D ৰ পুত্ৰ; গতিকে A, D ৰ নাতি।',
    {'Son': ('a son of D is C',
             'D ৰ পুত্ৰ C'),
     'Nephew': ('a nephew of D would be the son of D\'s brother or sister',
                'ভতিজা D ৰ ভাই-ভনীৰ পুত্ৰ'),
     'Brother': ('a brother of C would share C\'s parents',
                 'ভাই C ৰ একেই পিতৃ-মাতৃ')},
    'Check: son of the son = grandson.', 'পৰীক্ষা: পুত্ৰৰ পুত্ৰ = নাতি।')

ROWS[29] = (
    'F is the child of E and the wife of G, so E is the father of G\'s wife, that is his father-in-law.',
    'F, E ৰ সন্তান আৰু G ৰ পত্নী; গতিকে E, G ৰ শাহু-দেউতা।',
    {'Father': ('a father of G would be named separately',
                'G ৰ পিতৃ সুকীয়া'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Brother': ('a brother of G would share G\'s parents',
                 'ভাই G ৰ একেই পিতৃ-মাতৃ')},
    'Check: father of the wife = father-in-law.', 'পৰীক্ষা: পত্নীৰ পিতৃ = শাহু-দেউতা।')

ROWS[30] = (
    'L is the son of M and M is the father of N, so L and N are brother and sister, which makes K, L\'s daughter, the niece of N.',
    'L, M ৰ পুত্ৰ; M, N ৰ পিতৃ; গতিকে L আৰু N ভাই-ভনী, K (L ৰ জীয়েক) N ৰ ভতিজী।',
    {'Daughter': ('a daughter of N would be born to N',
                  'জীয়েক N ৰেই হ\'ব'),
     'Sister': ('a sister of N would share N\'s parents',
                'ভনী N ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an uncle or aunt of the same generation',
                'খুৰা-পুত্ৰ একেই প্ৰজন্মৰ')},
    'Check: daughter of the brother = niece.', 'পৰীক্ষা: ভাইৰ জীয়েক = ভতিজী।')

ROWS[31] = (
    'T is the mother of U and U is the son of V, so T and V are husband and wife, and S, T\'s brother, is the brother-in-law of V.',
    'T, U ৰ মাতৃ; U, V ৰ পুত্ৰ; গতিকে T আৰু V দম্পতী, T ৰ ভাই S, V ৰ ভাই-জোঁৱাই।',
    {'Brother': ('a brother of V would share V\'s parents',
                 'ভাই V ৰ একেই পিতৃ-মাতৃ'),
     'Father': ('a father of V would be one step up',
                'পিতৃ এখোপ ওপৰত'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই')},
    'Check: brother of the wife = brother-in-law.', 'পৰীক্ষা: পত্নীৰ ভাই = ভাই-জোঁৱাই।')

ROWS[32] = (
    'A is the father of both B and C, and D is the mother of B, so D is the mother of C too.',
    'A, B আৰু C ৰ পিতৃ; D, B ৰ মাতৃ; গতিকে D, C ৰো মাতৃ।',
    {'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of C would share C\'s parents but D is a generation up',
                'ভনী একেই পিতৃ-মাতৃৰ, D এখোপ ওপৰত'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: the mother of one child of A is the mother of the other.',
    'পৰীক্ষা: A ৰ এটা সন্তানৰ মাক আনটোৰো মাক।')

ROWS[33] = (
    'R is the father of P\'s father Q, and S is the brother of R, so S is the grand-uncle of P.',
    'R, Q ৰ পিতৃ; S, R ৰ ভাই; গতিকে S, P ৰ ককাকৰ ভাই।',
    {'Uncle': ('an uncle is the brother of P\'s father, and S is a step higher',
               'খুৰা পিতৃৰ ভাই, S এখোপ ওপৰত'),
     'Father': ('a father of P is Q',
                'P ৰ পিতৃ Q'),
     'Brother': ('a brother of P would share P\'s parents',
                 'ভাই P ৰ একেই পিতৃ-মাতৃ')},
    'Check: brother of the grandfather = grand-uncle.', 'পৰীক্ষা: ককাকৰ ভাই = মহাককা।')

ROWS[34] = (
    'M is the mother of N and O, and N is the sister of P, so P is another child of M; the stem never says whether P is a son or a daughter.',
    'M, N আৰু O ৰ মাতৃ; N, P ৰ ভগ্নী; গতিকে P, M ৰ সন্তান, লিংগ উল্লেখ নাই।',
    {'Son': ('the stem never says P is male',
             'stem ত P পুৰুষ বুলি নাই'),
     'Daughter': ('the stem never says P is female',
                  'stem ত P মহিলা বুলি নাই'),
     'Nephew': ('a nephew of M would be the son of M\'s brother or sister',
                'ভতিজা M ৰ ভাই-ভনীৰ পুত্ৰ')},
    'Check: N is a sister of P, so P is a child of N\'s mother.',
    'পৰীক্ষা: N, P ৰ ভগ্নী, গতিকে P, N ৰ মাকৰ সন্তান।')

ROWS[35] = (
    'A\'s son is D\'s brother, so D is a daughter of A, and C, her sister, is also a daughter of A; B, A\'s brother, is the uncle of C.',
    'A ৰ পুত্ৰ D ৰ ভাই; গতিকে D আৰু C, A ৰ জীয়েক; A ৰ ভাই B, C ৰ খুৰা।',
    {'Father': ('C\'s father is A',
                'C ৰ পিতৃ A'),
     'Brother': ('a brother of C would share C\'s parents',
                 'ভাই C ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: brother of the father = uncle.', 'পৰীক্ষা: পিতৃৰ ভাই = খুৰা।')

ROWS[36] = (
    'A\'s mother is a daughter of B, so B is a parent of A\'s mother, that is a grandparent of A.',
    'A ৰ মাক B ৰ জীয়েক, গতিকে B, A ৰ ককাক বা আইতা।',
    {'Parent': ('a parent of A is A\'s mother or father, and B is one step higher',
                'পিতৃ-মাতৃ এখোপ ওপৰত, B তাতোকৈ ওপৰত'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Sibling': ('a sibling shares A\'s parents',
                 'ভাই-ভনী একেই পিতৃ-মাতৃৰ')},
    'Check: parent of the mother = grandparent.', 'পৰীক্ষা: মাকৰ পিতৃ-মাতৃ = ককা-আইতা।')

ROWS[37] = (
    'The only son of the woman\'s grandmother is the woman\'s maternal uncle, so he is the brother of the woman\'s mother.',
    'আইতাৰ একমাত্ৰ পুত্ৰ মহিলাগৰাকীৰ মোমাই, গতিকে তেওঁ তাইৰ মাকৰ ভাই।',
    {'Father': ('a father of the woman is her mother\'s husband',
                'দেউতা মাকৰ স্বামী'),
     'Son': ('the son of the woman\'s mother would be her brother, not her mother\'s brother',
             'মাকৰ পুত্ৰ তাইৰ ভাই'),
     'Husband': ('a husband of the woman\'s mother is her father',
                 'মাকৰ স্বামী দেউতা')},
    'Check: the only son of the grandmother is the mother\'s brother.',
    'পৰীক্ষা: আইতাৰ একমাত্ৰ পুত্ৰ = মাকৰ ভাই।')

ROWS[38] = (
    'P\'s father and Q\'s mother are brother and sister, so P and Q are children of siblings, that is cousins.',
    'P ৰ পিতৃ আৰু Q ৰ মাতৃ ভাই-ভনী, গতিকে P আৰু Q খুৰা-পুত্ৰ।',
    {'Brother': ('a brother of Q would share Q\'s parents',
                 'ভাই Q ৰ একেই পিতৃ-মাতৃ'),
     'Uncle': ('an uncle of Q is one generation up, and P is of Q\'s generation',
               'খুৰা ওপৰৰ প্ৰজন্ম, P Q ৰেই প্ৰজন্ম'),
     'Nephew': ('a nephew of Q would be the child of Q\'s brother or sister',
                'ভতিজা Q ৰ ভাই-ভনীৰ সন্তান')},
    'Check: children of siblings are cousins.', 'পৰীক্ষা: ভাই-ভনীৰ সন্তান = খুৰা-পুত্ৰ।')

ROWS[39] = (
    'A maternal uncle is the brother of B\'s mother, so his sister is B\'s mother.',
    'মোমাই মাকৰ ভাই, গতিকে তেওঁৰ ভগ্নী B ৰ মাতৃ।',
    {'Aunt': ('an aunt is the sister of B\'s father, and here the uncle is maternal',
              'পেহী পিতৃৰ ভগ্নী, ইয়াত মোমাই'),
     'Sister': ('a sister of B would share B\'s parents, and this woman is a generation up',
                'ভনী B ৰ একেই পিতৃ-মাতৃ, এইগৰাকী ওপৰৰ প্ৰজন্ম'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: the sister of the maternal uncle is the mother.',
    'পৰীক্ষা: মোমাইৰ ভগ্নী = মাতৃ।')

ROWS[40] = (
    'T is the mother of S and U is the mother of T, so U is two generations above R: his great-grandmother.',
    'T, S ৰ মাতৃ; U, T ৰ মাতৃ; গতিকে U, R ৰ আজীআইতা।',
    {'Grandmother': ('a grandmother would be one generation up, and U is two',
                     'আইতা এখোপ ওপৰত, U দুখোপ'),
     'Mother': ('a mother of R is not named, and U is higher still',
                'R ৰ মাতৃ উল্লেখ নাই'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী')},
    'Check: mother of the grandmother = great-grandmother.',
    'পৰীক্ষা: আইতাৰ মাক = আজীআইতা।')

ROWS[41] = (
    'The brother of the woman\'s grandfather is a grand-uncle, and his son is either her father or her uncle, so the stem cannot decide between the two.',
    'ককাকৰ ভাই মহাককা; তেওঁৰ পুত্ৰ তাইৰ দেউতা বা খুৰা, গতিকে দুয়ো সম্ভৱ।',
    {'Brother': ('a brother would share her parents',
                 'ভাই একেই পিতৃ-মাতৃৰ'),
     'Cousin': ('a cousin would be the son of an aunt, and the stem names a grandfather\'s brother',
                'খুৰা-পুত্ৰ পেহীৰ পুত্ৰ হয়'),
     'Nephew': ('a nephew is the son of her brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ')},
    'Check: grand-uncle\'s son is a father or an uncle, never a brother.',
    'পৰীক্ষা: মহাককাৰ পুত্ৰ দেউতা বা খুৰা।')

ROWS[42] = (
    'The son of Q\'s son is a grandson of Q, and P, his brother, is another grandson of Q.',
    'Q ৰ পুত্ৰৰ পুত্ৰ Q ৰ নাতি, তাৰ ভাই Pও Q ৰ নাতি।',
    {'Son': ('a son of Q is one step up, and P is the son of that son',
             'পুত্ৰ এখোপ ওপৰত, P তাৰ পুত্ৰ'),
     'Brother': ('a brother of Q would share Q\'s parents',
                 'ভাই Q ৰ একেই পিতৃ-মাতৃ'),
     'Nephew': ('a nephew of Q would be the son of Q\'s brother or sister',
                'ভতিজা Q ৰ ভাই-ভনীৰ পুত্ৰ')},
    'Check: brother of the grandson is also a grandson.',
    'পৰীক্ষা: নাতিৰ ভাইও নাতি।')

ROWS[43] = (
    'T is the sister of U and U is the father of V, so S, the daughter of T, is the cousin of V.',
    'T, U ৰ ভগ্নী; U, V ৰ পিতৃ; গতিকে T ৰ জীয়েক S, V ৰ খুৰা-পুত্ৰ।',
    {'Sister': ('a sister of V would share V\'s parents',
                'ভনী V ৰ একেই পিতৃ-মাতৃ'),
     'Niece': ('a niece of V would be the daughter of V\'s brother or sister',
               'ভতিজী V ৰ ভাই-ভনীৰ জীয়েক'),
     'Aunt': ('an aunt of V is one generation up, and S is of V\'s generation',
              'পেহী ওপৰৰ প্ৰজন্ম, S V ৰেই প্ৰজন্ম')},
    'Check: children of siblings are cousins.', 'পৰীক্ষা: ভাই-ভনীৰ সন্তান = খুৰা-পুত্ৰ।')

ROWS[44] = (
    'The sister of B\'s father is B\'s aunt, and her son is the cousin of B.',
    'B ৰ পিতৃৰ ভগ্নী পেহী, তাইৰ পুত্ৰ B ৰ খুৰা-পুত্ৰ।',
    {'Brother': ('a brother of B would share B\'s parents',
                 'ভাই B ৰ একেই পিতৃ-মাতৃ'),
     'Uncle': ('an uncle is one generation up, and A is of B\'s generation',
               'খুৰা ওপৰৰ প্ৰজন্ম, A B ৰেই প্ৰজন্ম'),
     'Nephew': ('a nephew of B would be the son of B\'s brother or sister',
                'ভতিজা B ৰ ভাই-ভনীৰ পুত্ৰ')},
    'Check: son of the aunt = cousin.', 'পৰীক্ষা: পেহীৰ পুত্ৰ = খুৰা-পুত্ৰ।')

ROWS[45] = (
    'The only daughter of the woman\'s mother is the woman herself, so the man\'s mother is the woman, and he is her son.',
    'মাকৰ একমাত্ৰ জীয়েক সেই মহিলাগৰাকী নিজেই, গতিকে মানুহজনাৰ মাক তাই, তেওঁ তাইৰ পুত্ৰ।',
    {'Nephew': ('a nephew would be the son of her brother or sister',
                'ভতিজা তাইৰ ভাই-ভনীৰ পুত্ৰ'),
     'Brother': ('a brother would have the same mother, not her as mother',
                 'ভাইৰ মাক একেই, তাই মাক নহয়'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: only daughter = herself, her son = son.', 'পৰীক্ষা: একমাত্ৰ জীয়েক = নিজেই।')

ROWS[46] = (
    'Q is the brother of R and R is the sister of S, so Q is the brother of S, which makes him the maternal uncle of T.',
    'Q, R ৰ ভাই; R, S ৰ ভগ্নী; গতিকে Q, S ৰ ভাই আৰু T ৰ মোমাই।',
    {'Father': ('T\'s father is not named',
                'T ৰ পিতৃ উল্লেখ নাই'),
     'Brother': ('a brother of T would share T\'s parents',
                 'ভাই T ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: brother of the mother = maternal uncle.', 'পৰীক্ষা: মাকৰ ভাই = মোমাই।')

ROWS[47] = (
    'B is the sister of C, so A is the father of C as well, and C is the mother of D, which makes A the grandfather of D.',
    'B, C ৰ ভগ্নী; গতিকে A, C ৰো পিতৃ; C, D ৰ মাতৃ; গতিকে A, D ৰ ককাক।',
    {'Father': ('D\'s father is not named',
                'D ৰ পিতৃ উল্লেখ নাই'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Brother': ('a brother of D would share D\'s parents',
                 'ভাই D ৰ একেই পিতৃ-মাতৃ')},
    'Check: father of the mother = grandfather.', 'পৰীক্ষা: মাকৰ পিতৃ = ককাক।')

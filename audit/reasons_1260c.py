"""Reasoning for rows 48-71 of batch 1260, blood relations."""

ROWS = {}

ROWS[48] = (
    'Each link father-of moves down one generation: A to B, B to C, C to D, which is four people in four generations.',
    'প্ৰতিটো পিতৃ সম্পৰ্কে এটা প্ৰজন্ম তললৈ যায়: A, B, C, D — চাৰিটা প্ৰজন্ম।',
    {'Two': ('two generations would stop at B',
             'দুই প্ৰজন্ম B ত ৰ\'ব'),
     'Three': ('three generations would stop at C',
               'তিনি প্ৰজন্ম C ত ৰ\'ব'),
     'Five': ('a fifth generation would need one more father',
              'পাঁচৰ বাবে আৰু এজন পিতৃ লাগে')},
    'Check: A, B, C and D are four people in a straight line.',
    'পৰীক্ষা: A, B, C, D চাৰিজন সোজা শাৰীত।')

ROWS[49] = (
    'B is the daughter of C and the mother of A, and D is another child of C, so D is a brother or sister of B, that is an uncle or aunt of A.',
    'B, C ৰ জীয়েক আৰু A ৰ মাতৃ; D বাৰু C ৰ সন্তান; গতিকে D, A ৰ মোমাই বা পেহী।',
    {'Brother': ('a brother of A would be a child of B, not of C',
                 'ভাই B ৰ সন্তান হ\'ব'),
     'Father': ('a father of A would be B\'s husband',
                'পিতৃ B ৰ স্বামী'),
     'Cousin': ('a cousin would be the child of C\'s sibling, and D is the child of C',
                'খুৰা-পুত্ৰ C ৰ ভাই-ভনীৰ সন্তান')},
    'Check: C\'s children are B and D, so D is A\'s uncle or aunt.',
    'পৰীক্ষা: C ৰ সন্তান B আৰু D।')

ROWS[50] = (
    'Q is the daughter of S through R, so P, the husband of Q, is the son-in-law of S.',
    'R, S ৰ সন্তান; Q, R ৰ ভগ্নী; গতিকে Q, S ৰ জীয়েক, তাৰ স্বামী P, S ৰ জোঁৱাই।',
    {'Son': ('a son of S is R, who is named',
             'S ৰ পুত্ৰ R'),
     'Brother': ('a brother of S would share S\'s parents',
                 'ভাই S ৰ একেই পিতৃ-মাতৃ'),
     'Father': ('a father of S would be one step up',
                'পিতৃ এখোপ ওপৰত')},
    'Check: husband of the daughter = son-in-law.', 'পৰীক্ষা: জীয়েকৰ স্বামী = জোঁৱাই।')

ROWS[51] = (
    'C is a daughter of B and D is the mother of B, so D is the grandmother of C.',
    'C, B ৰ জীয়েক; D, B ৰ মাতৃ; গতিকে D, C ৰ আইতা।',
    {'Mother': ('C\'s mother is not named, and D is a step higher',
                'C ৰ মাতৃ উল্লেখ নাই'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of C would share C\'s parents',
                'ভনী C ৰ একেই পিতৃ-মাতৃ')},
    'Check: mother of the father = grandmother.', 'পৰীক্ষা: পিতৃৰ মাতৃ = আইতা।')

ROWS[52] = (
    'N is the wife of O and P is the son of O, so P is also the son of N, and M, N\'s brother, is the maternal uncle of P.',
    'N, O ৰ পত্নী; P, O ৰ পুত্ৰ; গতিকে P, N ৰো পুত্ৰ; N ৰ ভাই M, P ৰ মোমাই।',
    {'Father': ('P\'s father is O',
                'P ৰ পিতৃ O'),
     'Brother': ('a brother of P would share P\'s parents',
                 'ভাই P ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: brother of the mother = maternal uncle.', 'পৰীক্ষা: মাকৰ ভাই = মোমাই।')

ROWS[53] = (
    'Y and Z are children of W, and X is the father of Y, so W is the mother of Y and therefore the wife of X.',
    'Y আৰু Z, W ৰ সন্তান; X, Y ৰ পিতৃ; গতিকে W, X ৰ পত্নী।',
    {'Sister': ('a sister of X would share X\'s parents',
                'ভনী X ৰ একেই পিতৃ-মাতৃ'),
     'Mother': ('a mother of X would be one step up',
                'মাতৃ এখোপ ওপৰত'),
     'Daughter': ('a daughter of someone would be one step down',
                  'জীয়েক এখোপ তলত')},
    'Check: mother of his child = wife.', 'পৰীক্ষা: সন্তানৰ মাতৃ = পত্নী।')

ROWS[54] = (
    'B is the son of C and D is also a child of C, so B and D are siblings and A, B\'s daughter, is the niece of D.',
    'B, C ৰ পুত্ৰ; Dও C ৰ সন্তান; গতিকে B আৰু D ভাই-ভনী, B ৰ জীয়েক A, D ৰ ভতিজী।',
    {'Daughter': ('a daughter of D would be born to D',
                  'জীয়েক D ৰেই'),
     'Sister': ('a sister of D would share D\'s parents',
                'ভনী D ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle of the same generation',
                'খুৰা-পুত্ৰ একেই প্ৰজন্মৰ')},
    'Check: daughter of the brother = niece.', 'পৰীক্ষা: ভাইৰ জীয়েক = ভতিজী।')

ROWS[55] = (
    'U is the sister of V and T is the son of U, so T and W, the child of V, are cousins.',
    'U, V ৰ ভগ্নী; T, U ৰ পুত্ৰ; V ৰ সন্তান W; গতিকে T আৰু W খুৰা-পুত্ৰ।',
    {'Brother': ('a brother of W would share W\'s parents',
                 'ভাই W ৰ একেই পিতৃ-মাতৃ'),
     'Nephew': ('a nephew of W would be the son of W\'s brother or sister',
                'ভতিজা W ৰ ভাই-ভনীৰ পুত্ৰ'),
     'Uncle': ('an uncle of W is one generation up',
               'খুৰা ওপৰৰ প্ৰজন্ম')},
    'Check: children of siblings are cousins.', 'পৰীক্ষা: ভাই-ভনীৰ সন্তান = খুৰা-পুত্ৰ।')

ROWS[56] = (
    'The brother of B\'s mother is B\'s maternal uncle, and his wife is the aunt of B.',
    'B ৰ মাকৰ ভাই মোমাই, তেওঁৰ পত্নী B ৰ পেহী।',
    {'Mother': ('a mother of B is the sister of that uncle, not his wife',
                'মাক সেই মোমাইৰ ভগ্নী'),
     'Sister': ('a sister of B would share B\'s parents',
                'ভনী B ৰ একেই পিতৃ-মাতৃ'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: wife of the maternal uncle = aunt.', 'পৰীক্ষা: মোমাইৰ পত্নী = পেহী।')

ROWS[57] = (
    'P is the father of R and S is the mother of Q, who shares the father P with R, so S is a parent of R and the grandmother of T.',
    'P, Q আৰু R ৰ পিতৃ; S, Q ৰ মাতৃ; গতিকে S, R ৰো মাতৃ আৰু T ৰ আইতা।',
    {'Mother': ('a mother of T is R\'s wife, not S',
                'T ৰ মাতৃ R ৰ পত্নী'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of T would share T\'s parents',
                'ভনী T ৰ একেই পিতৃ-মাতৃ')},
    'Check: mother of the father = grandmother.', 'পৰীক্ষা: পিতৃৰ মাতৃ = আইতা।')

ROWS[58] = (
    'The paternal grandfather of the son is the father of the man, so the paternal grandmother of the son is the mother of the man.',
    'পুত্ৰৰ পিতৃপক্ষীয় ককাক সেই মানুহজনৰ পিতৃ, গতিকে পিতৃপক্ষীয় আইতা তেওঁৰ মাতৃ।',
    {'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of the man would share his parents',
                'ভনী তেওঁৰ একেই পিতৃ-মাতৃ'),
     'Grandmother': ('the grandmother of the son is the man\'s mother, and the question asks for her relation to the man',
                     'পুত্ৰৰ আইতা তেওঁৰ মাতৃ, প্ৰশ্ন মাকৰ সম্পৰ্ক')},
    'Check: the father\'s wife and mother of his child is his mother.',
    'পৰীক্ষা: পিতৃৰ পত্নী = মাতৃ।')

ROWS[59] = (
    'The only son of the man\'s father is the man himself, so the wife of that son is his own wife.',
    'দেউতাৰ একমাত্ৰ পুত্ৰ তেওঁ নিজেই, গতিকে তাৰ পত্নী তেওঁৰ পত্নী।',
    {'Sister': ('a sister would be a daughter of his father',
                'ভনী দেউতাৰ জীয়েক'),
     'Sister-in-law': ('a sister-in-law would be the sister of his wife or the wife of his brother',
                       'ননদ পত্নীৰ ভনী হয়'),
     'Mother': ('a mother is a generation above him',
                'মাতৃ ওপৰৰ প্ৰজন্ম')},
    'Check: wife of the only son = his wife.', 'পৰীক্ষা: একমাত্ৰ পুত্ৰৰ পত্নী = পত্নী।')

ROWS[60] = (
    'P + Q makes P the father of Q, and Q × R makes Q the mother of R, so P is the grandfather of R.',
    'P, Q ৰ পিতৃ; Q, R ৰ মাতৃ; গতিকে P, R ৰ ককাক।',
    {'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাতৃ-পিতৃৰ ভগ্নী'),
     'Sister': ('a sister of R would share R\'s parents',
                'ভনী R ৰ একেই পিতৃ-মাতৃ'),
     'Grandmother': ('that would be the mother of R\'s mother, and P is a man',
                     'সেয়া মাকৰ মাতৃ হয়, P পুৰুষ')},
    'Check: father of the mother = grandfather.', 'পৰীক্ষা: মাতৃৰ পিতৃ = ককাক।')

ROWS[61] = (
    'C is the father of A and D is the brother of C, so D is the uncle of A and therefore of B, A\'s sister.',
    'C, A ৰ পিতৃ; D, C ৰ ভাই; গতিকে D, A ৰ খুৰা আৰু B ৰো।',
    {'Father': ('B\'s father is C',
                'B ৰ পিতৃ C'),
     'Brother': ('a brother of B would share B\'s parents',
                 'ভাই B ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: brother of the father = uncle.', 'পৰীক্ষা: পিতৃৰ ভাই = খুৰা।')

ROWS[62] = (
    'N is the son of O and O is the wife of P, so N is the son of P too, and M, N\'s sister, is the daughter of P.',
    'N, O ৰ পুত্ৰ; O, P ৰ পত্নী; গতিকে N, P ৰো পুত্ৰ, N ৰ ভগ্নী M, P ৰ জীয়েক।',
    {'Sister': ('a sister of P would share P\'s parents',
                'ভনী P ৰ একেই পিতৃ-মাতৃ'),
     'Niece': ('a niece of P would be the daughter of P\'s brother or sister',
               'ভতিজী P ৰ ভাই-ভনীৰ জীয়েক'),
     'Mother': ('a mother of P would be one step up',
                'মাতৃ এখোপ ওপৰত')},
    'Check: the daughter of O and P is the daughter of P.',
    'পৰীক্ষা: O আৰু P ৰ জীয়েক P ৰ জীয়েক।')

ROWS[63] = (
    'R is the father of S and S is the brother of T, so R is the father of T as well, and Q, R\'s mother, is the grandmother of T.',
    'R, S ৰ পিতৃ; S, T ৰ ভাই; গতিকে R, T ৰো পিতৃ; R ৰ মাতৃ Q, T ৰ আইতা।',
    {'Mother': ('a mother of T is not named, and Q is a step higher',
                'T ৰ মাতৃ উল্লেখ নাই'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Sister': ('a sister of T would share T\'s parents',
                'ভনী T ৰ একেই পিতৃ-মাতৃ')},
    'Check: mother of the father = grandmother.', 'পৰীক্ষা: পিতৃৰ মাতৃ = আইতা।')

ROWS[64] = (
    'B is the brother of C and C is the sister of D, so B and D are siblings, and A, B\'s son, is the nephew of D.',
    'B, C ৰ ভাই; C, D ৰ ভগ্নী; গতিকে B আৰু D ভাই-ভনী, B ৰ পুত্ৰ A, D ৰ ভতিজা।',
    {'Son': ('a son of D would be born to D',
             'পুত্ৰ D ৰেই'),
     'Brother': ('a brother of D would share D\'s parents',
                 'ভাই D ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle of the same generation',
                'খুৰা-পুত্ৰ একেই প্ৰজন্মৰ')},
    'Check: son of the brother = nephew.', 'পৰীক্ষা: ভাইৰ পুত্ৰ = ভতিজা।')

ROWS[65] = (
    'Her sister\'s father is her own father, whose only son is her brother, so Q is the brother of P.',
    'ভনীৰ পিতৃ তাইৰ নিজৰ দেউতা, তেওঁৰ একমাত্ৰ পুত্ৰ তাইৰ ভাই।',
    {'Father': ('a father of P is the very person whose son is Q',
                'P ৰ পিতৃৰ পুত্ৰ Q'),
     'Uncle': ('an uncle would be a brother of P\'s father',
               'খুৰা পিতৃৰ ভাই'),
     'Cousin': ('a cousin would be the son of an uncle or aunt',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ পুত্ৰ')},
    'Check: the only son of the father = brother.', 'পৰীক্ষা: দেউতাৰ একমাত্ৰ পুত্ৰ = ভাই।')

ROWS[66] = (
    'A is the wife of B and B is the son of C, so A is the wife of C\'s son, that is the daughter-in-law of C.',
    'A, B ৰ পত্নী; B, C ৰ পুত্ৰ; গতিকে A, C ৰ বোৱাৰী।',
    {'Daughter': ('a daughter of C would be born to C',
                  'জীয়েক জন্মগত'),
     'Sister': ('a sister of C would share C\'s parents',
                'ভনী C ৰ একেই পিতৃ-মাতৃ'),
     'Mother': ('a mother of C would be one step up',
                'মাতৃ এখোপ ওপৰত')},
    'Check: wife of the son = daughter-in-law.', 'পৰীক্ষা: পুত্ৰৰ পত্নী = বোৱাৰী।')

ROWS[67] = (
    'R is the son of S and T is the daughter of S, so they are brother and sister, and U, the brother of R, is the brother of T.',
    'R আৰু T, S ৰ সন্তান, গতিকে ভাই-ভনী; R ৰ ভাই U, T ৰো ভাই।',
    {'Father': ('a father of T is S',
                'T ৰ পিতৃ S'),
     'Uncle': ('an uncle of T would be a brother of S',
               'খুৰা S ৰ ভাই'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: all three are children of S.', 'পৰীক্ষা: তিনিও S ৰ সন্তান।')

ROWS[68] = (
    'A is the father of B and C is the son of B, so A is the father of C\'s father, that is the grandfather of C.',
    'A, B ৰ পিতৃ; C, B ৰ পুত্ৰ; গতিকে A, C ৰ ককাক।',
    {'Father': ('C\'s father is B',
                'C ৰ পিতৃ B'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Brother': ('a brother of C would share C\'s parents',
                 'ভাই C ৰ একেই পিতৃ-মাতৃ')},
    'Check: father of the father = grandfather.', 'পৰীক্ষা: পিতৃৰ পিতৃ = ককাক।')

ROWS[69] = (
    'N is the wife of O and O is the son of P, so M, the daughter of N, is a grandchild of P: his granddaughter.',
    'N, O ৰ পত্নী; O, P ৰ পুত্ৰ; N ৰ জীয়েক M, P ৰ নাতিনী।',
    {'Daughter': ('a daughter of P would be born to P',
                  'জীয়েক P ৰেই'),
     'Niece': ('a niece of P would be the daughter of P\'s brother or sister',
               'ভতিজী P ৰ ভাই-ভনীৰ জীয়েক'),
     'Sister': ('a sister of P would share P\'s parents',
                'ভনী P ৰ একেই পিতৃ-মাতৃ')},
    'Check: daughter of the son = granddaughter.', 'পৰীক্ষা: পুত্ৰৰ জীয়েক = নাতিনী।')

ROWS[70] = (
    'A\'s brother\'s father is A\'s own father, and he is the son of B, so B is a parent of A\'s father, that is a grandparent of A.',
    'A ৰ ভাইৰ পিতৃ A ৰ দেউতা, তেওঁ B ৰ পুত্ৰ, গতিকে B, A ৰ ককা-আইতা।',
    {'Parent': ('a parent of A is the father just named, not his parent',
                'পিতৃ-মাতৃ সেই দেউতাই, তেওঁৰ পিতৃ-মাতৃ নহয়'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Sibling': ('a sibling shares A\'s parents',
                 'ভাই-ভনী একেই পিতৃ-মাতৃৰ')},
    'Check: parent of the father = grandparent.', 'পৰীক্ষা: পিতৃৰ পিতৃ-মাতৃ = ককা-আইতা।')

ROWS[71] = (
    'A is the brother of B and B is the mother of C, so A is the maternal uncle of C and of D, C\'s sister.',
    'A, B ৰ ভাই; B, C ৰ মাতৃ; গতিকে A, C ৰ আৰু C ৰ ভগ্নী D ৰ মোমাই।',
    {'Father': ('a father of D is not named',
                'D ৰ পিতৃ উল্লেখ নাই'),
     'Brother': ('a brother of D would share D\'s parents',
                 'ভাই D ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: brother of the mother = maternal uncle.', 'পৰীক্ষা: মাকৰ ভাই = মোমাই।')

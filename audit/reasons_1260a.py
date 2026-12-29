"""Reasoning for rows 0-23 of batch 1260, blood relations."""

ROWS = {}

ROWS[0] = (
    'The son of her mother is her brother, because they share the same mother.',
    'মাকৰ পুত্ৰ মানে তাইৰ ভাই, কাৰণ দুয়োৰে মাক একেই।',
    {'Uncle': ('an uncle would be the brother of her father or mother',
               'খুৰা মাক-দেউতাৰ ভাই হয়'),
     'Father': ('a father is a generation above her',
                'পিতৃ ওপৰৰ প্ৰজন্ম'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: mother\'s son = brother.', 'পৰীক্ষা: মাকৰ পুত্ৰ = ভাই।')

ROWS[1] = (
    'My grandfather\'s only son is my father, and the daughter of my father is my sister.',
    'ককাকৰ একমাত্ৰ পুত্ৰ মোৰ দেউতা, তেওঁৰ জীয়েক মোৰ ভনী।',
    {'Cousin': ('a cousin would come from an uncle, not from the only son',
                'খুৰা-পুত্ৰ খুৰাৰ পৰা হয়, একমাত্ৰ পুত্ৰৰ পৰা নহয়'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Niece': ('a niece is the daughter of a brother or sister',
               'ভতিজী ভাই-ভনীৰ জীয়েক')},
    'Check: grandfather → father → sister.', 'পৰীক্ষা: ককাক → দেউতা → ভনী।')

ROWS[2] = (
    'The only daughter of his mother is his sister, and the daughter of his sister is his niece.',
    'মাকৰ একমাত্ৰ জীয়েক তেওঁৰ ভনী, ভনীৰ জীয়েক ভতিজী।',
    {'Daughter': ('a daughter belongs to the next generation down from him',
                  'জীয়েক তেওঁৰ তলৰ প্ৰজন্ম'),
     'Sister': ('the sister is the mother here, not the woman pointed at',
                'ভনী ইয়াত মাক, দেখুওৱা মহিলা নহয়'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: his sister\'s daughter = his niece.', 'পৰীক্ষা: ভনীৰ জীয়েক = ভতিজী।')

ROWS[3] = (
    'My grandmother\'s only child is one of my parents, and the son of my parent is my brother.',
    'আইতাৰ একমাত্ৰ সন্তান মোৰ মাক বা দেউতা, তেওঁলোকৰ পুত্ৰ মোৰ ভাই।',
    {'Cousin': ('a cousin would need an uncle or aunt, and there is only one child',
                'খুৰা-পুত্ৰৰ বাবে খুৰা-পেহী লাগে, ইয়াত এজনেহে সন্তান'),
     'Uncle': ('an uncle is a generation above her',
               'খুৰা ওপৰৰ প্ৰজন্ম'),
     'Nephew': ('a nephew is the son of a brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ')},
    'Check: grandmother → parent → brother.', 'পৰীক্ষা: আইতা → মাক-দেউতা → ভাই।')

ROWS[4] = (
    'The son of his sister is his nephew, and the mother of that nephew is his sister.',
    'ভনীৰ পুত্ৰ ভতিজা, তাৰ মাক তেওঁৰ ভনী।',
    {'Mother': ('his mother is a generation above him',
                'মাক তেওঁৰ ওপৰৰ প্ৰজন্ম'),
     'Aunt': ('an aunt is the sister of a parent, not of him',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Wife': ('a wife is not named by a sister\'s child',
              'পত্নীক ভনীৰ সন্তানে নুবুজায়')},
    'Check: sister → her son → his mother is the sister.', 'পৰীক্ষা: ভনী → পুত্ৰ → মাক = ভনী।')

ROWS[5] = (
    'The sister of his father is his aunt, and her brother is his father.',
    'দেউতাৰ ভগ্নী পেহী, তাইৰ ভাই দেউতা।',
    {'Uncle': ('the brother of the father is the father here, keep following the words',
               'দেউতাৰ ভাই ইয়াত দেউতাই'),
     'Brother': ('a brother shares the same parents as the woman, and this man is one step up',
                 'ভাই একেই মাক-দেউতাৰ, এই মানুহ এখোপ ওপৰত'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: father\'s sister\'s brother = father.', 'পৰীক্ষা: দেউতাৰ ভগ্নীৰ ভাই = দেউতা।')

ROWS[6] = (
    'Her mother\'s mother is her grandmother, and the only son of her grandmother is her maternal uncle.',
    'মাকৰ মাক আইতা, আইতাৰ একমাত্ৰ পুত্ৰ মোমাই।',
    {'Father': ('her father is the husband of her mother, not the son of her grandmother',
                'দেউতা মাকৰ স্বামী, আইতাৰ পুত্ৰ নহয়'),
     'Brother': ('a brother would share her mother, and this man is a step above',
                 'ভাই মাক একেই, এই মানুহ এখোপ ওপৰত'),
     'Cousin': ('the only son of the grandmother cannot be a cousin',
                'আইতাৰ একমাত্ৰ পুত্ৰ খুৰা-পুত্ৰ নহয়')},
    'Check: mother\'s mother → her only son = maternal uncle.',
    'পৰীক্ষা: মাকৰ মাকৰ একমাত্ৰ পুত্ৰ = মোমাই।')

ROWS[7] = (
    'My grandfather\'s only daughter is my mother, and the son of my mother is my brother.',
    'ককাকৰ একমাত্ৰ জীয়েক মোৰ মাক, মাকৰ পুত্ৰ মোৰ ভাই।',
    {'Cousin': ('a cousin would need an aunt as the daughter, and there is only one daughter',
                'খুৰা-পুত্ৰৰ বাবে পেহী লাগে, ইয়াত এগৰাকীহে জীয়েক'),
     'Uncle': ('an uncle is a generation above her',
               'খুৰা ওপৰৰ প্ৰজন্ম'),
     'Nephew': ('a nephew is the son of her brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ')},
    'Check: grandfather → mother → brother.', 'পৰীক্ষা: ককাক → মাক → ভাই।')

ROWS[8] = (
    'The only son of the man\'s father is the man himself, so the daughter of that son is his daughter.',
    'দেউতাৰ একমাত্ৰ পুত্ৰ তেওঁ নিজেই, গতিকে তেওঁৰ জীয়েক তেওঁৰ জীয়েক।',
    {'Sister': ('a sister would be the daughter of his father, not of himself',
                'ভনী দেউতাৰ জীয়েক হয়'),
     'Niece': ('a niece is the daughter of his brother or sister',
               'ভতিজী ভাই-ভনীৰ জীয়েক'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: only son = himself, his daughter = daughter.', 'পৰীক্ষা: একমাত্ৰ পুত্ৰ = নিজেই।')

ROWS[9] = (
    'The only brother of his sister is the man himself, so the mother of that brother is his mother.',
    'ভনীৰ একমাত্ৰ ভাই তেওঁ নিজেই, গতিকে তেওঁৰ মাক তেওঁৰ মাক।',
    {'Sister': ('a sister is the one named in the stem, not the woman pointed at',
                'ভনী stem ত উল্লেখ কৰা জনী'),
     'Aunt': ('an aunt is the sister of his parents',
              'পেহী মাক-দেউতাৰ ভগ্নী'),
     'Wife': ('a wife is not reached through a sister\'s brother',
              'ভনীৰ ভাইৰ জৰিয়তে পত্নী নাহে')},
    'Check: sister\'s only brother = himself, his mother = mother.',
    'পৰীক্ষা: ভনীৰ একমাত্ৰ ভাই = নিজেই।')

ROWS[10] = (
    'The father of his son is the man himself, so the man is the son of the woman\'s father, that is her brother.',
    'পুত্ৰৰ পিতৃ সেই মানুহজনেই, তেওঁ মাকৰ পুত্ৰ, গতিকে ভাই।',
    {'Father': ('a father is a generation above her',
                'পিতৃ ওপৰৰ প্ৰজন্ম'),
     'Uncle': ('an uncle is the brother of her parents, not her own brother',
               'খুৰা মাক-দেউতাৰ ভাই'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: son of my father = my brother.', 'পৰীক্ষা: মোৰ দেউতাৰ পুত্ৰ = ভাই।')

ROWS[11] = (
    'The only son of his father is the man himself, so the son of that son is his own son.',
    'দেউতাৰ একমাত্ৰ পুত্ৰ তেওঁ নিজেই, গতিকে তেওঁৰ পুত্ৰ তেওঁৰ পুত্ৰ।',
    {'Nephew': ('a nephew is the son of his brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ'),
     'Brother': ('a brother is the son of the same father, not of himself',
                 'ভাই একেই দেউতাৰ পুত্ৰ'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: father\'s only son = himself, his son = son.', 'পৰীক্ষা: দেউতাৰ একমাত্ৰ পুত্ৰ = নিজেই।')

ROWS[12] = (
    'P − Q makes P the mother of Q, and Q + R makes Q the father of R, so P is the grandmother of R.',
    'P, Q ৰ মাতৃ; Q, R ৰ পিতৃ; গতিকে P, R ৰ আইতা।',
    {'Mother': ('a mother is one step above R, and P stands two steps up',
                'মাতৃ এখোপ ওপৰত, P দুখোপ ওপৰত'),
     'Grandfather': ('P is a woman, so she cannot be a grandfather',
                     'P মহিলা, ককাক নহয়'),
     'Aunt': ('an aunt is the sister of a parent',
              'পেহী মাক-দেউতাৰ ভগ্নী')},
    'Check: mother of the father = grandmother.', 'পৰীক্ষা: পিতৃৰ মাতৃ = আইতা।')

ROWS[13] = (
    'A × B makes A the son of B, and B × C makes B the son of C, so A is the grandson of C.',
    'A, B ৰ পুত্ৰ; B, C ৰ পুত্ৰ; গতিকে A, C ৰ নাতি।',
    {'Son': ('a son is one step down, and A stands two steps down',
             'পুত্ৰ এখোপ তলত, A দুখোপ তলত'),
     'Nephew': ('a nephew is the son of a brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ'),
     'Brother': ('a brother shares the same father, not the grandfather',
                 'ভাই একেই পিতৃৰ পুত্ৰ')},
    'Check: son of the son = grandson.', 'পৰীক্ষা: পুত্ৰৰ পুত্ৰ = নাতি।')

ROWS[14] = (
    'P ÷ Q makes P the brother of Q, and Q × R makes Q the father of R, so P is the uncle of R.',
    'P, Q ৰ ভাই; Q, R ৰ পিতৃ; গতিকে P, R ৰ খুৰা।',
    {'Father': ('a father of R would be Q, who is named separately',
                'R ৰ পিতৃ Q'),
     'Brother': ('a brother of R would share R\'s parents',
                 'ভাই R ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an uncle or aunt',
                'খুৰা-পুত্ৰ খুৰা-পেহীৰ সন্তান')},
    'Check: brother of the father = uncle.', 'পৰীক্ষা: পিতৃৰ ভাই = খুৰা।')

ROWS[15] = (
    'P # Q makes P the mother of Q, and Q $ R makes Q the wife of R, so P is the mother-in-law of R.',
    'P, Q ৰ মাতৃ; Q, R ৰ পত্নী; গতিকে P, R ৰ শাহু।',
    {'Mother': ('a mother is the relation to Q, not to R',
                'মাতৃ Q ৰ সৈতে সম্পৰ্ক'),
     'Grandmother': ('a grandmother would be two steps up, and P is one',
                     'আইতা দুখোপ ওপৰত'),
     'Sister': ('a sister of R would share R\'s parents',
                'ভনী R ৰ একেই পিতৃ-মাতৃ')},
    'Check: mother of the wife = mother-in-law.', 'পৰীক্ষা: পত্নীৰ মাক = শাহু।')

ROWS[16] = (
    'P + Q makes P the sister of Q, and Q − R makes Q the husband of R, so P is the sister-in-law of R.',
    'P, Q ৰ ভনী; Q, R ৰ স্বামী; গতিকে P, R ৰ ননদ।',
    {'Sister': ('a sister of R would share R\'s parents',
                'ভনী R ৰ একেই পিতৃ-মাতৃ'),
     'Wife': ('a wife of R is not possible, and P is R\'s husband\'s sister',
              'পত্নী হ\'ব নোৱাৰে, P স্বামীৰ ভনী'),
     'Mother': ('a mother is one step above R',
                'মাতৃ এখোপ ওপৰত')},
    'Check: sister of the husband = sister-in-law.', 'পৰীক্ষা: স্বামীৰ ভনী = ননদ।')

ROWS[17] = (
    'A % B makes A the sister of B, and B @ C makes B the father of C, so A is the aunt of C.',
    'A, B ৰ ভনী; B, C ৰ পিতৃ; গতিকে A, C ৰ পেহী।',
    {'Mother': ('a mother of C would be B\'s wife',
                'C ৰ মাতৃ B ৰ পত্নী'),
     'Sister': ('a sister of C would share C\'s parents',
                'ভনী C ৰ একেই পিতৃ-মাতৃ'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: sister of the father = aunt.', 'পৰীক্ষা: পিতৃৰ ভগ্নী = পেহী।')

ROWS[18] = (
    'P * Q makes P the brother of Q, and Q · R makes Q the mother of R, so P is the maternal uncle of R.',
    'P, Q ৰ ভাই; Q, R ৰ মাতৃ; গতিকে P, R ৰ মোমাই।',
    {'Father': ('a father of R would be Q\'s husband',
                'R ৰ পিতৃ Q ৰ স্বামী'),
     'Brother': ('a brother of R would share R\'s mother',
                 'ভাই R ৰ একেই মাক'),
     'Uncle': ('the brother of a father is a paternal uncle, and here the link runs through the mother',
               'পিতৃৰ ভাই খুৰা, ইয়াত সম্পৰ্ক মাকৰ জৰিয়তে')},
    'Check: brother of the mother = maternal uncle.', 'পৰীক্ষা: মাকৰ ভাই = মোমাই।')

ROWS[19] = (
    'P > Q makes P the daughter of Q, and Q < R makes Q the son of R, so P is the granddaughter of R.',
    'P, Q ৰ জীয়েক; Q, R ৰ পুত্ৰ; গতিকে P, R ৰ নাতিনী।',
    {'Daughter': ('a daughter is one step down, and P stands two steps down',
                  'জীয়েক এখোপ তলত, P দুখোপ তলত'),
     'Cousin': ('a cousin would need R to be an uncle or aunt',
                'খুৰা-পুত্ৰৰ বাবে R খুৰা-পেহী হ\'ব লাগে'),
     'Niece': ('a niece is the daughter of a brother or sister',
               'ভতিজী ভাই-ভনীৰ জীয়েক')},
    'Check: daughter of the son = granddaughter.', 'পৰীক্ষা: পুত্ৰৰ জীয়েক = নাতিনী।')

ROWS[20] = (
    'P Δ Q makes P the father of Q, and Q ○ R makes Q the wife of R, so P is the father-in-law of R.',
    'P, Q ৰ পিতৃ; Q, R ৰ পত্নী; গতিকে P, R ৰ শাহু-দেউতা।',
    {'Father': ('a father of R would be named separately',
                'R ৰ পিতৃ সুকীয়াকৈ উল্লেখ থাকিলহেঁতেন'),
     'Grandfather': ('a grandfather would be two steps up',
                     'ককাক দুখোপ ওপৰত'),
     'Uncle': ('an uncle is the brother of a parent',
               'খুৰা মাক-দেউতাৰ ভাই')},
    'Check: father of the wife = father-in-law.', 'পৰীক্ষা: পত্নীৰ পিতৃ = শাহু-দেউতা।')

ROWS[21] = (
    'P ∪ Q makes P the sister of Q, and Q ∩ R makes Q the mother of R, so P is the aunt of R.',
    'P, Q ৰ ভনী; Q, R ৰ মাতৃ; গতিকে P, R ৰ পেহী।',
    {'Mother': ('a mother of R is Q',
                'R ৰ মাতৃ Q'),
     'Sister': ('a sister of R would share R\'s mother',
                'ভনী R ৰ একেই মাক'),
     'Grandmother': ('a grandmother would be two steps up',
                     'আইতা দুখোপ ওপৰত')},
    'Check: sister of the mother = aunt.', 'পৰীক্ষা: মাকৰ ভগ্নী = পেহী।')

ROWS[22] = (
    'P → Q makes P the son of Q, and Q ← R makes Q the daughter of R, so P is the grandson of R.',
    'P, Q ৰ পুত্ৰ; Q, R ৰ জীয়েক; গতিকে P, R ৰ নাতি।',
    {'Son': ('a son is one step down, and P stands two steps down',
             'পুত্ৰ এখোপ তলত, P দুখোপ তলত'),
     'Cousin': ('a cousin would need R to be an uncle or aunt',
                'খুৰা-পুত্ৰৰ বাবে R খুৰা-পেহী হ\'ব লাগে'),
     'Nephew': ('a nephew is the son of a brother or sister',
                'ভতিজা ভাই-ভনীৰ পুত্ৰ')},
    'Check: son of the daughter = grandson.', 'পৰীক্ষা: জীয়েকৰ পুত্ৰ = নাতি।')

ROWS[23] = (
    'Q ^ P makes Q the father of P, and P ~ R makes P the husband of R, so Q is the father-in-law of R.',
    'Q, P ৰ পিতৃ; P, R ৰ স্বামী; গতিকে Q, R ৰ শাহু-দেউতা।',
    {'Uncle': ('an uncle is the brother of a parent, and Q is the father of R\'s husband',
               'খুৰা মাক-দেউতাৰ ভাই, Q স্বামীৰ পিতৃ'),
     'Brother': ('a brother of R would share R\'s parents',
                 'ভাই R ৰ একেই পিতৃ-মাতৃ'),
     'Cousin': ('a cousin is the child of an aunt or uncle',
                'খুৰা-পুত্ৰ পেহী-খুৰাৰ সন্তান')},
    'Check: father of the husband = father-in-law.', 'পৰীক্ষা: স্বামীৰ পিতৃ = শাহু-দেউতা।')

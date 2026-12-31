"""All 55 rows of the blood-relations bank: the chain read out row by row."""

R = {
0: ("Her mother is also his mother, so the two share a parent and he is her brother. A cousin would need a shared "
    "uncle or aunt rather than a shared mother, an uncle belongs to her parents' generation and a father would have to "
    "be the husband of her mother, none of which the sentence gives. "
    "Check: 'The man is the woman's brother.'",
    "তাৰ মাকেই তাইৰ মাক, গতিকে দুয়ো এজনী মাকৰ সন্তান আৰু সি তাইৰ ভাই। কজিনা হ\'বলৈ মাক-বাপেকৰ ভাই-ভনীৰ "
    "সম্পৰ্ক লাগিলহেঁতেন, খুড়া হ\'বলৈ এটা পିଢ়ি ওপৰত থাকিব লাগিলহেঁতেন, আৰু বাপেক হ\'বলৈ তাইৰ মাকৰ স্বামী "
    "হ\'ব লাগিলহেঁতেন — এই বাক্যই একোৱেই নিদিয়ে।"),
1: ("My grandfather's only son must be my father, since there is no other son, so the girl is the daughter of my "
    "father and therefore my sister. A daughter would have to be his own child, a niece would need a brother's or "
    "sister's child and a cousin a shared uncle or aunt. "
    "Check: 'The girl is the man's sister.'",
    "মোৰ ককাকৰ একমাত্ৰ পুত্ৰ মোৰ বাপেকেই, কাৰণ আন কোনো পুত্ৰ নাই; গতিকে ছোৱালীজনী মোৰ বাপেকৰ জী আৰু সেয়া "
    "মোৰ ভনী। জী হ\'বলৈ তাই নিজৰ সন্তান হ\'ব লাগিলহেঁতেন আৰু ভতিজী হ\'বলৈ ভাই-ভনীৰ জী।"),
2: ("Ravi's mother is the only daughter of Mohan's father, so Ravi's mother and Mohan are brother and sister. That "
    "makes Mohan the brother of Ravi's mother, which is Ravi's maternal uncle. A father would have to be Ravi's own "
    "parent and a brother would need the same parents as Ravi. "
    "Check: 'Mohan is Ravi's uncle.'",
    "ৰবিৰ মাক মোহনৰ বাপেকৰ একমাত্ৰ জী, গতিকে ৰবিৰ মাক আৰু মোহন ভাই-ভনী। সেই কাৰণেই মোহন ৰবিৰ মাকৰ ভাই, "
    "অৰ্থাৎ ৰবিৰ মামা। বাপেক হ\'বলৈ ৰবিৰ নিজৰ পিতৃ হ\'ব লাগিলহেঁতেন।"),
3: ("The father of my uncle is my grandfather, and his daughter is my mother or my aunt. The son of my mother or aunt "
    "is therefore my cousin, since the two of us are one generation down from the same grandfather. A brother would "
    "need the same mother and a nephew would be one step lower. "
    "Check: 'The boy is Sita's cousin.'",
    "মামাৰ বাপেক মোৰ ককাক, আৰু তেওঁৰ জী মোৰ মাক বা মাহী। গতিকে মাক বা মাহীৰ পুত্ৰ মোৰ কজিনা, কাৰণ আমি দুয়ো "
    "একে ককাকৰ পৰা এটা পିଢ়ি তলত আছোঁ। ভাই হ\'বলৈ একেই মাক লাগিলহেঁতেন।"),
4: ("B's mother is C, and C's father is D, so D is B's grandfather and therefore also the grandfather of B's sister "
    "A. Being a girl one generation below D, A is his granddaughter. A grandson would be male and a daughter would be "
    "D's own child, which is C. Check: 'A is D's granddaughter.'",
    "B ৰ মাক C, আৰু C ৰ বাপেক D, গতিকে D হ\'ল B ৰ ককাক আৰু সেয়া B ৰ ভনী A ৰো ককাক। D ৰ পৰা এটা পିଢ়ি "
    "তলত থকা ছোৱালী হোৱাৰ বাবে A তেওঁৰ নাতিনী।"),
5: ("P and Q are brother and sister, and Q is the sister of R, so P is also the brother of R. Since R is the father of "
    "S, P is the brother of S's father, which makes P S's uncle. A grandfather would be two generations up and a "
    "cousin one generation sideways. Check: 'P is S's uncle.'",
    "P আৰু Q ভাই-ভনী, আৰু Q ৰ ভাই R, গতিকে P ৰো ভাই R। R হ\'ল S ৰ বাপেক, সেই কাৰণেই P হ\'ল S ৰ বাপেকৰ ভাই, "
    "অৰ্থাৎ S ৰ খুড়া। ককাক হ\'বলৈ দুটা পିଢ়ি ওপৰত থাকিব লাগিলহেঁতেন।"),
6: ("N is the wife of O and P is the son of O, so P is the child of O and N together, which makes N P's mother's "
    "side of the family. Since M is N's mother, M is the mother of P's mother and therefore P's grandmother. A "
    "mother-in-law would be described from O's side, not M's own line. "
    "Check: 'M is P's grandmother.'",
    "N হ\'ল O ৰ পত্নী আৰু P হ\'ল O ৰ পুত্ৰ, গতিকে P হ\'ল O আৰু N ৰ সন্তান। M হ\'ল N ৰ মাক, গতিকে M হ\'ল P ৰ "
    "মাকৰ মাক, অৰ্থাৎ P ৰ আইতা।"),
7: ("Z is the mother of Y and of W, so Y and W are brother and sister. X is the son of Y, which makes X the son of "
    "W's sister, and a sister's son is a nephew. A grandson would need W to be X's grandparent and a brother would "
    "need the same parents. Check: 'X is W's nephew.'",
    "Z হ\'ল Y আৰু W ৰ মাক, গতিকে Y আৰু W ভাই-ভনী। X হ\'ল Y ৰ পুত্ৰ, অৰ্থাৎ W ৰ ভনীৰ পুত্ৰ, আৰু ভনীৰ পুত্ৰক "
    "ভতিজা বোলা হয়। নাতি হ\'বলৈ W ক X ৰ ককাক-আইতা হ\'ব লাগিলহেঁতেন।"),
8: ("Her father and the listener's mother are brother and sister, so the woman and the listener are the children of "
    "two siblings and stand in the same generation. That relation is cousin. A sister would need the same parents and "
    "a niece would be one generation below. Check: 'The woman is the listener's cousin.'",
    "তাইৰ বাপেক আৰু শ্ৰোতাৰ মাক ভাই-ভনী, গতিকে মহিলাগৰাকী আৰু শ্ৰোতা দুজন ভাই-ভনীৰ সন্তান আৰু একেই পିଢ়িত "
    "আছে। এই সম্পৰ্কক কজিনা বোলে।"),
9: ("A is the father of C, and C is the brother of D, so D is A's daughter as well. Since D is the mother of E, A is "
    "the father of E's mother, which makes A E's grandfather. A father would be D's husband and an uncle would be a "
    "brother of A. Check: 'A is E's grandfather.'",
    "A হ\'ল C ৰ বাপেক, আৰু C হ\'ল D ৰ ভাই, গতিকে D ৰো বাপেক A। D হ\'ল E ৰ মাক, গতিকে A হ\'ল E ৰ মাকৰ বাপেক, "
    "অৰ্থাৎ E ৰ ককাক।"),
10: ("The speaker is a woman, and the only daughter of her father is herself, so the man's wife is the speaker. That "
    "makes the man her husband. A brother would need the same parents as her, a father would be one generation up and "
    "a brother-in-law would be her sister's husband. Check: 'The man is her husband.'",
     "কওঁ‌তাগৰাকী মহিলা, আৰু তাইৰ বাপেকৰ একমাত্ৰ জী তাই নিজেই, গতিকে সেই মানুহজনৰ পত্নী তাই। সেই কাৰণেই "
     "মানুহজন তাইৰ স্বামী। ভাই হ\'বলৈ একেই মাক-বাপেক লাগিলহেঁতেন।"),
11: ("M is the mother of L and K is the brother of L, so M is K's mother as well. N is the father of K, and since M "
     "and N are the parents of the same child, M is N's wife. A sister would need the same parents as N, and a mother "
     "would be one generation above. Check: 'M is N's wife.'",
     "M হ\'ল L ৰ মাক আৰু K হ\'ল L ৰ ভাই, গতিকে M ৰো পুত্ৰ K। N হ\'ল K ৰ বাপেক, আৰু একেই সন্তানৰ পিতৃ-মাতৃ "
     "হোৱাৰ বাবে M হ\'ল N ৰ পত্নী।"),
12: ("A and B are brother and sister, and B is the father of C, so A is the brother of C's father. C is the sister "
     "of D, which makes D another child of B, and the brother of a father is an uncle. A grandfather would be two "
     "generations up. Check: 'A is D's uncle.'",
     "A আৰু B ভাই-ভনী, আৰু B হ\'ল C ৰ বাপেক, গতিকে A হ\'ল C ৰ বাপেকৰ ভাই। C হ\'ল D ৰ ভাই বা ভনী, গতিকে D ৰো "
     "বাপেক B, আৰু বাপেকৰ ভাইক খুড়া বোলে।"),
13: ("The brother of my mother is my maternal uncle, and his son is the child of my uncle, which makes us cousins "
     "because we share a grandparent. A brother would need the same mother, and a nephew would be the child of my own "
     "brother or sister. Check: 'He is my cousin.'",
     "মোৰ মাকৰ ভাই মোৰ মামা, আৰু তেওঁৰ পুত্ৰ মামাৰ সন্তান; আমি একেই ককাক-আইতাৰ নাতি-নাতিনী হোৱাৰ বাবে "
     "কজিনা। ভাই হ\'বলৈ একেই মাক লাগিলহেঁতেন।"),
14: ("My father's sister is my aunt, the father's sister being called a bua or phuphu, and her husband is therefore my "
     "uncle by marriage. A brother would need the same parents as me and a cousin would be her child rather than her "
     "husband. Check: 'He is my uncle.'",
     "মোৰ বাপেকৰ ভনী মোৰ পেহী, আৰু তেওঁৰ স্বামী সম্পৰ্কৰে মোৰ খুড়া বা পেহী-দেউতা। ভাই হ\'বলৈ মোৰ দৰেই "
     "একে মাক-বাপেক লাগিলহেঁতেন।"),
15: ("My mother's father is my maternal grandfather, and his son is my mother's brother, that is my maternal uncle. "
     "The daughter of my maternal uncle is his child and mine of the same generation, so we are cousins. A sister "
     "would need the same mother. Check: 'She is my cousin.'",
     "মোৰ মাকৰ বাপেক মোৰ ককাক, আৰু তেওঁৰ পুত্ৰ মোৰ মাকৰ ভাই, অৰ্থাৎ মামা। মামাৰ জী তেওঁৰ সন্তান আৰু মোৰ "
     "সমগোত্ৰ, গতিকে আমি কজিনা।"),
16: ("Q's son is P's father, so the line runs from Q down to P's father and then to P, which puts P two steps below "
     "Q. That relation is grandchild. A son would be one step below Q and a brother would need the same parents as "
     "Q's son. Check: 'P is Q's grandchild.'",
     "Q ৰ পুত্ৰ P ৰ বাপেক, গতিকে Q ৰ পৰা P ৰ বাপেকলৈ আৰু তাৰ পৰা P লৈ, অৰ্থাৎ P দুটা খোজ তলত। এই সম্পৰ্কই "
     "নাতি-নাতিনী। পুত্ৰ হ\'বলৈ এটা খোজহে তলত থাকিব লাগিলহেঁতেন।"),
17: ("Q is the sister of P, and X's son is Q's brother, so Q and her brother are the children of X. That makes P also "
     "a child of X, and Y, being X's brother, is P's uncle. A father would have to be P's own parent and a cousin "
     "would be one generation sideways. Check: 'Y is P's uncle.'",
     "Q হ\'ল P ৰ ভনী, আৰু X ৰ পুত্ৰ Q ৰ ভাই, গতিকে Q আৰু তাৰ ভাই X ৰ সন্তান। তেতিয়া P ৰো পিতৃ X, আৰু "
     "X ৰ ভাই Y হ\'ল P ৰ খুড়া।"),
18: ("P + Q makes P the father of Q, and Q − R makes Q the mother of R, so R is the child of Q and grandchild of P. "
     "A father would be one step up and an uncle would be a brother of P rather than an ancestor. "
     "Check: 'P is R's grandfather.'",
     "P + Q মানে P হ\'ল Q ৰ বাপেক, আৰু Q − R মানে Q হ\'ল R ৰ মাক, গতিকে R হ\'ল Q ৰ সন্তান আৰু P ৰ নাতি। "
     "বাপেক হ\'বলৈ এটা খোজেই ওপৰত থাকিলহেঁতেন।"),
19: ("A × B makes A the son of B, and B × C makes B the son of C, so A is the son of C's son and stands two "
     "generations below C. A son would be one step down and a brother would need the same parents as C. "
     "Check: 'A is C's grandson.'",
     "A × B মানে A হ\'ল B ৰ পুত্ৰ, আৰু B × C মানে B হ\'ল C ৰ পুত্ৰ, গতিকে A হ\'ল C ৰ পুত্ৰৰ পুত্ৰ আৰু C ৰ পৰা "
     "দুটা পିଢ়ি তলত।"),
20: ("P ÷ Q makes P the mother of Q, and Q × R makes Q the brother of R, so R is another child of the same parents. "
     "That leaves P as the mother of R. A sister would be a sibling of Q rather than a parent, and an aunt would be a "
     "sister of P. Check: 'P is R's mother.'",
     "P ÷ Q মানে P হ\'ল Q ৰ মাক, আৰু Q × R মানে Q হ\'ল R ৰ ভাই, গতিকে R ৰো মাক P। ভনী হ\'বলৈ Q ৰ ভনী "
     "হ\'ব লাগিলহেঁতেন, মাক নহয়।"),
21: ("P − Q makes P the wife of Q, and Q + R makes Q the son of R, so P is the wife of R's son. The wife of a son is "
     "the daughter-in-law of his parents, so P is R's daughter-in-law. A daughter would be R's own child and a sister "
     "would share R's parents. Check: 'P is R's daughter-in-law.'",
     "P − Q মানে P হ\'ল Q ৰ পত্নী, আৰু Q + R মানে Q হ\'ল R ৰ পুত্ৰ, গতিকে P হ\'ল R ৰ পুত্ৰৰ পত্নী, অৰ্থাৎ "
     "R ৰ বোৱাৰী।"),
22: ("P @ Q makes P the husband of Q, and Q @ R makes Q the husband of R, so Q would be both a husband and a wife, "
     "which cannot happen in one family line. With the chain broken the relation cannot be worked out at all. "
     "Check: 'The relation cannot be determined.'",
     "P @ Q মানে P হ\'ল Q ৰ স্বামী, আৰু Q @ R মানে Q হ\'ল R ৰ স্বামী — তেতিয়া Q একেই সময়ে স্বামী আৰু পত্নী "
     "হ\'ব লাগিব, যি সম্ভৱ নহয়। গতিকে সম্পৰ্ক নিৰ্ণয় কৰিব নোৱাৰি।"),
23: ("M + N makes M the father of N, and N * O makes N the sister of O, so O is another child of the same parents as "
     "N. The father of N is therefore the father of O as well. A brother would need the same parents as O's, and an "
     "uncle would be a brother of M. Check: 'M is O's father.'",
     "M + N মানে M হ\'ল N ৰ বাপেক, আৰু N * O মানে N হ\'ল O ৰ ভনী, গতিকে O ৰো বাপেক M। ভাই হ\'বলৈ O ৰ দৰেই "
     "একে মাক-বাপেক লাগিলহেঁতেন।"),
24: ("X Δ Y makes X the mother of Y, and Y Δ Z makes Y the mother of Z, so Z is the child of X's child. A mother one "
     "generation up from a grandchild is a grandmother. A mother would be one step up only and a sister would need "
     "the same parents as X. Check: 'X is Z's grandmother.'",
     "X Δ Y মানে X হ\'ল Y ৰ মাক, আৰু Y Δ Z মানে Y হ\'ল Z ৰ মাক, গতিকে Z হ\'ল X ৰ সন্তানৰ সন্তান, অৰ্থাৎ X "
     "Z ৰ আইতা।"),
25: ("P # Q makes P the daughter of Q, and Q # R makes Q the daughter of R, so P is the daughter of R's daughter and "
     "stands two steps below R. A daughter would be one step down and a sister would need the same parents as Q. "
     "Check: 'P is R's granddaughter.'",
     "P # Q মানে P হ\'ল Q ৰ জী, আৰু Q # R মানে Q হ\'ল R ৰ জী, গতিকে P হ\'ল R ৰ জীৰ জী, অৰ্থাৎ R ৰ নাতিনী।"),
26: ("P % Q makes P the father of Q, and Q & R makes Q the brother of R, so R is another child of P. The father of Q "
     "is therefore the father of R too. An uncle would be a brother of P, and a grandfather would be two steps up. "
     "Check: 'P is R's father.'",
     "P % Q মানে P হ\'ল Q ৰ বাপেক, আৰু Q & R মানে Q হ\'ল R ৰ ভাই, গতিকে R ৰো বাপেক P। খুড়া হ\'বলৈ P ৰ ভাই "
     "হ\'ব লাগিলহেঁতেন।"),
27: ("P $ Q makes P the wife of Q, and Q $ R makes Q the wife of R, so Q would be both a wife and a wife of two "
     "people at once in one line, which the sentence cannot support. The relation therefore cannot be determined. "
     "Check: 'The relation cannot be determined.'",
     "P $ Q মানে P হ\'ল Q ৰ পত্নী, আৰু Q $ R মানে Q হ\'ল R ৰ পত্নী — এনেকৈ Q দুজনৰ পত্নী হ\'ব লাগিব, যি এটা "
     "বংশত সম্ভৱ নহয়। গতিকে সম্পৰ্ক নিৰ্ণয় কৰিব নোৱাৰি।"),
28: ("P × Q makes P the brother of Q, and Q + R makes Q the father of R, so P is the brother of R's father. The "
     "brother of a father is an uncle. A father would need P to be R's own parent, and a brother would need the same "
     "parents as R. Check: 'P is R's uncle.'",
     "P × Q মানে P হ\'ল Q ৰ ভাই, আৰু Q + R মানে Q হ\'ল R ৰ বাপেক, গতিকে P হ\'ল R ৰ বাপেকৰ ভাই, অৰ্থাৎ খুড়া। "
     "বাপেক হ\'বলৈ P ক R ৰ নিজৰ পিতৃ হ\'ব লাগিলহেঁতেন।"),
29: ("P / Q makes P the daughter of Q, and Q * R makes Q the son of R, so P is the daughter of R's son. The daughter "
     "of a son stands two steps below R and is a granddaughter. A daughter would be R's own child and a sister would "
     "share R's son as her brother. Check: 'P is R's granddaughter.'",
     "P / Q মানে P হ\'ল Q ৰ জী, আৰু Q * R মানে Q হ\'ল R ৰ পুত্ৰ, গতিকে P হ\'ল R ৰ পুত্ৰৰ জী, অৰ্থাৎ R ৰ "
     "নাতিনী।"),
30: ("X ! Y makes X the father of Y, and Y ! Z makes Y the father of Z, so Z is the son of X's son and stands two "
     "generations below X. A father would be one step up and a brother would need the same parents as X. "
     "Check: 'X is Z's grandfather.'",
     "X ! Y মানে X হ\'ল Y ৰ বাপেক, আৰু Y ! Z মানে Y হ\'ল Z ৰ বাপেক, গতিকে Z হ\'ল X ৰ পুত্ৰৰ পুত্ৰ, অৰ্থাৎ "
     "X ৰ নাতি।"),
31: ("P + Q makes P the son of Q, and Q + R makes Q the son of R, so P is the son of R's son and stands two steps "
     "below R. A son would be one step down and a brother would need the same parents as Q. "
     "Check: 'P is R's grandson.'",
     "P + Q মানে P হ\'ল Q ৰ পুত্ৰ, আৰু Q + R মানে Q হ\'ল R ৰ পুত্ৰ, গতিকে P হ\'ল R ৰ পুত্ৰৰ পুত্ৰ, অৰ্থাৎ "
     "R ৰ নাতি।"),
32: ("P × Q makes P the mother of Q, and Q × R makes Q the mother of R, so R is the child of P's child. A mother of "
     "a mother's child is a grandmother. A mother would be one step up and a sister would need the same parents as P. "
     "Check: 'P is R's grandmother.'",
     "P × Q মানে P হ\'ল Q ৰ মাক, আৰু Q × R মানে Q হ\'ল R ৰ মাক, গতিকে R হ\'ল P ৰ সন্তানৰ সন্তান, অৰ্থাৎ "
     "P ৰ নাতি।"),
33: ("P - Q makes P the sister of Q, and Q - R makes Q the sister of R, so P and R have the same parents and P is a "
     "girl among them, which makes her R's sister. A cousin would need a shared uncle or aunt and a mother would be "
     "one step up. Check: 'P is R's sister.'",
     "P - Q মানে P হ\'ল Q ৰ ভনী, আৰু Q - R মানে Q হ\'ল R ৰ ভনী, গতিকে P আৰু R ৰ একেই মাক-বাপেক আৰু P ছোৱালী "
     "হোৱাৰ বাবে R ৰ ভনী।"),
34: ("P − Q makes P the mother of Q, and Q + R makes Q the father of R, so R is the child of P's son. A mother one "
     "generation above a grandchild is a grandmother. A mother would be one step up and an aunt would need R to be the "
     "son of P's brother. Check: 'P is R's grandmother.'",
     "P − Q মানে P হ\'ল Q ৰ মাক, আৰু Q + R মানে Q হ\'ল R ৰ বাপেক, গতিকে R হ\'ল P ৰ পুত্ৰৰ সন্তান, অৰ্থাৎ "
     "P ৰ নাতি।"),
35: ("P * Q makes P the wife of Q, and Q * R makes Q the wife of R, so Q would have to be a wife in both links, "
     "which no single family tree allows. The chain breaks and the relation cannot be determined. "
     "Check: 'The relation cannot be determined.'",
     "P * Q মানে P হ\'ল Q ৰ পত্নী, আৰু Q * R মানে Q হ\'ল R ৰ পত্নী — এনেকৈ Q দুয়ো ঠাইতে পত্নী হ\'ব লাগিব, "
     "যি এটা বংশত্ৰিত সম্ভৱ নহয়।"),
36: ("P % Q makes P the sister of Q, and Q + R makes Q the father of R, so P is the sister of R's father. A father's "
     "sister is an aunt. A mother would need P to be R's own parent and a sister would need the same parents as R. "
     "Check: 'P is R's aunt.'",
     "P % Q মানে P হ\'ল Q ৰ ভনী, আৰু Q + R মানে Q হ\'ল R ৰ বাপেক, গতিকে P হ\'ল R ৰ বাপেকৰ ভনী, অৰ্থাৎ পেহী। "
     "মাক হ\'বলৈ P ক R ৰ নিজৰ মাতৃ হ\'ব লাগিলহেঁতেন।"),
37: ("C is the sister of D, and E is the mother of D, so E is also the mother of C. A is the father of C, and since E "
     "and A are the parents of the same child, E is A's wife. A sister would share A's parents and a daughter would "
     "be one step down. Check: 'E is A's wife.'",
     "C হ\'ল D ৰ ভনী, আৰু E হ\'ল D ৰ মাক, গতিকে E ৰো সন্তান C। A হ\'ল C ৰ বাপেক, আৰু একেই সন্তানৰ পিতৃ-মাতৃ "
     "হোৱাৰ বাবে E হ\'ল A ৰ পত্নী।"),
38: ("C is the mother of A, and A is the brother of B, so C is B's mother as well. D is the father of C, which makes "
     "D B's grandfather, and B one generation below him is his grandchild. A grandson would need B to be male. "
     "Check: 'B is D's grandchild.'",
     "C হ\'ল A ৰ মাক, আৰু A হ\'ল B ৰ ভাই, গতিকে C ৰো সন্তান B। D হ\'ল C ৰ বাপেক, গতিকে D হ\'ল B ৰ ককাক "
     "আৰু B তেওঁৰ নাতি-নাতিনী।"),
39: ("The man has no brother, so his father's son can only be himself. That makes the man in the photograph his own "
     "son, and the photograph his son's. His father's photograph would need the sentence to describe his own father, "
     "and his uncle's would need a brother of his father. "
     "Check: 'It is his son's photograph.'",
     "মানুহজনৰ কোনো ভাই নাই, গতিকে তেওঁৰ বাপেকৰ পুত্ৰ কেৱল তেওঁ নিজেই। সেই কাৰণেই ফটোত থকা মানুহজন তেওঁৰ "
     "পুত্ৰ, অৰ্থাৎ ফটোখন পুত্ৰৰ।"),
40: ("The woman's son is the father of the girl, so the girl is the child of the woman's son and stands one "
     "generation below her son's mother. That makes her the woman's granddaughter. A daughter would be the woman's own "
     "child and a niece the child of her brother or sister. "
     "Check: 'The girl is her granddaughter.'",
     "মহিলাগৰাকীৰ পুত্ৰ হ\'ল ছোৱালীজনীৰ বাপেক, গতিকে ছোৱালীজনী তেওঁৰ পুত্ৰৰ সন্তান, অৰ্থাৎ তেওঁৰ নাতিনী। জী "
     "হ\'বলৈ তাই নিজৰ সন্তান হ\'ব লাগিলহেঁতেন।"),
41: ("A is the mother of B, and B is the sister of C, so B and C have the same parents and A is the mother of C as "
     "well. A sister would need the same parents as C and an aunt would be a sister of A. "
     "Check: 'A is C's mother.'",
     "A হ\'ল B ৰ মাক, আৰু B হ\'ল C ৰ ভনী, গতিকে B আৰু C ৰ একেই মাক-বাপেক আৰু A ৰো সন্তান C। ভনী হ\'বলৈ C ৰ "
     "দৰেই একে মাক-বাপেক লাগিলহেঁতেন।"),
42: ("My father's only son is my brother if I am a girl and myself if I am a boy, and in either case his mother is the "
     "same woman, my mother. A grandmother would be two generations up and an aunt would be a sister of my father. "
     "Check: 'She is my mother.'",
     "মোৰ বাপেকৰ একমাত্ৰ পুত্ৰ মোৰ ভাই (মই ছোৱালী হ\'লে) বা মই নিজেই (মই ল\'ৰা হ\'লে), আৰু দুয়ো ক্ষেত্ৰতে "
     "তাৰ মাক একেই গৰাকী — মোৰ মাক।"),
43: ("S is the son of T and R is the son of S, so R is the son of T's son. U is the father of T, which puts U two "
     "generations above R, and a grandson of one's child's child is a great-grandson. A grandson would be one "
     "generation closer. Check: 'R is U's great-grandson.'",
     "S হ\'ল T ৰ পুত্ৰ আৰু R হ\'ল S ৰ পুত্ৰ, গতিকে R হ\'ল T ৰ পুত্ৰৰ পুত্ৰ। U হ\'ল T ৰ বাপেক, গতিকে U ৰ পৰা "
     "R দুটা পିଢ়ি তলত, অৰ্থাৎ U ৰ প্ৰপৌত্ৰ।"),
44: ("A is the father of B, and B is the sister of C, so C is another child of A. C is the son of D, which makes D "
     "the mother of C and therefore the mother of B too, and the husband of that mother is A. A wife would be one "
     "step down from parent. Check: 'A is D's husband.'",
     "A হ\'ল B ৰ বাপেক, আৰু B হ\'ল C ৰ ভনী, গতিকে C ৰো বাপেক A। C হ\'ল D ৰ পুত্ৰ, গতিকে D হ\'ল C ৰ মাক "
     "আৰু B ৰো মাক, আৰু সেই মাকৰ স্বামী A।"),
45: ("My grandmother's only son is my father, and the daughter of my father is my sister. A cousin would be the child "
     "of my father's brother or sister, a niece would be my brother's daughter and a mother would be one step up. "
     "Check: 'The lady is his sister.'",
     "মোৰ আইতাৰ একমাত্ৰ পুত্ৰ মোৰ বাপেক, আৰু বাপেকৰ জী মোৰ ভনী। কজিনা হ\'বলৈ বাপেকৰ ভাই বা ভনীৰ সন্তান হ\'ব "
     "লাগিলহেঁতেন আৰু মাক হ\'বলৈ এটা খোজ ওপৰত থাকিব লাগিলহেঁতেন।"),
46: ("C is the sister of A and D is the brother of B, and A and B are married to each other, so C and D are the "
     "sister and brother of a married couple. That relation between them is sister-in-law and brother-in-law, and from "
     "C's side D is her sister-in-law's brother. Check: 'C is D's sister-in-law.'",
     "C হ\'ল A ৰ ভনী আৰু D হ\'ল B ৰ ভাই, আৰু A-B বিবাহিত, গতিকে C আৰু D এহাল দম্পতীৰ ভনী আৰু ভাই। সেই "
     "সম্পৰ্কক শালী-ভিনীহিয়তীয়া বা সম্পৰ্কীয় ভাই-ভনী বোলা হয়।"),
47: ("A man's son is my father, so my father is the son of that man, which puts the man one generation above my "
     "father and two above me. That makes him my grandfather. A father would be the man's son himself and an uncle "
     "would be a brother of my father. Check: 'The man is my grandfather.'",
     "এজন মানুহৰ পুত্ৰ মোৰ বাপেক, গতিকে মোৰ বাপেক সেই মানুহজনৰ পুত্ৰ, অৰ্থাৎ মানুহজন মোৰ বাপেকৰ এটা পିଢ়ি "
     "ওপৰত — তেৱেঁই মোৰ ককাক।"),
48: ("P is the father of Q and Q is the daughter of R, so R is Q's mother and P is Q's father, which makes the two "
     "the parents of the same child. A wife is the mother of a man's child, so R is P's wife. A sister would need the "
     "same parents as P. Check: 'R is P's wife.'",
     "P হ\'ল Q ৰ বাপেক আৰু Q হ\'ল R ৰ জী, গতিকে R হ\'ল Q ৰ মাক; তেতিয়া P আৰু R একেই সন্তানৰ পিতৃ-মাতৃ, "
     "অৰ্থাৎ R হ\'ল P ৰ পত্নী।"),
49: ("A is the uncle of B and C is the sister of A, so C is B's mother, which is exactly how A comes to be B's "
     "uncle. Being the son of A's sister, B is A's nephew. A niece would be a daughter of A's brother or sister and a "
     "son would be A's own child. Check: 'B is A's nephew.'",
     "A হ\'ল B ৰ খুড়া আৰু C হ\'ল A ৰ ভনী, গতিকে C হ\'ল B ৰ মাক — এইদৰেই A ৰ খুড়া হয়। A ৰ ভনীৰ পুত্ৰ হোৱাৰ "
     "বাবে B হ\'ল A ৰ ভতিজা।"),
50: ("M is the brother of N, and N is the mother of O and P, so M is the brother of P's mother. That makes M P's "
     "maternal uncle. A father would need M to be P's own parent and a cousin would be the child of M rather than M "
     "himself. Check: 'M is P's uncle.'",
     "M হ\'ল N ৰ ভাই, আৰু N হ\'ল O আৰু P ৰ মাক, গতিকে M হ\'ল P ৰ মাকৰ ভাই, অৰ্থাৎ P ৰ মামা। বাপেক হ\'বলৈ "
     "M ক P ৰ নিজৰ পিতৃ হ\'ব লাগিলহেঁতেন।"),
51: ("Ram is the son of Mohan and Gita is Mohan's daughter, so Ram and Gita are brother and sister. Sita is Ram's "
     "daughter, which makes Gita the sister of Sita's father and therefore her aunt. A sister would need the same "
     "parents as Sita. Check: 'Gita is Sita's aunt.'",
     "ৰাম হ\'ল মোহনৰ পুত্ৰ আৰু গীতা হ\'ল মোহনৰ জী, গতিকে ৰাম আৰু গীতা ভাই-ভনী। সীতা হ\'ল ৰামৰ জী, গতিকে "
     "গীতা সীতাৰ বাপেকৰ ভনী, অৰ্থাৎ পেহী।"),
52: ("A is B's father and C is B's mother, so A and C are the parents of the same child and are husband and wife. D "
     "is C's brother, which makes D the brother of A's wife, that is A's brother-in-law. A brother would need the same "
     "parents as A. Check: 'D is A's brother-in-law.'",
     "A হ\'ল B ৰ বাপেক আৰু C হ\'ল B ৰ মাক, গতিকে A আৰু C একেই সন্তানৰ পিতৃ-মাতৃ, অৰ্থাৎ স্বামী-পত্নী। D হ\'ল "
     "C ৰ ভাই, গতিকে D হ\'ল A ৰ পত্নীৰ ভাই, অৰ্থাৎ শালী।"),
53: ("The son's wife is the lawyer, and the doctor is the father of that son, so the lawyer is the wife of the "
     "doctor's son. The wife of a son is the daughter-in-law of his father. A daughter would be the doctor's own child "
     "and a sister would share the doctor's parents. "
     "Check: 'The lawyer is the doctor's daughter-in-law.'",
     "পুত্ৰৰ পত্নী হ\'ল উকীলগৰাকী, আৰু ডাক্তৰজন সেই পুত্ৰৰ বাপেক, গতিকে উকীলগৰাকী ডাক্তৰৰ পুত্ৰৰ পত্নী, "
     "অৰ্থাৎ বোৱাৰী। জী হ\'বলৈ তাই ডাক্তৰৰ নিজৰ সন্তান হ\'ব লাগিলহেঁতেন।"),
54: ("A's mother and B's father are brother and sister, so A and B are the children of two siblings and sit in the "
     "same generation of one family. That relation is cousin. A brother or sister would need the same parents, and an "
     "uncle or aunt would be one generation up. Check: 'A and B are cousins.'",
     "A ৰ মাক আৰু B ৰ বাপেক ভাই-ভনী, গতিকে A আৰু B দুজন ভাই-ভনীৰ সন্তান আৰু এটা বংশৰ একেই পିଢ়িত আছে। "
     "এই সম্পৰ্কক কজিনা বোলে।"),
}

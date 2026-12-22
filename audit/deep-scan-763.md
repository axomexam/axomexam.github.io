# Deep scan, batch 763 - subject-verb agreement, 62 items read one by one

One row per item, from that item's own subject. `audit/scan_quality.py` rejects a missing index, a repeated reasoning
cell or a short row.

| # | item | key | the test on this item's own subject | each rejected verb and why it fails | verdict |
|---|---|---|---|---|---|
| 0 | He ___ to school daily. | goes | the subject He is third person singular, so the verb takes -es and is goes | go (base form); going (participle); gone (past participle) | holds |
| 1 | They ___ in a big house. | live | the subject They is plural, so the base form live is used | lives (third person singular); is living (singular continuous); living (participle) | holds |
| 2 | She ___ a beautiful song. | sings | the subject She is third person singular, so sings takes -s | singing (participle); sing (base form); sung (past participle) | holds |
| 3 | The boys ___ football well. | play | the subject The boys is plural, so the base form play is used | plays (third person singular); has played (singular perfect); is playing (singular continuous) | holds |
| 4 | The girl ___ her homework. | does | the subject The girl is singular, so does takes -es | do (base form); doing (participle); done (past participle) | holds |
| 5 | Ram and Shyam ___ friends. | are | Ram and Shyam are two people joined by and, so the verb is are | is (singular); was (past singular); has (singular perfect) | holds |
| 6 | The mangoes and the bananas ___ ripe. | are | the mangoes and the bananas are two plural things, so the verb is are | is (singular); was (past singular); has (singular perfect) | FIXED: stem rebuilt: Rice and dal IS also said, so the pair is now plainly plural |
| 7 | Bread and butter ___ a good breakfast. | is | bread and butter names one dish, so the subject is singular and takes is | have (plural perfect); are (plural); were (past plural) | holds |
| 8 | The poet and scholar ___ dead. | is | the poet and scholar has one article and names one man, so the verb is is | were (past plural); have (plural perfect); are (plural) | holds |
| 9 | The poet and the scholar ___ dead. | are | the poet and the scholar repeats the article and names two men, so are | is (singular); was (past singular); has (singular perfect) | holds |
| 10 | Each of the boys ___ a book. | has | each of the boys is singular whatever follows of, so has | have (plural perfect); are (plural); were (past plural) | holds |
| 11 | Every student ___ present. | is | every student is singular, so is | have (plural perfect); are (plural); were (past plural) | holds |
| 12 | Either of the answers ___ correct. | is | either of the answers is singular, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 13 | Neither of them ___ come. | has | neither of them is singular, so has | have (plural perfect); are (plural); were (past plural) | holds |
| 14 | Either he or his brothers ___ coming. | are | with either or the verb follows the nearer subject, his brothers, so are | is (singular); was (past singular); has (singular perfect) | holds |
| 15 | Neither the teacher nor the students ___ present. | are | with neither nor the nearer subject is the students, so are | is (singular); has (singular perfect); was (past singular) | holds |
| 16 | Neither the students nor the teacher ___ present. | is | with neither nor the nearer subject is the teacher, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 17 | Either the boys or Ram ___ done it. | has | with either or the nearer subject is Ram, so has | have (plural perfect); are (plural); were (past plural) | holds |
| 18 | The captain, with his players, ___ arrived. | has | with his players is a parenthetical phrase and the subject stays the captain, so has | have (plural perfect); are (plural); were (past plural) | holds |
| 19 | He as well as his friends ___ coming. | is | as well as leaves the first subject he in charge, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 20 | The teacher, along with the students, ___ in the hall. | is | along with the students is parenthetical and the teacher is the subject, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 21 | The jury ___ unable to agree among themselves. | are | themselves shows the jury as members, so the verb is the plural are | is (singular); was (past singular); has (singular perfect) | FIXED: stem now says among themselves, which forces the plural |
| 22 | The committee ___ taken a decision. | has | the committee acts as one body taking a decision, so the verb is has | are (plural); having (participle); were (past plural) | FIXED: have removed: the committee have taken a decision is correct BrE |
| 23 | The team ___ playing well today. | is | the team is one side here, so the singular is is used | has (singular perfect); had (past perfect); have (plural perfect) | FIXED: are and were removed: the team are/were playing are correct BrE |
| 24 | Many a man ___ tried it. | has | many a man is singular, so the verb is has | are (plural); have (plural perfect); were (past plural) | holds |
| 25 | More than one student ___ absent. | was | more than one student is singular, so the verb is was | are (plural); were (past plural); have (plural perfect) | holds |
| 26 | A number of students ___ absent. | are | a number of students means many and takes a plural verb are | is (singular); was (past singular); has (singular perfect) | holds |
| 27 | The number of students ___ small. | is | the number of students is one figure and takes is | are (plural); were (past plural); have (plural perfect) | holds |
| 28 | Ten kilometres ___ a long distance. | is | ten kilometres is one distance and takes is | were (past plural); have (plural perfect); are (plural) | holds |
| 29 | Fifty rupees ___ not a big amount. | is | fifty rupees is one sum and takes is | are (plural); were (past plural); have (plural perfect) | holds |
| 30 | Mathematics ___ my favourite subject. | is | mathematics is a subject name and always takes is | are (plural); were (past plural); have (plural perfect) | holds |
| 31 | The news ___ very good. | is | news ends in -s but is singular and takes is | have (plural perfect); are (plural); were (past plural) | holds |
| 32 | There ___ many books on the table. | are | the real subject after there is many books, which is plural, so are | was (past singular); is (singular); has (singular perfect) | holds |
| 33 | There ___ a book on the table. | is | the real subject after there is a book, which is singular, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 34 | Here ___ the boys. | come | the subject after here is the boys, which is plural, so come | comes (third person singular); is coming (singular continuous); has come (singular perfect) | holds |
| 35 | It is I who ___ done it. | have | who refers to I in it is I who, so the verb is have | has (singular perfect); is (singular); was (past singular) | holds |
| 36 | He is one of those who ___ honest. | are | one of those who makes who refer to those, which is plural, so are | was (past singular); is (singular); has (singular perfect) | holds |
| 37 | She is the girl who ___ won the prize. | has | who refers to the girl, which is singular, so has | have (plural perfect); are (plural); were (past plural) | holds |
| 38 | Reading books ___ my hobby. | is | reading books is a gerund subject and takes is | are (plural); were (past plural); have (plural perfect) | holds |
| 39 | Swimming and cycling ___ good exercise. | are | swimming and cycling are two activities, so the verb is are | has (singular perfect); had (past perfect); was (past singular) | FIXED: is removed: swimming and cycling is good exercise is defensible |
| 40 | To err ___ human. | is | to err is an infinitive subject and takes is | were (past plural); are (plural); have (plural perfect) | holds |
| 41 | My friend and I ___ going to the fair. | are | my friend and I are two people, so the verb is are | is (singular); was (past singular); has (singular perfect) | holds |
| 42 | Neither he nor I ___ present. | am | with neither nor the nearer subject is I, which takes am | is (singular); are (plural); was (past singular) | holds |
| 43 | The quality of the mangoes ___ good. | is | the head noun is quality, not mangoes, so the verb is is | are (plural); have (plural perfect); were (past plural) | holds |
| 44 | The list of items ___ long. | is | the head noun is list, not items, so the verb is is | were (past plural); have (plural perfect); are (plural) | holds |
| 45 | He and his brother ___ arrived. | have | he and his brother are two people, so the verb is have | has (singular perfect); was (past singular); is (singular) | holds |
| 46 | One of my friends ___ a doctor. | is | the head word of one of my friends is one, which is singular, so is | are (plural); were (past plural); have (plural perfect) | holds |
| 47 | One of the boys ___ absent yesterday. | was | one of the boys is singular and the past time yesterday keeps the past was | is (singular); were (past plural); has (singular perfect) | FIXED: stem rebuilt: none takes both was and were, so the item is now one of the boys ... yesterday |
| 48 | Each boy and each girl ___ given a prize. | was | each boy and each girl is singular because each governs both, so was | were (past plural); are (plural); have (plural perfect) | holds |
| 49 | The police ___ investigating the case. | are | police is always plural and takes are | is (singular); was (past singular); has (singular perfect) | holds |
| 50 | Cattle ___ grazing in the field. | are | cattle is always plural and takes are | was (past singular); is (singular); has (singular perfect) | holds |
| 51 | Physics ___ a difficult subject. | is | physics is a subject name and takes is | have (plural perfect); are (plural); were (past plural) | holds |
| 52 | My trousers ___ torn. | are | trousers is always plural and takes are | was (past singular); has (singular perfect); is (singular) | holds |
| 53 | The scissors ___ sharp. | are | scissors is always plural and takes are | is (singular); has (singular perfect); was (past singular) | holds |
| 54 | Twenty years ___ a long time. | is | twenty years is one period of time and takes is | are (plural); were (past plural); have (plural perfect) | holds |
| 55 | Neither of the two boys ___ done the work. | has | neither of the two boys is singular and takes has | were (past plural); have (plural perfect); are (plural) | holds |
| 56 | A great many students ___ present. | are | a great many students is plural and takes are | was (past singular); has (singular perfect); is (singular) | holds |
| 57 | The furniture ___ new. | is | furniture is uncountable and takes the singular is | are (plural); were (past plural); have (plural perfect) | holds |
| 58 | His hair ___ grey. | is | hair is uncountable here and takes the singular is | are (plural); were (past plural); have (plural perfect) | holds |
| 59 | The scenery of the hills ___ beautiful. | is | the head noun is scenery, not hills, so the verb is is | are (plural); have (plural perfect); were (past plural) | holds |
| 60 | Either of the two roads ___ to the town. | leads | either of the two roads is singular and takes leads | lead (base form); are leading (plural continuous); have led (plural perfect) | holds |
| 61 | Not only the students but also the teacher ___ happy. | is | with not only but also the nearer subject is the teacher, so is | are (plural); were (past plural); have (plural perfect) | holds |

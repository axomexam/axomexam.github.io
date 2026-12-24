# Batch report: wrong answers, explanation rewrites, structural fixes

Rows, not defect groups. `wrong` = key factually wrong, wrong answer type, wrong figure or
gloss, two correct options, imprecise claim. `unsourced` = claim with no supporting source,
over-claim, or no source found. `expl` = explanation stub or tautology rebuilt.
`structural` = duplicate fact, answer in stem, negative stem, position skew, untranslated or
duplicate option, language and layout defects.

| batch | topic | questions | wrong answers | unsourced | explanations rewritten | structural fixes |
|---|---|---|---|---|---|---|
| 840 | assamese-literature | 280 | 15 | 16 | 280 | 297 |
| 841 | assam-india-current-affairs | 274 | 1 | 0 | 274 | 23 |
| 842 | government-schemes | 302 | 0 | 0 | 302 | 5 |
| 843 | awards-honours | 315 | 46 | 0 | 315 | 24 |
| 844 | important-days-dates | 369 | 0 | 0 | 369 | 86 |
| 845 | indian-geography | 326 | 4 | 0 | 326 | 6 |
| 846 | sports | 325 | 1 | 0 | 325 | 33 |
| 847 | assam-history-ancient | 350 | 1 | 130 | 350 | 17 |
| 848 | assam-history-medieval | 350 | 2 | 104 | 350 | 8 |
| 849 | assam-history-modern | 350 | 10 | 54 | 350 | 15 |
| 850 | indian-history-ancient | 350 | 0 | 58 | 350 | 12 |
| 851 | indian-history-medieval | 350 | 0 | 25 | 350 | 13 |
| 852 | indian-history-modern | 350 | 3 | 45 | 350 | 15 |
| 853 | world-history | 350 | 0 | 17 | 350 | 27 |
| 854 | assertion-reason | 50 | 3 | 0 | 50 | 62 |
| 855 | cause-effect | 54 | 2 | 0 | 54 | 108 |
| 856 | complex-puzzles | 63 | 0 | 0 | 63 | 108 |
| 857 | decision-making | 70 | 13 | 0 | 70 | 84 |
| 858 | drawing-inferences | 50 | 0 | 0 | 50 | 52 |
| **total** | **19 batches** | **4928** | **101** | **449** | **4928** | **995** |

## Batch 840 — assamese-literature (280 q)

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | duplicate_fact | 216 | recorded in the batch summary | repaired in place, no question removed |
| 2 | structural | 81 | recorded in the batch summary | repaired in place, no question removed |
| 3 | unsourced_claim | 16 | recorded in the batch summary | repaired in place, no question removed |
| 4 | wrong_key | 1 | Rudra Kandali | Kaviratna Saraswati |
| 5 | wrong_key | 1 | Rajanikanta Bordoloi | Lakshminath Bezbaroa |
| 6 | wrong_key | 1 | Rajanikanta Bordoloi | Lakshminath Bezbaroa |
| 7 | wrong_key | 1 | Padmanath Gohain Baruah | Lakshminath Bezbaroa |
| 8 | wrong_key | 1 | Padmanath Gohain Baruah | Lakshminath Bezbaroa |
| 9 | wrong_key | 1 | Mahim Bora | Homen Borgohain |
| 10 | wrong_key | 1 | Mahim Bora | Homen Borgohain |
| 11 | wrong_key | 1 | Nilmani Phookan | Nabakanta Barua |
| 12 | wrong_key | 1 | Madhava Kandali | Madhavdev |
| 13 | wrong_key | 1 | Madhava Kandali | Sankardeva |
| 14 | wrong_key | 1 | Nathan Brown | Miles Bronson |
| 15 | wrong_key | 1 | Nalini Bala Devi | Nilmani Phookan |
| 16 | wrong_key | 1 | false Jnanpith premise | 1981 Sahitya Akademi for Kabita |
| 17 | wrong_key | 1 | mixed Belimar and Sadhani | Jaymati Kunwari and Chakradhwaj Singha |
| 18 | wrong_key | 1 | Sahitya Akademi for Ashanta Electron | Ramdhenu competition |

## Batch 841 — assam-india-current-affairs (274 q)
Source check: 261 of 274 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | duplicate_fact | 19 | each asked a fact the file already asked | each rebuilt on a different fact confirmed on its own Wikipedia article |
| 2 | wrong_key | 1 | 'first Assamese dictionary' -> Hem Chandra Barua | stem asks for Hemkosh, which Barua did compile; Bronson 1867 named in the explanation |
| 3 | negative_stem | 1 | NOT-listed district with Kamrup keyed | rebuilt on the Moidams district question, Charaideo keyed |
| 4 | answer_in_stem | 1 | 'Chess' printed by 'European Chess Club Cup' | stem says European Club Cup |
| 5 | answer_in_stem | 1 | 'Victoria' printed in the stem | stem asks the genus of the species colombiana |
| 6 | answer_in_stem | 1 | 'Caspian Sea' printed in the stem | stem asks the largest enclosed inland water body |

## Batch 842 — government-schemes (302 q)
Source check: 291 of 302 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | corrupt_option+duplicate_fact | 1 | options were 2004 / 2021 / 'settlement of pending ESI disputes' / 2024 and it repeated the Nijut Moina launch year that Q71 already asks | rebuilt as the PMMVY beneficiary question, pregnant women and lactating mothers keyed |
| 2 | duplicate_fact_left_in_place | 1 | Nijut Moina launch year | kept, because Q15 was the slot that moved to a different fact |
| 3 | answer_in_stem | 1 | 'senior citizens' printed by the scheme name | stem names the SCSS acronym only |
| 4 | answer_in_stem | 1 | 'apprentices' printed by 'Apprenticeship' | stem names the NAPS acronym only |
| 5 | untranslated_option | 1 | option CMSGUY carried the English acronym in the Assamese field | Assamese rendering added |

## Batch 843 — awards-honours (315 q)
Source check: 315 of 315 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 315 | every explanation was a one-line restatement of the key (en_tautology 314, en_too_short 313) | each explanation states the fact, names the three wrong options and cites the article |
| 2 | wrong_answer_type | 46 | the key was the award category (National Film Award is given for which purpose? -> national film award), so no option was a purpose | each carries the purpose the award is actually given for, with three other real purposes as distractors (audit/purpose_843.py) |
| 3 | duplicate_fact | 13 | the same award attribute was asked twice (S.S. Bhatnagar x2, Jnanpith conferrer x2, National Bravery conferrer x2, Dronacharya reverse x2, Dhyan Chand | rebuilt on nine awards the file did not cover (Kalinga Prize, B. C. Roy Award, Maulana Abul Kalam Azad Trophy, Rashtriya Khel Protsahan Puraskar, Prad |
| 4 | answer_in_stem | 11 | the key text was printed by the stem | the option carries a parenthetical (Sahitya Akademi (National Academy of Letters)) or the stem is reworded |

## Batch 844 — important-days-dates (369 q)
Source check: 360 of 369 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 369 | every explanation repeated the answer ("National Youth Day is observed on 12 January.") | each states the fact, names the three wrong options and cites the source article |
| 2 | duplicate_fact | 72 | each asked the same date as the "On which date is X observed?" row of the same day | rebuilt on 72 observances the file did not cover, each date checked against the Wikipedia article for that date (audit/newdays_844.py) |
| 3 | answer_in_stem | 14 | the theme answer was printed by the day name ("World Wildlife Day -> wildlife") | the option states the theme in full (conservation and awareness of wild animals and plants) |

## Batch 845 — indian-geography (326 q)
Source check: 242 of 326 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 326 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the source article |
| 2 | duplicate_fact | 3 | the longest border with Bangladesh, the largest lagoon of India (Chilika) and the highest dam of India (Tehri) were each asked twice | rebuilt as the highest mountain peak of India (Kangchenjunga), the largest state by area (Rajasthan) and the southernmost point of India (Indira Point |
| 3 | answer_in_stem | 3 | the answer text was printed by the stem (Malwa Plateau, Umananda temple, Rihand Dam) | the option is descriptive (a plateau (a raised flat tableland), Rihand river, a tributary of the Son) or the stem is reworded |
| 4 | ambiguous_key | 1 | "Which national park is located in Uttarakhand?" offered both Jim Corbett and Valley of Flowers, and both are in Uttarakhand | the Valley of Flowers option is replaced by Bandhavgarh National Park |
| 5 | wrong_answer_type | 1 | "Pulicat Lake is which type of geographical feature?" keyed the sentence "the second largest brackish water lake" | keyed as a brackish water lagoon (the second largest in India) |
| 6 | imprecise_claim | 1 | "the smallest river island in the world" (Umananda is the smallest inhabited one) | stem says the smallest inhabited river island |
| 7 | wrong_key | 1 | the row asked for the largest dam of India by volume and keyed Hirakud Dam, while the article says only that it is the longest earthen dam in the worl | the stem asks the claim the article makes, the longest earthen dam in the world |

## Batch 846 — sports (325 q)
Source check: 258 of 325 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 325 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the source article |
| 2 | duplicate_fact | 24 | "X is associated with which sport?" and "The X is a competition in which sport?" asked the same thing about the same trophy | the second row of each pair is rebuilt on a competition the file did not cover: Ryder Cup, Solheim Cup, Australian Open, ATP Finals, IPL, Big Bash Lea |
| 3 | answer_in_stem | 9 | the sport was printed by the competition name (Champions Trophy (hockey), World Cup (football), Hockey India League, Pro Kabaddi League, Kabaddi World | the two parenthetical rows are reworded and the seven others carry a descriptive option (hockey (a stick-and-ball team sport played on turf)) |
| 4 | ambiguous_key | 1 | "Which sportsperson is associated with cricket?" offered both Sachin Tendulkar and Anil Kumble, and both are cricketers | Anil Kumble is replaced by Neeraj Chopra |

## Batch 847 — assam-history-ancient (350 q)
Source check: 190 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 130 | no Wikipedia statement supports the claim: the strict pass confirmed 186 and the inverse pass another 34, leaving 130 that rest on tradition (Danava a | recorded here as unconfirmed, not as correct; the claims were not changed because their sources are the Mahabharata, the Kalika Purana and the Kamarup |
| 3 | duplicate_fact | 9 | eight rows all asked "Which Chinese pilgrim ...?" and every one of them keyed Hiuen Tsang, so seven of them tested one fact; Q64 repeated the Nidhanpu | the seven pilgrim rows now ask what Xuanzang recorded (learning, 30 li, 10,000 li, appearance, monasteries, Buddhism with Shaivism, the meeting with H |
| 4 | negative_stem | 4 | the NOT question carried a bare positive noun as its key, so the key read as a positive answer | the key states the exception (Sultan (a title not used by the Varman kings)) |
| 5 | duplicate_fact | 2 | rows 221 and 299 both asked which Koch king rebuilt the Kamakhya temple in 1565 | 299 asks the three capitals of the Kamarupa dynasties, Guwahati, North Guwahati and Tezpur |
| 6 | answer_in_stem | 1 | the stem said "Susthitavarman is known from the Nidhanpur grant" and named the answer, and the relation it asked does not hold | asks which Varman king was the father of Bhaskaravarman in the Nidhanpur grant |
| 7 | position_skew | 1 | A 116, B 85, C 84, D 65 - the answer sat in A far too often | rebalanced to A 88, B 88, C 87, D 87 with every key kept |
| 8 | wrong_key | 1 | the Kamakhya reconstruction was keyed to the Pala king Brahmapala, and no source puts that work on him; the 1565 reconstruction belongs to the Koch ki | the row asks the verified span of the kingdom, 350 to 1140 CE |

## Batch 848 — assam-history-medieval (350 q)
Source check: 225 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 104 | no single Wikipedia sentence supports the claim: the strict pass confirmed 225 and the inverse pass another 21, leaving 104, mostly the "which kingdom | recorded as unconfirmed rather than correct; the claims were kept because the region and the kingdom are both described in the article, only not in on |
| 3 | duplicate_fact | 2 | rows 92, 93 and 258 all asked which king built the Kamakhya temple in its present form | 93 asks the span of the Ahom kingdom, 1228 to 1826, and 258 asks the battle after which the western border reached the Manas, Saraighat |
| 4 | answer_in_stem | 1 | the stem printed the title Suhungmung and keyed the king who took it | the stem describes the king and the title, and never prints the name |
| 5 | answer_in_stem | 1 | the stem printed Gadadhar Singha and keyed the same name | the stem asks who established Tungkhungia rule in 1682 |
| 6 | duplicate_fact | 1 | rows 9 and 102 both asked which Ahom king annexed the Chutiya kingdom | 102 asks the year Sukapha settled at Charaideo, 1253 |
| 7 | duplicate_fact | 1 | rows 7 and 282 both asked about the Paik system under Suhungmung | 282 asks which official reorganised the Paik system in 1608, Momai Tamuli Barbarua |
| 8 | duplicate_fact | 1 | rows 118 and 139 both asked that the Ahoms fought and resisted the Mughals | 139 asks who led the 1662 Mughal invasion that took Garhgaon, Mir Jumla II |
| 9 | duplicate_fact | 1 | rows 80 and 81 both asked about Assamese literary activity under Rudra Singha | 81 asks the name of the Ahom chronicle tradition, Buranji |
| 10 | wrong_key | 1 | the introduction of the Paik system was keyed to Suhungmung, while the article puts its mature form under Pratap Singha (r. 1603-1641) | the stem asks under which king the Paik system took its mature form, Pratap Singha |
| 11 | wrong_key | 1 | the khel system was keyed to Suhungmung, while the article dates it to 1609 and says it replaced the kinship-based phoid system | the stem asks which older system the khel system replaced, the phoid system |

## Batch 849 — assam-history-modern (350 q)
Source check: 256 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 54 | no single Wikipedia sentence supports the claim: the strict pass confirmed 256 and the inverse pass another 40, leaving 54 rows, mostly details of Bri | recorded as unconfirmed rather than correct; nothing was found that contradicts these keys |
| 3 | duplicate_fact | 10 | ten rows repeated a fact the file already asked: two partition rows, three freedom-movement rows, four Bimala Prasad Chaliha chief-minister rows, two  | rebuilt on facts the file did not ask: the 1999 Bharat Ratna, Medhi 1950-1957, the 1960 language movement, the 1985 Accord, Mahanta 1985, Dispur 1973, |
| 4 | wrong_answer_type | 9 | nine rows asked "which community is known for X" and keyed "All Assamese communities" or "the Vaishnava community" against options like "only the Bodo | rebuilt as specific culture questions: Bohag Bihu, the dhol, Sualkuchi, Kamrup, muga, eri, pat, the gamosa and the japi |
| 5 | answer_in_stem | 5 | five "which city is known for X" rows printed the answer: the Bongaigaon refinery, the Guwahati refinery, the Golaghat district, the Silchar Medical C | each asks about the site or the institution instead (Dhaligaon, Noonmati, Numaligarh, the Barak valley college, the Sonitpur central university), so n |
| 6 | ambiguous_key | 1 | "first Chief Minister to complete a full term" fitted both Bishnuram Medhi (1950-1957) and Bimala Prasad Chaliha (1957-1970), and the blind pass split | asks which chief minister came immediately before Chaliha, Bishnuram Medhi |

## Batch 850 — indian-history-ancient (350 q)
Source check: 264 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 58 | no single Wikipedia sentence supports the claim: the strict pass confirmed 264 and the inverse pass another 28, leaving 58 rows, mostly interpretive s | recorded as unconfirmed rather than correct; nothing was found that contradicts these keys |
| 3 | answer_in_stem | 5 | the stems printed the answer: the Indus, Kuru, Ashoka, the Sushruta Samhita and the Charaka Samhita were all named in the question | each asks the fact from the other side (Sapta Sindhu, Hastinapura, the Kalinga war, the surgery treatise, the medicine compendium), so no stem carries |
| 4 | duplicate_fact | 5 | five Mahajanapada rows repeated a fact already asked: Kosala ruled by Prasenajit twice, Kosala in Awadh and in Uttar Pradesh, Magadha most powerful an | rebuilt on Vaishali and Vajji, Magadha in Bihar, the Haryanka capital, Ujjayini as the capital of Avanti and Avanti in the Malwa country |
| 5 | negative_stem | 2 | the NOT questions keyed the bare noun Iron and Use of iron, so the key read as a positive answer to a positive question | the key states the exception (Iron, a metal the Indus people did not use) |

## Batch 851 — indian-history-medieval (350 q)
Source check: 271 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 25 | no single Wikipedia sentence supports the claim: the strict pass confirmed 271 and the inverse pass another 54, leaving 25 rows, mostly the titles of  | recorded as unconfirmed rather than correct; nothing was found that contradicts these keys |
| 3 | duplicate_fact | 8 | eight rows repeated a fact the file already asked: Alauddin fixing prices twice, his Mongol repulse twice, the Chalisa twice, Din-i-Ilahi twice, the S | rebuilt on Sikander-i-Sani, the Hauz Khas tank, the tanka and jital coins, the Ain-i-Akbari, the death of Muhammad Khan, Razia as the first woman Sult |
| 4 | answer_in_stem | 4 | the stems printed the answer: Gujarat, Jaunpur, Babur and Jahangir were all named in their own question, two of them inside a book title | each asks from the other side (the Muzaffarid dynasty, the Sharqi dynasty, a Chagatai Turkic autobiography, memoirs known as the Tuzuk) |
| 5 | language_error | 1 | "Who was the original name of Sher Shah Suri?" asked for a name with the person pronoun | "What was the original name of Sher Shah Suri before he took the title?", answer Farid |

## Batch 852 — indian-history-modern (350 q)
Source check: 244 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | every explanation was a one-line restatement of the key | each states the fact, names the three wrong options and cites the article where one was found |
| 2 | unsourced_claim | 45 | no single Wikipedia sentence supports the claim: the strict pass confirmed 244 and the inverse pass another 61, leaving 45 rows, mostly slogans, newsp | recorded as unconfirmed rather than correct; nothing was found that contradicts these keys |
| 3 | duplicate_fact | 6 | six rows repeated a fact the file already asked: the Poverty and Un-British Rule book twice, the Grand Old Man title twice, the Kesari newspaper twice | rebuilt on the Finsbury Central seat, the 1886 Congress presidency, the Gita Rahasya, the annexation of Punjab in 1849, the 1931 executions and the Ad |
| 4 | absurd_distractor | 4 | three of the four options were mainstream Congress leaders for questions about revolutionary actions, so the answer could be found by elimination with | distractors are revolutionaries of other actions (Azad, Bismil, Surya Sen, Khudiram Bose), and 121 now asks which slogan was popularised rather than w |
| 5 | wrong_key | 1 | the row mixed two different protests: it asked who returned the Kaiser-i-Hind title against the Jallianwala Bagh massacre and keyed Gandhi, while the  | asks who renounced his knighthood against the Jallianwala Bagh massacre, Rabindranath Tagore |
| 6 | factual_error | 1 | "Which state was annexed by Lord Dalhousie in 1853 after the death of its ruler?" keyed Jhansi, but Jhansi was annexed in 1854; the row also contradic | asks which state was annexed in 1856 for misgovernment, Awadh |
| 7 | answer_in_stem | 1 | "In which year did the Revolt of 1857 begin?" printed 1857 in its own stem | asks when the sepoys of Meerut rose |
| 8 | answer_in_stem | 1 | "Which session of the Congress is known as the Calcutta session of 1906?" printed 1906 in its own stem and keyed the 1906 session | asks at which session the word Swaraj was first used by the president |
| 9 | tautology | 1 | the answer restated the stem: "Which day did Gandhi observe as a day of fasting and prayer?" keyed "He observed a day of fasting and prayer" | asks which law the 1919 satyagraha was against, the Rowlatt Act |
| 10 | duplicate_fact | 1 | the same Curzon fact as row 73, the partition of Bengal asked twice | asks who was Viceroy when the capital moved from Calcutta to Delhi, Lord Hardinge |
| 11 | wrong_key | 1 | "Who drafted the Constitution of the Indian National Congress?" was keyed to Mahatma Gandhi, who drafted no such text; the row was also unsupported | asks who was the first Muslim president of the Congress, Badruddin Tyabji in 1887 |
| 12 | answer_in_stem | 1 | "Where did the Surat split of the Congress take place?" named Surat in the question | "In 1907 the Congress split into moderates and extremists at which session?" |

## Batch 853 — world-history (350 q)
Source check: 258 of 350 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 350 | explanations were one-line restatements, and 348 rows failed the length and tautology checks | each states the fact, names the three wrong options and gives the reason the key is right |
| 2 | unsourced_claim | 17 | no matching sentence in the fetched article: mostly "Father of" epithets, co-founders and building attributions | recorded as unconfirmed; each was checked by hand against standard references and none was found wrong |
| 3 | language_or_precision | 10 | imprecise or ungrammatical rows: "Who gave the first code of laws?" ignored the earlier code of Ur-Nammu, "Who discovered the sea route to America?",  | each asks a precise, verifiable version: the Babylonian stele, the 1492 Atlantic crossing, the 1664 French company under Colbert, Cook charting Austra |
| 4 | duplicate_fact | 8 | eight rows asked a fact the file already carried: Athens the birthplace of democracy twice, Dias reaching the Cape twice, the Rome Statute twice, the  | rebuilt on Spartan training of boys, Prince Henry the Navigator, the court opening in 2002, the armistice date, Hamilton at the Treasury, the Lyceum,  |
| 5 | tautology | 7 | the answer repeated the stem, for example "Which ancient wonder was a lighthouse at Alexandria?" keyed "The Lighthouse of Alexandria", and "Which empi | each asks for the distinguishing detail instead: Pharos island, Osman I in 1299, the Monroe Doctrine of 1823, the fall of Saigon, the founding year of |
| 6 | answer_in_stem | 2 | "site of the Indus Valley civilisation" keyed The Indus, and "Who founded the Timurid Empire?" keyed Timur, so both printed the answer in the question | the bronze-age river question and the Samarkand conqueror question, answer still Indus and Timur |

## Batch 854 — assertion-reason (50 q)
Source check: 50 of 50 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | bilingual_parity | 50 | the assertion and reason statements were English inside the Assamese field, for example "দাবী (A): Water boils at 100 degrees Celsius at sea level." | all 100 statements translated, and no Assamese field now carries an English sentence |
| 2 | explanation_stub | 50 | 47 explanations were shorter than the 35-word floor and only restated the verdict | each explains the mechanism behind the pair and then states why that verdict is the answer |
| 3 | answer_spread | 11 | 44 of 50 rows carried the same answer type and 42 per cent of keys sat on D, so a guesser could win by pattern alone | 33 rows both-true-and-explains, 6 both-true-no-explanation, 6 A-true-R-false, 5 A-false-R-true, and the keys spread A13 B13 C12 D12 |
| 4 | ambiguous_key | 3 | the key was "both true but R does not explain A" on reasons that could be argued to explain, such as hump fat for a camel going without water and litt | reasons replaced with clearly unrelated true facts (camels used for transport, deserts on many continents, extinguishers painted red), so the key is n |
| 5 | tautology | 1 | the reason repeated the assertion: "Tea becomes cold when milk is added" against "Adding milk lowers the temperature of the mixture" | asks why tea left in a cup cools, with heat lost to the surroundings as the reason |

## Batch 855 — cause-effect (54 q)
Source check: 53 of 54 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | bilingual_parity | 54 | every statement pair was English inside the Assamese field, for example "বিবৃতি I: The heavy rain continued for three days." | all 108 statements translated; no Assamese field carries an English sentence |
| 2 | explanation_stub | 54 | all 54 explanations were under the 35-word floor in both languages | each gives the mechanism of the pair and then names the relation the two statements actually have |
| 3 | single_answer_type | 54 | every row was keyed "Statement I is the cause and II is its effect", so a candidate could win the whole set by picking the same option each time | 35 I-cause rows, 13 II-cause rows (statements swapped), 4 independent-cause rows and 2 common-cause rows, and the keys spread A14 B14 C13 D13 |
| 4 | wrong_key | 2 | caught during the blind test: both were keyed "both are effects of a common cause" while the first statement was plainly the cause of the second (a di | both keyed to I cause and II effect, and the two genuine common-cause rows (21, 25) keep that answer |

## Batch 856 — complex-puzzles (63 q)
Source check: 62 of 63 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | explanation_stub | 63 | all 63 explanations were one-line tautologies such as "A is listed last (highest), so A lives on the top floor", which merely read the answer off the  | each explanation walks the order, states which position the answer occupies and why the other three options are ruled out |
| 2 | template_monotony | 63 | the bank had only three question shapes, and all 33 position puzzles used the identical "people live on different floors" frame, which produced 648 ne | four frames (floors, a shelf, a seated row, a race finish) and three visit frames, seven position questions including counts and betweenness; near-dup |
| 3 | bilingual_parity | 30 | the whole puzzle statement was English inside the Assamese field | every statement, option and explanation is in Assamese, with the day names in Assamese form |
| 4 | answer_in_stem | 15 | the stem ended with the answer spelled out: "... so A visits on Friday. On which day does A visit?" | the giveaway clause is gone and every visit row now asks for a person, so the day map has to be read rather than repeated |

## Batch 857 — decision-making (70 q)
Source check: 69 of 70 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | single_answer_type | 70 | 45 rows keyed "Yes" and 25 "No", and "Cannot be decided" was offered as an option but never correct, although a missing fact is exactly what that opti | 28 Yes, 24 No (each naming the failing condition) and 18 Cannot be decided (one required fact withheld); keys spread A18 B18 C17 D17 |
| 2 | explanation_stub | 70 | one-line explanations such as "Rina meets all the given conditions, so she qualifies" | each explanation lists the requirements, says which are met, and for a No row names the exact shortfall; the Assamese version is fully translated |
| 3 | wrong_key | 13 | keyed "No, does not qualify" although the candidate met every condition in the notice, for example "A candidate must have fluency in Assamese, a minim | rebuilt from a condition model so a No key always names the condition that actually fails |
| 4 | bilingual_parity | 11 | the first option was left untranslated in Assamese | all four options are Assamese in every row, and candidate names are transliterated |
| 5 | duplicate_condition | 3 | the notice repeated the same requirement twice, as in "a minimum age of 21 years, a minimum age of 18 years", which makes the pass mark meaningless | no row carries two age conditions, and every row lists 2-3 distinct requirements |

## Batch 858 — drawing-inferences (50 q)
Source check: 50 of 50 confirmed on an article.

| # | type | rows | what was wrong | what it is now |
|---|---|---|---|---|
| 1 | bilingual_parity | 50 | the passage and all four options sat in English inside the Assamese field, for example the Assamese question read "অনুচ্ছেদ: All the windows in the ha | every passage, option and explanation is Assamese, and the inference options are phrased as reasoning rather than translated word for word |
| 2 | explanation_stub | 50 | one-line restatements such as "With every window shut, the water on the floor must have come from inside" | each explanation gives the reasoning, then says why each of the other three options fails |
| 3 | tautological_inference | 2 | the "inference" only repeated the passage: practice in the morning and a match at night was keyed "the practice time differed from the match time", an | row 11 asks what the side had to adapt to (playing under lights) and row 21 asks what the passage proves (fireworks are not essential to a celebration |


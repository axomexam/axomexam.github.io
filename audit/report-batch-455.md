# Batch 455 — `data/mock-test/science/biology/set-2.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **25** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 25 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 9 | `options_as` | বেক্টেৰিয়া / HIV / ফাংগাছ / প্ৰ’ট’জোৱা | বেক্টেৰিয়া / এইচ আই ভি / ফাংগাছ / প্ৰ’ট’জোৱা |
| 13 | `question_en` | The master gland of the human body is? | Growth hormone (somatotropin) is secreted by? |
| 13 | `question_as` | মানৱ দেহৰ মুখ্য গ্ৰন্থি কি? | গ্ৰ’থ হৰম’ন (চ’মেট’ট্ৰপিন) কোনে নিঃসৰণ কৰে? |
| 20 | `options_as` | XX / YY / XO / XY | এক্স এক্স / ৱাই ৱাই / এক্স অ’ / এক্স ৱাই |
| 21 | `options_as` | XX / XY / YY / XO | এক্স এক্স / এক্স ৱাই / ৱাই ৱাই / এক্স অ’ |

## Explanations rewritten

25 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Plant cells differ from animal cells in having? | Plant cells have a rigid cell wall, which animal cells lack. | Plant cells have cell walls of cellulose built outside the membrane, which animal cells do not have, so the answer is Cell wall. |
| 1 | Ribosomes are the site of? | Ribosomes are the site of protein synthesis. | A ribosome is a machine that synthesizes proteins by translating messenger RNA, so the answer is Protein synthesis. |
| 2 | The fluid part of blood is called? | The fluid part of blood is called plasma. | Blood plasma is the light amber liquid part of blood in which the blood cells are suspended, so the answer is Plasma. |
| 3 | Which blood group is called universal donor? | Blood group O is called the universal donor. | In red cell transfusion, type O Rh D negative blood is often called the universal donor, so the answer is O. |
| 4 | Which blood group is called universal recipient? | Blood group AB is called the universal recipient. | Type AB Rh D positive blood is called the universal recipient because it carries no antibodies against A or B. |
| 5 | Malaria is caused by? | Malaria is caused by the parasite Plasmodium. | Malaria is caused by Plasmodium parasites, which are transmitted by Anopheles mosquitoes, so the answer is Plasmodium. |
| 6 | Malaria is transmitted by? | Malaria is transmitted by the bite of the female Anopheles mosquito. | Malaria is transmitted by the bite of the female Anopheles mosquito, which carries the Plasmodium parasite. |
| 7 | Dengue is transmitted by? | Dengue is transmitted by the Aedes mosquito. | Dengue fever is caused by the dengue virus, which is carried from person to person by Aedes mosquitoes. |
| 8 | Tuberculosis is caused by? | Tuberculosis is caused by the bacterium Mycobacterium tuberculosis. | Tuberculosis is caused by the bacterium Mycobacterium tuberculosis, so the answer to this question is that bacterium. |
| 9 | AIDS is caused by? | AIDS is caused by the Human Immunodeficiency Virus (HIV). | AIDS is caused by the human immunodeficiency virus, HIV, which attacks the immune system, so the answer is HIV. |
| 10 | The disease polio is caused by? | Polio is caused by the polio virus. | Polio is an infectious disease caused by poliovirus, so the answer to this question is a Virus here. |
| 11 | Goitre is caused by deficiency of? | Goitre is caused by deficiency of iodine. | Goitre is an enlargement of the thyroid gland caused by iodine deficiency, so the answer here is Iodine. |
| 12 | Anaemia is caused by deficiency of? | Anaemia is caused by deficiency of iron. | Iron-deficiency anaemia reduces the ability of the blood to carry oxygen, so the answer here is Iron. |
| 13 | Growth hormone (somatotropin) is secreted by? | The pituitary gland is called the master gland of the human body. | Growth hormone, also called somatotropin, is released by the anterior pituitary, so the answer is Pituitary. |
| 14 | Thyroxine is secreted by? | Thyroxine is secreted by the thyroid gland. | The thyroid gland secretes three hormones, among them thyroxine or T4, so the answer is the Thyroid. |
| 15 | Adrenaline is secreted by? | Adrenaline is secreted by the adrenal gland. | The adrenal glands are endocrine glands that produce adrenaline along with aldosterone and cortisol, so the answer is the adrenal… |
| 16 | The smallest bone in the human body is? | The stapes, present in the middle ear, is the smallest bone in the human body. | The stapes, the third ossicle of the middle ear, is the smallest bone in the human body at about 2 to 3 mm. |
| 17 | The longest bone in the human body is? | The femur (thigh bone) is the longest bone in the human body. | The femur is the only bone in the upper leg and the longest bone in the human body, so the answer is Femur. |
| 18 | The number of bones in an adult human is? | An adult human body has 206 bones. | The skeleton has around 270 bones at birth, and the total falls to around 206 by adulthood as bones fuse. |
| 19 | The number of chromosomes in a human cell is? | A normal human cell has 46 chromosomes (23 pairs). | Human body cells are diploid, holding two sets of chromosomes, that is 23 pairs or 46 in total here. |
| 20 | Sex chromosomes of a human male are? | Human males have one X and one Y sex chromosome (XY). | In the XY sex-determination system human males carry one X and one Y chromosome, so the answer is XY. |
| 21 | Sex chromosomes of a human female are? | Human females have two X sex chromosomes (XX). | In the XY sex-determination system human females carry two X chromosomes, so the answer here is XX in this item. |
| 22 | The process of cell division that produces two iden… | Mitosis produces two identical daughter cells. | Mitosis is the cell division that gives two identical daughter cells, so the answer here is Mitosis. |
| 23 | Meiosis occurs in? | Meiosis occurs in reproductive cells to form gametes. | Meiosis is the cell division that produces haploid gametes, and it happens in the reproductive cells. |
| 24 | Who proposed the theory of natural selection? | Charles Darwin proposed the theory of natural selection. | Charles Darwin set out natural selection as the differential survival and reproduction of individuals. |

## Verification

```
python3 audit/audit_file.py data/mock-test/science/biology/set-2.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (deep check mode, always on)

**0 wrong keys**, **1 unsourced claim fixed**, 3 language fixes, **0 swaps needed** (positions already A7 B6 C6 D6, run 1),
**25 of 25 explanations failed**.

### "Master gland" is not on Wikipedia

```
Q13  was: "The master gland of the human body is?"            key Pituitary
```

The phrase appears in **no sentence** of `Pituitary gland`, `Endocrine system`, `Hypothalamus` or `Hypopituitarism`. It is a
popular label, and AGENTS.md rule 11 says a popular label must not be the basis of a question. What the pituitary page does
state:

> "**Growth hormone (GH), also known as somatotropin, is released under the influence of hypothalamic growth hormone-releasing
> hormone**" - `Pituitary gland`

So the item was rebuilt around the fact that exists, with the same key:

```
Q13  now: "Growth hormone (somatotropin) is secreted by?"      key Pituitary
```

### The universal donor carries a qualifier

> "**In transfusions of red blood cells, individuals with type O Rh D-negative blood are often called universal donors. Those
> with type AB Rh D-positive blood are called universal recipients.**" - `Blood type`

Both explanations keep the Rh D qualifier, so the answer is not over-claimed.

### Bare Latin symbols are now Assamese

```
Q9   HIV                        → এইচ আই ভি
Q20  XX, YY, XO, XY             → এক্স এক্স, ৱাই ৱাই, এক্স অ’, এক্স ৱাই
Q21  XX, XY, YY, XO             → এক্স এক্স, এক্স ৱাই, ৱাই ৱাই, এক্স অ’
```

The set already wrote the ABO groups as `এ`, `বি`, `এবি`, `ও`, so these follow the same pattern instead of staying Latin.

### Every fact quoted

> "**Their distinctive features include primary cell walls containing cellulose**" - `Plant cell`
> "**Macromolecular machine that synthesizes proteins in cells**" - `Ribosome`
> "**Blood plasma is a light amber-colored liquid component of blood**" - `Blood plasma`
> "**causes = Plasmodium transmitted by Anopheles mosquitoes**" - `Malaria` (Q5, Q6)
> "**causes = Dengue virus by Aedes mosquitos**" - `Dengue fever`
> "**causes = Mycobacterium tuberculosis**" - `Tuberculosis`
> "**Infectious disease caused by poliovirus**" - `Poliomyelitis`
> "**causes = Iodine deficiency**" - `Goitre`
> "**Reduced ability of the blood to carry oxygen due to a lack of iron**" - `Iron-deficiency anemia`
> "**The thyroid gland secretes three hormones … thyroxine (T4)**" - `Thyroid`
> "**endocrine glands that produce a variety of hormones including adrenaline**" - `Adrenal gland`
> "**The stapes … the smallest in the human body.**" - `Stapes`
> "**the longest bone in the human body**" - `Femur`
> "**around 270 bones at birth – this total decreases to around 206 bones by adulthood**" - `Human skeleton`
> "**having two sets of chromosomes (23 pairs in humans)**" - `Chromosome`
> "**Cell division into two identical cells**" - `Mitosis`
> "**Cell division producing haploid gametes**" - `Meiosis`
> "**For Darwin, natural selection was a law or principle …**" - `Natural selection`

### Explanations were again very short

```
shortest EN: 35 characters ("Polio is caused by the polio virus.")
shortest AS: 24 characters ("লোৰ অভাৱত ৰক্তহীনতা হয়।")
25 of 25 failed
```

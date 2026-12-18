# Batch 383 — `data/mock-test/english/grammar/set-10.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **14** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 14 |
| Questions already correct (no change) | 11 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 4 | `options_en` | bravery / braveness / bravely / brave | bravery / braving / bravely / brave |
| 4 | `options_as` | bravery (বিমূৰ্ত বিশেষ্য) / braveness (অশুদ্ধ ৰূপ) / bravely (ক্ৰিয়া বিশেষণ) / brave (বিশেষণ) | bravery (বিমূৰ্ত বিশেষ্য) / braving (কৃদন্ত ৰূপ) / bravely (ক্ৰিয়া বিশেষণ) / brave (বিশেষণ) |
| 7 | `question_as` | এইটো সেই ঘৰটো যাৰ চালি ৰঙা। | এইটো সেই ঘৰটো ___ চালি ৰঙা। |
| 8 | `question_as` | ল'ৰা-ছোৱালীবোৰ খেলি থাকোঁতে নিজকে আঘাত কৰিলে। | ল'ৰা-ছোৱালীবোৰ খেলি থাকোঁতে ___ আঘাত কৰিলে। |
| 12 | `question_as` | তেওঁ তেওঁৰ ভাইৰ পৰা পৃথক। | তেওঁ তেওঁৰ ভাই ___ পৃথক। |

## Explanations rewritten

14 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 2 | Choose the correct plural: 'These ___ are hard to e… |  |  |
| 4 | The abstract noun of 'brave' is: | The abstract noun 'bravery' names the quality itself, while 'bravely' is an adverb and 'brave'… | The abstract noun 'bravery' names the quality itself, while 'bravely' is an adverb and 'braving' a participle. |
| 7 | This is the house ___ roof is red. |  |  |
| 8 | The children hurt ___ while playing. |  |  |
| 9 | She and ___ went to the market. |  |  |
| 10 | The comparative degree of 'many' is: |  |  |
| 12 | He is different ___ his brother. |  |  |
| 14 | He is neither tall ___ strong. |  |  |
| 15 | Either of the answers ___ correct. |  |  |
| 17 | He ___ TV when I called him. |  |  |
| 20 | Change into indirect speech: She said, 'Where are y… |  |  |
| 22 | Everyone has arrived, ___? | 'Everyone' takes a plural tag, so the question tag here is 'haven't they' rather than 'hasn't … | 'Everyone' takes a plural tag, so the question tag here is 'haven't they' and not the singular 'hasn't he'. |
| 23 | If I were you, I ___ accept the offer. |  |  |
| 24 | Choose the correct negative sentence with 'doesn't': |  |  |

## Verification

```
python3 audit/audit_file.py data/mock-test/english/grammar/set-10.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis

This file arrived in the best shape of any grammar file: the gate passed on the first run, the key spread was
already A7 B6 C6 D6 with a run of 1, and no question needed rebalancing. That is not luck - batches 377 and 378 had
already moved set-4 Q4 and set-5 Q19 out of its way. **The real work was the Assamese side.**

### Q4 - braveness is a word

> The abstract noun of 'brave' is: -> **bravery** (distractor: *braveness*)

*Braveness* is in the dictionaries and it is also an abstract noun, so two options were defensible. The distractor
is now the participle **braving**, which is a different word class. This is the same class of defect as *cactuses*
in set-9: the key was right, the option set was not.

### Thirteen Assamese explanations were padded to length

An earlier pass had pushed them over the character count by repeating the verb:

> "'deer' এনে বিশেষ্য যাৰ বহুবচন একেই শব্দ, সেয়ে 'ten deer' শুদ্ধ আৰু 'deers' অশুদ্ধ বুলি ধৰা হয় **সদায়**।"
> "'whose' এ অধিকাৰ বুজাই ... কৰিব নোৱাৰে **কেতিয়াও নহয়**।"  (can never do never is)
> "মান্য যুগল হৈছে 'different from' ... বহে **সদায়েই বহে**।"  (takes always takes)

Padding clears a character count and still reads badly in the language the student actually sees. All thirteen were
rewritten in plain prose and pushed past 100 characters properly.

### Three Assamese stems printed their answer

Q7 **যাৰ** (whose), Q8 **নিজকে** (themselves), Q12 **পৰা** (from). All three now carry a blank.

### Sourcing - 14 of 25, second best in the sub-bank

> "Notable natural landmarks—**rivers**, seas, mountain ranges, deserts ... are generally used with a *the* definite
> article (*the Rhine*)" - `The`
> "*words such as criteria and **phenomena** are used as singular by some speakers, although this is still
> considered incorrect in standard usage*" - `English plurals`
> "*deer* (and all species in the deer family such as *moose* and *elk*)" - `English plurals`
> "In its relative use, ***whose*** can also refer to **inanimate antecedents**" - `English possessive`
> "***Can/could** you pass me the cheese?* means 'Please pass me the cheese' (where ***could*** is **more polite**)"
> - `English modal auxiliary verbs`
> "The following verb is a bare **infinitive which does not inflect**: *does he laugh?* (not *laughs*)" - `Do-support`

Eleven have no article. Three worth naming: `English articles` never gives the /j/ sound that makes *a European*
correct, the `Degrees of comparison` table has rows for *good* and *little* but **none for *well***, and
`Tag question` never mentions *everyone*.

### Positions and blind read

Already A7 B6 C6 D6 (run 1) -> unchanged. Blind read 25/25.

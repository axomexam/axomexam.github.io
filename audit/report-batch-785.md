# Batch 785 — parts of speech: 391 explanation failures cleared

`audit_file.py --check`: **391 failing → PASS 412/412**.

## The recipe: a reason per label, then the item

Parts of speech has only ~35 possible labels, so a generic template would be worthless — but a **reason per label** is not. Each
label got one true sentence ("a collective noun names a group taken as one unit", "an auxiliary verb helps the main verb to form a
tense or a question"), and each explanation combines that reason with the actual item:

> In 'The machine was very heavy.' the word 'machine' is a common noun: it names one member of a class of people, places or things,
> not a particular one. Collective noun, Abstract noun and Material noun do not do that work here. So the answer is Common noun.

Assamese versions carry the same label reason in Assamese. This is why the file can be cleared honestly at this speed: the shared
part is genuinely shared (a label means one thing), and the item-specific part is the sentence, the word and the three options.

## Parity, found behind the explanations

Nine items — the word-form family ("The plural of 'mouse' is", "The abstract noun of 'child' is"…) — had the English word in the
Assamese field for every option. 36 option texts were glossed, wrong forms marked as `ভুল ৰূপ`.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 412/412** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A101 B106 C103 D102 |
| `no_removal.py` | 412 → 412 |
| parity | 0 untranslated options |

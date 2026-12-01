#!/usr/bin/env python3
"""Build the hard 120-item fill-in-the-blanks bank from the audited error bank."""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import DATA, add, opt, write_bank

POOL = {
    "fill_sva": ["do", "does", "is", "are", "was", "were", "have", "has", "go", "goes"],
    "fill_article": ["a", "the", "one", "some"],
    "fill_preposition": ["in", "on", "at", "for", "with", "to", "of", "by", "about"],
    "fill_tense": ["go", "went", "gone", "is", "was", "were", "has", "had", "knows", "knew"],
    "fill_pronoun": ["I", "me", "my", "mine", "he", "him", "his", "she", "her", "hers", "they", "them", "their", "theirs"],
    "fill_adjective_adverb": ["beautiful", "beautifully", "quick", "quickly", "soft", "softly", "careful", "carefully", "sweet", "sweetly"],
    "fill_comparative": ["more", "most", "than", "then", "taller", "tallest", "better", "best"],
    "fill_countable": ["much", "many", "less", "fewer", "a few", "a little"],
    "fill_conjunction": ["and", "but", "or", "so", "because", "although", "nor", "unless"],
    "fill_double_negative": ["nothing", "anything", "nowhere", "anywhere", "nobody", "anybody", "no", "any"],
    "fill_infinitive_gerund": ["to read", "reading", "to go", "going", "to meet", "meeting", "to answer", "answering"],
    "fill_reporting": ["is", "was", "are", "were", "will", "would", "said", "told"],
    "fill_passive": ["wrote", "written", "clean", "cleaned", "were", "was", "being", "been", "repair", "repaired", "speak", "spoken"],
    "fill_question_order": ["he is", "is he", "you will", "will you", "she does", "does she", "you met", "did you meet"],
    "fill_conditional": ["will rain", "rains", "would study", "studied", "will pass", "would have passed", "was", "were", "will work", "work", "would pass"],
    "fill_spelling": [],
    "fill_word_choice": ["effect", "affect", "lie", "lay", "principal", "principle", "prescribe", "prescription", "hard working", "hard work", "advise", "advice"],
    "fill_apostrophe": ["boys", "boy's", "boys'", "girls", "girl's", "parents", "parents'", "its", "it's", "dogs", "dog's", "were", "we're"],
}

EXTRA = {
    "fill_preposition": [
        ("She is afraid ___ spiders.", "of", ["from", "with", "at"]),
    ],
    "fill_reporting": [
        ("She said that she ___ busy.", "was", ["is", "were", "be"]),
    ],
    "fill_adjective_adverb": [
        ("She sings the song ___.", "beautifully", ["beautiful", "beauty", "beautify"]),
        ("He runs ___ in the race.", "quickly", ["quick", "quickness", "quicken"]),
        ("The weather is ___ today.", "beautiful", ["beautifully", "beauty", "beautify"]),
        ("She speaks very ___.", "softly", ["soft", "softness", "soften"]),
        ("He did the work ___.", "carefully", ["careful", "care", "carefulness"]),
        ("The flower has a ___ scent.", "sweet", ["sweetly", "sweetness", "sweeten"]),
    ],
    "fill_comparative": [
        ("She is ___ than her elder sister.", "taller", ["more tall", "tallest", "tall"]),
        ("This is the ___ book in the library.", "best", ["most best", "better", "good"]),
        ("He is senior ___ me in the office.", "to", ["than", "more", "most"]),
        ("This book is better ___ that.", "than", ["then", "more", "most"]),
        ("She is the ___ of the two sisters.", "cleverer", ["more cleverest", "clever", "most clever"]),
        ("My house is ___ than yours.", "bigger", ["more big", "biggest", "big"]),
    ],
    "fill_countable": [
        ("How ___ books do you have in your bag?", "many", ["much", "less", "fewer"]),
        ("She has ___ friends than me.", "fewer", ["less", "much", "many"]),
        ("There is too ___ water in the glass.", "much", ["many", "few", "fewer"]),
        ("He gave me ___ advice before the interview.", "a little", ["a few", "many", "few"]),
        ("I have ___ friends in Delhi now.", "many", ["much", "less", "a little"]),
        ("There is ___ milk today than yesterday.", "less", ["fewer", "many", "few"]),
    ],
    "fill_conjunction": [
        ("Both Ram ___ Shyam are present.", "and", ["or", "but", "nor"]),
        ("He is not only a teacher ___ also a writer.", "but", ["and", "or", "so"]),
        ("Although she was ill, ___ she attended the class.", "yet", ["and", "so", "or"]),
        ("Neither Ram ___ Shyam was present.", "nor", ["or", "and", "but"]),
        ("She is not only intelligent ___ also hard-working.", "but", ["and", "or", "so"]),
        ("He studied hard, ___ he passed.", "so", ["but", "or", "because"]),
    ],
    "fill_double_negative": [
        ("I do not know ___.", "anything", ["nothing", "nowhere", "anywhere"]),
        ("He never goes ___.", "anywhere", ["nowhere", "nothing", "anything"]),
        ("She did not say ___.", "anything", ["nothing", "nowhere", "anywhere"]),
        ("I ___ wait for the result.", "can hardly", ["can't hardly", "cannot hardly", "couldn't hardly"]),
        ("Nobody ___ to the party.", "came", ["did not come", "did not came", "not came"]),
        ("They did not speak to ___.", "anybody", ["nobody", "nothing", "anything"]),
    ],
    "fill_passive": [
        ("The letter was ___ by him.", "written", ["wrote", "write", "writing"]),
        ("The room is ___ by her.", "cleaned", ["clean", "cleaning", "cleans"]),
        ("The house ___ built in 1990.", "was", ["were", "been", "being"]),
        ("The work has ___ completed.", "been", ["being", "be", "was"]),
        ("The car can be ___.", "repaired", ["repair", "repairing", "repairs"]),
        ("English is ___ here.", "spoken", ["speak", "speaking", "spoke"]),
    ],
    "fill_conditional": [
        ("If it ___, we will stay home.", "rains", ["will rain", "rained", "raining"]),
        ("If she ___, she would pass.", "studied", ["would study", "studies", "will study"]),
        ("If he had studied, he ___.", "would have passed", ["will pass", "would pass", "passes"]),
        ("If I ___ you, I would apologize.", "were", ["am", "is", "be"]),
        ("Unless you ___ hard, you will fail.", "work", ["will work", "worked", "working"]),
        ("If she studies, she ___.", "will pass", ["would pass", "passed", "passes"]),
    ],
    "fill_apostrophe": [
        ("The ___ books are new.", "boy's", ["boys", "boy", "boys's"]),
        ("___ color is red.", "Its", ["It's", "Its'", "It"]),
        ("The ___ books are on the desk near the window.", "girl's", ["girls", "girl", "girls's"]),
        ("My ___ house is big.", "parents'", ["parents", "parent", "parents's"]),
        ("The ___ are barking.", "dogs", ["dog's", "dogs'", "dog"]),
        ("___ going to the market.", "We're", ["Were", "We", "Our"]),
    ],
    "fill_phrasal": [
        ("He ___ off the meeting.", "put", ["take", "get", "set"]),
        ("They ___ off the strike.", "called", ["took", "set", "got"]),
        ("He ___ over the company after the founder retired.", "took", ["put", "got", "set"]),
        ("She ___ back the loan to the bank.", "paid", ["took", "got", "put"]),
        ("Please ___ off your shoes.", "take", ["put", "get", "set"]),
        ("She ___ after her younger brother when her mother is away.", "looks", ["takes", "gets", "puts"]),
    ],
    "fill_word_choice": [
        ("The rain will ___ the crops.", "affect", ["effect", "affects", "effecting"]),
        ("Please ___ the book on the table.", "lay", ["lie", "laid", "lying"]),
        ("It is a matter of ___.", "principle", ["principal", "principally", "principals"]),
        ("The doctor gave me a ___.", "prescription", ["prescribe", "prescribing", "prescribed"]),
        ("His success was due to his ___.", "hard work", ["hard working", "hardly work", "hard works"]),
        ("She has a good ___ for us.", "advice", ["advise", "advising", "advised"]),
    ],
    "fill_collocation": [
        ("She ___ a mistake.", "made", ["did", "took", "gave"]),
        ("He ___ his homework.", "did", ["made", "took", "gave"]),
        ("She ___ a photograph.", "took", ["made", "did", "gave"]),
        ("He ___ a promise.", "made", ["did", "took", "gave"]),
        ("They ___ a party.", "held", ["made", "did", "took"]),
        ("She ___ progress.", "made", ["did", "took", "gave"]),
    ],
}

CUSTOM = {
    "fill_adjective_adverb", "fill_comparative", "fill_countable", "fill_conjunction",
    "fill_double_negative", "fill_passive", "fill_conditional", "fill_apostrophe",
    "fill_phrasal", "fill_word_choice", "fill_collocation",
}


def spelling_wrongs(correct, error):
    out = [error]
    for a, b in (("e", "a"), ("a", "e"), ("i", "e"), ("y", "i"), ("ll", "l"), ("l", "ll"),
                 ("ie", "ei"), ("tt", "t"), ("rr", "r"), ("ss", "s"), ("ee", "e"), ("oo", "o")):
        word = correct.replace(a, b, 1)
        if word != correct and word not in out:
            out.append(word)
        if len(out) == 3:
            return out
    raise ValueError(f"cannot build spelling wrongs for {correct!r}: {out}")


def pick_wrongs(correct, error, kind):
    if kind == "fill_spelling":
        return spelling_wrongs(correct, error)
    out = [error]
    seen = {w.lower() for w in out}
    for word in POOL[kind]:
        if word.lower() != correct.lower() and word.lower() not in seen:
            seen.add(word.lower())
            out.append(word)
        if len(out) == 3:
            return out
    raise ValueError(f"cannot build wrongs for {correct!r} / {error!r} / {kind}: {out}")


errors = json.load(open(os.path.join(DATA, "..", "usage-comprehension", "error-spotting", "question-001.json")))
rows = []
for kind in [k for k in POOL if k not in CUSTOM]:
    source_kind = kind.replace("fill_", "err_")
    items = [q for q in errors if q["_kind"] == source_kind and q["_args"]["correction"]]
    for q in items:
        sentence = re.search(r'"(.+)"$', q["q"]["en"]).group(1)
        error = q["_args"]["error"]
        correct = q["_args"]["correction"]
        blank = sentence.replace(error, "___", 1)
        wrongs = pick_wrongs(correct, error, kind)
        add(rows, f"Fill in the blank: {blank}", f"ৰিক্ত স্থান পূৰণ কৰা: {blank}",
            opt(correct), [opt(w) for w in wrongs],
            f'The correct word is "{correct}". "{correct}" completes the sentence correctly.',
            f'শুদ্ধ শব্দটো "{correct}"। "{correct}" ৰিক্ত স্থানটো শুদ্ধভাৱে পূৰণ কৰে।',
            kind, {"answer": correct})
    for sentence, correct, wrongs in EXTRA.get(kind, []):
        add(rows, f"Fill in the blank: {sentence}", f"ৰিক্ত স্থান পূৰণ কৰা: {sentence}",
            opt(correct), [opt(w) for w in wrongs],
            f'The correct word is "{correct}". "{correct}" completes the sentence correctly.',
            f'শুদ্ধ শব্দটো "{correct}"। "{correct}" ৰিক্ত স্থানটো শুদ্ধভাৱে পূৰণ কৰে।',
            kind, {"answer": correct})

for kind in CUSTOM:
    for sentence, correct, wrongs in EXTRA[kind]:
        add(rows, f"Fill in the blank: {sentence}", f"ৰিক্ত স্থান পূৰণ কৰা: {sentence}",
            opt(correct), [opt(w) for w in wrongs],
            f'The correct word is "{correct}". "{correct}" completes the sentence correctly.',
            f'শুদ্ধ শব্দটো "{correct}"। "{correct}" ৰিক্ত স্থানটো শুদ্ধভাৱে পূৰণ কৰে।',
            kind, {"answer": correct})

write_bank("fill-in-the-blanks", rows, section="usage-comprehension")

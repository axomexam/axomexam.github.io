#!/usr/bin/env python3
"""Build the hard 120-item error-spotting bank."""

import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

DATA = {
    "err_sva": [
        ("He do not like strong tea in the morning.", "do", "does"),
        ("The boys is playing outside.", "is", "are"),
        ("She have completed the work.", "have", "has"),
        ("The dog bark loudly.", "bark", "barks"),
        ("They was late yesterday.", "was", "were"),
        ("My friends goes to school.", "goes", "go"),
    ],
    "err_article": [
        ("She is a engineer.", "a", "an"),
        ("He bought a umbrella from the shop.", "a", "an"),
        ("The sun rises in east every morning.", "east", "the east"),
        ("She is best student in the class.", "best", "the best"),
        ("He goes to school by a bus.", "a bus", "bus"),
        ("Mount Everest is highest peak.", "highest", "the highest"),
    ],
    "err_preposition": [
        ("He is good in mathematics and science.", "in", "at"),
        ("She was born on June.", "on", "in"),
        ("We discussed about the problem.", "about", ""),
        ("He is married with her for ten years.", "with", "to"),
        ("She insisted on to go there alone.", "on to go", "on going"),
        ("The train arrived on the station late.", "on", "at"),
    ],
    "err_tense": [
        ("She go to school yesterday.", "go", "went"),
        ("He has went home.", "went", "gone"),
        ("They are playing when I called.", "are", "were"),
        ("I will call you yesterday.", "will call", "called"),
        ("She had finish the work.", "finish", "finished"),
        ("He is knowing the answer.", "is knowing", "knows"),
    ],
    "err_pronoun": [
        ("Me and my friend went out.", "Me", "I"),
        ("The book on the table is your's.", "your's", "yours"),
        ("He gave the book to I.", "I", "me"),
        ("The dog wagged it's tail happily.", "it's", "its"),
        ("This is between you and I.", "I", "me"),
        ("The children enjoyed themself.", "themself", "themselves"),
    ],
    "err_adjective_adverb": [
        ("She sings beautiful songs.", "beautiful", "beautifully"),
        ("He runs quick in the race.", "quick", "quickly"),
        ("The weather is beautifully today.", "beautifully", "beautiful"),
        ("She speaks very soft.", "soft", "softly"),
        ("He did the work careful.", "careful", "carefully"),
        ("The flower smells sweetly.", "sweetly", "sweet"),
    ],
    "err_comparative": [
        ("She is more taller than her elder sister.", "more taller", "taller"),
        ("This is the most best book in the shop.", "most best", "best"),
        ("He is senior than me in the office.", "than", "to"),
        ("This book is better then that.", "then", "than"),
        ("She is the cleverest of the two.", "cleverest", "cleverer"),
        ("My house is more big than yours.", "more big", "bigger"),
    ],
    "err_countable": [
        ("How much books do you have?", "much", "many"),
        ("She has less friends than me.", "less", "fewer"),
        ("There are many water in the glass.", "many", "much"),
        ("He gave me a few advice before the interview.", "a few", "a little"),
        ("I have much friends.", "much", "many"),
        ("There is fewer milk today.", "fewer", "less"),
    ],
    "err_conjunction": [
        ("Although he was tired, but he continued.", "but", ""),
        ("Because he was ill, so he stayed home.", "so", ""),
        ("Both Ram and Shyam is present.", "is", "are"),
        ("He is not only a teacher and also a writer.", "and", "but"),
        ("He studied hard, so he failed.", "so", "but"),
        ("Unless you do not study, you will fail.", "do not", ""),
    ],
    "err_double_negative": [
        ("I do not know nothing.", "nothing", "anything"),
        ("He never goes nowhere.", "nowhere", "anywhere"),
        ("She did not say nothing.", "nothing", "anything"),
        ("I can't hardly wait for the result.", "can't hardly", "can hardly"),
        ("Nobody did not come to the party.", "did not come", "came"),
        ("They did not find nobody in the house.", "nobody", "anybody"),
    ],
    "err_modal": [
        ("She can to swim.", "to", ""),
        ("He must to go now.", "to", ""),
        ("You should to study.", "to", ""),
        ("I can able to help you.", "can able", "am able"),
        ("He may goes tomorrow.", "goes", "go"),
        ("She need not to worry.", "to", ""),
    ],
    "err_infinitive_gerund": [
        ("She enjoys to read novels at night.", "to read", "reading"),
        ("He wants going home.", "going", "to go"),
        ("They decided going out.", "going", "to go"),
        ("I look forward to meet you.", "meet", "meeting"),
        ("She is used to walk daily.", "walk", "walking"),
        ("He avoided to answer the teacher's question.", "to answer", "answering"),
    ],
    "err_reporting": [
        ("He said that he is tired.", "is", "was"),
        ("She said me to wait.", "said", "told"),
        ("He asked that where I lived.", "that", ""),
        ("He said that he will come.", "will", "would"),
        ("They said that they are happy.", "are", "were"),
        ("He told that he was busy.", "told", "said"),
    ],
    "err_passive": [
        ("The letter was wrote by him.", "wrote", "written"),
        ("The room is clean by her.", "clean", "cleaned"),
        ("The house were built in 1990.", "were", "was"),
        ("The work has being completed.", "being", "been"),
        ("The car can be repair.", "repair", "repaired"),
        ("English is speak here.", "speak", "spoken"),
    ],
    "err_question_order": [
        ("Why he is always late for class?", "he is", "is he"),
        ("When you will come to my house?", "you will", "will you"),
        ("How much this book costs in the market?", "this book costs", "does this book cost"),
        ("Where you are going now?", "you are", "are you"),
        ("What she does want from the shop?", "she does", "does she"),
        ("Who you met at the market yesterday?", "you met", "did you meet"),
    ],
    "err_conditional": [
        ("If it will rain, we will stay home.", "will rain", "rains"),
        ("If she would study, she would pass.", "would study", "studied"),
        ("If he had studied, he will pass.", "will pass", "would have passed"),
        ("If I was you, I would apologize at once.", "was", "were"),
        ("Unless you will work hard, you will fail.", "will work", "work"),
        ("If she studies, she would pass.", "would pass", "will pass"),
    ],
    "err_redundancy": [
        ("He returned back to his home town.", "returned back", "returned"),
        ("She repeated the same mistake again.", "again", ""),
        ("The reason is because he was late for the meeting.", "because", "that"),
        ("He discussed about the matter with his teacher.", "about", ""),
        ("She is more wiser than me.", "more wiser", "wiser"),
        ("He entered into the room quietly.", "into", ""),
    ],
    "err_spelling": [
        ("He is a very inteligent boy.", "inteligent", "intelligent"),
        ("She received a latter yesterday.", "latter", "letter"),
        ("The whether is pleasant.", "whether", "weather"),
        ("He gave a beautifull speech at the function.", "beautifull", "beautiful"),
        ("I have difinition of the word.", "difinition", "definition"),
        ("She is my best freind.", "freind", "friend"),
    ],
    "err_word_choice": [
        ("The rain will effect the crops.", "effect", "affect"),
        ("Please lie the book on the table.", "lie", "lay"),
        ("He follows a strict principal.", "principal", "principle"),
        ("The doctor gave me a prescribe for the fever.", "prescribe", "prescription"),
        ("His success was due to his hard working.", "hard working", "hard work"),
        ("She has a good advise for us.", "advise", "advice"),
    ],
    "err_apostrophe": [
        ("The boys books are new.", "boys", "boy's"),
        ("It's color is red.", "It's", "Its"),
        ("The girls books are on the table.", "girls", "girl's"),
        ("My parents house is big.", "parents", "parents'"),
        ("The dog's are barking.", "dog's", "dogs"),
        ("Were going to the market.", "Were", "We're"),
    ],
}

WORDS = re.compile(r"[A-Za-z']+")


def pick_options(sentence, error):
    bad = {w.lower() for w in WORDS.findall(error)}
    out = []
    for w in WORDS.findall(sentence):
        if w.lower() in bad:
            continue
        if w not in out:
            out.append(w)
        if len(out) == 3:
            return out
    raise ValueError(f"not enough options for {sentence!r} / {error!r}: {out}")


rows = []
for kind, items in DATA.items():
    for sentence, error, correction in items:
        hits = len(re.findall(r"\b" + re.escape(error) + r"\b", sentence, re.I))
        if hits != 1:
            raise ValueError(f"error segment occurs {hits}x: {sentence!r} / {error!r}")
        opts = pick_options(sentence, error)
        q_en = f'Find the error in the sentence: "{sentence}"'
        q_as = f'বাক্যটোত ভুলটো বিচাৰি উলিওৱা: "{sentence}"'
        if correction:
            exp_en = f'The error is in "{error}"; it should be "{correction}".'
            exp_as = f'ভুলটো "{error}" ত; ই "{correction}" হ\'ব লাগে।'
        else:
            exp_en = f'The error is in "{error}"; it should be removed.'
            exp_as = f'ভুলটো "{error}" ত; ই বাদ দিব লাগে।'
        add(rows, q_en, q_as, opt(error), [opt(w) for w in opts],
            exp_en, exp_as, kind, {"error": error, "correction": correction})

write_bank("error-spotting", rows, section="usage-comprehension")

#!/usr/bin/env python3
"""Build the hard 120-item subject-verb agreement bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

DATA = {
    "sva_singular": [
        ("The boy ___ to school every day.", "goes", ["go", "went", "going"]),
        ("She ___ English well.", "speaks", ["speak", "spoke", "speaking"]),
        ("The dog ___ loudly at night.", "barks", ["bark", "barked", "barking"]),
        ("He ___ in a bank.", "works", ["work", "worked", "working"]),
        ("The train ___ at six.", "leaves", ["leave", "left", "leaving"]),
        ("My sister ___ beautiful songs.", "sings", ["sing", "sang", "singing"]),
    ],
    "sva_plural": [
        ("The boys ___ to school every day.", "go", ["goes", "went", "going"]),
        ("They ___ English well.", "speak", ["speaks", "spoke", "speaking"]),
        ("The dogs ___ loudly at night.", "bark", ["barks", "barked", "barking"]),
        ("We ___ in a bank.", "work", ["works", "worked", "working"]),
        ("The trains ___ at six.", "leave", ["leaves", "left", "leaving"]),
        ("My sisters ___ beautiful songs.", "sing", ["sings", "sang", "singing"]),
    ],
    "sva_and": [
        ("Ram and Shyam ___ close friends since childhood.", "are", ["is", "was", "has"]),
        ("The teacher and the student ___ present.", "are", ["is", "was", "has"]),
        ("The pen and the book ___ on the table.", "are", ["is", "was", "has"]),
        ("My father and mother ___ teachers.", "are", ["is", "was", "has"]),
        ("The cat and the dog ___ playing.", "are", ["is", "was", "has"]),
        ("You and I ___ responsible.", "are", ["is", "was", "has"]),
    ],
    "sva_nearest": [
        ("Neither the teacher nor the students ___ ready.", "are", ["is", "was", "has"]),
        ("Either the boys or the girl ___ responsible.", "is", ["are", "were", "have"]),
        ("Neither the boys nor the teacher ___ ready.", "is", ["are", "were", "have"]),
        ("Either the girl or the boys ___ responsible.", "are", ["is", "was", "has"]),
        ("Not only the students but also the teacher ___ present.", "is", ["are", "were", "have"]),
        ("Not only the teacher but also the students ___ present.", "are", ["is", "was", "has"]),
    ],
    "sva_either": [
        ("Either of the two answers ___ correct in this test.", "is", ["are", "were", "have"]),
        ("Neither of the boys ___ present.", "is", ["are", "were", "have"]),
        ("Either of the roads ___ safe.", "is", ["are", "were", "have"]),
        ("Neither of the proposals ___ acceptable.", "is", ["are", "were", "have"]),
        ("Either of the candidates ___ suitable.", "is", ["are", "were", "have"]),
        ("Neither of the books ___ useful.", "is", ["are", "were", "have"]),
    ],
    "sva_each": [
        ("Each of the students in the class ___ a new book.", "has", ["have", "are", "were"]),
        ("Every one of the players on the field ___ ready to start.", "is", ["are", "were", "have"]),
        ("Each of the girls in the group ___ a blue dress.", "has", ["have", "are", "were"]),
        ("Every one of the houses ___ a garden.", "has", ["have", "are", "were"]),
        ("Each of the answers ___ correct.", "is", ["are", "were", "have"]),
        ("Every one of the members ___ present.", "is", ["are", "were", "have"]),
    ],
    "sva_indefinite": [
        ("Everyone ___ present today.", "is", ["are", "were", "have"]),
        ("Somebody ___ at the door.", "is", ["are", "were", "have"]),
        ("Nobody in the room ___ the correct answer.", "knows", ["know", "knew", "knowing"]),
        ("Anyone ___ welcome.", "is", ["are", "were", "have"]),
        ("Everything ___ ready.", "is", ["are", "were", "have"]),
        ("Nothing ___ impossible.", "is", ["are", "were", "have"]),
    ],
    "sva_collective": [
        ("The committee ___ meeting now.", "is", ["are", "were", "have"]),
        ("The team ___ playing well in today's match.", "is", ["are", "were", "have"]),
        ("The jury ___ given its verdict.", "has", ["have", "are", "were"]),
        ("The family ___ going on a long trip next week.", "is", ["are", "were", "have"]),
        ("The crowd ___ cheering loudly at the stadium.", "is", ["are", "were", "have"]),
        ("The government ___ announced a new scheme.", "has", ["have", "are", "were"]),
    ],
    "sva_news": [
        ("The news about the accident ___ shocking.", "is", ["are", "were", "have"]),
        ("Mathematics ___ my favourite subject at school.", "is", ["are", "were", "have"]),
        ("Physics ___ difficult for some students.", "is", ["are", "were", "have"]),
        ("The United States ___ a large country in North America.", "is", ["are", "were", "have"]),
        ("Measles ___ a contagious disease among children.", "is", ["are", "were", "have"]),
        ("Athletics ___ a popular sport.", "is", ["are", "were", "have"]),
    ],
    "sva_pair": [
        ("The scissors on the desk ___ very sharp.", "are", ["is", "was", "has"]),
        ("The trousers I bought yesterday ___ too long.", "are", ["is", "was", "has"]),
        ("The spectacles ___ broken.", "are", ["is", "was", "has"]),
        ("The pliers ___ in the toolbox.", "are", ["is", "was", "has"]),
        ("The shorts ___ wet.", "are", ["is", "was", "has"]),
        ("The jeans ___ expensive.", "are", ["is", "was", "has"]),
    ],
    "sva_there": [
        ("There ___ many books on the shelf near the window.", "are", ["is", "was", "has"]),
        ("There ___ a pen in my bag.", "is", ["are", "were", "have"]),
        ("There ___ two temples in the village.", "are", ["is", "was", "has"]),
        ("There ___ some milk in the glass.", "is", ["are", "were", "have"]),
        ("There ___ several students in the hall.", "are", ["is", "was", "has"]),
        ("There ___ one chair near the door.", "is", ["are", "were", "have"]),
    ],
    "sva_one_of": [
        ("One of the boys in my class ___ absent today.", "is", ["are", "were", "have"]),
        ("One of the girls ___ a prize.", "has", ["have", "are", "were"]),
        ("One of the books on the shelf ___ missing.", "is", ["are", "were", "have"]),
        ("One of the players in the team ___ injured.", "is", ["are", "were", "have"]),
        ("One of the houses on the street ___ empty.", "is", ["are", "were", "have"]),
        ("One of the answers ___ wrong.", "is", ["are", "were", "have"]),
    ],
    "sva_amount": [
        ("Ten kilometres ___ a long walk.", "is", ["are", "were", "have"]),
        ("Five hundred rupees ___ enough for the trip.", "is", ["are", "were", "have"]),
        ("Two hours ___ a long time.", "is", ["are", "were", "have"]),
        ("Fifty years ___ a long period.", "is", ["are", "were", "have"]),
        ("Ten kilograms ___ too heavy.", "is", ["are", "were", "have"]),
        ("Three litres ___ enough for us.", "is", ["are", "were", "have"]),
    ],
    "sva_relative": [
        ("The man who ___ here is my uncle.", "works", ["work", "worked", "working"]),
        ("The students who ___ hard will pass.", "work", ["works", "worked", "working"]),
        ("The book that ___ on the table is mine.", "is", ["are", "were", "have"]),
        ("The books that ___ on the table are mine.", "are", ["is", "was", "has"]),
        ("The girl who ___ songs is my sister.", "sings", ["sing", "sang", "singing"]),
        ("The boys who ___ football are my friends.", "play", ["plays", "played", "playing"]),
    ],
    "sva_gerund": [
        ("Swimming ___ good exercise.", "is", ["are", "were", "have"]),
        ("Reading ___ a useful habit.", "is", ["are", "were", "have"]),
        ("Walking ___ good for health.", "is", ["are", "were", "have"]),
        ("Collecting stamps ___ his hobby.", "is", ["are", "were", "have"]),
        ("Singing ___ her passion.", "is", ["are", "were", "have"]),
        ("Cooking ___ an art.", "is", ["are", "were", "have"]),
    ],
    "sva_title": [
        ("The Arabian Nights ___ famous.", "is", ["are", "were", "have"]),
        ("The Mahabharata ___ a long epic.", "is", ["are", "were", "have"]),
        ("The Ramayana ___ sacred.", "is", ["are", "were", "have"]),
        ("The Times of India ___ a daily newspaper.", "is", ["are", "were", "have"]),
        ("The United Nations ___ an international body.", "is", ["are", "were", "have"]),
        ("The Odyssey ___ an ancient poem.", "is", ["are", "were", "have"]),
    ],
    "sva_fraction": [
        ("Two-thirds of the cake ___ gone.", "is", ["are", "were", "have"]),
        ("Half of the milk ___ left.", "is", ["are", "were", "have"]),
        ("One-third of the students ___ absent.", "are", ["is", "was", "has"]),
        ("Most of the water ___ polluted.", "is", ["are", "were", "have"]),
        ("Some of the books ___ new.", "are", ["is", "was", "has"]),
        ("A quarter of the work ___ done.", "is", ["are", "were", "have"]),
    ],
    "sva_majority": [
        ("The majority of students ___ passed.", "have", ["has", "is", "was"]),
        ("The majority of the work ___ done.", "is", ["are", "were", "have"]),
        ("A majority of members ___ agreed.", "have", ["has", "is", "was"]),
        ("The majority of the water ___ clean.", "is", ["are", "were", "have"]),
        ("A majority of voters ___ supported the plan.", "have", ["has", "is", "was"]),
        ("The majority of the cake ___ eaten.", "is", ["are", "were", "have"]),
    ],
    "sva_a_number": [
        ("A number of students in the school ___ absent today.", "are", ["is", "was", "has"]),
        ("A number of books in the library ___ missing.", "are", ["is", "was", "has"]),
        ("A number of people ___ waiting.", "are", ["is", "was", "has"]),
        ("A number of trees ___ cut down.", "are", ["is", "was", "has"]),
        ("A number of cars ___ parked outside.", "are", ["is", "was", "has"]),
        ("A number of questions ___ difficult.", "are", ["is", "was", "has"]),
    ],
    "sva_the_number": [
        ("The number of students in the school ___ increasing every year.", "is", ["are", "were", "have"]),
        ("The number of cars ___ rising.", "is", ["are", "were", "have"]),
        ("The number of books ___ limited.", "is", ["are", "were", "have"]),
        ("The number of accidents ___ decreasing.", "is", ["are", "were", "have"]),
        ("The number of members ___ small.", "is", ["are", "were", "have"]),
        ("The number of questions ___ large.", "is", ["are", "were", "have"]),
    ],
}

REASON = {
    "sva_singular": ("a singular subject takes a singular verb", "একবচন কৰ্তাই একবচন ক্ৰিয়া লয়"),
    "sva_plural": ("a plural subject takes a plural verb", "বহুবচন কৰ্তাই বহুবচন ক্ৰিয়া লয়"),
    "sva_and": ("two subjects joined by \"and\" take a plural verb", "\"and\" ৰে যুক্ত দুটা কৰ্তাই বহুবচন ক্ৰিয়া লয়"),
    "sva_nearest": ("with \"or/nor\", the verb agrees with the nearer subject", "\"or/nor\" ৰ ক্ষেত্ৰত ক্ৰিয়া নিকটৱৰ্তী কৰ্তাৰ সৈতে মেলে"),
    "sva_either": ("\"either/neither of\" takes a singular verb", "\"either/neither of\" ৰ সৈতে একবচন ক্ৰিয়া লয়"),
    "sva_each": ("\"each/every one of\" takes a singular verb", "\"each/every one of\" ৰ সৈতে একবচন ক্ৰিয়া লয়"),
    "sva_indefinite": ("an indefinite pronoun such as everyone or nobody is singular", "everyone, nobody আদি indefinite pronoun একবচন"),
    "sva_collective": ("a collective noun acting as one unit takes a singular verb", "একক হিচাপে ব্যৱহৃত collective noun এ একবচন ক্ৰিয়া লয়"),
    "sva_news": ("nouns such as news, mathematics and physics are singular", "news, mathematics, physics আদি একবচন"),
    "sva_pair": ("a pair noun such as scissors or trousers is plural", "scissors, trousers আদি pair noun বহুবচন"),
    "sva_there": ("the verb after \"there\" agrees with the following noun", "\"there\" ৰ পিছৰ ক্ৰিয়া পৰৱৰ্তী বিশেষ্যৰ সৈতে মেলে"),
    "sva_one_of": ("\"one of\" takes a singular verb", "\"one of\" ৰ সৈতে একবচন ক্ৰিয়া লয়"),
    "sva_amount": ("a distance, amount or period is treated as one unit", "দূৰত্ব, পৰিমাণ বা সময় একক হিচাপে গণ্য হয়"),
    "sva_relative": ("the verb in a relative clause agrees with its antecedent", "relative clause ৰ ক্ৰিয়া তাৰ antecedent ৰ সৈতে মেলে"),
    "sva_gerund": ("a gerund subject takes a singular verb", "gerund কৰ্তাই একবচন ক্ৰিয়া লয়"),
    "sva_title": ("a title or name treated as one work takes a singular verb", "এখন গ্ৰন্থ বা নাম একক হিচাপে গণ্য হ'লে একবচন ক্ৰিয়া লয়"),
    "sva_fraction": ("with a fraction, the verb agrees with the noun after \"of\"", "ভগ্নাংশৰ ক্ষেত্ৰত ক্ৰিয়া \"of\" ৰ পিছৰ বিশেষ্যৰ সৈতে মেলে"),
    "sva_majority": ("with \"the majority of\", the verb agrees with the noun after \"of\"", "\"the majority of\" ৰ ক্ষেত্ৰত \"of\" ৰ পিছৰ বিশেষ্যৰ সৈতে ক্ৰিয়া মেলে"),
    "sva_a_number": ("\"a number of\" takes a plural verb", "\"a number of\" ৰ সৈতে বহুবচন ক্ৰিয়া লয়"),
    "sva_the_number": ("\"the number of\" takes a singular verb", "\"the number of\" ৰ সৈতে একবচন ক্ৰিয়া লয়"),
}

rows = []
for kind, items in DATA.items():
    reason_en, reason_as = REASON[kind]
    for sentence, correct, wrongs in items:
        q_en = f'Choose the correct verb: "{sentence}"'
        q_as = f'শুদ্ধ ক্ৰিয়া বাছনি কৰা: "{sentence}"'
        exp_en = f'Here {reason_en}, so "{correct}" is correct.'
        exp_as = f'ইয়াত {reason_as}, সেয়ে "{correct}" শুদ্ধ।'
        add(rows, q_en, q_as, opt(correct), [opt(w) for w in wrongs],
            exp_en, exp_as, kind, {"answer": correct})

write_bank("subject-verb-agreement", rows)

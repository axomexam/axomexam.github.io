#!/usr/bin/env python3
"""Build the hard 120-item direct and indirect speech bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

LABEL = {
    "narration_present_simple": ("present simple shifts to past simple", "present simple, past simple লৈ সলনি হয়"),
    "narration_present_continuous": ("present continuous shifts to past continuous", "present continuous, past continuous লৈ সলনি হয়"),
    "narration_present_perfect": ("present perfect shifts to past perfect", "present perfect, past perfect লৈ সলনি হয়"),
    "narration_past_simple": ("past simple shifts to past perfect", "past simple, past perfect লৈ সলনি হয়"),
    "narration_future": ("will/shall shifts to would", "will/shall, would লৈ সলনি হয়"),
    "narration_can": ("can shifts to could", "can, could লৈ সলনি হয়"),
    "narration_may": ("may shifts to might", "may, might লৈ সলনি হয়"),
    "narration_must": ("must shifts to had to", "must, had to লৈ সলনি হয়"),
    "narration_pronoun": ("pronouns change to match the reporter and listener", "সৰ্বনাম প্ৰতিবেদক আৰু শ্ৰোতা অনুসৰি সলনি হয়"),
    "narration_time_place": ("time and place words shift (now to then, tomorrow to the next day)", "সময় আৰু স্থানৰ শব্দ সলনি হয় (now ৰ পৰা then, tomorrow ৰ পৰা the next day)"),
    "narration_yesno": ("a yes/no question becomes if/whether + statement order", "yes/no প্ৰশ্ন if/whether + statement order হয়"),
    "narration_wh": ("a wh-question keeps the wh-word and uses statement order", "wh-প্ৰশ্নত wh-শব্দ ৰাখি statement order ব্যৱহাৰ হয়"),
    "narration_order": ("an order becomes ordered/told + object + to-infinitive", "আদেশ ordered/told + object + to-infinitive হয়"),
    "narration_request": ("a request becomes requested + object + to-infinitive", "অনুৰোধ requested + object + to-infinitive হয়"),
    "narration_negative_imperative": ("a negative imperative becomes advised/ordered + object + not to-infinitive", "নঞৰ্থক আদেশ advised/ordered + object + not to-infinitive হয়"),
    "narration_exclamatory": ("an exclamation becomes exclaimed that + statement", "বিস্ময়সূচক বাক্য exclaimed that + statement হয়"),
    "narration_optative": ("a wish becomes wished/prayed that + might", "প্ৰাৰ্থনা wished/prayed that + might হয়"),
    "narration_universal": ("a universal truth keeps its present tense", "সাৰ্বজনীন সত্যৰ কাল সলনি নহয়"),
    "narration_present_reporting": ("a present reporting verb keeps the original tense", "present reporting verb হ'লে মূল কাল সলনি নহয়"),
    "narration_let": ("\"Let us\" becomes suggested that + should", "\"Let us\" suggested that + should হয়"),
}

DATA = {
    "narration_present_simple": [
        ('He said, "I am tired."', "He said that he was tired."),
        ('She said, "I am busy."', "She said that she was busy."),
        ('He said, "I have a pen."', "He said that he had a pen."),
        ('She said, "I know the answer."', "She said that she knew the answer."),
        ('He said, "I want to go."', "He said that he wanted to go."),
        ('She said, "I need help."', "She said that she needed help."),
    ],
    "narration_present_continuous": [
        ('He said, "I am reading a book."', "He said that he was reading a book."),
        ('She said, "I am going home."', "She said that she was going home."),
        ('He said, "I am waiting for you."', "He said that he was waiting for me."),
        ('She said, "I am cooking dinner."', "She said that she was cooking dinner."),
        ('He said, "I am writing a letter."', "He said that he was writing a letter."),
        ('She said, "I am learning English."', "She said that she was learning English."),
    ],
    "narration_present_perfect": [
        ('He said, "I have finished."', "He said that he had finished."),
        ('She said, "I have eaten."', "She said that she had eaten."),
        ('He said, "I have seen the film."', "He said that he had seen the film."),
        ('She said, "I have lost my keys."', "She said that she had lost her keys."),
        ('He said, "I have completed the work."', "He said that he had completed the work."),
        ('She said, "I have bought a car."', "She said that she had bought a car."),
    ],
    "narration_past_simple": [
        ('He said, "I saw him."', "He said that he had seen him."),
        ('She said, "I wrote a letter."', "She said that she had written a letter."),
        ('He said, "I ate rice."', "He said that he had eaten rice."),
        ('She said, "I went to Delhi."', "She said that she had gone to Delhi."),
        ('He said, "I bought a book."', "He said that he had bought a book."),
        ('She said, "I met him."', "She said that she had met him."),
    ],
    "narration_future": [
        ('He said, "I will come."', "He said that he would come."),
        ('She said, "I will help you."', "She said that she would help me."),
        ('He said, "I shall return."', "He said that he would return."),
        ('She said, "I will call you."', "She said that she would call me."),
        ('He said, "I will finish it."', "He said that he would finish it."),
        ('She said, "I will visit Delhi."', "She said that she would visit Delhi."),
    ],
    "narration_can": [
        ('He said, "I can swim."', "He said that he could swim."),
        ('She said, "I can solve it."', "She said that she could solve it."),
        ('He said, "I can drive."', "He said that he could drive."),
        ('She said, "I can speak French."', "She said that she could speak French."),
        ('He said, "I can help you."', "He said that he could help me."),
        ('She said, "I can lift it."', "She said that she could lift it."),
    ],
    "narration_may": [
        ('He said, "I may go."', "He said that he might go."),
        ('She said, "I may come."', "She said that she might come."),
        ('He said, "I may pass."', "He said that he might pass."),
        ('She said, "I may win."', "She said that she might win."),
        ('He said, "I may need help."', "He said that he might need help."),
        ('She said, "I may stay."', "She said that she might stay."),
    ],
    "narration_must": [
        ('He said, "I must go."', "He said that he had to go."),
        ('She said, "I must study."', "She said that she had to study."),
        ('He said, "I must finish it."', "He said that he had to finish it."),
        ('She said, "I must leave."', "She said that she had to leave."),
        ('He said, "I must try."', "He said that he had to try."),
        ('She said, "I must rest."', "She said that she had to rest."),
    ],
    "narration_pronoun": [
        ('He said, "I am ready."', "He said that he was ready."),
        ('She said, "I am ready."', "She said that she was ready."),
        ('He said, "I have my book."', "He said that he had his book."),
        ('She said, "I have my bag."', "She said that she had her bag."),
        ('They said, "We are ready."', "They said that they were ready."),
        ('We said, "We are ready."', "We said that we were ready."),
    ],
    "narration_time_place": [
        ('He said, "I will come tomorrow."', "He said that he would come the next day."),
        ('She said, "I met him yesterday."', "She said that she had met him the previous day."),
        ('He said, "I am busy today."', "He said that he was busy that day."),
        ('She said, "I am here now."', "She said that she was there then."),
        ('He said, "I will do it now."', "He said that he would do it then."),
        ('She said, "These books are mine."', "She said that those books were hers."),
    ],
    "narration_yesno": [
        ('He said, "Are you ready?"', "He asked if I was ready."),
        ('She said, "Do you know him?"', "She asked if I knew him."),
        ('He said, "Have you finished?"', "He asked if I had finished."),
        ('She said, "Will you come?"', "She asked if I would come."),
        ('He said, "Can you help me?"', "He asked if I could help him."),
        ('She said, "Did you call?"', "She asked if I had called."),
    ],
    "narration_wh": [
        ('He said, "Where do you live?"', "He asked where I lived."),
        ('She said, "What are you doing?"', "She asked what I was doing."),
        ('He said, "Why are you late?"', "He asked why I was late."),
        ('She said, "When will they arrive?"', "She asked when they would arrive."),
        ('He said, "Who is your teacher?"', "He asked who my teacher was."),
        ('She said, "How did you solve it?"', "She asked how I had solved it."),
    ],
    "narration_order": [
        ('He said to me, "Close the window."', "He ordered me to close the window."),
        ('She said to him, "Open the door."', "She ordered him to open the door."),
        ('He said to her, "Bring me water."', "He ordered her to bring him water."),
        ('She said to me, "Wait here."', "She ordered me to wait there."),
        ('He said to us, "Sit down."', "He ordered us to sit down."),
        ('She said to them, "Go home."', "She ordered them to go home."),
    ],
    "narration_request": [
        ('He said to me, "Please help me."', "He requested me to help him."),
        ('She said to me, "Please sit down."', "She requested me to sit down."),
        ('He said to her, "Please bring me water."', "He requested her to bring him water."),
        ('She said to him, "Please wait for me."', "She requested him to wait for her."),
        ('He said to us, "Please be quiet."', "He requested us to be quiet."),
        ('She said to them, "Please come early."', "She requested them to come early."),
    ],
    "narration_negative_imperative": [
        ('He said to me, "Do not be late."', "He advised me not to be late."),
        ('She said to him, "Do not touch the wire."', "She advised him not to touch the wire."),
        ('He said to her, "Do not make noise."', "He advised her not to make noise."),
        ('She said to me, "Do not go there."', "She advised me not to go there."),
        ('He said to us, "Do not waste water."', "He advised us not to waste water."),
        ('She said to them, "Do not break the glass."', "She advised them not to break the glass."),
    ],
    "narration_exclamatory": [
        ('He said, "What a beautiful garden!"', "He exclaimed that it was a very beautiful garden."),
        ('She said, "How clever you are!"', "She exclaimed that I was very clever."),
        ('He said, "What a pity!"', "He exclaimed that it was a pity."),
        ('She said, "How sad!"', "She exclaimed that it was very sad."),
        ('He said, "What a mistake!"', "He exclaimed that it was a mistake."),
        ('She said, "What a lovely dress!"', "She exclaimed that it was a very lovely dress."),
    ],
    "narration_optative": [
        ('He said, "May you succeed!"', "He wished that I might succeed."),
        ('She said, "May God bless you!"', "She prayed that God might bless me."),
        ('He said, "May you be happy!"', "He wished that I might be happy."),
        ('She said, "May God help us!"', "She prayed that God might help us."),
        ('He said, "May you live long!"', "He wished that I might live long."),
        ('She said, "May we meet again!"', "She wished that they might meet again."),
    ],
    "narration_universal": [
        ('He said, "The sun is a star."', "He said that the sun is a star."),
        ('She said, "Water is essential for life."', "She said that water is essential for life."),
        ('He said, "The earth is round."', "He said that the earth is round."),
        ('She said, "Plants need sunlight."', "She said that plants need sunlight."),
        ('He said, "Water boils at 100 degrees Celsius."', "He said that water boils at 100 degrees Celsius."),
        ('She said, "Birds fly in the sky."', "She said that birds fly in the sky."),
    ],
    "narration_present_reporting": [
        ('He says, "I am tired."', "He says that he is tired."),
        ('She says, "I am busy."', "She says that she is busy."),
        ('He says, "I have finished."', "He says that he has finished."),
        ('She says, "I will come."', "She says that she will come."),
        ('He says, "I can swim."', "He says that he can swim."),
        ('She says, "I need help."', "She says that she needs help."),
    ],
    "narration_let": [
        ('He said, "Let us go."', "He suggested that they should go."),
        ('She said, "Let us start."', "She suggested that they should start."),
        ('He said, "Let us wait."', "He suggested that they should wait."),
        ('She said, "Let us try."', "She suggested that they should try."),
        ('He said, "Let us begin."', "He suggested that they should begin."),
        ('She said, "Let us meet tomorrow."', "She suggested that they should meet the next day."),
    ],
}

PAIRS = [
    ("asked", "said"), ("said", "asked"), ("told", "said"), ("ordered", "requested"),
    ("requested", "ordered"), ("advised", "ordered"), ("exclaimed", "said"),
    ("wished", "said"), ("prayed", "wished"), ("suggested", "said"),
]
TENSE = [
    (" was ", " is "), (" were ", " are "), (" had ", " has "), (" would ", " will "),
    (" could ", " can "), (" might ", " may "), (" had to ", " must "),
    (" is ", " was "), (" are ", " were "), (" has ", " had "), (" will ", " would "),
    (" can ", " could "), (" may ", " might "), (" must ", " had to "),
    (" lived ", " lives "), (" knew ", " knows "), (" finished ", " finishes "),
    (" came ", " comes "), (" went ", " goes "), (" helped ", " helps "),
]


def make_wrongs(correct, kind):
    out = []
    if kind == "narration_let":
        for a, b in (("suggested", "said"), (" should ", " would "), (" suggested that ", " suggested if ")):
            if a in correct:
                c = correct.replace(a, b, 1)
                if c != correct and c not in out:
                    out.append(c)
    elif kind == "narration_optative":
        if " prayed " in correct:
            out.append(correct.replace(" prayed ", " said ", 1))
        elif " wished " in correct:
            out.append(correct.replace(" wished ", " said ", 1))
        out.append(correct.replace(" might ", " may ", 1))
        out.append(correct.replace(" that ", " if ", 1))
    elif kind in {"narration_yesno", "narration_wh"}:
        for a, b in (("asked", "said"), ("asked if", "asked that"), ("asked whether", "asked that")):
            if a in correct:
                c = correct.replace(a, b, 1)
                if c != correct and c not in out:
                    out.append(c)
        for a, b in ((" I was ", " was I "), (" I had ", " had I "), (" they would ", " would they "),
                     ("where I lived", "where did I live"), ("what I was doing", "what was I doing"),
                     ("why I was", "why was I"), ("who my teacher was", "who was my teacher"),
                     ("how I had solved", "how did I solve"), ("when they would", "when would they"),
                     (" asked where ", " asked that where "), (" asked what ", " asked that what "),
                     (" asked why ", " asked that why "), (" asked when ", " asked that when "),
                     (" asked who ", " asked that who "), (" asked how ", " asked that how ")):
            if a in correct:
                c = correct.replace(a, b, 1)
                if c != correct and c not in out:
                    out.append(c)
    elif kind in {"narration_order", "narration_request", "narration_negative_imperative"}:
        for a, b in ((" to ", " that "), (" to ", " for "), (" me ", " I "), (" him ", " he "),
                     (" her ", " she "), (" us ", " we "), (" them ", " they "),
                     ("ordered", "said"), ("requested", "said"), ("advised", "said")):
            if a in correct:
                c = correct.replace(a, b, 1)
                if c != correct and c not in out:
                    out.append(c)
    else:
        for a, b in PAIRS:
            if a in correct:
                c = correct.replace(a, b, 1)
                if c != correct and c not in out:
                    out.append(c)
    for a, b in TENSE:
        if len(out) == 3:
            return out
        if a in correct:
            c = correct.replace(a, b, 1)
            if c != correct and c not in out:
                out.append(c)
    for a, b in ((" he ", " I "), (" she ", " I "), (" his ", " my "), (" her ", " my "),
                 (" they ", " we "), (" their ", " our "), (" me ", " him "), (" my ", " his ")):
        if len(out) == 3:
            break
        if a in correct:
            c = correct.replace(a, b, 1)
            if c != correct and c not in out:
                out.append(c)
    for a, b in ((" said that ", " told that "), (" that ", " if "),
                 (" to go ", " go "), (" to ", " that "), (" that he ", " that I "),
                 (" that she ", " that I "), (" not to ", " to not "),
                 (" the next day", " tomorrow"), (" that day", " today"),
                 ("needs", "needed"), ("says", "said"), ("says", "say"),
                 ("is", "was"), ("are", "were"), ("has", "had"), ("can", "could")):
        if len(out) == 3:
            break
        if a in correct:
            c = correct.replace(a, b, 1)
            if c != correct and c not in out:
                out.append(c)
    if len(out) < 3:
        raise ValueError(f"cannot build wrongs for {correct!r}: {out}")
    return out[:3]


rows = []
for kind, items in DATA.items():
    label_en, label_as = LABEL[kind]
    for direct, correct in items:
        q_en = f'Rewrite in indirect speech: {direct}'
        q_as = f'পৰোক্ষ উক্তিলৈ সলনি কৰা: {direct}'
        wrongs = make_wrongs(correct, kind)
        exp_en = f'In indirect speech, {label_en}, so "{correct}" is correct.'
        exp_as = f'পৰোক্ষ উক্তিত {label_as}, সেয়ে "{correct}" শুদ্ধ।'
        add(rows, q_en, q_as, opt(correct), [opt(w) for w in wrongs],
            exp_en, exp_as, kind, {"answer": correct})

write_bank("direct-indirect-speech", rows)

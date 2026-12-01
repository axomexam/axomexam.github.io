#!/usr/bin/env python3
"""Build the hard 120-item active and passive voice bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

LABEL = {
    "voice_present_simple": ("simple present passive uses is/are + past participle", "simple present কৰ্মবাচ্যত is/are + past participle"),
    "voice_past_simple": ("simple past passive uses was/were + past participle", "simple past কৰ্মবাচ্যত was/were + past participle"),
    "voice_present_continuous": ("present continuous passive uses is/are being + past participle", "present continuous কৰ্মবাচ্যত is/are being + past participle"),
    "voice_past_continuous": ("past continuous passive uses was/were being + past participle", "past continuous কৰ্মবাচ্যত was/were being + past participle"),
    "voice_present_perfect": ("present perfect passive uses has/have been + past participle", "present perfect কৰ্মবাচ্যত has/have been + past participle"),
    "voice_past_perfect": ("past perfect passive uses had been + past participle", "past perfect কৰ্মবাচ্যত had been + past participle"),
    "voice_future_simple": ("simple future passive uses will be + past participle", "simple future কৰ্মবাচ্যত will be + past participle"),
    "voice_modal_can": ("a modal passive uses can be + past participle", "modal কৰ্মবাচ্যত can be + past participle"),
    "voice_modal_must": ("a modal passive uses must be + past participle", "modal কৰ্মবাচ্যত must be + past participle"),
    "voice_interrogative_yesno": ("a yes/no passive question puts the auxiliary before the subject", "yes/no কৰ্মবাচ্য প্ৰশ্নত auxiliary কৰ্তাৰ আগত যায়"),
    "voice_wh_question": ("a wh-passive question keeps the wh-word and puts the auxiliary before the subject", "wh-কৰ্মবাচ্য প্ৰশ্নত wh-শব্দ ৰাখি auxiliary কৰ্তাৰ আগত দিয়া হয়"),
    "voice_imperative": ("an imperative passive uses Let + object + be + past participle", "অনুজ্ঞাসূচক কৰ্মবাচ্যত Let + object + be + past participle"),
    "voice_imperative_negative": ("a negative imperative passive uses Let + object + not be + past participle", "নঞৰ্থক অনুজ্ঞাসূচক কৰ্মবাচ্যত Let + object + not be + past participle"),
    "voice_double_object": ("with a double object, the person is usually made the passive subject", "দুটা object থকা বাক্যত সাধাৰণতে ব্যক্তি কৰ্মবাচ্যৰ কৰ্তা হয়"),
    "voice_infinitive": ("the infinitive stays after the passive verb", "কৰ্মবাচ্য ক্ৰিয়াৰ পিছত infinitive ৰাখিব লাগে"),
    "voice_gerund": ("an active gerund becomes being + past participle", "active gerund, being + past participle হয়"),
    "voice_phrasal": ("the particle stays with the phrasal verb in the passive", "কৰ্মবাচ্যত phrasal verb ৰ particle লগত থাকে"),
    "voice_agent_omitted": ("the agent is omitted when it is unknown or unimportant", "কৰ্তা অজ্ঞাত বা অপ্ৰাসংগিক হ'লে agent বাদ দিয়া হয়"),
    "voice_active_from_passive": ("the passive subject becomes the active object and the agent becomes the subject", "কৰ্মবাচ্যৰ কৰ্তা active ৰ object আৰু agent active ৰ subject হয়"),
    "voice_reporting": ("reporting passives use is/are said, believed or thought + to-infinitive", "reporting passive ত is/are said, believed, thought + to-infinitive ব্যৱহাৰ হয়"),
}

DATA = {
    "voice_present_simple": [
        ("She writes a letter.", "A letter is written by her.", "is", "written", "write", "her"),
        ("He cleans the room.", "The room is cleaned by him.", "is", "cleaned", "clean", "him"),
        ("They grow rice.", "Rice is grown by them.", "is", "grown", "grow", "them"),
        ("The teacher teaches us.", "We are taught by the teacher.", "are", "taught", "teach", "the teacher"),
        ("She sings a song.", "A song is sung by her.", "is", "sung", "sing", "her"),
        ("He sells vegetables.", "Vegetables are sold by him.", "are", "sold", "sell", "him"),
    ],
    "voice_past_simple": [
        ("The boy broke the window.", "The window was broken by the boy.", "was", "broken", "break", "the boy"),
        ("She wrote a letter.", "A letter was written by her.", "was", "written", "write", "her"),
        ("They built the bridge.", "The bridge was built by them.", "was", "built", "build", "them"),
        ("He ate the mango.", "The mango was eaten by him.", "was", "eaten", "eat", "him"),
        ("She cleaned the room.", "The room was cleaned by her.", "was", "cleaned", "clean", "her"),
        ("The teacher praised him.", "He was praised by the teacher.", "was", "praised", "praise", "the teacher"),
    ],
    "voice_present_continuous": [
        ("She is writing a letter.", "A letter is being written by her.", "is being", "written", "write", "her"),
        ("They are playing football.", "Football is being played by them.", "is being", "played", "play", "them"),
        ("He is cleaning the room.", "The room is being cleaned by him.", "is being", "cleaned", "clean", "him"),
        ("She is cooking dinner.", "Dinner is being cooked by her.", "is being", "cooked", "cook", "her"),
        ("The workers are building the road.", "The road is being built by the workers.", "is being", "built", "build", "the workers"),
        ("He is repairing the car.", "The car is being repaired by him.", "is being", "repaired", "repair", "him"),
    ],
    "voice_past_continuous": [
        ("She was writing a letter.", "A letter was being written by her.", "was being", "written", "write", "her"),
        ("They were playing football.", "Football was being played by them.", "was being", "played", "play", "them"),
        ("He was repairing the car.", "The car was being repaired by him.", "was being", "repaired", "repair", "him"),
        ("She was cooking dinner.", "Dinner was being cooked by her.", "was being", "cooked", "cook", "her"),
        ("The workers were building the road.", "The road was being built by the workers.", "was being", "built", "build", "the workers"),
        ("He was cleaning the room.", "The room was being cleaned by him.", "was being", "cleaned", "clean", "him"),
    ],
    "voice_present_perfect": [
        ("She has written a letter.", "A letter has been written by her.", "has been", "written", "write", "her"),
        ("They have completed the work.", "The work has been completed by them.", "has been", "completed", "complete", "them"),
        ("He has broken the glass.", "The glass has been broken by him.", "has been", "broken", "break", "him"),
        ("She has cooked dinner.", "Dinner has been cooked by her.", "has been", "cooked", "cook", "her"),
        ("The workers have built the bridge.", "The bridge has been built by the workers.", "has been", "built", "build", "the workers"),
        ("He has repaired the car.", "The car has been repaired by him.", "has been", "repaired", "repair", "him"),
    ],
    "voice_past_perfect": [
        ("She had written a letter.", "A letter had been written by her.", "had been", "written", "write", "her"),
        ("They had completed the work.", "The work had been completed by them.", "had been", "completed", "complete", "them"),
        ("He had broken the glass.", "The glass had been broken by him.", "had been", "broken", "break", "him"),
        ("She had cooked dinner.", "Dinner had been cooked by her.", "had been", "cooked", "cook", "her"),
        ("The workers had built the bridge.", "The bridge had been built by the workers.", "had been", "built", "build", "the workers"),
        ("He had repaired the car.", "The car had been repaired by him.", "had been", "repaired", "repair", "him"),
    ],
    "voice_future_simple": [
        ("She will write a letter.", "A letter will be written by her.", "will be", "written", "write", "her"),
        ("They will complete the work.", "The work will be completed by them.", "will be", "completed", "complete", "them"),
        ("He will break the glass.", "The glass will be broken by him.", "will be", "broken", "break", "him"),
        ("She will cook dinner.", "Dinner will be cooked by her.", "will be", "cooked", "cook", "her"),
        ("The workers will build the bridge.", "The bridge will be built by the workers.", "will be", "built", "build", "the workers"),
        ("He will repair the car.", "The car will be repaired by him.", "will be", "repaired", "repair", "him"),
    ],
    "voice_modal_can": [
        ("She can solve the problem.", "The problem can be solved by her.", "can be", "solved", "solve", "her"),
        ("He can drive the car.", "The car can be driven by him.", "can be", "driven", "drive", "him"),
        ("They can finish the work.", "The work can be finished by them.", "can be", "finished", "finish", "them"),
        ("She can speak English.", "English can be spoken by her.", "can be", "spoken", "speak", "her"),
        ("He can repair the radio.", "The radio can be repaired by him.", "can be", "repaired", "repair", "him"),
        ("They can grow rice here.", "Rice can be grown here by them.", "can be", "grown", "grow", "them"),
    ],
    "voice_modal_must": [
        ("You must follow the rules.", "The rules must be followed by you.", "must be", "followed", "follow", "you"),
        ("She must write the report.", "The report must be written by her.", "must be", "written", "write", "her"),
        ("He must clean the room.", "The room must be cleaned by him.", "must be", "cleaned", "clean", "him"),
        ("They must complete the work.", "The work must be completed by them.", "must be", "completed", "complete", "them"),
        ("We must protect nature.", "Nature must be protected by us.", "must be", "protected", "protect", "us"),
        ("She must return the book.", "The book must be returned by her.", "must be", "returned", "return", "her"),
    ],
    "voice_interrogative_yesno": [
        ("Did she write the letter?", "Was the letter written by her?", "Was", "written", "write", "her"),
        ("Does he clean the room?", "Is the room cleaned by him?", "Is", "cleaned", "clean", "him"),
        ("Have they completed the work?", "Has the work been completed by them?", "Has", "completed", "complete", "them"),
        ("Will she cook dinner?", "Will dinner be cooked by her?", "Will", "cooked", "cook", "her"),
        ("Can he solve the problem?", "Can the problem be solved by him?", "Can", "solved", "solve", "him"),
        ("Did they build the bridge?", "Was the bridge built by them?", "Was", "built", "build", "them"),
    ],
    "voice_wh_question": [
        ("Who broke the window?", "By whom was the window broken?", "was", "broken", "break", ""),
        ("What did she write?", "What was written by her?", "was", "written", "write", "her"),
        ("Where did they build the bridge?", "Where was the bridge built by them?", "was", "built", "build", "them"),
        ("When did he clean the room?", "When was the room cleaned by him?", "was", "cleaned", "clean", "him"),
        ("Why did she cook dinner?", "Why was dinner cooked by her?", "was", "cooked", "cook", "her"),
        ("How did they solve the problem?", "How was the problem solved by them?", "was", "solved", "solve", "them"),
    ],
    "voice_imperative": [
        ("Close the door.", "Let the door be closed.", "be", "closed", "close", ""),
        ("Open the window.", "Let the window be opened.", "be", "opened", "open", ""),
        ("Clean the room.", "Let the room be cleaned.", "be", "cleaned", "clean", ""),
        ("Write the letter.", "Let the letter be written.", "be", "written", "write", ""),
        ("Post the letter.", "Let the letter be posted.", "be", "posted", "post", ""),
        ("Turn off the light.", "Let the light be turned off.", "be", "turned", "turn", ""),
    ],
    "voice_imperative_negative": [
        ("Do not open the door.", "Let the door not be opened.", "be", "opened", "open", ""),
        ("Do not touch the wire.", "Let the wire not be touched.", "be", "touched", "touch", ""),
        ("Do not waste water.", "Let water not be wasted.", "be", "wasted", "waste", ""),
        ("Do not break the glass.", "Let the glass not be broken.", "be", "broken", "break", ""),
        ("Do not disturb the class.", "Let the class not be disturbed.", "be", "disturbed", "disturb", ""),
        ("Do not close the window.", "Let the window not be closed.", "be", "closed", "close", ""),
    ],
    "voice_double_object": [
        ("She gave me a book.", "I was given a book by her.", "was", "given", "give", "her"),
        ("He sent her a letter.", "She was sent a letter by him.", "was", "sent", "send", "him"),
        ("They offered him a job.", "He was offered a job by them.", "was", "offered", "offer", "them"),
        ("She told us a story.", "We were told a story by her.", "were", "told", "tell", "her"),
        ("He gave them money.", "They were given money by him.", "were", "given", "give", "him"),
        ("She showed me the picture.", "I was shown the picture by her.", "was", "shown", "show", "her"),
    ],
    "voice_infinitive": [
        ("They expect him to win the match.", "He is expected to win the match.", "is", "expected", "expect", ""),
        ("People believe her to be honest.", "She is believed to be honest.", "is", "believed", "believe", ""),
        ("They asked me to wait.", "I was asked to wait.", "was", "asked", "ask", ""),
        ("The teacher told him to leave.", "He was told to leave.", "was", "told", "tell", ""),
        ("They advised us to study.", "We were advised to study.", "were", "advised", "advise", ""),
        ("The doctor asked her to rest.", "She was asked to rest.", "was", "asked", "ask", ""),
    ],
    "voice_gerund": [
        ("I remember them helping me.", "I remember being helped by them.", "being", "helped", "help", "them"),
        ("She likes people praising her.", "She likes being praised.", "being", "praised", "praise", ""),
        ("He avoids people disturbing him.", "He avoids being disturbed.", "being", "disturbed", "disturb", ""),
        ("They enjoy people serving them.", "They enjoy being served.", "being", "served", "serve", ""),
        ("I do not like people telling me lies.", "I do not like being told lies.", "being", "told", "tell", ""),
        ("She hates people ignoring her.", "She hates being ignored.", "being", "ignored", "ignore", ""),
    ],
    "voice_phrasal": [
        ("They look after the children.", "The children are looked after by them.", "are", "looked", "look", "them"),
        ("She turned down the offer.", "The offer was turned down by her.", "was", "turned", "turn", "her"),
        ("He put off the meeting.", "The meeting was put off by him.", "was", "put", "put", "him"),
        ("They called off the strike.", "The strike was called off by them.", "was", "called", "call", "them"),
        ("She paid back the loan.", "The loan was paid back by her.", "was", "paid", "pay", "her"),
        ("He took over the company.", "The company was taken over by him.", "was", "taken", "take", "him"),
    ],
    "voice_agent_omitted": [
        ("Someone stole my bag.", "My bag was stolen.", "was", "stolen", "steal", ""),
        ("People speak English here.", "English is spoken here.", "is", "spoken", "speak", ""),
        ("They built this temple in 1900.", "This temple was built in 1900.", "was", "built", "build", ""),
        ("Someone has broken the window.", "The window has been broken.", "has been", "broken", "break", ""),
        ("They are repairing the road.", "The road is being repaired.", "is being", "repaired", "repair", ""),
        ("People grow tea in Assam.", "Tea is grown in Assam.", "is", "grown", "grow", ""),
    ],
    "voice_active_from_passive": [
        ("The letter was written by her.", "She wrote the letter."),
        ("The room is cleaned by him.", "He cleans the room."),
        ("The bridge was built by them.", "They built the bridge."),
        ("Dinner has been cooked by her.", "She has cooked dinner."),
        ("The car will be repaired by him.", "He will repair the car."),
        ("The problem can be solved by her.", "She can solve the problem."),
    ],
    "voice_reporting": [
        ("People say that he is honest.", "He is said to be honest.", "is", "said", "say", ""),
        ("People believe that she works hard.", "She is believed to work hard.", "is", "believed", "believe", ""),
        ("They report that the thief was caught.", "The thief is reported to have been caught.", "is", "reported", "report", ""),
        ("People think that he lives in Delhi.", "He is thought to live in Delhi.", "is", "thought", "think", ""),
        ("They say that the team won the match.", "The team is said to have won the match.", "is", "said", "say", ""),
        ("People know that she sings well.", "She is known to sing well.", "is", "known", "know", ""),
    ],
}

SWAPS = [
    (" is being ", " was being "), (" was being ", " is being "),
    (" has been ", " had been "), (" had been ", " has been "),
    (" is ", " was "), (" are ", " were "), (" was ", " is "), (" were ", " are "),
    (" will be ", " would be "), (" can be ", " could be "), (" must be ", " might be "),
    (" being ", " been "), (" been ", " being "), (" be ", " been "),
    ("Was ", "Is "), ("Is ", "Was "), ("Has ", "Have "), ("Have ", "Has "),
    ("Can ", "Could "), ("Will ", "Would "),
]


def make_wrongs(correct, part, base, agent):
    out = []
    for a, b in SWAPS:
        if a in correct:
            c = correct.replace(a, b, 1)
            if c != correct and c not in out:
                out.append(c)
        if len(out) == 3:
            return out
    if part in correct:
        c = correct.replace(part, base, 1)
        if c != correct and c not in out:
            out.append(c)
    if agent and " by " + agent in correct:
        out.append(correct.replace(" by " + agent, " with " + agent, 1))
    if " not be " in correct:
        out.append(correct.replace(" not be ", " be not ", 1))
    for c in (
        correct.replace("Let ", "Let not ", 1),
        correct.replace(" to ", " to be ", 1),
        correct.replace("By whom was", "By whom", 1),
        correct.replace(" being ", " be ", 1),
        correct.replace(" being ", " been being ", 1),
        correct.replace(" was the ", " the was ", 1),
        correct.replace(" is the ", " the is ", 1),
        correct.replace(" was ", " has ", 1),
        correct.replace(" is ", " has ", 1),
    ):
        if len(out) == 3:
            break
        if c != correct and c not in out:
            out.append(c)
    if len(out) < 3:
        raise ValueError(f"cannot build wrongs for {correct!r}: {out}")
    return out[:3]


ACTIVE_WRONG = {
    "She wrote the letter.": ["Her wrote the letter.", "She was written the letter.", "The letter wrote her."],
    "He cleans the room.": ["Him cleans the room.", "He is cleaned the room.", "The room cleans him."],
    "They built the bridge.": ["Them built the bridge.", "They were built the bridge.", "The bridge built them."],
    "She has cooked dinner.": ["Her has cooked dinner.", "She has been cooked dinner.", "Dinner has cooked her."],
    "He will repair the car.": ["Him will repair the car.", "He will be repaired the car.", "The car will repair him."],
    "She can solve the problem.": ["Her can solve the problem.", "She can be solved the problem.", "The problem can solve her."],
}

rows = []
for kind, items in DATA.items():
    label_en, label_as = LABEL[kind]
    for item in items:
        if kind == "voice_active_from_passive":
            passive_input, correct_s = item
            q_en = f'Choose the active voice of: "{passive_input}"'
            q_as = f'সক্ৰিয় বাচ্য বাছনি কৰা: "{passive_input}"'
            wrongs = ACTIVE_WRONG[correct_s]
            exp_en = f'In the passive, "{passive_input}" has the agent at the end. Moving it to the subject gives "{correct_s}".'
            exp_as = f'কৰ্মবাচ্য "{passive_input}" ত agent শেষত আছে। তাক কৰ্তা কৰিলে "{correct_s}" হয়।'
        else:
            active, correct_s, aux, part, base, agent = item
            q_en = f'Choose the passive voice of: "{active}"'
            q_as = f'কৰ্মবাচ্য বাছনি কৰা: "{active}"'
            wrongs = make_wrongs(correct_s, part, base, agent)
            exp_en = f'Here the {label_en}, so "{correct_s}" is correct.'
            exp_as = f'ইয়াত {label_as}, সেয়ে "{correct_s}" শুদ্ধ।'
        add(rows, q_en, q_as, opt(correct_s), [opt(w) for w in wrongs],
            exp_en, exp_as, kind, {"answer": correct_s})

write_bank("active-passive-voice", rows)

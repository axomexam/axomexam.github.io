#!/usr/bin/env python3
"""Build the hard 120-item tenses bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

LABEL = {
    "tense_present_simple": ("simple present for a habitual action", "নিত্য কাৰ্যৰ বাবে simple present"),
    "tense_present_continuous": ("present continuous for an action happening now", "এতিয়া চলি থকা কাৰ্যৰ বাবে present continuous"),
    "tense_present_perfect": ("present perfect for a completed action with present relevance", "বৰ্তমানৰ সৈতে সম্পৰ্ক থকা সম্পূৰ্ণ কাৰ্যৰ বাবে present perfect"),
    "tense_present_perfect_cont": ("present perfect continuous for an action continuing from the past", "অতীতৰ পৰা চলি থকা কাৰ্যৰ বাবে present perfect continuous"),
    "tense_past_simple": ("simple past for a finished past action", "অতীতত সম্পূৰ্ণ হোৱা কাৰ্যৰ বাবে simple past"),
    "tense_past_continuous": ("past continuous for an action in progress in the past", "অতীতত চলি থকা কাৰ্যৰ বাবে past continuous"),
    "tense_past_perfect": ("past perfect for the earlier of two past actions", "দুটা অতীত কাৰ্যৰ আগৰটোৰ বাবে past perfect"),
    "tense_past_perfect_cont": ("past perfect continuous for a past action continuing up to another past point", "অতীতৰ আন এটা বিন্দুলৈ চলি থকা কাৰ্যৰ বাবে past perfect continuous"),
    "tense_future_simple": ("simple future for a future action", "ভৱিষ্যতৰ কাৰ্যৰ বাবে simple future"),
    "tense_future_continuous": ("future continuous for an action in progress at a future time", "ভৱিষ্যতৰ এটা সময়ত চলি থকা কাৰ্যৰ বাবে future continuous"),
    "tense_future_perfect": ("future perfect for an action completed before a future time", "ভৱিষ্যতৰ এটা সময়ৰ আগতে সম্পূৰ্ণ হোৱা কাৰ্যৰ বাবে future perfect"),
    "tense_future_perfect_cont": ("future perfect continuous for duration up to a future time", "ভৱিষ্যতৰ এটা সময়লৈকে চলি থকা সময়ৰ বাবে future perfect continuous"),
    "tense_conditional_1": ("first conditional for a real future possibility", "বাস্তৱ ভৱিষ্যত সম্ভাৱনাৰ বাবে first conditional"),
    "tense_conditional_2": ("second conditional for an unreal present condition", "অবাস্তৱ বৰ্তমান অৱস্থাৰ বাবে second conditional"),
    "tense_conditional_3": ("third conditional for an unreal past condition", "অবাস্তৱ অতীত অৱস্থাৰ বাবে third conditional"),
    "tense_time_clause_future": ("present simple in a future time clause", "ভৱিষ্যতৰ সময়-উপবাক্যত present simple"),
    "tense_stative": ("simple present because stative verbs are not normally continuous", "stative ক্ৰিয়া সাধাৰণতে continuous নহয়, সেয়ে simple present"),
    "tense_passive_present": ("present simple passive", "present simple কৰ্মবাচ্য"),
    "tense_passive_past": ("past simple passive", "past simple কৰ্মবাচ্য"),
    "tense_reported": ("past tense in reported speech after a past reporting verb", "অতীতৰ reporting verb ৰ পিছত reported speech ত অতীত কাল"),
}

DATA = {
    "tense_present_simple": [
        ("She ___ to school every day.", "goes", ["go", "went", "is going"]),
        ("He ___ football on Sundays.", "plays", ["play", "played", "is playing"]),
        ("My mother ___ delicious food.", "cooks", ["cook", "cooked", "is cooking"]),
        ("The teacher ___ us grammar.", "teaches", ["teach", "taught", "is teaching"]),
        ("Rina ___ hard for her exams.", "studies", ["study", "studied", "is studying"]),
        ("My father ___ in a bank.", "works", ["work", "worked", "is working"]),
    ],
    "tense_present_continuous": [
        ("She ___ a book now.", "is reading", ["reads", "read", "has read"]),
        ("The children ___ in the garden.", "are playing", ["play", "played", "have played"]),
        ("I ___ a letter at the moment.", "am writing", ["write", "wrote", "have written"]),
        ("Mother ___ dinner in the kitchen.", "is cooking", ["cooks", "cooked", "has cooked"]),
        ("They ___ for the bus now.", "are waiting", ["wait", "waited", "have waited"]),
        ("It ___ heavily outside.", "is raining", ["rains", "rained", "has rained"]),
    ],
    "tense_present_perfect": [
        ("She ___ her homework already.", "has finished", ["finished", "finishes", "is finishing"]),
        ("They ___ the project on time.", "have completed", ["completed", "complete", "are completing"]),
        ("He ___ his lunch already.", "has eaten", ["ate", "eats", "is eating"]),
        ("We ___ that film before.", "have seen", ["saw", "see", "are seeing"]),
        ("Someone ___ the window.", "has broken", ["broke", "breaks", "is breaking"]),
        ("I ___ a new laptop.", "have bought", ["bought", "buy", "am buying"]),
    ],
    "tense_present_perfect_cont": [
        ("She ___ here since 2020.", "has been working", ["works", "worked", "is working"]),
        ("They ___ for two hours.", "have been waiting", ["wait", "waited", "are waiting"]),
        ("He ___ medicine for five years.", "has been studying", ["studies", "studied", "is studying"]),
        ("We ___ in this house since childhood.", "have been living", ["live", "lived", "are living"]),
        ("It ___ since morning.", "has been raining", ["rains", "rained", "is raining"]),
        ("The children ___ since four o'clock.", "have been playing", ["play", "played", "are playing"]),
    ],
    "tense_past_simple": [
        ("We ___ the museum yesterday.", "visited", ["visit", "have visited", "are visiting"]),
        ("She ___ a long letter last night.", "wrote", ["writes", "has written", "is writing"]),
        ("He ___ rice for dinner.", "ate", ["eats", "has eaten", "is eating"]),
        ("They ___ to Delhi last week.", "went", ["go", "have gone", "are going"]),
        ("I ___ a new pen yesterday.", "bought", ["buy", "have bought", "am buying"]),
        ("We ___ a rainbow after the rain.", "saw", ["see", "have seen", "are seeing"]),
    ],
    "tense_past_continuous": [
        ("I ___ when the phone rang.", "was reading", ["read", "have read", "am reading"]),
        ("The boys ___ football at five.", "were playing", ["play", "have played", "are playing"]),
        ("She ___ dinner when we arrived.", "was cooking", ["cooks", "has cooked", "is cooking"]),
        ("They ___ outside the hall.", "were waiting", ["wait", "have waited", "are waiting"]),
        ("It ___ when we left home.", "was raining", ["rains", "has rained", "is raining"]),
        ("We ___ in the library at noon.", "were studying", ["study", "have studied", "are studying"]),
    ],
    "tense_past_perfect": [
        ("They ___ before the train arrived.", "had left", ["left", "have left", "leave"]),
        ("She ___ the work before noon.", "had finished", ["finished", "has finished", "finishes"]),
        ("He ___ dinner before the guests came.", "had eaten", ["ate", "has eaten", "eats"]),
        ("We ___ the film before that day.", "had seen", ["saw", "have seen", "see"]),
        ("She ___ home before the storm began.", "had gone", ["went", "has gone", "goes"]),
        ("He ___ the letter before the post office closed.", "had written", ["wrote", "has written", "writes"]),
    ],
    "tense_past_perfect_cont": [
        ("He ___ for two hours when she came.", "had been studying", ["studied", "has been studying", "studies"]),
        ("They ___ since morning before the bus came.", "had been waiting", ["waited", "have been waiting", "wait"]),
        ("She ___ in that office for a year before she resigned.", "had been working", ["worked", "has been working", "works"]),
        ("We ___ there for a decade before we moved.", "had been living", ["lived", "have been living", "live"]),
        ("It ___ for three days before the flood.", "had been raining", ["rained", "has been raining", "rains"]),
        ("The children ___ since noon before it got dark.", "had been playing", ["played", "have been playing", "play"]),
    ],
    "tense_future_simple": [
        ("I ___ you tomorrow.", "will call", ["called", "call", "am calling"]),
        ("We ___ the museum next week.", "will visit", ["visited", "visit", "are visiting"]),
        ("She ___ a letter to her friend.", "will write", ["wrote", "writes", "is writing"]),
        ("They ___ us with the project.", "will help", ["helped", "help", "are helping"]),
        ("He ___ a new car next month.", "will buy", ["bought", "buys", "is buying"]),
        ("We ___ them at the station.", "will meet", ["met", "meet", "are meeting"]),
    ],
    "tense_future_continuous": [
        ("At 8 p.m. they ___ dinner.", "will be having", ["have", "had", "are having"]),
        ("This time tomorrow I ___ for the exam.", "will be preparing", ["prepare", "prepared", "am preparing"]),
        ("At noon she ___ in the garden.", "will be working", ["works", "worked", "is working"]),
        ("They ___ for us when we arrive.", "will be waiting", ["wait", "waited", "are waiting"]),
        ("He ___ the car at this time tomorrow.", "will be driving", ["drives", "drove", "is driving"]),
        ("We ___ cricket at 4 p.m. tomorrow.", "will be playing", ["play", "played", "are playing"]),
    ],
    "tense_future_perfect": [
        ("By next June, she ___ the course.", "will have completed", ["completed", "has completed", "will complete"]),
        ("By 2030, they ___ the bridge.", "will have built", ["built", "have built", "will build"]),
        ("He ___ the report before the meeting.", "will have finished", ["finished", "has finished", "will finish"]),
        ("By evening, we ___ the whole house.", "will have cleaned", ["cleaned", "have cleaned", "will clean"]),
        ("She ___ the book before the exam.", "will have read", ["read", "has read", "will read"]),
        ("By Friday, they ___ the work.", "will have done", ["did", "have done", "will do"]),
    ],
    "tense_future_perfect_cont": [
        ("By 2027, he ___ here for ten years.", "will have been working", ["worked", "has been working", "will work"]),
        ("By next month, they ___ for six months.", "will have been waiting", ["waited", "have been waiting", "will wait"]),
        ("By June, she ___ medicine for five years.", "will have been studying", ["studied", "has been studying", "will study"]),
        ("In May, we ___ here for a year.", "will have been living", ["lived", "have been living", "will live"]),
        ("By noon, it ___ for six hours.", "will have been raining", ["rained", "has been raining", "will rain"]),
        ("By 5 p.m., they ___ for three hours.", "will have been playing", ["played", "have been playing", "will play"]),
    ],
    "tense_conditional_1": [
        ("If it rains, we ___ at home.", "will stay", ["stayed", "would stay", "had stayed"]),
        ("If you work hard, you ___ the exam.", "will pass", ["passed", "would pass", "had passed"]),
        ("If she runs fast, she ___ the bus.", "will catch", ["caught", "would catch", "had caught"]),
        ("If they call, I ___ them the news.", "will tell", ["told", "would tell", "had told"]),
        ("If he studies, he ___ good marks.", "will get", ["got", "would get", "had got"]),
        ("If we leave now, we ___ the train.", "will catch", ["caught", "would catch", "had caught"]),
    ],
    "tense_conditional_2": [
        ("If I were rich, I ___ a car.", "would buy", ["will buy", "bought", "buy"]),
        ("If she had time, she ___ us.", "would help", ["will help", "helped", "helps"]),
        ("If they lived here, they ___ every day.", "would come", ["will come", "came", "come"]),
        ("If he knew the answer, he ___ it.", "would tell", ["will tell", "told", "tells"]),
        ("If I were you, I ___ the offer.", "would accept", ["will accept", "accepted", "accept"]),
        ("If we had a car, we ___ to the hills.", "would drive", ["will drive", "drove", "drive"]),
    ],
    "tense_conditional_3": [
        ("If she had studied, she ___ the exam.", "would have passed", ["passed", "passes", "will pass"]),
        ("If they had left early, they ___ the bus.", "would have caught", ["caught", "catch", "will catch"]),
        ("If he had known, he ___ us.", "would have told", ["told", "tells", "will tell"]),
        ("If we had saved money, we ___ a house.", "would have bought", ["bought", "buy", "will buy"]),
        ("If you had practised, you ___ the match.", "would have won", ["won", "win", "will win"]),
        ("If she had called, I ___ her.", "would have helped", ["helped", "help", "will help"]),
    ],
    "tense_time_clause_future": [
        ("When he ___, we will start.", "arrives", ["will arrive", "arrived", "is arriving"]),
        ("Before she ___, she will call us.", "leaves", ["will leave", "left", "is leaving"]),
        ("After you ___ the work, you can go.", "finish", ["will finish", "finished", "are finishing"]),
        ("We will wait until the rain ___.", "stops", ["will stop", "stopped", "is stopping"]),
        ("As soon as he ___, tell me.", "returns", ["will return", "returned", "is returning"]),
        ("I will call you when I ___ home.", "reach", ["will reach", "reached", "am reaching"]),
    ],
    "tense_stative": [
        ("She ___ the answer.", "knows", ["is knowing", "knew", "has known"]),
        ("He ___ two cars.", "owns", ["is owning", "owned", "has owned"]),
        ("I ___ your point.", "understand", ["am understanding", "understood", "have understood"]),
        ("They ___ in honesty.", "believe", ["are believing", "believed", "have believed"]),
        ("She ___ a new dress.", "wants", ["is wanting", "wanted", "has wanted"]),
        ("He ___ tea to coffee.", "prefers", ["is preferring", "preferred", "has preferred"]),
    ],
    "tense_passive_present": [
        ("The letter ___ by him.", "is written", ["writes", "wrote", "has written"]),
        ("These toys ___ in Assam.", "are made", ["make", "made", "have made"]),
        ("English ___ in many countries.", "is spoken", ["speaks", "spoke", "has spoken"]),
        ("Rice ___ in the fields.", "is grown", ["grows", "grew", "has grown"]),
        ("The rooms ___ every morning.", "are cleaned", ["clean", "cleaned", "have cleaned"]),
        ("We ___ grammar by the teacher.", "are taught", ["teach", "taught", "have taught"]),
    ],
    "tense_passive_past": [
        ("The house ___ in 1990.", "was built", ["built", "is built", "has built"]),
        ("The guests ___ to dinner.", "were invited", ["invited", "are invited", "have invited"]),
        ("The letter ___ yesterday.", "was written", ["wrote", "is written", "has written"]),
        ("These trees ___ last year.", "were planted", ["planted", "are planted", "have planted"]),
        ("America ___ in 1492.", "was discovered", ["discovered", "is discovered", "has discovered"]),
        ("The thieves ___ last night.", "were arrested", ["arrested", "are arrested", "have arrested"]),
    ],
    "tense_reported": [
        ("He said that he ___ tired.", "was", ["is", "has been", "will be"]),
        ("She said that she ___ a car.", "had", ["has", "is having", "will have"]),
        ("They said that they ___ come.", "would", ["will", "have", "are"]),
        ("He said that he ___ swim.", "could", ["can", "has", "is"]),
        ("She said that she ___ waiting.", "had been", ["has been", "is", "will be"]),
        ("He said that he ___ the next day.", "would come", ["will come", "came", "comes"]),
    ],
}

rows = []
for kind, items in DATA.items():
    label_en, label_as = LABEL[kind]
    for sentence, correct, wrongs in items:
        q_en = f'Select the correct verb form: "{sentence}"'
        q_as = f'শুদ্ধ ক্ৰিয়া ৰূপ বাছনি কৰা: "{sentence}"'
        exp_en = f'The sentence needs the {label_en}, so "{correct}" is correct.'
        exp_as = f'বাক্যটোত {label_as} লাগে, সেয়ে "{correct}" শুদ্ধ।'
        add(rows, q_en, q_as, opt(correct), [opt(w) for w in wrongs],
            exp_en, exp_as, kind, {"answer": correct})

write_bank("tenses", rows)

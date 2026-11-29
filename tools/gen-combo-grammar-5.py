#!/usr/bin/env python3
"""Build 150-item banks for the five remaining Assam Police Combo grammar topics."""

import json
import os
import re
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar")
DHS_NARRATION = os.path.join(ROOT, "data", "exams", "dhs-dme-technical", "general-english", "grammar", "narration", "question-001.json")

TOPICS = {
    "articles": {
        "src": "articles",
        "old_prefix": "Choose the correct article: ",
        "new_prefix": "Fill in the blank with the correct article: ",
        "as_prefix": "শুদ্ধ article বাছনি কৰা: ",
        "fallback": ["a", "an", "the", "no article"],
    },
    "tenses": {
        "src": "tenses",
        "old_prefix": "Choose the correct verb form: ",
        "new_prefix": "Select the correct verb form: ",
        "as_prefix": "শুদ্ধ ক্ৰিয়া ৰূপ বাছনি কৰা: ",
        "fallback": ["go", "went", "gone", "going", "goes"],
    },
    "subject-verb-agreement": {
        "src": "agreement",
        "old_prefix": "Choose the correct verb: ",
        "new_prefix": "Select the correct verb: ",
        "as_prefix": "শুদ্ধ ক্ৰিয়া বাছনি কৰা: ",
        "fallback": ["is", "are", "was", "were", "has", "have"],
    },
    "active-passive-voice": {
        "src": "voice",
        "old_prefix": "Change into passive voice: ",
        "new_prefix": "Rewrite in the passive voice: ",
        "as_prefix": "কৰ্মবাচ্যলৈ সলনি কৰা: ",
        "fallback": [],
    },
    "direct-indirect-speech": {
        "src": None,
        "old_prefix": "Change into indirect speech: ",
        "new_prefix": "Rewrite in indirect speech: ",
        "as_prefix": "পৰোক্ষ উক্তিলৈ সলনি কৰা: ",
        "fallback": [],
    },
}


def norm(s):
    return re.sub(r"[^a-z0-9\u0980-\u09ff]+", "", str(s).lower())


def clean_exp(text):
    text = re.sub(r"[^.!?।]*\boption\s*[A-D]\b[^.!?।]*[.!?।]?", "", text, flags=re.I)
    text = re.sub(r"[^.!?।]*বিকল্প\s*[A-D][^.!?।]*[।.!?]?", "", text)
    return re.sub(r"\s+", " ", text).strip()


def content_key(stem, prefix):
    text = stem.split(":", 1)[1] if ":" in stem else stem
    return norm(text)


def exec_rows(module):
    src = open(os.path.join(ROOT, "tools", f"gen-grammar-{module}.py"), encoding="utf-8").read()
    head = src.split("append(LEAF, rows)")[0]
    ns = {}
    exec(head, ns)
    return ns["rows"]


PLURAL_PASSIVE = ("the clothes", "the plants")


def plural_passive(s):
    s = s.replace(" has been ", " have been ")
    s = s.replace(" is being ", " are being ")
    s = s.replace(" is ", " are ")
    s = s.replace(" was being ", " were being ")
    s = s.replace(" was ", " were ")
    return s


def row_from_q(q):
    opts = q["options"]
    c = q["correct"]
    return {
        "stem": q["q"]["en"],
        "stem_as": q["q"]["as"],
        "correct": (opts[c]["en"], opts[c]["as"]),
        "dists": [(o["en"], o["as"]) for i, o in enumerate(opts) if i != c],
        "exp_en": q["explanation"]["en"],
        "exp_as": q["explanation"]["as"],
    }


NARR_REASON = {
    "assertive": ("In indirect speech 'that' is added and the present tense shifts to the past.",
                  "পৰোক্ষ উক্তিত 'that' যোগ হয় আৰু বৰ্তমান কাল অতীত কাললৈ সলনি হয়।"),
    "interrogative": ("Yes/no questions take 'if/whether'; wh-questions keep the wh-word and use statement order.",
                      "হয়/নহয় প্ৰশ্নত 'if/whether' আৰু wh-প্ৰশ্নত wh-শব্দ ৰাখি বাক্যৰ ক্ৰম ব্যৱহাৰ হয়।"),
    "imperative": ("Imperatives become 'to + verb'; negatives become 'not to + verb'.",
                   "অনুজ্ঞাসূচক বাক্য 'to + ক্ৰিয়া' হয়; নঞৰ্থক হ'লে 'not to + ক্ৰিয়া' হয়।"),
    "exclamatory": ("Exclamations become statements with 'exclaimed that' and intensifiers such as 'very'.",
                    "বিস্ময়সূচক বাক্য 'exclaimed that' আৰু 'very' আদিৰ সৈতে বিবৃতিত পৰিণত হয়।"),
    "optative": ("Optative sentences take 'wished/prayed that ... might'.",
                 "প্ৰাৰ্থনাসূচক বাক্যত 'wished/prayed that ... might' ব্যৱহাৰ হয়।"),
    "universal": ("Universal truths keep their present tense in indirect speech.",
                  "সাৰ্বজনীন সত্যৰ কাল পৰোক্ষ উক্তিত সলনি নহয়।"),
}

NEW_NARRATION = [
    ("assertive", 'He said, "I am hungry."', "He said that he was hungry.",
     ["He said that he is hungry.", "He says that he was hungry.", "He said that I was hungry."]),
    ("assertive", 'She said, "I have a car."', "She said that she had a car.",
     ["She said that she has a car.", "She says that she had a car.", "She said that I had a car."]),
    ("assertive", 'He said, "I will help you."', "He said that he would help me.",
     ["He said that he will help me.", "He said that he would help you.", "He says that he would help me."]),
    ("assertive", 'She said, "I can solve it."', "She said that she could solve it.",
     ["She said that she can solve it.", "She says that she could solve it.", "She said that she could solve them."]),
    ("assertive", 'He said, "I saw the movie."', "He said that he had seen the movie.",
     ["He said that he saw the movie.", "He said that he has seen the movie.", "He says that he had seen the movie."]),
    ("interrogative", 'He said, "Where do you live?"', "He asked where I lived.",
     ["He asked where did I live.", "He said where I lived.", "He asked that where I lived."]),
    ("interrogative", 'She said, "What are you doing?"', "She asked what I was doing.",
     ["She asked what was I doing.", "She said what I was doing.", "She asked that what I was doing."]),
    ("interrogative", 'He said, "Are you ready?"', "He asked if I was ready.",
     ["He asked that I was ready.", "He asked if I am ready.", "He said if I was ready."]),
    ("interrogative", 'She said, "Did you finish the work?"', "She asked if I had finished the work.",
     ["She asked if I finished the work.", "She asked that I had finished the work.", "She said if I had finished the work."]),
    ("imperative", 'He said to me, "Close the window."', "He ordered me to close the window.",
     ["He ordered me that close the window.", "He said me to close the window.", "He ordered me to closing the window."]),
    ("imperative", 'She said to me, "Please help me."', "She requested me to help her.",
     ["She requested me that help her.", "She said me to help her.", "She requested me to helped her."]),
    ("imperative", 'He said to me, "Do not be late."', "He advised me not to be late.",
     ["He advised me do not be late.", "He said me not to be late.", "He advised me not to being late."]),
    ("imperative", 'She said to me, "Please sit down."', "She requested me to sit down.",
     ["She requested me that sit down.", "She said me to sit down.", "She requested me to sitting down."]),
    ("exclamatory", 'He said, "What a beautiful garden!"', "He exclaimed that it was a very beautiful garden.",
     ["He exclaimed that it is a very beautiful garden.", "He said that it was a very beautiful garden.",
      "He exclaimed what a beautiful garden."]),
    ("exclamatory", 'She said, "How clever you are!"', "She exclaimed that I was very clever.",
     ["She exclaimed that I am very clever.", "She said that I was very clever.", "She exclaimed that I were very clever."]),
    ("exclamatory", 'He said, "What a pity!"', "He exclaimed that it was a pity.",
     ["He exclaimed that it is a pity.", "He said that it was a pity.", "He exclaimed what a pity."]),
    ("exclamatory", 'She said, "How sad!"', "She exclaimed that it was very sad.",
     ["She exclaimed that it is very sad.", "She said that it was very sad.", "She exclaimed how sad."]),
    ("optative", 'He said, "May you succeed!"', "He wished that I might succeed.",
     ["He wished that I may succeed.", "He said that I might succeed.", "He prayed that I might succeeded."]),
    ("optative", 'She said, "May God bless you!"', "She prayed that God might bless me.",
     ["She prayed that God may bless me.", "She said that God might bless me.", "She prayed that God might blessed me."]),
    ("universal", 'He said, "The sun is a star."', "He said that the sun is a star.",
     ["He said that the sun was a star.", "He says that the sun is a star.", "He said if the sun is a star."]),
    ("universal", 'She said, "Water is essential for life."', "She said that water is essential for life.",
     ["She said that water was essential for life.", "She says that water is essential for life.",
      "She said if water is essential for life."]),
    ("assertive", 'She said, "I need your help."', "She said that she needed my help.",
     ["She said that she needs my help.", "She said that she needed your help.", "She says that she needed my help."]),
    ("assertive", 'He said, "I have lost my keys."', "He said that he had lost his keys.",
     ["He said that he has lost his keys.", "He said that he lost his keys.", "He says that he had lost his keys."]),
    ("assertive", 'He said, "I am reading a book."', "He said that he was reading a book.",
     ["He said that he is reading a book.", "He said that he read a book.", "He says that he was reading a book."]),
    ("assertive", 'She said, "I will call you tomorrow."', "She said that she would call me the next day.",
     ["She said that she will call me tomorrow.", "She said that she would call you the next day.",
      "She says that she would call me the next day."]),
    ("assertive", 'He said, "I can speak French."', "He said that he could speak French.",
     ["He said that he can speak French.", "He says that he could speak French.", "He said that he could spoke French."]),
    ("assertive", 'She said, "I have been waiting."', "She said that she had been waiting.",
     ["She said that she has been waiting.", "She said that she was waiting.", "She says that she had been waiting."]),
    ("assertive", 'He said, "I do not like coffee."', "He said that he did not like coffee.",
     ["He said that he does not like coffee.", "He says that he did not like coffee.", "He said that I did not like coffee."]),
    ("interrogative", 'She said, "Where is my bag?"', "She asked where her bag was.",
     ["She asked where was her bag.", "She said where her bag was.", "She asked that where her bag was."]),
    ("interrogative", 'He said, "Why are you late?"', "He asked why I was late.",
     ["He asked why was I late.", "He said why I was late.", "He asked that why I was late."]),
    ("interrogative", 'She said, "Have you seen the film?"', "She asked if I had seen the film.",
     ["She asked if I have seen the film.", "She asked that I had seen the film.", "She said if I had seen the film."]),
    ("interrogative", 'He said, "When will they arrive?"', "He asked when they would arrive.",
     ["He asked when will they arrive.", "He said when they would arrive.", "He asked that when they would arrive."]),
    ("imperative", 'She said to me, "Open the door."', "She ordered me to open the door.",
     ["She ordered me that open the door.", "She said me to open the door.", "She ordered me to opening the door."]),
    ("imperative", 'He said to me, "Please bring me water."', "He requested me to bring him water.",
     ["He requested me that bring him water.", "He said me to bring him water.", "He requested me to brought him water."]),
    ("imperative", 'She said to me, "Do not touch the wire."', "She advised me not to touch the wire.",
     ["She advised me do not touch the wire.", "She said me not to touch the wire.", "She advised me not to touching the wire."]),
    ("imperative", 'He said to me, "Please wait for me."', "He requested me to wait for him.",
     ["He requested me that wait for him.", "He said me to wait for him.", "He requested me to waiting for him."]),
    ("exclamatory", 'She said, "What a lovely dress!"', "She exclaimed that it was a very lovely dress.",
     ["She exclaimed that it is a very lovely dress.", "She said that it was a very lovely dress.",
      "She exclaimed what a lovely dress."]),
    ("exclamatory", 'He said, "How brave you are!"', "He exclaimed that I was very brave.",
     ["He exclaimed that I am very brave.", "He said that I was very brave.", "He exclaimed that I were very brave."]),
    ("exclamatory", 'She said, "What a terrible mistake!"', "She exclaimed that it was a terrible mistake.",
     ["She exclaimed that it is a terrible mistake.", "She said that it was a terrible mistake.",
      "She exclaimed what a terrible mistake."]),
    ("optative", 'He said, "May you be happy!"', "He wished that I might be happy.",
     ["He wished that I may be happy.", "He said that I might be happy.", "He prayed that I might been happy."]),
    ("optative", 'She said, "May God help us!"', "She prayed that God might help us.",
     ["She prayed that God may help us.", "She said that God might help us.", "She prayed that God might helped us."]),
    ("universal", 'He said, "The earth is round."', "He said that the earth is round.",
     ["He said that the earth was round.", "He says that the earth is round.", "He said if the earth is round."]),
    ("universal", 'She said, "Plants need sunlight."', "She said that plants need sunlight.",
     ["She said that plants needed sunlight.", "She says that plants need sunlight.", "She said if plants need sunlight."]),
    ("assertive", 'He said, "I am tired of waiting."', "He said that he was tired of waiting.",
     ["He said that he is tired of waiting.", "He says that he was tired of waiting.", "He said that I was tired of waiting."]),
    ("assertive", 'She said, "I want to learn English."', "She said that she wanted to learn English.",
     ["She said that she wants to learn English.", "She says that she wanted to learn English.", "She said that I wanted to learn English."]),
    ("interrogative", 'He said, "Who is your teacher?"', "He asked who my teacher was.",
     ["He asked who was my teacher.", "He said who my teacher was.", "He asked that who my teacher was."]),
    ("interrogative", 'She said, "Can you help me?"', "She asked if I could help her.",
     ["She asked if I can help her.", "She asked that I could help her.", "She said if I could help her."]),
    ("imperative", 'He said to me, "Please close the door."', "He requested me to close the door.",
     ["He requested me that close the door.", "He said me to close the door.", "He requested me to closing the door."]),
    ("imperative", 'She said to me, "Do not make noise."', "She advised me not to make noise.",
     ["She advised me do not make noise.", "She said me not to make noise.", "She advised me not to making noise."]),
    ("exclamatory", 'He said, "What a wonderful idea!"', "He exclaimed that it was a very wonderful idea.",
     ["He exclaimed that it is a very wonderful idea.", "He said that it was a very wonderful idea.",
      "He exclaimed what a wonderful idea."]),
    ("optative", 'She said, "May you live long!"', "She wished that I might live long.",
     ["She wished that I may live long.", "She said that I might live long.", "She prayed that I might lived long."]),
    ("universal", 'He said, "The sky is blue."', "He said that the sky is blue.",
     ["He said that the sky was blue.", "He says that the sky is blue.", "He said if the sky is blue."]),
]


def narration_rows():
    rows = [row_from_q(q) for q in json.load(open(DHS_NARRATION, encoding="utf-8"))]
    for kind, direct, correct, dists in NEW_NARRATION:
        rows.append({
            "stem": f"Change into indirect speech: {direct}",
            "stem_as": f"পৰোক্ষ উক্তিলৈ সলনি কৰা: {direct}",
            "correct": (correct, correct),
            "dists": [(d, d) for d in dists],
            "exp_en": NARR_REASON[kind][0],
            "exp_as": NARR_REASON[kind][1],
        })
    return rows


def narration_candidates(correct_en, correct_as, existing):
    pairs = [
        (" that ", " if "), (" that ", " whether "), (" said ", " asked "), (" said ", " told "),
        (" told ", " said "), (" asked ", " said "), (" was ", " is "), (" is ", " was "),
        (" had ", " has "), (" has ", " had "), (" would ", " will "), (" will ", " would "),
        (" could ", " can "), (" can ", " could "), (" might ", " may "), (" may ", " might "),
        (" to ", " that "), (" ordered ", " requested "), (" advised ", " ordered "),
        (" exclaimed ", " said "), (" very ", " "),
    ]
    out = []
    for a, b in pairs:
        if a in correct_en:
            cand = correct_en.replace(a, b, 1).replace("  ", " ").strip()
            if cand != correct_en and all(cand != x[0] for x in existing) and cand not in out:
                out.append(cand)
    return [(x, x) for x in out]


def clean_options(row, fallback, fill=None):
    correct_en, correct_as = row["correct"]
    opts = [(correct_en, correct_as)]
    for en, as_ in row["dists"]:
        if en != correct_en and all(en != x[0] for x in opts):
            opts.append((en, as_))
    # Tenses: the irregular verb 'read' has identical past and past participle.
    if len(opts) < 4:
        for en, as_ in row["dists"]:
            if en.endswith("ing"):
                cand = ("is " + en, "is " + as_)
                if cand[0] != correct_en and all(cand[0] != x[0] for x in opts):
                    opts.append(cand)
    for cand in fallback:
        if len(opts) >= 4:
            break
        if cand != correct_en and all(cand != x[0] for x in opts):
            opts.append((cand, cand))
    if len(opts) < 4 and fill:
        for cand in fill(correct_en, correct_as, opts):
            if len(opts) >= 4:
                break
            if all(cand[0] != x[0] for x in opts):
                opts.append(cand)
    return opts if len(opts) == 4 else None


def pick(rows, prefix, sample_content, n=160):
    uniq = []
    seen = set()
    for r in rows:
        key = content_key(r["stem"], prefix)
        if key in seen or key == sample_content:
            continue
        seen.add(key)
        uniq.append(r)
    n = min(n, len(uniq))
    step = len(uniq) / n
    return [uniq[int(i * step)] for i in range(n)]


def slots_for(n=149):
    # Sample has key 1. Totals become 38/37/38/37.
    vals = [0] * 38 + [1] * 36 + [2] * 38 + [3] * 37
    out = []
    for i in range(n):
        out.append(vals[(i * 7) % len(vals)])
    # The stride above can repeat; build a balanced sequence instead.
    out = []
    buckets = {0: 38, 1: 36, 2: 38, 3: 37}
    order = [0, 2, 1, 3]
    while sum(buckets.values()):
        for k in order:
            if buckets[k]:
                out.append(k)
                buckets[k] -= 1
    return out[:n]


def build(leaf):
    cfg = TOPICS[leaf]
    bank_path = os.path.join(DATA, leaf, "question-001.json")
    sample = json.load(open(bank_path, encoding="utf-8"))[0]
    sample["id"] = f"{leaf}-001"
    sample_stems = {
        "articles": ("Choose the right article for the blank: 'He is ___ honest man.'",
                     "ৰিক্ত ঠাইৰ বাবে শুদ্ধ article বাছনি কৰা: 'He is ___ honest man.'"),
        "tenses": ("Select the correct verb form: 'She ___ to school every day.'",
                   "শুদ্ধ ক্ৰিয়া ৰূপ বাছনি কৰা: 'She ___ to school every day.'"),
        "direct-indirect-speech": ('Rewrite in indirect speech: He said, "I am tired."',
                                   'পৰোক্ষ উক্তিলৈ সলনি কৰা: He said, "I am tired."'),
    }
    if leaf in sample_stems:
        sample["q"]["en"], sample["q"]["as"] = sample_stems[leaf]

    def strip_key(text, pattern):
        prev = None
        while prev != text:
            prev = text
            text = re.sub(pattern, "", text).strip()
        return text

    sample["explanation"]["en"] = clean_exp(strip_key(sample["explanation"]["en"], r'\s*The correct answer is "[^"]*"\.\s*$'))
    sample["explanation"]["as"] = clean_exp(strip_key(sample["explanation"]["as"], r'\s*শুদ্ধ উত্তৰ "[^"]*"।\s*$'))
    sample["explanation"]["en"] = sample["explanation"]["en"].rstrip() + f' The correct answer is "{sample["options"][sample["correct"]]["en"]}".'
    sample["explanation"]["as"] = sample["explanation"]["as"].rstrip() + f' শুদ্ধ উত্তৰ "{sample["options"][sample["correct"]]["as"]}"।'
    sample_content = content_key(sample["q"]["en"], cfg["old_prefix"])

    rows = exec_rows(cfg["src"]) if cfg["src"] else narration_rows()
    if leaf == "active-passive-voice":
        for r in rows:
            if any(x in r["stem"].lower() for x in PLURAL_PASSIVE):
                r["correct"] = (plural_passive(r["correct"][0]), plural_passive(r["correct"][1]))
                r["dists"] = [(plural_passive(en), plural_passive(as_)) for en, as_ in r["dists"]]
    chosen = pick(rows, cfg["old_prefix"], sample_content, 999 if leaf == "direct-indirect-speech" else 160)
    slots = slots_for(149)
    questions = [sample]
    side = [{"id": sample["id"], "expected_en": sample["options"][sample["correct"]]["en"],
             "expected_as": sample["options"][sample["correct"]]["as"]}]
    valid = []
    for row in chosen:
        fill = narration_candidates if leaf == "direct-indirect-speech" else None
        opts = clean_options(row, cfg["fallback"], fill)
        if opts:
            valid.append((row, opts))
        if len(valid) == 149:
            break
    if len(valid) < 149:
        raise SystemExit(f"{leaf}: only {len(valid)} usable rows, need 149")
    for i, ((row, opts), slot) in enumerate(zip(valid, slots)):
        correct_en, correct_as = row["correct"]
        ordered = opts[:]
        picked = next(x for x in ordered if x[0] == correct_en)
        ordered.remove(picked)
        ordered.insert(slot, picked)
        sentence = row["stem"].replace(cfg["old_prefix"], "", 1).strip()
        if leaf == "direct-indirect-speech" and len(sentence) > 1 and sentence[0] == "'" and sentence[-1] == "'":
            sentence = sentence[1:-1]
        qid = f"{leaf}-{i + 2:03d}"
        questions.append({
            "id": qid,
            "q": {"en": cfg["new_prefix"] + sentence, "as": cfg["as_prefix"] + sentence},
            "options": [{"en": en, "as": as_} for en, as_ in ordered],
            "correct": slot,
            "explanation": {
                "en": clean_exp(row["exp_en"]).rstrip() + f' The correct answer is "{correct_en}".',
                "as": clean_exp(row["exp_as"]).rstrip() + f' শুদ্ধ উত্তৰ "{correct_as}"।',
            },
        })
        side.append({"id": qid, "expected_en": correct_en, "expected_as": correct_as})

    assert len(questions) == 150, (leaf, len(questions))
    json.dump(questions, open(bank_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    side_path = os.path.join(ROOT, "tools", "verification", f"combo-grammar-{leaf}.json")
    json.dump(side, open(side_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(leaf, len(questions), "key", dict(Counter(q["correct"] for q in questions)))


for leaf in TOPICS:
    build(leaf)

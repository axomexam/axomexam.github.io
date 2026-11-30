#!/usr/bin/env python3
"""Build 200 bilingual questions for each Usage & Comprehension topic.

The existing sample is kept as question 001. The other 199 items are built
from QA-gated ADRE / DHS / Assam Police banks, converted to the same public
format as the sample, deduplicated, and re-keyed to a balanced answer spread.
"""

import json
import os
import random
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "usage-comprehension")
LEAVES = ["error-spotting", "fill-in-the-blanks", "reading-comprehension",
          "sentence-improvement", "sentence-rearrangement"]
TARGET = 200
GENERATED = TARGET - 1

DONORS = {
    "error-spotting": [
        "data/exams/adre-grade-3/general-english/vocabulary/error-detection/question-001.json",
        "data/exams/adre-grade-4/general-english/vocabulary/error-detection/question-001.json",
        "data/exams/assam-police/general-english/error-detection/question-001.json",
    ],
    "fill-in-the-blanks": [
        "data/exams/adre-grade-3/general-english/vocabulary/fill-in-the-blanks/question-001.json",
        "data/exams/adre-grade-4/general-english/vocabulary/fill-in-the-blanks/question-001.json",
        "data/exams/assam-police/general-english/fill-in-the-blanks/question-001.json",
        "data/exams/dhs-dme-technical/general-english/comprehension-usage/sentence-completion/question-001.json",
    ],
    "sentence-rearrangement": [
        "data/exams/adre-grade-3/general-english/vocabulary/sentence-rearrangement/question-001.json",
        "data/exams/assam-police/general-english/sentence-rearrangement/question-001.json",
    ],
    "reading-comprehension": [
        "data/exams/dhs-dme-technical/general-english/comprehension-usage/reading-comprehension/question-001.json",
        "data/exams/dhs-dme-technical/general-english/comprehension-usage/precis-summary/question-001.json",
    ],
    "sentence-improvement": [
        "data/exams/dhs-dme-technical/general-english/grammar/sentence-correction/question-001.json",
        "data/exams/dhs-dme-technical/general-english/grammar/articles-determiners/question-001.json",
        "data/exams/dhs-dme-technical/general-english/grammar/non-finite-verbs/question-001.json",
        "data/exams/dhs-dme-technical/general-english/grammar/subject-verb-agreement/question-001.json",
    ],
}


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def load(path):
    with open(os.path.join(ROOT, path), encoding="utf-8") as f:
        bank = json.load(f)
    return bank if isinstance(bank, list) else []


def valid(item, min_words=0):
    if not isinstance(item, dict):
        return False
    q = item.get("q", {})
    if not q.get("en") or not q.get("as"):
        return False
    if min_words and len(q["en"].split()) < min_words:
        return False
    opts = item.get("options", [])
    if len(opts) != 4 or not all(o.get("en") and o.get("as") for o in opts):
        return False
    if len({norm(o["en"]) for o in opts}) != 4:
        return False
    if len({o["as"].strip() for o in opts}) != 4:
        return False
    k = item.get("correct")
    if not isinstance(k, int) or not 0 <= k < 4:
        return False
    e = item.get("explanation", {})
    if not e.get("en") or not e.get("as"):
        return False
    if re.search(r"option\s*[A-D]|বিকল্প\s*[A-D]", e["en"] + e["as"], re.I):
        return False
    return True


def clean_exp(text):
    text = re.sub(r"[^.!?।]*\boption\s*[A-D]\b[^.!?।]*[.!?।]?", "", text, flags=re.I)
    text = re.sub(r"[^.!?।]*বিকল্প\s*[A-D][^.!?।]*[।.!?]?", "", text)
    return re.sub(r"\s+", " ", text).strip()


def strip_key(text):
    prev = None
    while prev != text:
        prev = text
        text = re.sub(r'\s*The correct answer is "[^"]*"\.\s*$', "", text).strip()
        text = re.sub(r'\s*শুদ্ধ উত্তৰ "[^"]*"।\s*$', "", text).strip()
    return text


def quote(text, danda=False):
    text = str(text).strip()
    if text.endswith((".", "?", "!", "।")):
        return f'"{text}"'
    return f'"{text}"' + ("।" if danda else ".")


def add_key(exp_en, exp_as, correct_en, correct_as,
            label_en="The correct answer is", label_as="শুদ্ধ উত্তৰ"):
    en = clean_exp(strip_key(exp_en)) + f' {label_en} {quote(correct_en)}'
    as_ = clean_exp(strip_key(exp_as)) + f' {label_as} {quote(correct_as, True)}'
    return en, as_


def rekey(options, correct, slot):
    picked = options[correct]
    rest = [o for i, o in enumerate(options) if i != correct]
    out = rest.copy()
    out.insert(slot, picked)
    return out


def make(q_en, q_as, options, correct, exp_en, exp_as, slot,
         label_en="The correct answer is", label_as="শুদ্ধ উত্তৰ"):
    opts = rekey(options, correct, slot)
    c = opts[slot]
    en, as_ = add_key(exp_en, exp_as, c["en"], c["as"], label_en, label_as)
    return {
        "q": {"en": q_en, "as": q_as},
        "options": [{"en": o["en"], "as": o["as"]} for o in opts],
        "correct": slot,
        "explanation": {"en": en, "as": as_},
    }


def slots(sample_key):
    target = {0: 50, 1: 50, 2: 50, 3: 50}
    target[sample_key] -= 1
    out = []
    for k in range(4):
        out += [k] * target[k]
    assert len(out) == GENERATED
    return out


# ---------- converters ----------

BAD_ERROR_PHRASES = (
    "too interesting to put down", "a most intelligent", "free of pain",
    "my older brother", "the older of the two sisters", "sailed in the sea",
    "different than", "as tall as me", "angry with my behaviour",
    "angry at me for", "the committee have", "the two twins", "very unique",
    "none of the boys were", "no any money",
)


def error_sentence(stem):
    m = re.search(r"sentence:\s*(.+)$", stem, re.I | re.S)
    s = (m.group(1) if m else stem).strip().strip('"').strip("'").strip()
    s = s.rstrip(".")
    return s if s.endswith(("?", "!")) else s + "."


def convert_error(item):
    if not valid(item):
        return None
    sentence = error_sentence(item["q"]["en"])
    if len(sentence.split()) < 3:
        return None
    if any(bad in sentence.lower() for bad in BAD_ERROR_PHRASES):
        return None
    return make(
        f"Find the error in the sentence: '{sentence}'",
        f"বাক্যটোত ভুলটো বিচাৰি উলিওৱা: '{sentence}'",
        item["options"], item["correct"],
        item["explanation"]["en"], item["explanation"]["as"], 0,
        label_en="The error is", label_as="ভুলটো হ'ল",
    ), norm(sentence)


def fill_sentence(stem):
    m = re.search(r"(?:sentence|blank):\s*(.+)$", stem, re.I | re.S)
    s = (m.group(1) if m else stem).strip().strip('"').strip("'").strip()
    return s


BAD_FILL_PHRASES = (
    "of the two brothers", "tallest ___ the class", "popular ___ his students",
    "grateful ___ our parents", "failed ___ his carelessness",
    "homework before he came", "would you like ___ sugar",
    "the day ___ we first met", "died ___ malaria",
    "angry ___ the naughty boy", "angry ___ his behaviour",
    "in this office for five years", "the same girl ___ came yesterday",
)


def convert_fill(item):
    if not valid(item):
        return None
    sentence = fill_sentence(item["q"]["en"])
    if sentence.count("___") != 1:
        return None
    if len(sentence.split()) < 3:
        return None
    if any(bad in sentence.lower() for bad in BAD_FILL_PHRASES):
        return None
    correct = item["options"][item["correct"]]["en"]
    exp_en = item["explanation"]["en"]
    exp_as = item["explanation"]["as"]
    if correct.strip().lower() in {"no article", "none"}:
        filled = sentence.replace("___ ", "").replace("___", "").strip()
        exp_en = f'No article is needed here: "{filled}"'
        exp_as = f'ইয়াত কোনো আৰ্টিকলৰ প্ৰয়োজন নাই: "{filled}"'
    return make(
        f"Fill in the blank: '{sentence}'",
        f"ৰিক্ত স্থান পূৰণ কৰা: '{sentence}'",
        item["options"], item["correct"],
        exp_en, exp_as, 0,
    ), norm(sentence)


def parse_parts(stem):
    body = stem.split(":", 1)[-1].strip()
    found = re.findall(r"\((\d)\)\s*(.*?)(?=\s*\(\d\)|\.?\s*$)", body)
    parts = {int(n): t.strip().rstrip(".").strip() for n, t in found}
    return parts if set(parts) == {1, 2, 3, 4} else None


QUESTION_STARTS = {
    "what", "where", "when", "who", "whom", "whose", "why", "how", "which",
    "is", "are", "am", "was", "were", "do", "does", "did", "can", "could",
    "will", "would", "shall", "should", "may", "might", "must", "have", "has",
    "had",
}


def sentence_from_seq(parts, seq, end="."):
    sent = " ".join(parts[n] for n in seq).strip()
    return (sent[:1].upper() + sent[1:]).rstrip(".") + end


def convert_rearrangement(item):
    if not valid(item):
        return None
    parts = parse_parts(item["q"]["en"])
    if not parts:
        return None
    seqs = []
    for o in item["options"]:
        seq = [int(x) for x in re.findall(r"\d", o["en"])]
        if sorted(seq) != [1, 2, 3, 4]:
            return None
        seqs.append(seq)
    correct = seqs[item["correct"]]
    first_word = parts[correct[0]].strip().lower()
    second_word = parts[correct[1]].strip().lower() if len(correct) > 1 else ""
    is_question = first_word in QUESTION_STARTS and not (first_word == "do" and second_word.startswith("not"))
    end = "?" if is_question else "."
    correct_sentence = sentence_from_seq(parts, correct, end)
    if " since " in correct_sentence.lower() and re.search(r"\b(is|are|am)\b", correct_sentence, re.I):
        return None
    rev = list(reversed(correct))
    bad_orders = [
        rev,
        [rev[0]] + rev[1:3][::-1] + [rev[3]],
        rev[1:3] + [rev[0]] + [rev[3]],
        [rev[0], rev[2], rev[1], rev[3]],
    ]
    bad_sentences = []
    for order in bad_orders:
        sent = sentence_from_seq(parts, order, end)
        if norm(sent) != norm(correct_sentence) and sent not in bad_sentences:
            bad_sentences.append(sent)
        if len(bad_sentences) == 3:
            break
    if len(bad_sentences) < 3:
        return None
    opts = [{"en": correct_sentence, "as": correct_sentence}]
    opts += [{"en": s, "as": s} for s in bad_sentences]
    prompt_order = correct[2:] + correct[:2]
    prompt = " / ".join(parts[n] for n in prompt_order)
    return make(
        "Arrange the words into a meaningful sentence: " + prompt,
        "শব্দবোৰ সজাই অৰ্থপূৰ্ণ বাক্য গঠন কৰা: " + prompt,
        opts, 0,
        f'The correct sentence is {quote(correct_sentence)}',
        f'শুদ্ধ বাক্য হ\'ল {quote(correct_sentence, True)}', 0,
    ), norm(correct_sentence)


def convert_reading(item):
    if not valid(item):
        return None
    if "Read the passage:" not in item["q"]["en"]:
        return None
    if "sports teach teamwork" in item["q"]["en"].lower() and "author's purpose" in item["q"]["en"].lower():
        return None
    return make(
        item["q"]["en"], item["q"]["as"], item["options"], item["correct"],
        item["explanation"]["en"], item["explanation"]["as"], 0,
    ), norm(item["q"]["en"])


def convert_sentence_correction(item):
    if not valid(item):
        return None
    if len(item["options"]) != 4:
        return None
    k = item["correct"]
    m = re.search(r"Improve the sentence:\s*['\"](.+?)['\"]", item["q"]["en"], re.I)
    if m:
        wrong = m.group(1).strip()
    else:
        wrong = item["options"][next(i for i in range(4) if i != k)]["en"].strip()
    if not wrong or norm(wrong) == norm(item["options"][k]["en"]):
        return None
    return make(
        f"Improve the sentence: '{wrong}'",
        f"বাক্যটো উন্নত কৰা: '{wrong}'",
        item["options"], k,
        item["explanation"]["en"], item["explanation"]["as"], 0,
    ), norm(wrong)


SV_PAIRS = {
    ("go", "goes"), ("go", "goes"), ("live", "lives"), ("play", "plays"),
    ("like", "likes"), ("like", "likes"), ("want", "wants"), ("need", "needs"),
    ("come", "comes"), ("work", "works"), ("study", "studies"), ("study", "studies"),
    ("write", "writes"), ("write", "writes"), ("read", "reads"), ("eat", "eats"),
    ("make", "makes"), ("take", "takes"), ("give", "gives"), ("know", "knows"),
    ("think", "thinks"), ("say", "says"), ("try", "tries"), ("carry", "carries"),
    ("carry", "carries"), ("fly", "flies"), ("cry", "cries"), ("watch", "watches"),
    ("teach", "teaches"), ("brush", "brushes"), ("fix", "fixes"), ("miss", "misses"),
    ("pass", "passes"), ("discuss", "discusses"), ("kiss", "kisses"), ("buzz", "buzzes"),
    ("do", "does"), ("have", "has"), ("is", "are"), ("was", "were"),
    ("am", "is"), ("am", "are"),
}
SV_PAIRS |= {(b, a) for a, b in list(SV_PAIRS)}
ARTICLE = {"a", "an"}
GERUND_ONLY = {
    "avoid", "avoids", "avoided", "mind", "minds", "minded", "suggest",
    "suggests", "suggested", "finish", "finishes", "finished", "enjoy",
    "enjoys", "enjoyed", "keep", "keeps", "kept", "practise", "practises",
    "practised", "consider", "considers",
    "considered", "imagine", "imagines", "imagined", "admit", "admits",
    "admited", "deny", "denies", "denied", "risk", "risks", "risked",
    "postpone", "postpones", "postponed",
}
INFINITIVE_ONLY = {
    "hope", "hopes", "hoped", "plan", "plans",
    "planned", "decide", "decides", "decided", "promise", "promises",
    "promised", "agree", "agrees", "agreed", "refuse", "refuses", "refused",
    "offer", "offers", "offered",
}


def grammar_sentence(item):
    stem = item["q"]["en"]
    if stem.count("___") != 1:
        return None
    sentence = stem.split(":", 1)[-1].strip().strip('"').strip("'").strip()
    if len(sentence.split()) < 4:
        return None
    return sentence


def end_sentence(text):
    text = text.strip()
    return text if text.endswith((".", "?", "!", "।")) else text + "."


def improve(item, wrong_sent, correct_sent):
    wrong_sent = end_sentence(wrong_sent)
    correct_sent = end_sentence(correct_sent)
    if norm(wrong_sent) == norm(correct_sent):
        return None
    return make(
        f"Improve the sentence: '{wrong_sent}'",
        f"বাক্যটো উন্নত কৰা: '{wrong_sent}'",
        item["options"], item["correct"],
        f'The correct sentence is {quote(correct_sent)} ' + item["explanation"]["en"],
        f'শুদ্ধ বাক্য হ\'ল {quote(correct_sent, True)} ' + item["explanation"]["as"], 0,
    ), norm(wrong_sent)


AMBIG_SV = {
    "each", "either", "neither", "none", "one", "everyone", "everybody",
    "someone", "somebody", "anyone", "anybody", "nobody", "team", "family",
    "committee", "government", "jury", "crowd", "audience", "class", "staff",
    "police", "group", "public", "media", "bread", "flock", "herd", "fleet",
}


def convert_sv(item):
    if not valid(item):
        return None
    sentence = grammar_sentence(item)
    if not sentence:
        return None
    low = sentence.lower()
    words = low.split()
    if words and words[0] in AMBIG_SV:
        return None
    if len(words) > 1 and words[1] in AMBIG_SV:
        return None
    if " and " in low.split("___")[0] or " or " in low.split("___")[0]:
        return None
    k = item["correct"]
    c = item["options"][k]["en"].strip().lower()
    for i, o in enumerate(item["options"]):
        if i == k:
            continue
        w = o["en"].strip().lower()
        if (c, w) in SV_PAIRS:
            return improve(item, sentence.replace("___", o["en"].strip()),
                           sentence.replace("___", item["options"][k]["en"].strip()))
    return None


def convert_article(item):
    if not valid(item):
        return None
    sentence = grammar_sentence(item)
    if not sentence:
        return None
    k = item["correct"]
    c = item["options"][k]["en"].strip().lower()
    if c not in ARTICLE:
        return None
    for i, o in enumerate(item["options"]):
        if i != k and o["en"].strip().lower() in ARTICLE and o["en"].strip().lower() != c:
            return improve(item, sentence.replace("___", o["en"].strip()),
                           sentence.replace("___", item["options"][k]["en"].strip()))
    return None


def convert_nonfinite(item):
    if not valid(item):
        return None
    sentence = grammar_sentence(item)
    if not sentence:
        return None
    before = sentence.split("___")[0].strip().lower().split()
    verb = before[-1] if before else ""
    k = item["correct"]
    c = item["options"][k]["en"].strip()
    cl = c.lower()
    if verb in GERUND_ONLY and cl.endswith("ing"):
        for i, o in enumerate(item["options"]):
            if i != k and not o["en"].strip().lower().endswith("ing"):
                return improve(item, sentence.replace("___", o["en"].strip()),
                               sentence.replace("___", c))
    if verb in INFINITIVE_ONLY and cl.startswith("to "):
        for i, o in enumerate(item["options"]):
            if i != k and o["en"].strip().lower().endswith("ing"):
                return improve(item, sentence.replace("___", o["en"].strip()),
                               sentence.replace("___", c))
    return None


AUTHORED_SI = [
    ("He don't know the answer.", "doesn't", ["don't", "didn't", "isn't"],
     "'He' takes 'doesn't' in the simple present negative."),
    ("The boys is playing outside.", "are", ["is", "was", "be"],
     "'The boys' is plural, so the verb must be 'are'."),
    ("She have a beautiful garden.", "has", ["have", "had", "having"],
     "'She' is third-person singular, so use 'has'."),
    ("I has finished my homework.", "have", ["has", "had", "having"],
     "'I' takes 'have', not 'has'."),
    ("They was late for the class.", "were", ["was", "is", "be"],
     "'They' is plural, so the past form is 'were'."),
    ("The news are surprising.", "is", ["are", "were", "be"],
     "'News' is an uncountable singular noun, so use 'is'."),
    ("Each of the students have a book.", "has", ["have", "had", "having"],
     "'Each' is singular, so the verb is 'has'."),
    ("Neither of the answers are correct.", "is", ["are", "were", "be"],
     "'Neither' is singular here, so use 'is'."),
    ("He is senior than me.", "to", ["than", "from", "of"],
     "The correct pair is 'senior to', not 'senior than'."),
    ("She prefers coffee than tea.", "to", ["than", "from", "over"],
     "'Prefer' is followed by 'to', not 'than'."),
    ("This is the most easiest question.", "easiest", ["most easiest", "more easiest", "easy"],
     "'Easiest' is already superlative, so 'most' is redundant."),
    ("I am going to home.", "home", ["to home", "at home", "for home"],
     "'Home' is not preceded by 'to' in this fixed expression."),
    ("She discussed about the problem.", "discussed", ["discussed about", "discussed on", "discussed for"],
     "'Discuss' is transitive and takes no 'about'."),
    ("He returned back from Delhi.", "returned", ["returned back", "returned to", "returned from"],
     "'Return' already means 'go back', so 'back' is redundant."),
    ("He can able to solve the problem.", "is able to", ["can able to", "can", "could able to"],
     "Use either 'can' or 'is able to', not 'can able to'."),
    ("She must has finished the work.", "have", ["has", "had", "having"],
     "After 'must', use the base form 'have'."),
    ("You should to study daily.", "study", ["to study", "studying", "studied"],
     "After 'should', use the base verb without 'to'."),
    ("He dare not to speak.", "speak", ["to speak", "speaking", "spoke"],
     "After 'dare not', use the base verb without 'to'."),
    ("I look forward to meet you.", "meeting", ["meet", "met", "to meet"],
     "In 'look forward to', 'to' is a preposition, so use the gerund 'meeting'."),
    ("She is used to get up early.", "getting", ["get", "got", "to get"],
     "In 'be used to', 'to' is a preposition, so use the gerund 'getting'."),
    ("He prevented me to go there.", "from going", ["to go", "go", "going"],
     "The correct pattern is 'prevent someone from doing something'."),
    ("She insisted to pay the bill.", "on paying", ["to pay", "pay", "for paying"],
     "The correct pattern is 'insist on doing something'."),
    ("He is good in mathematics.", "at", ["in", "on", "for"],
     "The correct collocation is 'good at' a subject or skill."),
    ("She is afraid from dogs.", "of", ["from", "with", "by"],
     "The correct collocation is 'afraid of'."),
    ("He is married with a doctor.", "to", ["with", "from", "of"],
     "The correct collocation is 'married to' a person."),
    ("The teacher was angry on the students.", "with", ["on", "at", "for"],
     "The correct collocation is 'angry with' a person."),
    ("He died from malaria.", "of", ["from", "by", "with"],
     "The correct collocation is 'die of' a disease."),
    ("One of my friend is a doctor.", "friends", ["friend", "friendly", "friend's"],
     "After 'one of', use a plural noun: 'one of my friends'."),
    ("The number of students are increasing.", "is", ["are", "were", "be"],
     "'The number of' takes a singular verb: 'is increasing'."),
    ("A number of students is absent.", "are", ["is", "was", "be"],
     "'A number of' takes a plural verb: 'are absent'."),
    ("He is one of the best player in the team.", "players", ["player", "playing", "played"],
     "After 'one of the best', use a plural noun: 'players'."),
    ("The scenery of Assam are beautiful.", "is", ["are", "were", "be"],
     "'Scenery' is an uncountable singular noun, so use 'is'."),
    ("My hairs are black.", "hair is", ["hairs are", "hair are", "hairs is"],
     "'Hair' is uncountable here, so use 'hair is'."),
    ("She gave me an useful book.", "a", ["an", "the", "no article"],
     "'Useful' begins with a consonant sound, so use 'a'."),
    ("I saw a elephant in the forest.", "an", ["a", "the", "no article"],
     "'Elephant' begins with a vowel sound, so use 'an'."),
    ("The furnitures are new.", "furniture is", ["furnitures are", "furniture are", "furnitures is"],
     "'Furniture' is uncountable, so use 'furniture is'."),
    ("He is junior from me.", "to", ["from", "than", "of"],
     "The correct pair is 'junior to', not 'junior from'."),
    ("She is superior than me.", "to", ["than", "from", "of"],
     "The correct pair is 'superior to', not 'superior than'."),
    ("This is different than that.", "from", ["than", "to", "of"],
     "The correct pair is 'different from'."),
    ("He is addicted with drugs.", "to", ["with", "from", "of"],
     "The correct collocation is 'addicted to'."),
    ("She is capable to do it.", "of doing", ["to do", "for doing", "to doing"],
     "The correct pattern is 'capable of doing something'."),
    ("He don't likes tea.", "like", ["likes", "liking", "liked"],
     "After 'don't', use the base verb 'like'."),
    ("She doesn't knows the answer.", "know", ["knows", "knew", "knowing"],
     "After 'doesn't', use the base verb 'know'."),
    ("They doesn't play cricket.", "don't", ["doesn't", "didn't", "isn't"],
     "'They' takes 'don't', not 'doesn't'."),
    ("He didn't went to school.", "go", ["went", "going", "gone"],
     "After 'didn't', use the base verb 'go'."),
    ("She has ate her lunch.", "eaten", ["ate", "eating", "eat"],
     "After 'has', use the past participle 'eaten'."),
    ("He had saw the movie.", "seen", ["saw", "see", "seeing"],
     "After 'had', use the past participle 'seen'."),
    ("The work was did by him.", "done", ["did", "do", "doing"],
     "The passive uses the past participle 'done'."),
    ("She was gave a prize.", "given", ["gave", "give", "giving"],
     "The passive uses the past participle 'given'."),
    ("He is knowing the answer.", "knows", ["knowing", "know", "knew"],
     "State verbs such as 'know' are not used in the continuous form."),
    ("I am having a car.", "have", ["having", "has", "had"],
     "'Have' for possession is a state verb, so use the simple present."),
    ("She is believing in God.", "believes", ["believing", "believe", "believed"],
     "'Believe' is a state verb, so use the simple present 'believes'."),
    ("If I was you, I would apologize.", "were", ["was", "am", "be"],
     "In a hypothetical 'if' clause, use 'were' for all subjects."),
    ("He acts as if he was a king.", "were", ["was", "is", "be"],
     "After 'as if' in an unreal comparison, use 'were'."),
    ("I wish I was taller.", "were", ["was", "am", "be"],
     "After 'wish', use 'were' for an unreal present wish."),
    ("She suggested me to consult a doctor.", "suggested consulting",
     ["suggested me to consult", "suggested to consult", "suggested consult"],
     "The correct pattern is 'suggest doing something'."),
    ("He explained me the rule.", "explained the rule to me",
     ["explained me the rule", "explained to me the rule", "explained me to the rule"],
     "The correct pattern is 'explain something to someone'."),
    ("She told to me the truth.", "told me", ["told to me", "said to me", "said me"],
     "'Tell' takes a direct object without 'to': 'told me'."),
    ("He asked me where was I going.", "where I was going",
     ["where was I going", "where I am going", "where I go"],
     "In reported speech, use statement order: 'where I was going'."),
    ("No sooner had he arrived when it started raining.", "than",
     ["when", "then", "that"], "'No sooner' is followed by 'than'."),
    ("Hardly had he reached the station than the train left.", "when",
     ["than", "then", "that"], "'Hardly' is followed by 'when'."),
    ("Scarcely had he gone out than a guest arrived.", "when",
     ["than", "then", "that"], "'Scarcely' is followed by 'when'."),
    ("She is enough old to vote.", "old enough",
     ["enough old", "older enough", "enough older"],
     "The correct order is adjective + 'enough': 'old enough'."),
    ("He is too much tired.", "very tired",
     ["too much tired", "too tired", "very much tired"],
     "Use 'very tired' or 'too tired', not 'too much tired'."),
    ("I prefer tea than coffee.", "to", ["than", "from", "over"],
     "'Prefer' is followed by 'to', not 'than'."),
    ("He is afraid to dogs.", "of", ["to", "from", "with"],
     "The correct collocation is 'afraid of'."),
    ("She is angry on me.", "with", ["on", "at", "for"],
     "The correct collocation is 'angry with' a person."),
    ("She is married with him.", "to", ["with", "from", "of"],
     "The correct collocation is 'married to' a person."),
    ("He is addicted with drugs.", "to", ["with", "from", "of"],
     "The correct collocation is 'addicted to'."),
    ("She is junior than me.", "to", ["than", "from", "of"],
     "The correct pair is 'junior to', not 'junior than'."),
    ("He is inferior than me.", "to", ["than", "from", "of"],
     "The correct pair is 'inferior to', not 'inferior than'."),
    ("She is superior from me.", "to", ["from", "than", "of"],
     "The correct pair is 'superior to', not 'superior from'."),
    ("He is fond to music.", "of", ["to", "for", "with"],
     "The correct collocation is 'fond of'."),
    ("She is interested to learn.", "in learning",
     ["to learn", "for learning", "on learning"],
     "The correct pattern is 'interested in learning'."),
    ("He is bad in mathematics.", "at", ["in", "on", "for"],
     "The correct collocation is 'bad at' a subject or skill."),
    ("She is good in English.", "at", ["in", "on", "for"],
     "The correct collocation is 'good at' a subject or skill."),
    ("They are married with each other.", "to", ["with", "from", "of"],
     "The correct collocation is 'married to'."),
    ("She is capable to solve it.", "of solving",
     ["to solve", "for solving", "to solving"],
     "The correct pattern is 'capable of solving something'."),
    ("She is afraid to darkness.", "of", ["to", "from", "with"],
     "The correct collocation is 'afraid of'."),
    ("He is a hour late.", "an", ["a", "the", "no article"],
     "'Hour' begins with a vowel sound, so use 'an'."),
    ("She is a honest girl.", "an", ["a", "the", "no article"],
     "'Honest' begins with a vowel sound, so use 'an'."),
    ("He is a MLA.", "an", ["a", "the", "no article"],
     "'MLA' begins with a vowel sound, so use 'an'."),
    ("She is a MP.", "an", ["a", "the", "no article"],
     "'MP' begins with a vowel sound, so use 'an'."),
    ("He is a LLB graduate.", "an", ["a", "the", "no article"],
     "'LLB' begins with a vowel sound, so use 'an'."),
    ("She is a intelligent girl.", "an", ["a", "the", "no article"],
     "'Intelligent' begins with a vowel sound, so use 'an'."),
    ("He is a old friend.", "an", ["a", "the", "no article"],
     "'Old' begins with a vowel sound, so use 'an'."),
    ("She is a umbrella seller.", "an", ["a", "the", "no article"],
     "'Umbrella' begins with a vowel sound, so use 'an'."),
    ("He is a egg seller.", "an", ["a", "the", "no article"],
     "'Egg' begins with a vowel sound, so use 'an'."),
    ("She is a orange seller.", "an", ["a", "the", "no article"],
     "'Orange' begins with a vowel sound, so use 'an'."),
    ("He is a MBA graduate.", "an", ["a", "the", "no article"],
     "'MBA' begins with a vowel sound, so use 'an'."),
    ("She is a NGO worker.", "an", ["a", "the", "no article"],
     "'NGO' begins with a vowel sound, so use 'an'."),
    ("She is a honest officer.", "an", ["a", "the", "no article"],
     "'Honest' begins with a vowel sound, so use 'an'."),
    ("She is a intelligent student.", "an", ["a", "the", "no article"],
     "'Intelligent' begins with a vowel sound, so use 'an'."),
    ("He is a honest boy.", "an", ["a", "the", "no article"],
     "'Honest' begins with a vowel sound, so use 'an'."),
]


def convert_authored_si(row):
    wrong, correct, dists, exp_en = row
    opts = [{"en": correct, "as": correct}]
    opts += [{"en": d, "as": d} for d in dists]
    exp_as = f"বাক্যটোত '{wrong}' ভুল; শুদ্ধ ৰূপ '{correct}'।"
    return make(
        f"Improve the sentence: '{wrong}'",
        f"বাক্যটো উন্নত কৰা: '{wrong}'",
        opts, 0, exp_en, exp_as, 0,
    ), norm(wrong)


def candidates(leaf):
    out = []
    for path in DONORS[leaf]:
        for item in load(path):
            if leaf == "error-spotting":
                got = convert_error(item)
            elif leaf == "fill-in-the-blanks":
                got = convert_fill(item)
            elif leaf == "sentence-rearrangement":
                got = convert_rearrangement(item)
            elif leaf == "reading-comprehension":
                got = convert_reading(item)
            elif path.endswith("sentence-correction/question-001.json"):
                got = convert_sentence_correction(item)
            elif path.endswith("articles-determiners/question-001.json"):
                got = convert_article(item)
            elif path.endswith("subject-verb-agreement/question-001.json"):
                got = convert_sv(item)
            elif path.endswith("non-finite-verbs/question-001.json"):
                got = convert_nonfinite(item)
            else:
                got = None
            if got:
                out.append(got)
    if leaf == "sentence-improvement":
        for row in AUTHORED_SI:
            out.append(convert_authored_si(row))
    random.Random("usage-" + leaf).shuffle(out)
    return out


def normalize_sample(leaf, sample):
    exp = sample["explanation"]
    correct = sample["options"][sample["correct"]]
    if leaf == "error-spotting":
        exp["en"] = exp["en"].split(" The error is ")[0].rstrip()
        exp["as"] = exp["as"].split(" ভুলটো হ'ল ")[0].rstrip()
        exp["en"] += f' The error is {quote(correct["en"])}'
        exp["as"] += f' ভুলটো হ\'ল {quote(correct["as"], True)}'
    elif leaf == "reading-comprehension" and "Question:" not in sample["q"]["en"]:
        sample["q"]["en"] = sample["q"]["en"].replace(".' ", ".' Question: ", 1)
        sample["q"]["as"] = sample["q"]["as"].replace(".' ", ".' প্ৰশ্ন: ", 1)
    elif leaf == "sentence-rearrangement":
        exp["en"] = exp["en"].split(" The correct sentence is ")[0].rstrip()
        exp["as"] = exp["as"].split(" শুদ্ধ বাক্য হ'ল ")[0].rstrip()
        exp["en"] += f' The correct sentence is {quote(correct["en"])}'
        exp["as"] += f' শুদ্ধ বাক্য হ\'ল {quote(correct["as"], True)}'
    return sample


def main():
    for leaf in LEAVES:
        path = os.path.join(DATA, leaf, "question-001.json")
        bank = json.load(open(path, encoding="utf-8"))[:1]
        sample = normalize_sample(leaf, bank[0])
        picked = []
        seen = {norm(sample["q"]["en"])}
        for built, key in candidates(leaf):
            if key in seen or norm(built["q"]["en"]) in seen:
                continue
            seen.add(key)
            seen.add(norm(built["q"]["en"]))
            picked.append(built)
            if len(picked) == GENERATED:
                break
        if len(picked) < GENERATED:
            raise SystemExit(f"{leaf}: only {len(picked)} unique items, need {GENERATED}")

        slot_list = slots(sample["correct"])
        for built, slot in zip(picked, slot_list):
            item = dict(built)
            item["id"] = f"{leaf}-{len(bank)+1:03d}"
            opts = rekey(item["options"], item["correct"], slot)
            item["options"] = opts
            item["correct"] = slot
            bank.append(item)
        assert len(bank) == TARGET, (leaf, len(bank))
        json.dump(bank, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
        print(f"{leaf}: {len(bank)} items, keys "
              f"{ {i: sum(1 for q in bank if q['correct'] == i) for i in range(4)} }")


if __name__ == "__main__":
    main()

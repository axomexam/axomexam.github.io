#!/usr/bin/env python3
"""Shared writer for the Assam Police Combo General English hard banks."""

import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, "data", "exams", "assam-police-combo", "general-english", "grammar")
VERIFY = os.path.join(ROOT, "tools", "verification")

AS_DIGITS = str.maketrans("0123456789", "0123456789")

_SLOTS = []
for _start in (0, 2, 1, 3, 2, 0, 3, 1):
    _SLOTS.extend((_start + i) % 4 for i in range(15))
SLOTS = _SLOTS


def norm(s):
    return re.sub(r"[^a-z0-9]+", " ", str(s).lower()).strip()


def opt(en, as_=None):
    return (str(en), str(en) if as_ is None else str(as_))


def add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, kind, args=None):
    options = [correct] + list(wrongs)
    if len({o[0] for o in options}) != 4:
        raise ValueError(f"English options are not distinct: {options}")
    if len({o[1] for o in options}) != 4:
        raise ValueError(f"Assamese options are not distinct: {options}")
    rows.append({
        "q_en": q_en, "q_as": q_as, "correct": correct, "wrongs": list(wrongs)[:3],
        "exp_en": exp_en, "exp_as": exp_as, "kind": kind, "args": args or {},
    })


SOURCE = {
    "pos_noun_person": "https://en.wikipedia.org/wiki/Noun",
    "pos_noun_place": "https://en.wikipedia.org/wiki/Noun",
    "pos_noun_thing": "https://en.wikipedia.org/wiki/Noun",
    "pos_pronoun": "https://en.wikipedia.org/wiki/Pronoun",
    "pos_pronoun_poss": "https://en.wikipedia.org/wiki/Possessive_pronoun",
    "pos_pronoun_refl": "https://en.wikipedia.org/wiki/Reflexive_pronoun",
    "pos_verb": "https://en.wikipedia.org/wiki/Verb",
    "pos_verb_action": "https://en.wikipedia.org/wiki/Verb",
    "pos_verb_linking": "https://en.wikipedia.org/wiki/Linking_verb",
    "pos_verb_aux": "https://en.wikipedia.org/wiki/Auxiliary_verb",
    "pos_adjective": "https://en.wikipedia.org/wiki/Adjective",
    "pos_adj_quality": "https://en.wikipedia.org/wiki/Adjective",
    "pos_adj_quantity": "https://en.wikipedia.org/wiki/Quantifier_(linguistics)",
    "pos_adj_demonstrative": "https://en.wikipedia.org/wiki/Demonstrative",
    "pos_adverb": "https://en.wikipedia.org/wiki/Adverb",
    "pos_adv_manner": "https://en.wikipedia.org/wiki/Adverb",
    "pos_adv_time": "https://en.wikipedia.org/wiki/Adverb",
    "pos_adv_place": "https://en.wikipedia.org/wiki/Adverb",
    "pos_preposition": "https://en.wikipedia.org/wiki/Preposition_and_postposition",
    "pos_prep_place": "https://en.wikipedia.org/wiki/Preposition_and_postposition",
    "pos_prep_time": "https://en.wikipedia.org/wiki/Preposition_and_postposition",
    "pos_conjunction": "https://en.wikipedia.org/wiki/Conjunction_(grammar)",
    "pos_conj_coord": "https://en.wikipedia.org/wiki/Conjunction_(grammar)",
    "pos_conj_sub": "https://en.wikipedia.org/wiki/Conjunction_(grammar)",
    "pos_interjection": "https://en.wikipedia.org/wiki/Interjection",
    "art_vowel_sound": "https://en.wikipedia.org/wiki/English_articles",
    "art_consonant_sound": "https://en.wikipedia.org/wiki/English_articles",
    "art_silent_h": "https://en.wikipedia.org/wiki/English_articles",
    "art_unique": "https://en.wikipedia.org/wiki/Definite_article",
    "art_superlative": "https://en.wikipedia.org/wiki/English_articles",
    "art_river": "https://en.wikipedia.org/wiki/English_articles",
    "art_zero_country": "https://en.wikipedia.org/wiki/Zero_article",
    "art_zero_meal": "https://en.wikipedia.org/wiki/Zero_article",
    "art_zero_language": "https://en.wikipedia.org/wiki/Zero_article",
    "art_instrument": "https://en.wikipedia.org/wiki/English_articles",
    "art_profession": "https://en.wikipedia.org/wiki/English_articles",
    "art_ordinal": "https://en.wikipedia.org/wiki/English_articles",
    "art_exclamation": "https://en.wikipedia.org/wiki/English_articles",
    "art_abbreviation": "https://en.wikipedia.org/wiki/English_articles",
    "art_fixed_phrase": "https://en.wikipedia.org/wiki/English_articles",
    "art_the_adjective": "https://en.wikipedia.org/wiki/Nominalized_adjective",
    "art_geographical": "https://en.wikipedia.org/wiki/English_articles",
    "art_newspaper": "https://en.wikipedia.org/wiki/English_articles",
    "art_landmark": "https://en.wikipedia.org/wiki/English_articles",
    "art_zero_abstract": "https://en.wikipedia.org/wiki/Zero_article",
    "narration_present_simple": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_present_continuous": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_present_perfect": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_past_simple": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_future": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_can": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_may": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_must": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_pronoun": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_time_place": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_yesno": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_wh": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_order": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_request": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_negative_imperative": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_exclamatory": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_optative": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_universal": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_present_reporting": "https://en.wikipedia.org/wiki/Indirect_speech",
    "narration_let": "https://en.wikipedia.org/wiki/Indirect_speech",
    "fill_sva": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "fill_article": "https://en.wikipedia.org/wiki/English_articles",
    "fill_preposition": "https://en.wikipedia.org/wiki/English_prepositions",
    "fill_tense": "https://en.wikipedia.org/wiki/Grammatical_tense",
    "fill_pronoun": "https://en.wikipedia.org/wiki/Pronoun",
    "fill_adjective_adverb": "https://en.wikipedia.org/wiki/Adverb",
    "fill_comparative": "https://en.wikipedia.org/wiki/Comparison_(grammar)",
    "fill_countable": "https://en.wikipedia.org/wiki/Count_noun",
    "fill_conjunction": "https://en.wikipedia.org/wiki/Conjunction_(grammar)",
    "fill_double_negative": "https://en.wikipedia.org/wiki/Double_negative",
    "fill_phrasal": "https://en.wikipedia.org/wiki/Phrasal_verb",
    "fill_infinitive_gerund": "https://en.wikipedia.org/wiki/Gerund",
    "fill_reporting": "https://en.wikipedia.org/wiki/Indirect_speech",
    "fill_passive": "https://en.wikipedia.org/wiki/English_passive_voice",
    "fill_question_order": "https://en.wikipedia.org/wiki/Question",
    "fill_conditional": "https://en.wikipedia.org/wiki/Conditional_sentence",
    "fill_collocation": "https://en.wikipedia.org/wiki/Collocation",
    "fill_spelling": "https://en.wikipedia.org/wiki/Spelling",
    "fill_word_choice": "https://en.wikipedia.org/wiki/Word_choice",
    "fill_apostrophe": "https://en.wikipedia.org/wiki/Apostrophe",
    "err_sva": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "err_article": "https://en.wikipedia.org/wiki/English_articles",
    "err_preposition": "https://en.wikipedia.org/wiki/English_prepositions",
    "err_tense": "https://en.wikipedia.org/wiki/Grammatical_tense",
    "err_pronoun": "https://en.wikipedia.org/wiki/Pronoun",
    "err_adjective_adverb": "https://en.wikipedia.org/wiki/Adverb",
    "err_comparative": "https://en.wikipedia.org/wiki/Comparison_(grammar)",
    "err_countable": "https://en.wikipedia.org/wiki/Count_noun",
    "err_conjunction": "https://en.wikipedia.org/wiki/Conjunction_(grammar)",
    "err_double_negative": "https://en.wikipedia.org/wiki/Double_negative",
    "err_modal": "https://en.wikipedia.org/wiki/English_modal_verbs",
    "err_infinitive_gerund": "https://en.wikipedia.org/wiki/Gerund",
    "err_reporting": "https://en.wikipedia.org/wiki/Indirect_speech",
    "err_passive": "https://en.wikipedia.org/wiki/English_passive_voice",
    "err_question_order": "https://en.wikipedia.org/wiki/Question",
    "err_conditional": "https://en.wikipedia.org/wiki/Conditional_sentence",
    "err_redundancy": "https://en.wikipedia.org/wiki/Pleonasm",
    "err_spelling": "https://en.wikipedia.org/wiki/Spelling",
    "err_word_choice": "https://en.wikipedia.org/wiki/Word_choice",
    "err_apostrophe": "https://en.wikipedia.org/wiki/Apostrophe",
    "voice_present_simple": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_past_simple": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_present_continuous": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_past_continuous": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_present_perfect": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_past_perfect": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_future_simple": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_modal_can": "https://en.wikipedia.org/wiki/English_modal_verbs",
    "voice_modal_must": "https://en.wikipedia.org/wiki/English_modal_verbs",
    "voice_interrogative_yesno": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_wh_question": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_imperative": "https://en.wikipedia.org/wiki/Imperative_mood",
    "voice_imperative_negative": "https://en.wikipedia.org/wiki/Imperative_mood",
    "voice_double_object": "https://en.wikipedia.org/wiki/Ditransitive_verb",
    "voice_infinitive": "https://en.wikipedia.org/wiki/Infinitive",
    "voice_gerund": "https://en.wikipedia.org/wiki/Gerund",
    "voice_phrasal": "https://en.wikipedia.org/wiki/Phrasal_verb",
    "voice_agent_omitted": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_active_from_passive": "https://en.wikipedia.org/wiki/English_passive_voice",
    "voice_reporting": "https://en.wikipedia.org/wiki/English_passive_voice",
    "tense_present_simple": "https://en.wikipedia.org/wiki/Simple_present",
    "tense_present_continuous": "https://en.wikipedia.org/wiki/Present_continuous",
    "tense_present_perfect": "https://en.wikipedia.org/wiki/Present_perfect",
    "tense_present_perfect_cont": "https://en.wikipedia.org/wiki/Present_perfect_continuous",
    "tense_past_simple": "https://en.wikipedia.org/wiki/Simple_past",
    "tense_past_continuous": "https://en.wikipedia.org/wiki/Past_continuous",
    "tense_past_perfect": "https://en.wikipedia.org/wiki/Past_perfect",
    "tense_past_perfect_cont": "https://en.wikipedia.org/wiki/Past_perfect_continuous",
    "tense_future_simple": "https://en.wikipedia.org/wiki/Simple_future",
    "tense_future_continuous": "https://en.wikipedia.org/wiki/Future_continuous",
    "tense_future_perfect": "https://en.wikipedia.org/wiki/Future_perfect",
    "tense_future_perfect_cont": "https://en.wikipedia.org/wiki/Future_perfect_continuous",
    "tense_conditional_1": "https://en.wikipedia.org/wiki/Conditional_sentence",
    "tense_conditional_2": "https://en.wikipedia.org/wiki/Conditional_sentence",
    "tense_conditional_3": "https://en.wikipedia.org/wiki/Conditional_sentence",
    "tense_time_clause_future": "https://en.wikipedia.org/wiki/Adverbial_clause",
    "tense_stative": "https://en.wikipedia.org/wiki/Stative_verb",
    "tense_passive_present": "https://en.wikipedia.org/wiki/Passive_voice",
    "tense_passive_past": "https://en.wikipedia.org/wiki/Passive_voice",
    "tense_reported": "https://en.wikipedia.org/wiki/Indirect_speech",
    "sva_singular": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_plural": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_and": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_nearest": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_either": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_each": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_indefinite": "https://en.wikipedia.org/wiki/Indefinite_pronoun",
    "sva_collective": "https://en.wikipedia.org/wiki/Collective_noun",
    "sva_news": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_pair": "https://en.wikipedia.org/wiki/Pluralia_tantum",
    "sva_there": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_one_of": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_amount": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_relative": "https://en.wikipedia.org/wiki/Relative_pronoun",
    "sva_gerund": "https://en.wikipedia.org/wiki/Gerund",
    "sva_title": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_fraction": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_majority": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_a_number": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
    "sva_the_number": "https://en.wikipedia.org/wiki/Subject-verb_agreement",
}


def write_bank(leaf, rows, target=120, section="grammar"):
    if len(rows) != target:
        raise ValueError(f"{leaf}: {len(rows)} rows, need {target}")
    kinds = {}
    for row in rows:
        kinds[row["kind"]] = kinds.get(row["kind"], 0) + 1
    if len(kinds) != 20 or any(v != 6 for v in kinds.values()):
        raise ValueError(f"{leaf}: expected 20 kinds x 6, got {kinds}")
    questions, manifest = [], []
    seen = set()
    for i, row in enumerate(rows, 1):
        key = norm(row["q_en"])
        if key in seen:
            raise ValueError(f"{leaf}: duplicate stem {row['q_en']!r}")
        seen.add(key)
        slot = SLOTS[i - 1]
        wrongs = list(row["wrongs"])
        ordered = wrongs[:]
        ordered.insert(slot, row["correct"])
        qid = f"{leaf}-{i:03d}"
        questions.append({
            "id": qid,
            "q": {"en": row["q_en"], "as": row["q_as"]},
            "options": [{"en": a, "as": b} for a, b in ordered],
            "correct": slot,
            "explanation": {"en": row["exp_en"], "as": row["exp_as"]},
            "difficulty": "hard",
            "_kind": row["kind"],
            "_args": row["args"],
            "source": SOURCE[row["kind"]],
        })
        manifest.append({
            "id": qid, "kind": row["kind"], "args": row["args"],
            "expected_en": row["correct"][0], "expected_as": row["correct"][1],
        })
    data_dir = os.path.join(os.path.dirname(DATA), section)
    path = os.path.join(data_dir, leaf, "question-001.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(questions, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    os.makedirs(VERIFY, exist_ok=True)
    json.dump({"leaf": leaf, "target": target, "items": manifest},
              open(os.path.join(VERIFY, f"combo-english-{leaf}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(f"{leaf}: {len(questions)} questions, {len(kinds)} kinds")

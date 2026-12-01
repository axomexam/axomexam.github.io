#!/usr/bin/env python3
"""Build the hard 120-item parts-of-speech bank."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from combo_english_bank import add, opt, write_bank

CATEGORY = {
    "pos_noun_person": ("noun", "বিশেষ্য"),
    "pos_noun_place": ("noun", "বিশেষ্য"),
    "pos_noun_thing": ("noun", "বিশেষ্য"),
    "pos_pronoun": ("pronoun", "সৰ্বনাম"),
    "pos_pronoun_poss": ("pronoun", "সৰ্বনাম"),
    "pos_pronoun_refl": ("pronoun", "সৰ্বনাম"),
    "pos_verb_action": ("verb", "ক্ৰিয়া"),
    "pos_verb_linking": ("verb", "ক্ৰিয়া"),
    "pos_verb_aux": ("verb", "ক্ৰিয়া"),
    "pos_adj_quality": ("adjective", "বিশেষণ"),
    "pos_adj_quantity": ("adjective", "বিশেষণ"),
    "pos_adj_demonstrative": ("adjective", "বিশেষণ"),
    "pos_adv_manner": ("adverb", "ক্ৰিয়াবিশেষণ"),
    "pos_adv_time": ("adverb", "ক্ৰিয়াবিশেষণ"),
    "pos_adv_place": ("adverb", "ক্ৰিয়াবিশেষণ"),
    "pos_prep_place": ("preposition", "পদান্বয়ী অব্যয়"),
    "pos_prep_time": ("preposition", "পদান্বয়ী অব্যয়"),
    "pos_conj_coord": ("conjunction", "সংযোজক"),
    "pos_conj_sub": ("conjunction", "সংযোজক"),
    "pos_interjection": ("interjection", "আবেগসূচক অব্যয়"),
}
WRONGS = {
    "noun": ("verb", "adjective", "adverb"),
    "pronoun": ("noun", "adjective", "verb"),
    "verb": ("noun", "adverb", "adjective"),
    "adjective": ("adverb", "noun", "verb"),
    "adverb": ("adjective", "preposition", "noun"),
    "preposition": ("adverb", "conjunction", "verb"),
    "conjunction": ("preposition", "adverb", "pronoun"),
    "interjection": ("noun", "adjective", "conjunction"),
}
AS_WRONG = {
    "noun": "বিশেষ্য", "pronoun": "সৰ্বনাম", "verb": "ক্ৰিয়া",
    "adjective": "বিশেষণ", "adverb": "ক্ৰিয়াবিশেষণ",
    "preposition": "পদান্বয়ী অব্যয়", "conjunction": "সংযোজক",
    "interjection": "আবেগসূচক অব্যয়",
}
REASON = {
    "pos_noun_person": ("names a person", "এজন ব্যক্তিৰ নাম সূচায়"),
    "pos_noun_place": ("names a place", "এটা ঠাইৰ নাম সূচায়"),
    "pos_noun_thing": ("names a thing or idea", "বস্তু বা ধাৰণাৰ নাম সূচায়"),
    "pos_pronoun": ("stands in place of a noun", "বিশেষ্যৰ সলনি ব্যৱহাৰ হয়"),
    "pos_pronoun_poss": ("shows ownership", "মালিকানা দেখুৱায়"),
    "pos_pronoun_refl": ("refers back to the subject", "কৰ্তাৰ ওপৰত ঘূৰি আহে"),
    "pos_verb_action": ("expresses an action", "কাৰ্য প্ৰকাশ কৰে"),
    "pos_verb_linking": ("links the subject to a description", "কৰ্তাক বিৱৰণৰ সৈতে সংযোগ কৰে"),
    "pos_verb_aux": ("helps another verb", "আন এটা ক্ৰিয়াক সহায় কৰে"),
    "pos_adj_quality": ("describes a noun", "বিশেষ্যক বৰ্ণনা কৰে"),
    "pos_adj_quantity": ("shows quantity", "পৰিমাণ দেখুৱায়"),
    "pos_adj_demonstrative": ("points to a noun", "বিশেষ্যলৈ আঙুলিয়াই দিয়ে"),
    "pos_adv_manner": ("shows how an action is done", "কাৰ্য কেনেকৈ হয় দেখুৱায়"),
    "pos_adv_time": ("shows when", "কেতিয়া হয় দেখুৱায়"),
    "pos_adv_place": ("shows where", "ক'ত হয় দেখুৱায়"),
    "pos_prep_place": ("shows position", "স্থান দেখুৱায়"),
    "pos_prep_time": ("shows time", "সময় দেখুৱায়"),
    "pos_conj_coord": ("joins equal parts", "সমান অংশ সংযোগ কৰে"),
    "pos_conj_sub": ("joins a dependent clause", "পৰাধীন বাক্যাংশ সংযোগ কৰে"),
    "pos_interjection": ("expresses sudden feeling", "আচমকা অনুভৱ প্ৰকাশ কৰে"),
}

DATA = {
    "pos_noun_person": [
        ("boy", "The boy runs fast."), ("teacher", "The teacher explained the lesson."),
        ("doctor", "The doctor treated the patient."), ("farmer", "The farmer grows rice."),
        ("girl", "The girl sang a song."), ("engineer", "The engineer designed the bridge."),
    ],
    "pos_noun_place": [
        ("Assam", "Assam is famous for tea."), ("Guwahati", "Guwahati is on the Brahmaputra."),
        ("school", "The school opens at nine."), ("market", "We buy vegetables in the market."),
        ("village", "My village has a small pond."), ("London", "London is a large city."),
    ],
    "pos_noun_thing": [
        ("book", "She bought a new book."), ("table", "The table is made of wood."),
        ("honesty", "Honesty is the best policy."), ("courage", "Courage helps us face danger."),
        ("river", "The river flows quietly."), ("kindness", "Kindness costs nothing."),
    ],
    "pos_pronoun": [
        ("He", "He plays football."), ("She", "She writes poems."),
        ("They", "They live in Delhi."), ("We", "We study together."),
        ("I", "I like mangoes."), ("You", "You should rest."),
    ],
    "pos_pronoun_poss": [
        ("My", "My bag is heavy."), ("Your", "Your answer is correct."),
        ("His", "His car is new."), ("Her", "Her voice is sweet."),
        ("Our", "Our team won the match."), ("Their", "Their house is near the river."),
    ],
    "pos_pronoun_refl": [
        ("myself", "I hurt myself while cooking."), ("yourself", "You should protect yourself."),
        ("himself", "He blamed himself for the loss."), ("herself", "She taught herself to paint."),
        ("ourselves", "We enjoyed ourselves at the fair."),
        ("themselves", "They built the shed themselves."),
    ],
    "pos_verb_action": [
        ("runs", "He runs every morning."), ("writes", "She writes a letter."),
        ("cook", "They cook dinner together."), ("sing", "We sing patriotic songs."),
        ("bought", "I bought a new pen."), ("played", "The boys played cricket."),
    ],
    "pos_verb_linking": [
        ("is", "She is a teacher."), ("are", "The apples are fresh."),
        ("was", "The film was boring."), ("were", "The children were happy."),
        ("seem", "They seem tired."), ("became", "He became a doctor."),
    ],
    "pos_verb_aux": [
        ("has", "She has finished the work."), ("have", "They have left the hall."),
        ("can", "He can solve the puzzle."), ("will", "We will meet tomorrow."),
        ("is", "The baby is sleeping."), ("do", "I do not know him."),
    ],
    "pos_adj_quality": [
        ("beautiful", "The beautiful garden attracts birds."),
        ("brave", "The brave soldier fought well."),
        ("sweet", "She has a sweet voice."), ("honest", "He is an honest officer."),
        ("cold", "The cold wind blew strongly."),
        ("intelligent", "The intelligent girl solved it quickly."),
    ],
    "pos_adj_quantity": [
        ("Many", "Many students attended the class."), ("Few", "Few people knew the answer."),
        ("Several", "Several books are on the table."),
        ("Some", "Some milk is left in the glass."), ("All", "All members agreed."),
        ("Three", "Three boys joined the team."),
    ],
    "pos_adj_demonstrative": [
        ("This", "This book is mine."), ("That", "That house is old."),
        ("These", "These flowers smell sweet."), ("Those", "Those birds fly south."),
        ("This", "This road leads to the temple."), ("Those", "Those mangoes are ripe."),
    ],
    "pos_adv_manner": [
        ("quickly", "She walked quickly to the station."),
        ("slowly", "The tortoise moved slowly."),
        ("carefully", "He handled the glass carefully."),
        ("loudly", "The children shouted loudly."),
        ("bravely", "The soldier fought bravely."), ("softly", "She spoke softly."),
    ],
    "pos_adv_time": [
        ("yesterday", "We met yesterday."), ("today", "She is busy today."),
        ("tomorrow", "He will return tomorrow."), ("now", "They are playing now."),
        ("soon", "The train will arrive soon."), ("always", "She always helps others."),
    ],
    "pos_adv_place": [
        ("here", "Please sit here."), ("there", "The keys are there."),
        ("outside", "The children are playing outside."), ("upstairs", "She went upstairs."),
        ("everywhere", "We searched everywhere."), ("nearby", "A shop is nearby."),
    ],
    "pos_prep_place": [
        ("in", "The book is in the bag."), ("on", "The pen is on the table."),
        ("under", "The cat is under the chair."), ("behind", "The car is behind the house."),
        ("between", "The school is between two temples."),
        ("near", "The river flows near the village."),
    ],
    "pos_prep_time": [
        ("at", "The meeting starts at nine."), ("on", "We meet on Monday."),
        ("in", "She was born in June."), ("before", "Wash your hands before dinner."),
        ("after", "We rested after lunch."), ("during", "He slept during the film."),
    ],
    "pos_conj_coord": [
        ("and", "Ram and Shyam are friends."), ("but", "She was tired but happy."),
        ("or", "Tea or coffee is fine."), ("so", "It rained, so we stayed home."),
        ("for", "He was late, for the bus broke down."),
        ("yet", "The task was hard, yet they finished it."),
    ],
    "pos_conj_sub": [
        ("because", "He stayed home because he was ill."),
        ("Although", "Although it rained, the match continued."),
        ("If", "If you work hard, you will pass."), ("when", "We left when the bell rang."),
        ("unless", "You will fail unless you practise."), ("while", "She read while he cooked."),
    ],
    "pos_interjection": [
        ("Oh", "Oh, I forgot my keys."), ("Alas", "Alas, the team lost the match."),
        ("Hurray", "Hurray, we won the trophy!"), ("Wow", "Wow, what a beautiful view!"),
        ("Hello", "Hello, how are you?"), ("Bravo", "Bravo, you performed well!"),
    ],
}

rows = []
for kind, items in DATA.items():
    cat_en, cat_as = CATEGORY[kind]
    reason_en, reason_as = REASON[kind]
    for word, sentence in items:
        q_en = f'Identify the part of speech of "{word}" in: "{sentence}"'
        q_as = f'"{sentence}" বাক্যটোত "{word}" ৰ শব্দৰ প্ৰকাৰ নিৰ্ণয় কৰা।'
        exp_en = f'"{word}" {reason_en}, so it is a {cat_en}. The correct answer is "{cat_en}".'
        exp_as = f'"{word}" য়ে {reason_as}, সেয়ে ই {cat_as}। শুদ্ধ উত্তৰ "{cat_as}"।'
        correct = opt(cat_en, cat_as)
        wrongs = [opt(w, AS_WRONG[w]) for w in WRONGS[cat_en]]
        add(rows, q_en, q_as, correct, wrongs, exp_en, exp_as, kind,
            {"word": word, "category": cat_en})

write_bank("parts-of-speech", rows)

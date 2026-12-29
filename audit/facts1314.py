"""Batch 1314, national and international news: each row is completed with its own key in both
languages, and the seven question-form rows are set by hand."""
import json

QS = json.load(open('/tmp/b1314.json', encoding='utf8'))
ROWS = {}

HAND = {
 2: ('According to the UN World Urbanization Prospects 2025, Jakarta is the most populous city in the world.',
     'ৰাষ্ট্ৰসংঘৰ বিশ্ব নগৰায়ন পূৰ্বানুমান ২০২৫ অনুসৰি জাকাৰ্টা বিশ্বৰ আটাইতকৈ জনবহুল চহৰ।'),
 22: ('Madurai was ranked the dirtiest city in India in Swachh Survekshan 2024-25.',
      'স্বচ্ছ সৰ্বেক্ষণ ২০২৪-২৫ ত মাদুৰাই ভাৰতৰ আটাইতকৈ অপৰিষ্কাৰ চহৰ হিচাপে স্থান পায়।'),
 29: ('From 1 January 2026, India announced zero duty on 100 per cent of Australian tariff lines.',
      '২০২৬ চনৰ ১ জানুৱাৰীৰপৰা ভাৰতে অষ্ট্ৰেলিয়াৰ ১০০ শতাংশ শুল্ক শাখাত শূন্য শুল্ক ঘোষণা কৰে।'),
 58: ('The Woraiyur cotton sari of Tamil Nadu received a GI tag in December 2025.',
      'তামিলনাডুৰ ৱোৰাইয়ুৰ কপাহী চাৰীয়ে ২০২৫ চনৰ ডিচেম্বৰত জিআই টেগ লাভ কৰে।'),
 70: ('According to the Numbeo Safety Index 2026, Mangaluru was ranked the safest Indian city.',
      'নাম্বিঅ’ সুৰক্ষা সূচক ২০২৬ অনুসৰি মংগালুৰু ভাৰতৰ আটাইতকৈ সুৰক্ষিত চহৰ হিচাপে স্থান পায়।'),
 72: ('Vidarbha won its maiden Vijay Hazare Trophy in the 2025-26 season.',
      'বিদৰ্ভই ২০২৫-২৬ শিতানত নিজৰ প্ৰথম বিজয় হাজাৰে ট্ৰফী জিকে।'),
 76: ('Karnataka emerged as the overall champion of the Khelo India Beach Games 2026.',
      'কেৰালাক্ৰমে ২০২৬ খেলো ইণ্ডিয়া বীচ গেমছৰ সামগ্ৰিক চেম্পিয়ন হয়।'),
}

for i, q in enumerate(QS):
    if i in HAND:
        fact_en, fact_as = HAND[i]
    else:
        fact_en = f'{q["q"]["en"].strip().rstrip("?")} {q["options"][q["correct"]]["en"]}.'
        fact_as = f'{q["q"]["as"].strip().rstrip("?")} {q["options"][q["correct"]]["as"]}।'
    ROWS[i] = (fact_en, fact_as)

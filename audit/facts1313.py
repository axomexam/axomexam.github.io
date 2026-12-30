"""Batch 1313, government schemes and launches: each row is completed with its own key in both
languages, and the three question-form rows are set by hand."""
import json

BASE = '/tmp/b1313.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}

HAND = {
 16: ('According to the UNEP Emissions Gap Report 2025, global greenhouse gas emissions reached a record 57.7 GtCO2e in 2024.',
      'ইউএনইপিৰ নিৰ্গমন ব্যৱধান প্ৰতিবেদন ২০২৫ অনুসৰি ২০২৪ চনত বিশ্বৰ গ্ৰীনহাউচ গেছ নিৰ্গমন অভিলেখ ৫৭.৭ গিগাটন CO2 সমতুল্যত উপনীত হয়।'),
 47: ('K. N. Balagopal presented Kerala FY27 budget in January 2026.',
      '২০২৬ চনৰ জানুৱাৰীত কে. এন. বালাগোপালে কেৰালাৰ FY27 বাজেট প্ৰদান কৰে।'),
 90: ('Alwar district became India first district to achieve 100 per cent insurance coverage in February 2026.',
      '২০২৬ চনৰ ফেব্ৰুৱাৰীত আলৱাৰ জিলা ১০০ শতাংশ বীমা সুৰক্ষা লাভ কৰা ভাৰতৰ প্ৰথম জিলা হয়।'),
 62: ('ESIC extended the registration window for the SPREE 2025 scheme till 31 January 2026.',
      'ইএছআইচিয়ে SPREE ২০২৫ আঁচনিৰ পঞ্জীয়নৰ সময়সীমা ২০২৬ চনৰ ৩১ জানুৱাৰীলৈ বঢ়ায়।'),
}

for i, q in enumerate(QS):
    if i in HAND:
        fact_en, fact_as = HAND[i]
    else:
        fact_en = f'{q["q"]["en"].strip().rstrip("?")} {q["options"][q["correct"]]["en"]}.'
        fact_as = f'{q["q"]["as"].strip().rstrip("?")} {q["options"][q["correct"]]["as"]}।'
    ROWS[i] = (fact_en, fact_as)

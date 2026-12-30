"""Batch 1317, Indian art and culture: every row is completed with its own key in both languages."""
import json

QS = json.load(open('/tmp/b1317.json', encoding='utf8'))
ROWS = {}

HAND = {
 88: ('The Bharat Ratna is the highest civilian award of India, above the Padma Vibhushan.',
      'ভাৰতৰ সৰ্বোচ্চ অসামৰিক সন্মান ভাৰত ৰত্ন, পদ্ম বিভূষণৰ ওপৰত।'),
 149: ('The great Buddhist stupa of Sanchi stands in Madhya Pradesh, near Bhopal.',
       'সাঁচীৰ মহান বৌদ্ধ স্তূপ মধ্যপ্ৰদেশত, ভূপালৰ ওচৰত অৱস্থিত।'),
 196: ('Sawai Jai Singh II commissioned the Jantar Mantar observatories, the astronomer king of Jaipur.',
       'জয়পুৰৰ জ্যোতিৰ্বিজ্ঞানী ৰজা দ্বিতীয় সাৱাই জয় সিংহে যন্তৰ মন্তৰ নিৰীক্ষণশালা নিৰ্মাণ কৰাইছিল।'),
}

for i, q in enumerate(QS):
    if i in HAND:
        ROWS[i] = HAND[i]
        continue
    stem = q['q']['en'].strip().rstrip('?')
    fact_en = f'{stem} {q["options"][q["correct"]]["en"]}.'
    fact_as = f'{q["q"]["as"].strip().rstrip("?")} {q["options"][q["correct"]]["as"]}।'
    ROWS[i] = (fact_en, fact_as)

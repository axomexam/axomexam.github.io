"""Batch 1318, Indian economy: every row is completed with its own key in both languages."""
import json

QS = json.load(open('/tmp/b1318.json', encoding='utf8'))
ROWS = {}

HAND = {
 22: ('The GST Council, the body that decides GST rates, is headed by the Union Finance Minister.',
      'জিএছটি হাৰ নিৰ্ধাৰণ কৰা জিএছটি পৰিষদৰ অধ্যক্ষ কেন্দ্ৰীয় বিত্তমন্ত্ৰী।'),
 71: ('The Monetary Policy Committee has six members, three from the RBI and three appointed by the government.',
      'মুদ্ৰা নীতি সমিতিত ছজন সদস্য আছে, তিনিজন আৰবিআইৰপৰা আৰু তিনিজন চৰকাৰে নিযুক্তি দিয়ে।'),
 85: ('The Finance Commission, the constitutional body that devolves central taxes, is set up every five years.',
      'কেন্দ্ৰীয় কৰ বিতৰণ কৰা সাংবিধানিক সংস্থা বিত্ত আয়োগ প্ৰতি পাঁচ বছৰত গঠন কৰা হয়।'),
}

for i, q in enumerate(QS):
    if i in HAND:
        ROWS[i] = HAND[i]
        continue
    stem = q['q']['en'].strip().rstrip('?')
    fact_en = f'{stem} {q["options"][q["correct"]]["en"]}.'
    fact_as = f'{q["q"]["as"].strip().rstrip("?")} {q["options"][q["correct"]]["as"]}।'
    ROWS[i] = (fact_en, fact_as)

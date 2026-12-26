# Batch 967 repair.
# Row 22 asked which team has won the most IPL titles. Mumbai Indians and Chennai Super Kings
# stand level on five titles, so the key did not answer the stem uniquely, and the count also
# moves with every season. The row now asks who runs the league, a fact that cannot drift.
STEM = {
22: ('The Indian Premier League is organised by which body?',
     'ইণ্ডিয়ান প্ৰিমিয়াৰ লীগ কোন সংস্থাই আয়োজন কৰে?'),
}
OPT = {
22: [(0, 'BCCI', 'বিচিচিআই'), (1, 'ICC', 'আইচিচি'),
     (2, 'IOA', 'আইঅ’এ'), (3, 'FIH', 'এফআইএইচ')],
}
KEY = {22: 0}
GLOSS = {
'BCCI': ('the Indian cricket board', 'ভাৰতীয় ক্ৰিকেট ব’ৰ্ড'),
'ICC': ('the world cricket body', 'বিশ্ব ক্ৰিকেট সংস্থা'),
'IOA': ('the Indian Olympic body', 'ভাৰতীয় অলিম্পিক সংস্থা'),
'FIH': ('the world hockey body', 'বিশ্ব হকী সংস্থা'),
}

# Batch 965 repair.
#
# Row 67 carried a fixed date (12 September) for World First Aid Day, which is observed on the
# second Saturday of September and therefore moves every year. The row now asks for the month,
# which never moves, and the option set is rebuilt around it.
STEM = {
67: ('World First Aid Day is observed on the second Saturday of which month?',
     'বিশ্ব প্ৰাথমিক চিকিৎসা দিৱস কোন মাহৰ দ্বিতীয় শনিবাৰে পালন কৰা হয়?'),
}
OPT = {
67: [(0, 'August', 'আগষ্ট'), (1, 'September', 'ছেপ্টেম্বৰ'),
     (2, 'October', 'অক্টোবৰ'), (3, 'November', 'নৱেম্বৰ')],
}
KEY = {67: 1}
GLOSS = {
'August': ('the eighth month', 'অষ্টম মাহ'),
'September': ('the ninth month', 'নৱম মাহ'),
'October': ('the tenth month', 'দশম মাহ'),
'November': ('the eleventh month', 'একাদশ মাহ'),
'January': ('the first month of the year', 'বছৰৰ প্ৰথম মাহ'),
'Last Sunday of January': ('the moving January date', 'জানুৱাৰীৰ সলনি হোৱা তাৰিখ'),
'second Saturday of September': ('the moving September date', 'ছেপ্টেম্বৰৰ সলনি হোৱা তাৰিখ'),
}

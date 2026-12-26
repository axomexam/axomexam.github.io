# Batch 964 repairs.
#
# Row 15 asked the highest award "for children" with the National Bravery Award as key; the
# stem now asks the award for a child's bravery, which is what the key is.
# Rows 75 and 76 printed their own answer ("named after whom" with the same name in the stem),
# so they now name the epic figure by his role.
# Row 97 repeated row 23 word for word; it now asks the year the Dhyan Chand Award began (2002).
STEM = {
15: ('Which award is given to children for acts of bravery?',
     'কোন বঁটাই শিশুক সাহসৰ কামৰ বাবে দিয়া হয়?'),
75: ('The award for coaches takes its name from which teacher of the Pandavas in the Mahabharata?',
     'প্ৰশিক্ষকৰ বঁটাই মহাভাৰতৰ পাণ্ডৱৰ কোন গুৰুৰ নাম লৈছে?'),
76: ('The award for sportspersons takes its name from which archer of the Mahabharata?',
     'ক্ৰীড়াবিদৰ বঁটাই মহাভাৰতৰ কোন ধনুৰ্দ্ধৰৰ নাম লৈছে?'),
97: ('In which year was the Dhyan Chand Award instituted?',
     'ধ্যানচান্দ বঁটা কোন বছৰত প্ৰতিষ্ঠা কৰা হৈছিল?'),
}
KEY = {97: 2}
OPT = {97: [(0, '1961', '1961'), (1, '1985', '1985'), (2, '2002', '2002'), (3, '1994', '1994')]}

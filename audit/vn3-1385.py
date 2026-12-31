"""Venn diagrams, batch 1385, rows 64-95."""
R = {}
T = {}
X = {}
S = {}
N = {}

S[66] = ("In a group of 72 people, 40 like Biology, 33 like Physics and 17 like both. How many like neither?",
 "72 জনৰ এটা দলত 40 জনে জীৱবিজ্ঞান, 33 জনে পদাৰ্থবিজ্ঞান আৰু 17 জনে দুয়োটা ভাল পায়। কিমানে কোনো এটা ভাল নাপায়?",
 [("12", "12"), ("18", "18"), ("14", "14"), ("16", "16")], 3)
S[70] = ("In a group of 62 people, 36 like Walking, 28 like Jogging and 12 like both. How many like neither?",
 "62 জনৰ এটা দলত 36 জনে খোজ কাঢ়িবলৈ, 28 জনে দৌৰিবলৈ আৰু 12 জনে দুয়োটা ভাল পায়। কিমানে কোনো এটা ভাল নাপায়?",
 [("10", "10"), ("6", "6"), ("12", "12"), ("8", "8")], 0)

R[64] = (
 "The union is 40 + 33 - 17 = 56. 58 and 54 are near misses, and 73 adds the totals without the overlap. "
 "Check: 56 people like at least one of the two subjects.",
 "সংযোগ 40 + 33 - 17 = 56। 58 আৰু 54 ওচৰৰ ভুল, আৰু 73 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 56 জনে দুয়ো "
 "বিষয়ৰ অন্ততঃ এটা ভাল পায়।")

R[65] = (
 "Only Physics is 33 - 17 = 16. 33 is the whole physics circle, and 18 and 50 are wrong subtractions. "
 "Check: 16 people like only Physics.",
 "কেৱল পদাৰ্থবিজ্ঞান 33 - 17 = 16। 33 গোটেই পদাৰ্থ বৃত্ত, আৰু 18 তথা 50 ভুল বিয়োগ। পৰীক্ষা: 16 জনে কেৱল "
 "পদাৰ্থবিজ্ঞান ভাল পায়।")

R[66] = (
 "The union is 56, so those outside both are 72 - 56 = 16. 18 and 14 are wrong subtractions, and 12 would need a "
 "larger overlap. Check: 16 people like neither subject.",
 "সংযোগ 56, গতিকে দুয়োৰ বাহিৰত থকা 72 - 56 = 16। 18 আৰু 14 ভুল বিয়োগ, আৰু 12 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 16 জনে কোনো বিষয় ভাল নাপায়।")

R[67] = (
 "Exactly one is 56 - 17 = 39, the same as (40 - 17) + (33 - 17). 56 counts the 17 twice, and 41 and 73 are wrong. "
 "Check: 39 people like exactly one of the two subjects.",
 "ঠিক এটা 56 - 17 = 39, যি (40 - 17) + (33 - 17) ৰ সমান। 56 এ 17 জনক দুবাৰ গণে, আৰু 41 তথা 73 ভুল। পৰীক্ষা: 39 "
 "জনে দুয়ো বিষয়ৰ ঠিক এটাহে ভাল পায়।")

R[68] = (
 "The union is 36 + 28 - 12 = 52. 54 and 50 are near misses, and 64 adds the totals without the overlap. "
 "Check: 52 people like at least one of the two activities.",
 "সংযোগ 36 + 28 - 12 = 52। 54 আৰু 50 ওচৰৰ ভুল, আৰু 64 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 52 জনে দুয়ো "
 "কাৰ্যৰ অন্ততঃ এটা ভাল পায়।")

R[69] = (
 "Only Jogging is 28 - 12 = 16. 28 is the whole jogging circle, and 18 and 40 are wrong subtractions. "
 "Check: 16 people like only Jogging.",
 "কেৱল দৌৰা 28 - 12 = 16। 28 গোটেই দৌৰা বৃত্ত, আৰু 18 তথা 40 ভুল বিয়োগ। পৰীক্ষা: 16 জনে কেৱল দৌৰিবলৈ ভাল পায়।")

R[70] = (
 "The union is 52, so those outside both are 62 - 52 = 10. 12 and 8 are wrong subtractions, and 6 would need a larger "
 "overlap. Check: 10 people like neither activity.",
 "সংযোগ 52, গতিকে দুয়োৰ বাহিৰত থকা 62 - 52 = 10। 12 আৰু 8 ভুল বিয়োগ, আৰু 6 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 10 জনে কোনো কাৰ্য ভাল নাপায়।")

R[71] = (
 "Exactly one is 52 - 12 = 40, the same as (36 - 12) + (28 - 12). 52 counts the 12 twice, and 42 and 64 are wrong. "
 "Check: 40 people like exactly one of the two activities.",
 "ঠিক এটা 52 - 12 = 40, যি (36 - 12) + (28 - 12) ৰ সমান। 52 এ 12 জনক দুবাৰ গণে, আৰু 42 তথা 64 ভুল। পৰীক্ষা: 40 "
 "জনে দুয়ো কাৰ্যৰ ঠিক এটাহে ভাল পায়।")

R[72] = (
 "Inclusion and exclusion gives 65 + 58 + 52 - 22 - 18 - 16 + 8 = 127. 130 and 124 come from a wrong correction, and "
 "175 is the plain sum of the three fruits. "
 "Check: 127 people use at least one of the three fruits.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 65 + 58 + 52 - 22 - 18 - 16 + 8 = 127। 130 আৰু 124 ভুল শুদ্ধিৰ পৰা, আৰু 175 তিনিও "
 "ফলৰ সৰল যোগফল। পৰীক্ষা: 127 জনে তিনিওটা ফলৰ অন্ততঃ এটা ব্যৱহাৰ কৰে।")

R[73] = (
 "The union is 127, so those using none of the three number 130 - 127 = 3. 5 and 1 are wrong subtractions, and 127 is "
 "the union. Check: 3 people use none of the three fruits.",
 "সংযোগ 127, গতিকে তিনিওটা নব্যৱহাৰ কৰা লোক 130 - 127 = 3। 5 আৰু 1 ভুল বিয়োগ, আৰু 127 সংযোগ। পৰীক্ষা: 3 জনে "
 "তিনিওটা ফলৰ এটাও ব্যৱহাৰ নকৰে।")

R[74] = (
 "Only Apple is 65 - 22 - 16 + 8 = 35. 37 and 33 add or drop the triple, and 65 is the whole apple circle. "
 "Check: 35 people use only Apple.",
 "কেৱল আপেল 65 - 22 - 16 + 8 = 35। 37 আৰু 33 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 65 গোটেই আপেল বৃত্ত। পৰীক্ষা: 35 জনে "
 "কেৱল আপেল ব্যৱহাৰ কৰে।")

R[75] = (
 "Exactly two is (22 - 8) + (18 - 8) + (16 - 8) = 14 + 10 + 8 = 32, the pairwise total 56 minus three times the triple "
 "24. 56 counts the triple three times, 35 and 29 are wrong corrections. "
 "Check: 32 people use exactly two of the three fruits.",
 "ঠিক দুটা হ'ল (22 - 8) + (18 - 8) + (16 - 8) = 14 + 10 + 8 = 32, যোৰৰ মুঠ 56 ৰ পৰা তিনিৰ তিনিগুণ 24 বাদ। 56 এ "
 "তিনিওটা তিনিবাৰ গণে, 35 আৰু 29 ভুল শুদ্ধি। পৰীক্ষা: 32 জনে তিনিওটা ফলৰ ঠিক দুটা ব্যৱহাৰ কৰে।")

R[76] = (
 "Inclusion and exclusion gives 48 + 42 + 38 - 16 - 14 - 12 + 6 = 92. 95 and 89 come from a wrong correction, and 128 "
 "is the plain sum of the three skills. "
 "Check: 92 people use at least one of the three skills.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 48 + 42 + 38 - 16 - 14 - 12 + 6 = 92। 95 আৰু 89 ভুল শুদ্ধিৰ পৰা, আৰু 128 তিনিও "
 "দক্ষতাৰ সৰল যোগফল। পৰীক্ষা: 92 জনে তিনিওটা দক্ষতাৰ অন্ততঃ এটা ব্যৱহাৰ কৰে।")

R[77] = (
 "The union is 92, so those using none number 95 - 92 = 3. 5 and 1 are wrong subtractions, and 92 is the union. "
 "Check: 3 people use none of the three skills.",
 "সংযোগ 92, গতিকে কোনো নব্যৱহাৰ কৰা লোক 95 - 92 = 3। 5 আৰু 1 ভুল বিয়োগ, আৰু 92 সংযোগ। পৰীক্ষা: 3 জনে তিনিওটা "
 "দক্ষতাৰ এটাও ব্যৱহাৰ নকৰে।")

R[78] = (
 "Only Reading is 48 - 16 - 12 + 6 = 26. 28 and 24 add or drop the triple, and 48 is the whole reading circle. "
 "Check: 26 people use only Reading.",
 "কেৱল পঢ়া 48 - 16 - 12 + 6 = 26। 28 আৰু 24 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 48 গোটেই পঢ়া বৃত্ত। পৰীক্ষা: 26 জনে "
 "কেৱল পঢ়া ব্যৱহাৰ কৰে।")

R[79] = (
 "Exactly two is (16 - 6) + (14 - 6) + (12 - 6) = 10 + 8 + 6 = 24, the pairwise total 42 minus three times the triple "
 "18. 42 counts the triple three times, 27 and 21 are wrong corrections. "
 "Check: 24 people use exactly two of the three skills.",
 "ঠিক দুটা হ'ল (16 - 6) + (14 - 6) + (12 - 6) = 10 + 8 + 6 = 24, যোৰৰ মুঠ 42 ৰ পৰা তিনিৰ তিনিগুণ 18 বাদ। 42 এ "
 "তিনিওটা তিনিবাৰ গণে, 27 আৰু 21 ভুল শুদ্ধি। পৰীক্ষা: 24 জনে তিনিওটা দক্ষতাৰ ঠিক দুটা ব্যৱহাৰ কৰে।")

R[80] = (
 "Inclusion and exclusion gives 40 + 38 + 32 - 12 - 10 - 9 + 4 = 83. 86 and 80 come from a wrong correction, and 110 "
 "is the plain sum of the three pets. "
 "Check: 83 people keep at least one of the three pets.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 40 + 38 + 32 - 12 - 10 - 9 + 4 = 83। 86 আৰু 80 ভুল শুদ্ধিৰ পৰা, আৰু 110 তিনিও "
 "পোহনৰ সৰল যোগফল। পৰীক্ষা: 83 জনে তিনিওটা পোহনৰ অন্ততঃ এটা ৰাখে।")

R[81] = (
 "The union is 83, so those keeping none number 85 - 83 = 2. 4 and 0 are wrong subtractions, and 83 is the union. "
 "Check: 2 people keep none of the three pets.",
 "সংযোগ 83, গতিকে কোনো নৰখা লোক 85 - 83 = 2। 4 আৰু 0 ভুল বিয়োগ, আৰু 83 সংযোগ। পৰীক্ষা: 2 জনে তিনিওটা পোহনৰ এটাও "
 "নৰাখে।")

R[82] = (
 "Only Cats is 40 - 12 - 9 + 4 = 23. 25 and 21 add or drop the triple, and 40 is the whole cats circle. "
 "Check: 23 people keep only Cats.",
 "কেৱল মেকুৰী 40 - 12 - 9 + 4 = 23। 25 আৰু 21 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 40 গোটেই মেকুৰী বৃত্ত। পৰীক্ষা: 23 জনে "
 "কেৱল মেকুৰী ৰাখে।")

R[83] = (
 "Exactly two is (12 - 4) + (10 - 4) + (9 - 4) = 8 + 6 + 5 = 19, the pairwise total 31 minus three times the triple "
 "12. 31 counts the triple three times, 22 and 16 are wrong corrections. "
 "Check: 19 people keep exactly two of the three pets.",
 "ঠিক দুটা হ'ল (12 - 4) + (10 - 4) + (9 - 4) = 8 + 6 + 5 = 19, যোৰৰ মুঠ 31 ৰ পৰা তিনিৰ তিনিগুণ 12 বাদ। 31 এ "
 "তিনিওটা তিনিবাৰ গণে, 22 আৰু 16 ভুল শুদ্ধি। পৰীক্ষা: 19 জনে তিনিওটা পোহনৰ ঠিক দুটা ৰাখে।")

R[84] = (
 "Inclusion and exclusion gives 70 + 62 + 58 - 24 - 20 - 18 + 9 = 137. 140 and 134 come from a wrong correction, and "
 "190 is the plain sum of the three items. "
 "Check: 137 people use at least one of the three items.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 70 + 62 + 58 - 24 - 20 - 18 + 9 = 137। 140 আৰু 134 ভুল শুদ্ধিৰ পৰা, আৰু 190 তিনিও "
 "বস্তুৰ সৰল যোগফল। পৰীক্ষা: 137 জনে তিনিওটা বস্তুৰ অন্ততঃ এটা ব্যৱহাৰ কৰে।")

R[85] = (
 "The union is 137, so those using none number 140 - 137 = 3. 5 and 1 are wrong subtractions, and 137 is the union. "
 "Check: 3 people use none of the three items.",
 "সংযোগ 137, গতিকে কোনো নব্যৱহাৰ কৰা লোক 140 - 137 = 3। 5 আৰু 1 ভুল বিয়োগ, আৰু 137 সংযোগ। পৰীক্ষা: 3 জনে তিনিওটা "
 "বস্তুৰ এটাও ব্যৱহাৰ নকৰে।")

R[86] = (
 "Only Rice is 70 - 24 - 18 + 9 = 37. 39 and 35 add or drop the triple, and 70 is the whole rice circle. "
 "Check: 37 people use only Rice.",
 "কেৱল ভাত 70 - 24 - 18 + 9 = 37। 39 আৰু 35 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 70 গোটেই ভাত বৃত্ত। পৰীক্ষা: 37 জনে "
 "কেৱল ভাত ব্যৱহাৰ কৰে।")

R[87] = (
 "Exactly two is (24 - 9) + (20 - 9) + (18 - 9) = 15 + 11 + 9 = 35, the pairwise total 62 minus three times the triple "
 "27. 62 counts the triple three times, 38 and 32 are wrong corrections. "
 "Check: 35 people use exactly two of the three items.",
 "ঠিক দুটা হ'ল (24 - 9) + (20 - 9) + (18 - 9) = 15 + 11 + 9 = 35, যোৰৰ মুঠ 62 ৰ পৰা তিনিৰ তিনিগুণ 27 বাদ। 62 এ "
 "তিনিওটা তিনিবাৰ গণে, 38 আৰু 32 ভুল শুদ্ধি। পৰীক্ষা: 35 জনে তিনিওটা বস্তুৰ ঠিক দুটা ব্যৱহাৰ কৰে।")

R[88] = (
 "Inclusion and exclusion gives 52 + 46 + 41 - 17 - 14 - 13 + 6 = 101. 104 and 98 come from a wrong correction, and 139 "
 "is the plain sum of the three colours. "
 "Check: 101 people use at least one of the three colours.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 52 + 46 + 41 - 17 - 14 - 13 + 6 = 101। 104 আৰু 98 ভুল শুদ্ধিৰ পৰা, আৰু 139 তিনিও "
 "ৰঙৰ সৰল যোগফল। পৰীক্ষা: 101 জনে তিনিওটা ৰঙৰ অন্ততঃ এটা ব্যৱহাৰ কৰে।")

R[89] = (
 "The union is 101, so those using none number 105 - 101 = 4. 6 and 2 are wrong subtractions, and 101 is the union. "
 "Check: 4 people use none of the three colours.",
 "সংযোগ 101, গতিকে কোনো নব্যৱহাৰ কৰা লোক 105 - 101 = 4। 6 আৰু 2 ভুল বিয়োগ, আৰু 101 সংযোগ। পৰীক্ষা: 4 জনে তিনিওটা "
 "ৰঙৰ এটাও ব্যৱহাৰ নকৰে।")

R[90] = (
 "Only Red is 52 - 17 - 13 + 6 = 28. 30 and 26 add or drop the triple, and 52 is the whole red circle. "
 "Check: 28 people use only Red.",
 "কেৱল ৰঙা 52 - 17 - 13 + 6 = 28। 30 আৰু 26 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 52 গোটেই ৰঙা বৃত্ত। পৰীক্ষা: 28 জনে "
 "কেৱল ৰঙা ব্যৱহাৰ কৰে।")

R[91] = (
 "Exactly two is (17 - 6) + (14 - 6) + (13 - 6) = 11 + 8 + 7 = 26, the pairwise total 44 minus three times the triple "
 "18. 44 counts the triple three times, 29 and 23 are wrong corrections. "
 "Check: 26 people use exactly two of the three colours.",
 "ঠিক দুটা হ'ল (17 - 6) + (14 - 6) + (13 - 6) = 11 + 8 + 7 = 26, যোৰৰ মুঠ 44 ৰ পৰা তিনিৰ তিনিগুণ 18 বাদ। 44 এ "
 "তিনিওটা তিনিবাৰ গণে, 29 আৰু 23 ভুল শুদ্ধি। পৰীক্ষা: 26 জনে তিনিওটা ৰঙৰ ঠিক দুটা ব্যৱহাৰ কৰে।")

R[92] = (
 "Inclusion and exclusion gives 72 + 65 + 55 - 26 - 22 - 19 + 10 = 135. 138 and 132 come from a wrong correction, and "
 "192 is the plain sum of the three modes. "
 "Check: 135 people use at least one of the three modes of transport.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 72 + 65 + 55 - 26 - 22 - 19 + 10 = 135। 138 আৰু 132 ভুল শুদ্ধিৰ পৰা, আৰু 192 তিনিও "
 "যানৰ সৰল যোগফল। পৰীক্ষা: 135 জনে তিনিওটা যানৰ অন্ততঃ এটা ব্যৱহাৰ কৰে।")

R[93] = (
 "The union is 135, so those using none number 150 - 135 = 15. 17 and 13 are wrong subtractions, and 135 is the union. "
 "Check: 15 people use none of the three modes of transport.",
 "সংযোগ 135, গতিকে কোনো নব্যৱহাৰ কৰা লোক 150 - 135 = 15। 17 আৰু 13 ভুল বিয়োগ, আৰু 135 সংযোগ। পৰীক্ষা: 15 জনে "
 "তিনিওটা যানৰ এটাও ব্যৱহাৰ নকৰে।")

R[94] = (
 "Only Train is 72 - 26 - 19 + 10 = 37. 39 and 35 add or drop the triple, and 72 is the whole train circle. "
 "Check: 37 people use only Train.",
 "কেৱল ৰেল 72 - 26 - 19 + 10 = 37। 39 আৰু 35 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 72 গোটেই ৰেল বৃত্ত। পৰীক্ষা: 37 জনে "
 "কেৱল ৰেল ব্যৱহাৰ কৰে।")

R[95] = (
 "Exactly two is (26 - 10) + (22 - 10) + (19 - 10) = 16 + 12 + 9 = 37, the pairwise total 67 minus three times the "
 "triple 30. 67 counts the triple three times, 40 and 34 are wrong corrections. "
 "Check: 37 people use exactly two of the three modes of transport.",
 "ঠিক দুটা হ'ল (26 - 10) + (22 - 10) + (19 - 10) = 16 + 12 + 9 = 37, যোৰৰ মুঠ 67 ৰ পৰা তিনিৰ তিনিগুণ 30 বাদ। 67 এ "
 "তিনিওটা তিনিবাৰ গণে, 40 আৰু 34 ভুল শুদ্ধি। পৰীক্ষা: 37 জনে তিনিওটা যানৰ ঠিক দুটা ব্যৱহাৰ কৰে।")

X[65] = ("The 17 who like both subjects sit inside the physics total, so they come out of the 33.")
X[69] = ("The 12 who like both activities sit inside the jogging total, so they come out of the 28.")
X[74] = ("Only Apple loses both of its overlaps and takes the triple back once, giving thirty-five.")
X[78] = ("Only Reading loses both of its overlaps and takes the triple back once, giving twenty-six.")
X[82] = ("Only Cats loses both of its overlaps and takes the triple back once, giving twenty-three.")
X[86] = ("Only Rice loses both of its overlaps and takes the triple back once, giving thirty-seven.")
X[90] = ("Only Red loses both of its overlaps and takes the triple back once, giving twenty-eight.")
X[94] = ("Only Train loses both of its overlaps and takes the triple back once, giving thirty-seven.")
T[64] = ("গতিকে 40 + 33 ৰ পৰা 17 এবাৰ বাদ দিলে সংযোগ 56 ওলায়, যি অন্ততঃ এটা বিষয় ভাল পোৱা লোক।")
T[65] = ("দুয়োটা বিষয় ভাল পোৱা 17 জন পদাৰ্থ বিজ্ঞানৰ মুঠৰ ভিতৰত আছে, গতিকে সিহঁতক 33 ৰ পৰা বাদ দিব লাগে।")
T[66] = ("গতিকে সংযোগ 56 আৰু দল 72, যাৰ পৰা বাহিৰত থকা লোক 16 ওলায়।")
T[68] = ("গতিকে 36 + 28 ৰ পৰা 12 এবাৰ বাদ দিলে সংযোগ 52 ওলায়, যি অন্ততঃ এটা কাৰ্য ভাল পোৱা লোক।")
T[69] = ("দুয়োটা কাৰ্য ভাল পোৱা 12 জন দৌৰা মুঠৰ ভিতৰত আছে, গতিকে সিহঁতক 28 ৰ পৰা বাদ দিব লাগে।")
T[70] = ("গতিকে সংযোগ 52 আৰু দল 62, যাৰ পৰা বাহিৰত থকা লোক 10 ওলায়।")
T[73] = ("গতিকে সংযোগ 127 আৰু লোক 130, যাৰ পৰা তিনিওটা নব্যৱহাৰ কৰা 3 ওলায়।")
T[74] = ("কেৱল আপেলে দুয়ো মিলন বাদ দিয়ে তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা পঁয়ত্ৰিশ ওলায়।")
T[77] = ("গতিকে সংযোগ 92 আৰু লোক 95, যাৰ পৰা তিনিওটা নব্যৱহাৰ কৰা 3 ওলায়।")
T[78] = ("কেৱল পঢ়াই দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা ছাব্বিশ ওলায়।")
T[81] = ("গতিকে সংযোগ 83 আৰু লোক 85, যাৰ পৰা তিনিওটা নৰখা 2 ওলায়।")
T[82] = ("কেৱল মেকুৰীয়ে দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা তেইছ ওলায়।")
T[85] = ("গতিকে সংযোগ 137 আৰু লোক 140, যাৰ পৰা তিনিওটা নব্যৱহাৰ কৰা 3 ওলায়।")
T[86] = ("কেৱল ভাতে দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা সাঁইত্ৰিশ ওলায়।")
T[89] = ("গতিকে সংযোগ 101 আৰু লোক 105, যাৰ পৰা তিনিওটা নব্যৱহাৰ কৰা 4 ওলায়।")
T[90] = ("কেৱল ৰঙাই দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা আঠাইশ ওলায়।")
T[93] = ("গতিকে সংযোগ 135 আৰু লোক 150, যাৰ পৰা তিনিওটা নব্যৱহাৰ কৰা 15 ওলায়।")
T[94] = ("কেৱল ৰেলে দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ ঘূৰাই লয়, যাৰ পৰা সাঁইত্ৰিশ ওলায়।")

X[66] = ("The union of the two subjects is 56, and the group has 72, so sixteen are outside both circles.")
X[70] = ("The union of the two activities is 52, and the group has 62, so ten are outside both circles.")
X[77] = ("The union of the three skills is 92, and the group has 95, so three are outside all three circles.")
X[81] = ("The union of the three pets is 83, and the group has 85, so two are outside all three circles.")
X[85] = ("The union of the three items is 137, and the group has 140, so three are outside all three circles.")
X[89] = ("The union of the three colours is 101, and the group has 105, so four are outside all three circles.")

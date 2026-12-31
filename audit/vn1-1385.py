"""Venn diagrams, batch 1385, rows 0-31."""
R = {}
T = {}
X = {}
S = {}
N = {}

B1 = ("In a group of 60 students, 35 like Cricket, 30 like Football and 12 like both. "
 "60 জন ছাত্ৰৰ এটা দলত 35 জনে ক্ৰিকেট, 30 জনে ফুটবল আৰু 12 জনে দুয়োটা ভাল পায়। ")
A1 = ("60 জন ছাত্ৰৰ এটা দলত 35 জনে ক্ৰিকেট, 30 জনে ফুটবল আৰু 12 জনে দুয়োটা ভাল পায়। ")
S[2] = (B1 + "How many like neither?", A1 + "কিমানে কোনো এটা ভাল নাপায়?",
 [("3", "3"), ("9", "9"), ("5", "5"), ("7", "7")], 3)

B2 = ("In a group of 80 students, 45 like Tea, 40 like Coffee and 15 like both. "
 "80 জন ছাত্ৰৰ এটা দলত 45 জনে চাহ, 40 জনে কফি আৰু 15 জনে দুয়োটা ভাল পায়। ")
A2 = ("80 জন ছাত্ৰৰ এটা দলত 45 জনে চাহ, 40 জনে কফি আৰু 15 জনে দুয়োটা ভাল পায়। ")
S[6] = (B2 + "How many like neither?", A2 + "কিমানে কোনো এটা ভাল নাপায়?",
 [("6", "6"), ("12", "12"), ("8", "8"), ("10", "10")], 3)

B3 = ("In a group of 50 students, 32 like Maths, 28 like Science and 10 like both. "
 "50 জন ছাত্ৰৰ এটা দলত 32 জনে গণিত, 28 জনে বিজ্ঞান আৰু 10 জনে দুয়োটা ভাল পায়। ")
A3 = ("50 জন ছাত্ৰৰ এটা দলত 32 জনে গণিত, 28 জনে বিজ্ঞান আৰু 10 জনে দুয়োটা ভাল পায়। ")
S[10] = (B3 + "How many like neither?", A3 + "কিমানে কোনো এটা ভাল নাপায়?",
 [("0", "0"), ("4", "4"), ("2", "2"), ("1", "1")], 0)

B4 = ("In a group of 70 students, 38 like Hindi, 34 like English and 14 like both. "
 "70 জন ছাত্ৰৰ এটা দলত 38 জনে হিন্দী, 34 জনে ইংৰাজী আৰু 14 জনে দুয়োটা ভাল পায়। ")
A4 = ("70 জন ছাত্ৰৰ এটা দলত 38 জনে হিন্দী, 34 জনে ইংৰাজী আৰু 14 জনে দুয়োটা ভাল পায়। ")
S[14] = (B4 + "How many like neither?", A4 + "কিমানে কোনো এটা ভাল নাপায়?",
 [("6", "6"), ("14", "14"), ("10", "10"), ("12", "12")], 3)

B5 = ("In a group of 45 students, 26 like Singing, 24 like Dancing and 8 like both. "
 "45 জন ছাত্ৰৰ এটা দলত 26 জনে গান, 24 জনে নাচ আৰু 8 জনে দুয়োটা ভাল পায়। ")
A5 = ("45 জন ছাত্ৰৰ এটা দলত 26 জনে গান, 24 জনে নাচ আৰু 8 জনে দুয়োটা ভাল পায়। ")
S[18] = (B5 + "How many like neither?", A5 + "কিমানে কোনো এটা ভাল নাপায়?",
 [("7", "7"), ("5", "5"), ("1", "1"), ("3", "3")], 3)

P3 = ("In a class of 110 students, 50 study Physics, 45 study Chemistry, 40 study Maths, 15 study Physics and "
 "Chemistry, 12 study Chemistry and Maths, 10 study Maths and Physics, and 5 study all three. "
 "110 জন ছাত্ৰৰ এটা শ্ৰেণীত 50 জনে পদাৰ্থবিজ্ঞান, 45 জনে ৰসায়নবিজ্ঞান, 40 জনে গণিত, 15 জনে পদাৰ্থ আৰু ৰসায়ন, "
 "12 জনে ৰসায়ন আৰু গণিত, 10 জনে গণিত আৰু পদাৰ্থ, আৰু 5 জনে তিনিওটা পঢ়ে। ")
Q3 = ("110 জন ছাত্ৰৰ এটা শ্ৰেণীত 50 জনে পদাৰ্থবিজ্ঞান, 45 জনে ৰসায়নবিজ্ঞান, 40 জনে গণিত, 15 জনে পদাৰ্থ আৰু ৰসায়ন, "
 "12 জনে ৰসায়ন আৰু গণিত, 10 জনে গণিত আৰু পদাৰ্থ, আৰু 5 জনে তিনিওটা পঢ়ে। ")
S[24] = (P3 + "How many study at least one?", Q3 + "কিমানে অন্ততঃ এটা বিষয় পঢ়ে?",
 [("106", "106"), ("103", "103"), ("100", "100"), ("135", "135")], 1)
S[25] = (P3 + "How many study only Physics?", Q3 + "কিমানে কেৱল পদাৰ্থবিজ্ঞান পঢ়ে?",
 [("32", "32"), ("28", "28"), ("30", "30"), ("50", "50")], 2)
S[26] = (P3 + "How many study none of the three?", Q3 + "কিমানে তিনিওটাৰ এটাও নপঢ়ে?",
 [("7", "7"), ("5", "5"), ("3", "3"), ("103", "103")], 0)
S[27] = (P3 + "How many study exactly two subjects?", Q3 + "কিমানে ঠিক দুটা বিষয় পঢ়ে?",
 [("37", "37"), ("25", "25"), ("22", "22"), ("19", "19")], 2)

R[0] = (
 "At least one is the union of the two sets, and the 12 who like both have been counted in both totals, so "
 "35 + 30 - 12 = 53. 55 and 51 are near misses, and 65 adds the two totals without removing the overlap. "
 "Check: 53 students like at least one of the two games.",
 "অন্ততঃ এটা মানে দুয়ো সংহতিৰ সংযোগ, আৰু দুয়োটা ভাল পোৱা 12 জন দুয়ো যোগফলতে গণা হৈছে, গতিকে 35 + 30 - 12 = 53। "
 "55 আৰু 51 ওচৰৰ ভুল, আৰু 65 এ দুয়ো যোগফল যোগ কৰি মিলনটো বাদ নিদিয়ে। পৰীক্ষা: 53 জনে অন্ততঃ এটা খেল ভাল পায়।")

R[1] = (
 "Only Cricket means the 35 cricket lovers minus the 12 who also like football: 35 - 12 = 23. 35 is the whole "
 "cricket circle, 25 is 30 - 5, and 24 is a rounding slip. "
 "Check: 23 students like only Cricket.",
 "কেৱল ক্ৰিকেট মানে 35 জন ক্ৰিকেট প্ৰেমীৰ পৰা 12 জনক বাদ দিয়া, যিসকলে ফুটবলো ভাল পায়: 35 - 12 = 23। 35 গোটেই "
 "ক্ৰিকেট বৃত্ত, 25 হ'ল 30 - 5, আৰু 24 এটা ভুল। পৰীক্ষা: 23 জনে কেৱল ক্ৰিকেট ভাল পায়।")

R[2] = (
 "The union is 35 + 30 - 12 = 53, so the students outside both circles number 60 - 53 = 7. 9 and 5 are wrong "
 "subtractions, and 3 would need a larger overlap. "
 "Check: 7 students like neither game.",
 "সংযোগ 35 + 30 - 12 = 53, গতিকে দুয়ো বৃত্তৰ বাহিৰত থকা ছাত্ৰ 60 - 53 = 7। 9 আৰু 5 ভুল বিয়োগ, আৰু 3 ৰ বাবে "
 "মিলনটো ডাঙৰ হ'ব লাগিলেহেঁতেন। পৰীক্ষা: 7 জনে কোনো খেল ভাল নাপায়।")

R[3] = (
 "Exactly one means the union minus the overlap: 53 - 12 = 41, which is also (35 - 12) + (30 - 12). 53 counts the "
 "12 twice, 43 and 65 are wrong totals. "
 "Check: 41 students like exactly one of the two games.",
 "ঠিক এটা মানে সংযোগ বিয়োগ মিলন: 53 - 12 = 41, যি (35 - 12) + (30 - 12) ৰ সমান। 53 এ 12 জনক দুবাৰ গণে, আৰু 43 "
 "তথা 65 ভুল মুঠ। পৰীক্ষা: 41 জনে দুয়ো খেলৰ ঠিক এটাহে ভাল পায়।")

R[4] = (
 "The union is 45 + 40 - 15 = 70. 72 and 68 are near misses, and 85 adds the totals without the overlap. "
 "Check: 70 students like at least one drink.",
 "সংযোগ 45 + 40 - 15 = 70। 72 আৰু 68 ওচৰৰ ভুল, আৰু 85 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 70 জনে অন্ততঃ "
 "এটা পানীয় ভাল পায়।")

R[5] = (
 "Only Tea is the tea circle minus the overlap: 45 - 15 = 30. 45 is the whole tea circle, and 32 and 31 are wrong "
 "subtractions. Check: 30 students like only Tea.",
 "কেৱল চাহ মানে চাহ বৃত্ত বিয়োগ মিলন: 45 - 15 = 30। 45 গোটেই চাহ বৃত্ত, আৰু 32 তথা 31 ভুল বিয়োগ। পৰীক্ষা: 30 জনে "
 "কেৱল চাহ ভাল পায়।")

R[6] = (
 "The union is 70, so the people outside both are 80 - 70 = 10. 12 and 8 are wrong subtractions, and 6 would need a "
 "bigger overlap. Check: 10 students like neither drink.",
 "সংযোগ 70, গতিকে দুয়োৰ বাহিৰত থকা লোক 80 - 70 = 10। 12 আৰু 8 ভুল বিয়োগ, আৰু 6 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 10 জনে কোনো পানীয় ভাল নাপায়।")

R[7] = (
 "Exactly one is the union minus the overlap: 70 - 15 = 55, the same as (45 - 15) + (40 - 15). 70 counts the 15 "
 "twice, 57 and 85 are wrong. Check: 55 students like exactly one drink.",
 "ঠিক এটা মানে সংযোগ বিয়োগ মিলন: 70 - 15 = 55, যি (45 - 15) + (40 - 15) ৰ সমান। 70 এ 15 জনক দুবাৰ গণে, 57 আৰু 85 "
 "ভুল। পৰীক্ষা: 55 জনে ঠিক এটা পানীয় ভাল পায়।")

R[8] = (
 "The union is 32 + 28 - 10 = 50, which is the whole class. 52 and 48 are near misses, and 60 adds the totals without "
 "the overlap. Check: all 50 students like at least one subject.",
 "সংযোগ 32 + 28 - 10 = 50, যি গোটেই শ্ৰেণী। 52 আৰু 48 ওচৰৰ ভুল, আৰু 60 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: "
 "50 জনেই অন্ততঃ এটা বিষয় ভাল পায়।")

R[9] = (
 "Only Maths is 32 - 10 = 22. 32 is the whole maths circle, and 24 and 23 are wrong subtractions. "
 "Check: 22 students like only Maths.",
 "কেৱল গণিত 32 - 10 = 22। 32 গোটেই গণিত বৃত্ত, আৰু 24 তথা 23 ভুল বিয়োগ। পৰীক্ষা: 22 জনে কেৱল গণিত ভাল পায়।")

R[10] = (
 "The union is 50 and the class is 50, so nobody is outside both circles: 50 - 50 = 0. 1, 2 and 4 would need a "
 "smaller union. Check: every student likes at least one of the two subjects.",
 "সংযোগ 50 আৰু শ্ৰেণীও 50, গতিকে কোনোৱে দুয়ো বৃত্তৰ বাহিৰত নাই: 50 - 50 = 0। 1, 2 আৰু 4 ৰ বাবে সংযোগ সৰু হ'ব "
 "লাগিলেহেঁতেন। পৰীক্ষা: প্ৰতিজন ছাত্ৰই অন্ততঃ এটা বিষয় ভাল পায়।")

R[11] = (
 "Exactly one is 50 - 10 = 40, the same as (32 - 10) + (28 - 10). 50 counts the 10 twice, and 42 and 60 are wrong. "
 "Check: 40 students like exactly one of the two subjects.",
 "ঠিক এটা 50 - 10 = 40, যি (32 - 10) + (28 - 10) ৰ সমান। 50 এ 10 জনক দুবাৰ গণে, আৰু 42 তথা 60 ভুল। পৰীক্ষা: 40 "
 "জনে ঠিক এটা বিষয় ভাল পায়।")

R[12] = (
 "The union is 38 + 34 - 14 = 58. 60 and 56 are near misses, and 72 adds the totals without removing the overlap. "
 "Check: 58 students like at least one language.",
 "সংযোগ 38 + 34 - 14 = 58। 60 আৰু 56 ওচৰৰ ভুল, আৰু 72 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 58 জনে অন্ততঃ "
 "এটা ভাষা ভাল পায়।")

R[13] = (
 "Only Hindi is 38 - 14 = 24. 38 is the whole Hindi circle, and 26 and 25 are wrong subtractions. "
 "Check: 24 students like only Hindi.",
 "কেৱল হিন্দী 38 - 14 = 24। 38 গোটেই হিন্দী বৃত্ত, আৰু 26 তথা 25 ভুল বিয়োগ। পৰীক্ষা: 24 জনে কেৱল হিন্দী ভাল পায়।")

R[14] = (
 "The union is 58, so the students outside both are 70 - 58 = 12. 14 and 10 are wrong subtractions, and 6 would need "
 "a larger overlap. Check: 12 students like neither language.",
 "সংযোগ 58, গতিকে দুয়োৰ বাহিৰত থকা ছাত্ৰ 70 - 58 = 12। 14 আৰু 10 ভুল বিয়োগ, আৰু 6 ৰ বাবে মিলন ডাঙৰ হ'ব "
 "লাগিলেহেঁতেন। পৰীক্ষা: 12 জনে কোনো ভাষা ভাল নাপায়।")

R[15] = (
 "Exactly one is 58 - 14 = 44, the same as (38 - 14) + (34 - 14). 58 counts the 14 twice, and 46 and 72 are wrong. "
 "Check: 44 students like exactly one language.",
 "ঠিক এটা 58 - 14 = 44, যি (38 - 14) + (34 - 14) ৰ সমান। 58 এ 14 জনক দুবাৰ গণে, আৰু 46 তথা 72 ভুল। পৰীক্ষা: 44 "
 "জনে ঠিক এটা ভাষা ভাল পায়।")

R[16] = (
 "The union is 26 + 24 - 8 = 42. 44 and 40 are near misses, and 50 adds the totals without the overlap. "
 "Check: 42 students like at least one of singing and dancing.",
 "সংযোগ 26 + 24 - 8 = 42। 44 আৰু 40 ওচৰৰ ভুল, আৰু 50 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 42 জনে গান বা "
 "নাচৰ অন্ততঃ এটা ভাল পায়।")

R[17] = (
 "Only Singing is 26 - 8 = 18. 26 is the whole singing circle, and 20 and 19 are wrong subtractions. "
 "Check: 18 students like only Singing.",
 "কেৱল গান 26 - 8 = 18। 26 গোটেই গান বৃত্ত, আৰু 20 তথা 19 ভুল বিয়োগ। পৰীক্ষা: 18 জনে কেৱল গান ভাল পায়।")

R[18] = (
 "The union is 42, so those outside both are 45 - 42 = 3. 5 and 1 are wrong subtractions, and 7 would need a larger "
 "overlap. Check: 3 students like neither singing nor dancing.",
 "সংযোগ 42, গতিকে দুয়োৰ বাহিৰত থকা 45 - 42 = 3। 5 আৰু 1 ভুল বিয়োগ, আৰু 7 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 3 জনে গান বা নাচ কোনোটোৱেই ভাল নাপায়।")

R[19] = (
 "Exactly one is 42 - 8 = 34, the same as (26 - 8) + (24 - 8). 42 counts the 8 twice, and 36 and 50 are wrong. "
 "Check: 34 students like exactly one of singing and dancing.",
 "ঠিক এটা 42 - 8 = 34, যি (26 - 8) + (24 - 8) ৰ সমান। 42 এ 8 জনক দুবাৰ গণে, আৰু 36 তথা 50 ভুল। পৰীক্ষা: 34 জনে "
 "গান বা নাচৰ ঠিক এটাহে ভাল পায়।")

R[20] = (
 "The union is 30 + 25 - 9 = 46. 48 and 44 are near misses, and 55 adds the totals without the overlap. "
 "Check: 46 students like at least one of chess and carrom.",
 "সংযোগ 30 + 25 - 9 = 46। 48 আৰু 44 ওচৰৰ ভুল, আৰু 55 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 46 জনে দবা বা "
 "কেৰামৰ অন্ততঃ এটা ভাল পায়।")

R[21] = (
 "Only Chess is 30 - 9 = 21. 30 is the whole chess circle, and 23 and 22 are wrong subtractions. "
 "Check: 21 students like only Chess.",
 "কেৱল দবা 30 - 9 = 21। 30 গোটেই দবা বৃত্ত, আৰু 23 তথা 22 ভুল বিয়োগ। পৰীক্ষা: 21 জনে কেৱল দবা ভাল পায়।")

R[22] = (
 "The union is 46, so those outside both are 55 - 46 = 9. 11 and 7 are wrong subtractions, and 0 would mean everyone "
 "plays one of the two. Check: 9 students like neither game.",
 "সংযোগ 46, গতিকে দুয়োৰ বাহিৰত থকা 55 - 46 = 9। 11 আৰু 7 ভুল বিয়োগ, আৰু 0 ৰ অৰ্থ প্ৰতিজনেই এটা খেল ভাল পায়। "
 "পৰীক্ষা: 9 জনে কোনো খেল ভাল নাপায়।")

R[23] = (
 "Exactly one is 46 - 9 = 37, the same as (30 - 9) + (25 - 9). 46 counts the 9 twice, and 39 and 55 are wrong. "
 "Check: 37 students like exactly one of chess and carrom.",
 "ঠিক এটা 46 - 9 = 37, যি (30 - 9) + (25 - 9) ৰ সমান। 46 এ 9 জনক দুবাৰ গণে, আৰু 39 তথা 55 ভুল। পৰীক্ষা: 37 জনে "
 "দবা বা কেৰামৰ ঠিক এটাহে ভাল পায়।")

R[24] = (
 "Inclusion and exclusion gives 50 + 45 + 40 - 15 - 12 - 10 + 5 = 103. 106 and 100 come from adding or dropping one "
 "correction, and 135 is the plain sum of the three subjects. "
 "Check: 103 students study at least one of the three subjects.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 50 + 45 + 40 - 15 - 12 - 10 + 5 = 103। 106 আৰু 100 এ এটা শুদ্ধি যোগ বা বাদ কৰে, আৰু "
 "135 তিনিও বিষয়ৰ সৰল যোগফল। পৰীক্ষা: 103 জনে তিনিওটাৰ অন্ততঃ এটা পঢ়ে।")

R[25] = (
 "Only Physics is the physics circle minus both overlaps plus the triple count once: 50 - 15 - 10 + 5 = 30. 32 and 28 "
 "add or drop the triple, and 50 is the whole physics circle. "
 "Check: 30 students study only Physics.",
 "কেৱল পদাৰ্থবিজ্ঞান মানে পদাৰ্থ বৃত্তৰ পৰা দুয়ো মিলন বাদ দি তিনিওটাৰ সংখ্যা এবাৰ যোগ: 50 - 15 - 10 + 5 = 30। 32 "
 "আৰু 28 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 50 গোটেই পদাৰ্থ বৃত্ত। পৰীক্ষা: 30 জনে কেৱল পদাৰ্থবিজ্ঞান পঢ়ে।")

R[26] = (
 "The union is 103, so the students studying none of the three number 110 - 103 = 7. 5 and 3 are wrong subtractions, "
 "and 103 is the union itself. Check: 7 students study none of the three subjects.",
 "সংযোগ 103, গতিকে তিনিওটা নপঢ়া ছাত্ৰ 110 - 103 = 7। 5 আৰু 3 ভুল বিয়োগ, আৰু 103 সংযোগেই। পৰীক্ষা: 7 জনে তিনিওটা "
 "বিষয়ৰ এটাও নপঢ়ে।")

R[27] = (
 "Exactly two is (15 - 5) + (12 - 5) + (10 - 5) = 10 + 7 + 5 = 22, that is the pairwise total 37 minus three times "
 "the triple 15. 37 counts the triple three times, 25 and 19 are wrong corrections. "
 "Check: 22 students study exactly two subjects.",
 "ঠিক দুটা হ'ল (15 - 5) + (12 - 5) + (10 - 5) = 10 + 7 + 5 = 22, অৰ্থাৎ যোৰৰ মুঠ 37 ৰ পৰা তিনিৰ তিনিগুণ 15 বাদ। "
 "37 এ তিনিওটা তিনিবাৰ গণে, 25 আৰু 19 ভুল শুদ্ধি। পৰীক্ষা: 22 জনে ঠিক দুটা বিষয় পঢ়ে।")

R[28] = (
 "Inclusion and exclusion gives 60 + 50 + 45 - 20 - 15 - 12 + 6 = 114. 117 and 111 come from a wrong correction, and "
 "155 is the plain sum of the three drinks. "
 "Check: 114 students study at least one of the three drinks.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 60 + 50 + 45 - 20 - 15 - 12 + 6 = 114। 117 আৰু 111 ভুল শুদ্ধিৰ পৰা, আৰু 155 তিনিও "
 "পানীয়ৰ সৰল যোগফল। পৰীক্ষা: 114 জনে তিনিওটা পানীয়ৰ অন্ততঃ এটা পঢ়ে।")

R[29] = (
 "Only Tea is 60 - 20 - 12 + 6 = 34. 36 and 32 add or drop the triple, and 60 is the whole tea circle. "
 "Check: 34 students study only Tea.",
 "কেৱল চাহ 60 - 20 - 12 + 6 = 34। 36 আৰু 32 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 60 গোটেই চাহ বৃত্ত। পৰীক্ষা: 34 জনে কেৱল "
 "চাহ পঢ়ে।")

R[30] = (
 "The union is 114, so the students outside all three number 120 - 114 = 6. 8 and 4 are wrong subtractions, and 114 "
 "is the union. Check: 6 students study none of the three drinks.",
 "সংযোগ 114, গতিকে তিনিওটাৰ বাহিৰত থকা ছাত্ৰ 120 - 114 = 6। 8 আৰু 4 ভুল বিয়োগ, আৰু 114 সংযোগ। পৰীক্ষা: 6 জনে তিনিওটা "
 "পানীয়ৰ এটাও নপঢ়ে।")

R[31] = (
 "Exactly two is (20 - 6) + (15 - 6) + (12 - 6) = 14 + 9 + 6 = 29, the pairwise total 47 minus three times the "
 "triple 18. 47 counts the triple three times, 32 and 26 are wrong corrections. "
 "Check: 29 students study exactly two of the three drinks.",
 "ঠিক দুটা হ'ল (20 - 6) + (15 - 6) + (12 - 6) = 14 + 9 + 6 = 29, যোৰৰ মুঠ 47 ৰ পৰা তিনিৰ তিনিগুণ 18 বাদ। 47 এ "
 "তিনিওটা তিনিবাৰ গণে, 32 আৰু 26 ভুল শুদ্ধি। পৰীক্ষা: 29 জনে তিনিওটা পানীয়ৰ ঠিক দুটা পঢ়ে।")

X[5] = ("The overlap is removed once because the people who like both drinks are already inside the Tea total.")
X[9] = ("The 10 students who like both subjects sit inside the Maths circle, so they must come out of the 32.")
X[13] = ("The 14 students who like both languages sit inside the Hindi circle, so they must come out of the 38.")
X[17] = ("The 8 students who like both singing and dancing sit inside the singing circle, so they must come out.")
X[21] = ("The 9 students who like both games sit inside the chess circle, so they must come out of the 30.")
X[29] = ("Only Tea takes the tea total, removes both of its overlaps and adds the triple count back once.")
T[4] = ("ইয়াত মিলন 15 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিব লাগে, নহ'লে মুঠ 85 হৈ যাব।")
T[5] = ("মিলনটো এবাৰহে বাদ দিয়া হয়, কাৰণ দুয়োটা পানীয় ভাল পোৱা লোক ইতিমধ্যে চাহৰ মুঠৰ ভিতৰত আছে।")
T[6] = ("গতিকে 80 ৰ পৰা সংযোগ 70 বাদ দিলে বাহিৰত থকা লোকৰ সংখ্যা ওলায়, যি 10।")
T[8] = ("গতিকে 50 ৰ ভিতৰত 50 জনেই কোনো এটা বিষয় ভাল পায়, আৰু বাহিৰত কোনো নাই।")
T[9] = ("দুয়োটা বিষয় ভাল পোৱা 10 জন গণিত বৃত্তৰ ভিতৰত আছে, গতিকে সিহঁতক 32 ৰ পৰা বাদ দিব লাগে।")
T[10] = ("সংযোগ আৰু শ্ৰেণীৰ সংখ্যা সমান হোৱা বাবে বাহিৰত থকা ছাত্ৰ শূন্য, যি একেবাৰে সম্ভৱ।")
T[12] = ("ইয়াত মিলন 14 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 58 ওলায়।")
T[13] = ("দুয়োটা ভাষা ভাল পোৱা 14 জন হিন্দী বৃত্তৰ ভিতৰত আছে, গতিকে সিহঁতক 38 ৰ পৰা বাদ দিব লাগে।")
T[14] = ("গতিকে 70 ৰ পৰা সংযোগ 58 বাদ দিলে বাহিৰত থকা ছাত্ৰ 12 ওলায়।")
T[16] = ("গতিকে 26 + 24 ৰ পৰা 8 এবাৰ বাদ দিলে সংযোগ 42 ওলায়, যি অন্ততঃ এটা ভাল পোৱা ছাত্ৰ।")
T[17] = ("গান আৰু নাচ দুয়োটা ভাল পোৱা 8 জন গান বৃত্তৰ ভিতৰত আছে, গতিকে সিহঁতক বাদ দিব লাগে।")
T[18] = ("গতিকে 45 ৰ পৰা সংযোগ 42 বাদ দিলে বাহিৰত থকা ছাত্ৰ 3 ওলায়।")
T[20] = ("গতিকে 30 + 25 ৰ পৰা 9 এবাৰ বাদ দিলে সংযোগ 46 ওলায়, যি অন্ততঃ এটা খেল ভাল পোৱা ছাত্ৰ।")
T[21] = ("দুয়োটা খেল ভাল পোৱা 9 জন দবা বৃত্তৰ ভিতৰত আছে, গতিকে সিহঁতক 30 ৰ পৰা বাদ দিব লাগে।")
T[22] = ("গতিকে 55 ৰ পৰা সংযোগ 46 বাদ দিলে বাহিৰত থকা ছাত্ৰ 9 ওলায়।")
T[26] = ("তিনিওটা পঢ়া 5 জনক তিনিবাৰ গণা হৈছিল আৰু তিনিবাৰ বাদ পৰিছিল, গতিকে এবাৰ ঘূৰাই যোগ কৰা হয়।")
T[29] = ("কেৱল চাহত চাহৰ মুঠৰ পৰা দুয়ো মিলন বাদ যায় আৰু তিনিওটাৰ সংখ্যা এবাৰ ঘূৰি আহে।")
T[30] = ("গতিকে 120 ৰ পৰা সংযোগ 114 বাদ দিলে তিনিওটাৰ বাহিৰত থকা ছাত্ৰ 6 ওলায়।")

X[4] = ("The 15 people who like both drinks are inside both totals, so one subtraction is enough.")
X[6] = ("The union of the two drinks is 70, and the class has 80, so ten are left outside.")
X[12] = ("The 14 students who like both languages are inside both totals, so one subtraction is enough.")
X[14] = ("The union of the two languages is 58, and the group has 70, so twelve are left outside.")

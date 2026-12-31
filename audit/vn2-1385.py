"""Venn diagrams, batch 1385, rows 32-63."""
R = {}
T = {}
X = {}
S = {}
N = {}

C3 = ("In a class of 100 students, 45 study Cricket, 40 study Football, 35 study Hockey, 12 study Cricket and Football, "
 "10 study Football and Hockey, 8 study Hockey and Cricket, and 4 study all three. "
 "100 জন ছাত্ৰৰ এটা শ্ৰেণীত 45 জনে ক্ৰিকেট, 40 জনে ফুটবল, 35 জনে হকী, 12 জনে ক্ৰিকেট আৰু ফুটবল, 10 জনে ফুটবল "
 "আৰু হকী, 8 জনে হকী আৰু ক্ৰিকেট, আৰু 4 জনে তিনিওটা খেলে। ")
D3 = ("100 জন ছাত্ৰৰ এটা শ্ৰেণীত 45 জনে ক্ৰিকেট, 40 জনে ফুটবল, 35 জনে হকী, 12 জনে ক্ৰিকেট আৰু ফুটবল, 10 জনে ফুটবল "
 "আৰু হকী, 8 জনে হকী আৰু ক্ৰিকেট, আৰু 4 জনে তিনিওটা খেলে। ")
S[32] = (C3 + "How many play at least one?", D3 + "কিমানে অন্ততঃ এটা খেলে?",
 [("97", "97"), ("91", "91"), ("94", "94"), ("120", "120")], 2)
S[33] = (C3 + "How many play only Cricket?", D3 + "কিমানে কেৱল ক্ৰিকেট খেলে?",
 [("31", "31"), ("27", "27"), ("45", "45"), ("29", "29")], 3)
S[34] = (C3 + "How many play none of the three?", D3 + "কিমানে তিনিওটাৰ এটাও নেখেলে?",
 [("6", "6"), ("4", "4"), ("2", "2"), ("94", "94")], 0)
S[35] = (C3 + "How many play exactly two games?", D3 + "কিমানে ঠিক দুটা খেল খেলে?",
 [("18", "18"), ("30", "30"), ("21", "21"), ("15", "15")], 0)

E3 = ("In a class of 120 students, 55 study English, 50 study Hindi, 48 study Assamese, 18 study English and Hindi, "
 "16 study Hindi and Assamese, 14 study Assamese and English, and 7 study all three. "
 "120 জন ছাত্ৰৰ এটা শ্ৰেণীত 55 জনে ইংৰাজী, 50 জনে হিন্দী, 48 জনে অসমীয়া, 18 জনে ইংৰাজী আৰু হিন্দী, 16 জনে "
 "হিন্দী আৰু অসমীয়া, 14 জনে অসমীয়া আৰু ইংৰাজী, আৰু 7 জনে তিনিওটা পঢ়ে। ")
F3 = ("120 জন ছাত্ৰৰ এটা শ্ৰেণীত 55 জনে ইংৰাজী, 50 জনে হিন্দী, 48 জনে অসমীয়া, 18 জনে ইংৰাজী আৰু হিন্দী, 16 জনে "
 "হিন্দী আৰু অসমীয়া, 14 জনে অসমীয়া আৰু ইংৰাজী, আৰু 7 জনে তিনিওটা পঢ়ে। ")
S[36] = (E3 + "How many study at least one?", F3 + "কিমানে অন্ততঃ এটা পঢ়ে?",
 [("115", "115"), ("112", "112"), ("109", "109"), ("153", "153")], 1)
S[37] = (E3 + "How many study only English?", F3 + "কিমানে কেৱল ইংৰাজী পঢ়ে?",
 [("32", "32"), ("28", "28"), ("30", "30"), ("55", "55")], 2)
S[38] = (E3 + "How many study none of the three?", F3 + "কিমানে তিনিওটাৰ এটাও নপঢ়ে?",
 [("8", "8"), ("6", "6"), ("4", "4"), ("112", "112")], 0)
S[39] = (E3 + "How many study exactly two languages?", F3 + "কিমানে ঠিক দুটা ভাষা পঢ়ে?",
 [("48", "48"), ("30", "30"), ("27", "27"), ("24", "24")], 2)

S[54] = ("In a group of 52 people, 29 like Painting, 25 like Music and 7 like both. How many like neither?",
 "52 জনৰ এটা দলত 29 জনে চিত্ৰকলা, 25 জনে সংগীত আৰু 7 জনে দুয়োটা ভাল পায়। কিমানে কোনো এটা ভাল নাপায়?",
 [("1", "1"), ("7", "7"), ("3", "3"), ("5", "5")], 3)
S[62] = ("In a group of 48 people, 27 like Badminton, 22 like Tennis and 6 like both. How many like neither?",
 "48 জনৰ এটা দলত 27 জনে বেডমিণ্টন, 22 জনে টেনিছ আৰু 6 জনে দুয়োটা ভাল পায়। কিমানে কোনো এটা ভাল নাপায়?",
 [("1", "1"), ("7", "7"), ("3", "3"), ("5", "5")], 3)

R[32] = (
 "Inclusion and exclusion gives 45 + 40 + 35 - 12 - 10 - 8 + 4 = 94. 97 and 91 come from a wrong correction, and 120 "
 "is the plain sum of the three games. "
 "Check: 94 students play at least one of the three games.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 45 + 40 + 35 - 12 - 10 - 8 + 4 = 94। 97 আৰু 91 ভুল শুদ্ধিৰ পৰা, আৰু 120 তিনিও খেলৰ "
 "সৰল যোগফল। পৰীক্ষা: 94 জনে তিনিওটা খেলৰ অন্ততঃ এটা খেলে।")

R[33] = (
 "Only Cricket is 45 - 12 - 8 + 4 = 29: the cricket total loses both of its overlaps and takes the triple back once. "
 "31 and 27 add or drop the triple, and 45 is the whole cricket circle. "
 "Check: 29 students play only Cricket.",
 "কেৱল ক্ৰিকেট 45 - 12 - 8 + 4 = 29: ক্ৰিকেটৰ মুঠৰ পৰা দুয়ো মিলন বাদ যায় আৰু তিনিওটাৰ সংখ্যা এবাৰ ঘূৰি আহে। 31 "
 "আৰু 27 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 45 গোটেই ক্ৰিকেট বৃত্ত। পৰীক্ষা: 29 জনে কেৱল ক্ৰিকেট খেলে।")

R[34] = (
 "The union is 94, so the students playing none of the three number 100 - 94 = 6. 4 and 2 are wrong subtractions, and "
 "94 is the union itself. Check: 6 students play none of the three games.",
 "সংযোগ 94, গতিকে তিনিওটা নেখেলা ছাত্ৰ 100 - 94 = 6। 4 আৰু 2 ভুল বিয়োগ, আৰু 94 সংযোগেই। পৰীক্ষা: 6 জনে তিনিওটা "
 "খেলৰ এটাও নেখেলে।")

R[35] = (
 "Exactly two is (12 - 4) + (10 - 4) + (8 - 4) = 8 + 6 + 4 = 18, the pairwise total 30 minus three times the triple "
 "12. 30 counts the triple three times, 21 and 15 are wrong corrections. "
 "Check: 18 students play exactly two of the three games.",
 "ঠিক দুটা হ'ল (12 - 4) + (10 - 4) + (8 - 4) = 8 + 6 + 4 = 18, যোৰৰ মুঠ 30 ৰ পৰা তিনিৰ তিনিগুণ 12 বাদ। 30 এ "
 "তিনিওটা তিনিবাৰ গণে, 21 আৰু 15 ভুল শুদ্ধি। পৰীক্ষা: 18 জনে তিনিওটা খেলৰ ঠিক দুটা খেলে।")

R[36] = (
 "Inclusion and exclusion gives 55 + 50 + 48 - 18 - 16 - 14 + 7 = 112. 115 and 109 come from a wrong correction, and "
 "153 is the plain sum of the three languages. "
 "Check: 112 students study at least one of the three languages.",
 "অন্তৰ্ভুক্তি-বহিষ্কৰণে দিয়ে 55 + 50 + 48 - 18 - 16 - 14 + 7 = 112। 115 আৰু 109 ভুল শুদ্ধিৰ পৰা, আৰু 153 তিনিও "
 "ভাষাৰ সৰল যোগফল। পৰীক্ষা: 112 জনে তিনিওটা ভাষাৰ অন্ততঃ এটা পঢ়ে।")

R[37] = (
 "Only English is 55 - 18 - 14 + 7 = 30. 32 and 28 add or drop the triple, and 55 is the whole English circle. "
 "Check: 30 students study only English.",
 "কেৱল ইংৰাজী 55 - 18 - 14 + 7 = 30। 32 আৰু 28 এ তিনিওটা যোগ বা বাদ কৰে, আৰু 55 গোটেই ইংৰাজী বৃত্ত। পৰীক্ষা: 30 "
 "জনே কেৱল ইংৰাজী পঢ়ে।")

R[38] = (
 "The union is 112, so the students studying none of the three number 120 - 112 = 8. 6 and 4 are wrong subtractions, "
 "and 112 is the union. Check: 8 students study none of the three languages.",
 "সংযোগ 112, গতিকে তিনিওটা নপঢ়া ছাত্ৰ 120 - 112 = 8। 6 আৰু 4 ভুল বিয়োগ, আৰু 112 সংযোগ। পৰীক্ষা: 8 জনে তিনিওটা "
 "ভাষাৰ এটাও নপঢ়ে।")

R[39] = (
 "Exactly two is (18 - 7) + (16 - 7) + (14 - 7) = 11 + 9 + 7 = 27, the pairwise total 48 minus three times the triple "
 "21. 48 counts the triple three times, 30 and 24 are wrong corrections. "
 "Check: 27 students study exactly two of the three languages.",
 "ঠিক দুটা হ'ল (18 - 7) + (16 - 7) + (14 - 7) = 11 + 9 + 7 = 27, যোৰৰ মুঠ 48 ৰ পৰা তিনিৰ তিনিগুণ 21 বাদ। 48 এ "
 "তিনিওটা তিনিবাৰ গণে, 30 আৰু 24 ভুল শুদ্ধি। পৰীক্ষা: 27 জনে তিনিওটা ভাষাৰ ঠিক দুটা পঢ়ে।")

R[40] = (
 "The union is 42 + 36 - 18 = 60. 62 and 58 are near misses, and 78 adds the totals without the overlap. "
 "Check: 60 people like at least one of the two fruits.",
 "সংযোগ 42 + 36 - 18 = 60। 62 আৰু 58 ওচৰৰ ভুল, আৰু 78 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 60 জনে দুয়ো "
 "ফলৰ অন্ততঃ এটা ভাল পায়।")

R[41] = (
 "Only Mango is 36 - 18 = 18. 36 is the whole mango circle, and 20 and 54 are wrong subtractions. "
 "Check: 18 people like only Mango.",
 "কেৱল আম 36 - 18 = 18। 36 গোটেই আম বৃত্ত, আৰু 20 তথা 54 ভুল বিয়োগ। পৰীক্ষা: 18 জনে কেৱল আম ভাল পায়।")

R[42] = (
 "The union is 60, so those outside both are 75 - 60 = 15. 17 and 13 are wrong subtractions, and 3 would need a "
 "larger overlap. Check: 15 people like neither fruit.",
 "সংযোগ 60, গতিকে দুয়োৰ বাহিৰত থকা 75 - 60 = 15। 17 আৰু 13 ভুল বিয়োগ, আৰু 3 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 15 জনে কোনো ফল ভাল নাপায়।")

R[43] = (
 "Exactly one is 60 - 18 = 42, the same as (42 - 18) + (36 - 18). 60 counts the 18 twice, and 44 and 78 are wrong. "
 "Check: 42 people like exactly one of the two fruits.",
 "ঠিক এটা 60 - 18 = 42, যি (42 - 18) + (36 - 18) ৰ সমান। 60 এ 18 জনক দুবাৰ গণে, আৰু 44 তথা 78 ভুল। পৰীক্ষা: 42 "
 "জনে দুয়ো ফলৰ ঠিক এটাহে ভাল পায়।")

R[44] = (
 "The union is 34 + 30 - 11 = 53. 55 and 51 are near misses, and 64 adds the totals without the overlap. "
 "Check: 53 people like at least one of the two activities.",
 "সংযোগ 34 + 30 - 11 = 53। 55 আৰু 51 ওচৰৰ ভুল, আৰু 64 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 53 জনে দুয়ো "
 "কাৰ্যৰ অন্ততঃ এটা ভাল পায়।")

R[45] = (
 "Only Swimming is 30 - 11 = 19. 30 is the whole swimming circle, 21 and 41 are wrong subtractions. "
 "Check: 19 people like only Swimming.",
 "কেৱল সাঁতোৰ 30 - 11 = 19। 30 গোটেই সাঁতোৰ বৃত্ত, 21 আৰু 41 ভুল বিয়োগ। পৰীক্ষা: 19 জনে কেৱল সাঁতোৰ ভাল পায়।")

R[46] = (
 "The union is 53, so those outside both are 65 - 53 = 12. 14 and 10 are wrong subtractions, and 1 would need a much "
 "larger overlap. Check: 12 people like neither activity.",
 "সংযোগ 53, গতিকে দুয়োৰ বাহিৰত থকা 65 - 53 = 12। 14 আৰু 10 ভুল বিয়োগ, আৰু 1 ৰ বাবে মিলন বহুত ডাঙৰ হ'ব "
 "লাগিলেহেঁতেন। পৰীক্ষা: 12 জনে কোনো কাৰ্য ভাল নাপায়।")

R[47] = (
 "Exactly one is 53 - 11 = 42, the same as (34 - 11) + (30 - 11). 53 counts the 11 twice, and 44 and 64 are wrong. "
 "Check: 42 people like exactly one of the two activities.",
 "ঠিক এটা 53 - 11 = 42, যি (34 - 11) + (30 - 11) ৰ সমান। 53 এ 11 জনক দুবাৰ গণে, আৰু 44 তথা 64 ভুল। পৰীক্ষা: 42 "
 "জনে দুয়ো কাৰ্যৰ ঠিক এটাহে ভাল পায়।")

R[48] = (
 "The union is 31 + 27 - 13 = 45. 47 and 43 are near misses, and 58 adds the totals without the overlap. "
 "Check: 45 people like at least one of the two subjects.",
 "সংযোগ 31 + 27 - 13 = 45। 47 আৰু 43 ওচৰৰ ভুল, আৰু 58 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 45 জনে দুয়ো "
 "বিষয়ৰ অন্ততঃ এটা ভাল পায়।")

R[49] = (
 "Only Geography is 27 - 13 = 14. 27 is the whole geography circle, 16 and 40 are wrong subtractions. "
 "Check: 14 people like only Geography.",
 "কেৱল ভূগোল 27 - 13 = 14। 27 গোটেই ভূগোল বৃত্ত, 16 আৰু 40 ভুল বিয়োগ। পৰীক্ষা: 14 জনে কেৱল ভূগোল ভাল পায়।")

R[50] = (
 "The union is 45, so those outside both are 58 - 45 = 13. 15 and 11 are wrong subtractions, and 0 would mean "
 "everyone likes one of the two. Check: 13 people like neither subject.",
 "সংযোগ 45, গতিকে দুয়োৰ বাহিৰত থকা 58 - 45 = 13। 15 আৰু 11 ভুল বিয়োগ, আৰু 0 ৰ অৰ্থ প্ৰতিজনেই এটা বিষয় ভাল পায়। "
 "পৰীক্ষা: 13 জনে কোনো বিষয় ভাল নাপায়।")

R[51] = (
 "Exactly one is 45 - 13 = 32, the same as (31 - 13) + (27 - 13). 45 counts the 13 twice, and 34 and 58 are wrong. "
 "Check: 32 people like exactly one of the two subjects.",
 "ঠিক এটা 45 - 13 = 32, যি (31 - 13) + (27 - 13) ৰ সমান। 45 এ 13 জনক দুবাৰ গণে, আৰু 34 তথা 58 ভুল। পৰীক্ষা: 32 "
 "জনে দুয়ো বিষয়ৰ ঠিক এটাহে ভাল পায়।")

R[52] = (
 "The union is 29 + 25 - 7 = 47. 49 and 45 are near misses, and 54 adds the totals without the overlap. "
 "Check: 47 people like at least one of the two arts.",
 "সংযোগ 29 + 25 - 7 = 47। 49 আৰু 45 ওচৰৰ ভুল, আৰু 54 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 47 জনে দুয়ো "
 "কলাৰ অন্ততঃ এটা ভাল পায়।")

R[53] = (
 "Only Music is 25 - 7 = 18. 25 is the whole music circle, 20 and 32 are wrong subtractions. "
 "Check: 18 people like only Music.",
 "কেৱল সংগীত 25 - 7 = 18। 25 গোটেই সংগীত বৃত্ত, 20 আৰু 32 ভুল বিয়োগ। পৰীক্ষা: 18 জনে কেৱল সংগীত ভাল পায়।")

R[54] = (
 "The union is 47, so those outside both are 52 - 47 = 5. 7 and 3 are wrong subtractions, and 1 would need a larger "
 "overlap. Check: 5 people like neither art.",
 "সংযোগ 47, গতিকে দুয়োৰ বাহিৰত থকা 52 - 47 = 5। 7 আৰু 3 ভুল বিয়োগ, আৰু 1 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 5 জনে কোনো কলা ভাল নাপায়।")

R[55] = (
 "Exactly one is 47 - 7 = 40, the same as (29 - 7) + (25 - 7). 47 counts the 7 twice, and 42 and 54 are wrong. "
 "Check: 40 people like exactly one of the two arts.",
 "ঠিক এটা 47 - 7 = 40, যি (29 - 7) + (25 - 7) ৰ সমান। 47 এ 7 জনক দুবাৰ গণে, আৰু 42 তথা 54 ভুল। পৰীক্ষা: 40 জনে "
 "দুয়ো কলাৰ ঠিক এটাহে ভাল পায়।")

R[56] = (
 "The union is 47 + 39 - 16 = 70. 72 and 68 are near misses, and 86 adds the totals without the overlap. "
 "Check: 70 people like at least one of the two drinks.",
 "সংযোগ 47 + 39 - 16 = 70। 72 আৰু 68 ওচৰৰ ভুল, আৰু 86 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 70 জনে দুয়ো "
 "পানীয়ৰ অন্ততঃ এটা ভাল পায়।")

R[57] = (
 "Only Juice is 39 - 16 = 23. 39 is the whole juice circle, 25 and 55 are wrong subtractions. "
 "Check: 23 people like only Juice.",
 "কেৱল ৰস 39 - 16 = 23। 39 গোটেই ৰস বৃত্ত, 25 আৰু 55 ভুল বিয়োগ। পৰীক্ষা: 23 জনে কেৱল ৰস ভাল পায়।")

R[58] = (
 "The union is 70, so those outside both are 88 - 70 = 18. 20 and 16 are wrong subtractions, and 2 would need a much "
 "larger overlap. Check: 18 people like neither drink.",
 "সংযোগ 70, গতিকে দুয়োৰ বাহিৰত থকা 88 - 70 = 18। 20 আৰু 16 ভুল বিয়োগ, আৰু 2 ৰ বাবে মিলন বহুত ডাঙৰ হ'ব "
 "লাগিলেহেঁতেন। পৰীক্ষা: 18 জনে কোনো পানীয় ভাল নাপায়।")

R[59] = (
 "Exactly one is 70 - 16 = 54, the same as (47 - 16) + (39 - 16). 70 counts the 16 twice, and 56 and 86 are wrong. "
 "Check: 54 people like exactly one of the two drinks.",
 "ঠিক এটা 70 - 16 = 54, যি (47 - 16) + (39 - 16) ৰ সমান। 70 এ 16 জনক দুবাৰ গণে, আৰু 56 তথা 86 ভুল। পৰীক্ষা: 54 "
 "জন দুয়ো পানীয়ৰ ঠিক এটাহে ভাল পায়।")

R[60] = (
 "The union is 27 + 22 - 6 = 43. 45 and 41 are near misses, and 49 adds the totals without the overlap. "
 "Check: 43 people like at least one of the two games.",
 "সংযোগ 27 + 22 - 6 = 43। 45 আৰু 41 ওচৰৰ ভুল, আৰু 49 এ মিলন বাদ নিদিয়াকৈ যোগফল যোগ কৰে। পৰীক্ষা: 43 জনে দুয়ো "
 "খেলৰ অন্ততঃ এটা ভাল পায়।")

R[61] = (
 "Only Tennis is 22 - 6 = 16. 22 is the whole tennis circle, 18 and 28 are wrong subtractions. "
 "Check: 16 people like only Tennis.",
 "কেৱল টেনিছ 22 - 6 = 16। 22 গোটেই টেনিছ বৃত্ত, 18 আৰু 28 ভুল বিয়োগ। পৰীক্ষা: 16 জনে কেৱল টেনিছ ভাল পায়।")

R[62] = (
 "The union is 43, so those outside both are 48 - 43 = 5. 7 and 3 are wrong subtractions, and 1 would need a larger "
 "overlap. Check: 5 people like neither game.",
 "সংযোগ 43, গতিকে দুয়োৰ বাহিৰত থকা 48 - 43 = 5। 7 আৰু 3 ভুল বিয়োগ, আৰু 1 ৰ বাবে মিলন ডাঙৰ হ'ব লাগিলেহেঁতেন। "
 "পৰীক্ষা: 5 জনে কোনো খেল ভাল নাপায়।")

R[63] = (
 "Exactly one is 43 - 6 = 37, the same as (27 - 6) + (22 - 6). 43 counts the 6 twice, and 39 and 49 are wrong. "
 "Check: 37 people like exactly one of the two games.",
 "ঠিক এটা 43 - 6 = 37, যি (27 - 6) + (22 - 6) ৰ সমান। 43 এ 6 জনক দুবাৰ গণে, আৰু 39 তথা 49 ভুল। পৰীক্ষা: 37 জনে "
 "দুয়ো খেলৰ ঠিক এটাহে ভাল পায়।")

X[37] = ("The 18 who study English and Hindi and the 14 who study Assamese and English are both inside the 55.")
X[41] = ("The 18 who like both fruits are already inside the mango total, so one subtraction clears them.")
X[42] = ("The union of the two fruits is 60 and the group has 75, so fifteen people sit outside both circles.")
X[45] = ("The 11 who like both activities are already inside the swimming total, so one subtraction clears them.")
X[46] = ("The union of the two activities is 53 and the group has 65, so twelve people sit outside both circles.")
X[49] = ("The 13 who like both subjects are already inside the geography total, so one subtraction clears them.")
X[53] = ("The 7 who like both arts are already inside the music total, so one subtraction clears them.")
X[54] = ("The union of the two arts is 47 and the group has 52, so five people sit outside both circles.")
X[57] = ("The 16 who like both drinks are already inside the juice total, so one subtraction clears them.")
X[58] = ("The union of the two drinks is 70 and the group has 88, so eighteen people sit outside both circles.")
X[61] = ("The 6 who like both games are already inside the tennis total, so one subtraction clears them.")
X[62] = ("The union of the two games is 43 and the group has 48, so five people sit outside both circles.")
T[34] = ("গতিকে সংযোগ 94 আৰু শ্ৰেণী 100, যাৰ পৰা বাহিৰত থকা ছাত্ৰ 6 ওলায়।")
T[37] = ("ইংৰাজী আৰু হিন্দী পঢ়া 18 জন আৰু অসমীয়া আৰু ইংৰাজী পঢ়া 14 জন দুয়ো 55 ৰ ভিতৰত আছে।")
T[38] = ("গতিকে সংযোগ 112 আৰু শ্ৰেণী 120, যাৰ পৰা বাহিৰত থকা ছাত্ৰ 8 ওলায়।")
T[40] = ("ইয়াত মিলন 18 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিব লাগে।")
T[41] = ("দুয়ো ফল ভাল পোৱা 18 জন ইতিমধ্যে আমৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[42] = ("সংযোগ 60 আৰু দল 75, গতিকে পোন্ধৰজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")
T[44] = ("ইয়াত মিলন 11 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 53 ওলায়।")
T[45] = ("দুয়ো কাৰ্য ভাল পোৱা 11 জন ইতিমধ্যে সাঁতোৰৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[46] = ("সংযোগ 53 আৰু দল 65, গতিকে বাৰজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")
T[48] = ("ইয়াত মিলন 13 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 45 ওলায়।")
T[49] = ("দুয়ো বিষয় ভাল পোৱা 13 জন ইতিমধ্যে ভূগোলৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[50] = ("সংযোগ 45 আৰু দল 58, গতিকে তেৰজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")
T[52] = ("ইয়াত মিলন 7 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 47 ওলায়।")
T[53] = ("দুয়ো কলা ভাল পোৱা 7 জন ইতিমধ্যে সংগীতৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[54] = ("সংযোগ 47 আৰু দল 52, গতিকে পাঁচজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")
T[56] = ("ইয়াত মিলন 16 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 70 ওলায়।")
T[57] = ("দুয়ো পানীয় ভাল পোৱা 16 জন ইতিমধ্যে ৰসৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[58] = ("সংযোগ 70 আৰু দল 88, গতিকে ওঠৰজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")
T[60] = ("ইয়াত মিলন 6 জনক দুবাৰ গণা হৈছে, গতিকে এবাৰ বাদ দিলে 43 ওলায়।")
T[61] = ("দুয়ো খেল ভাল পোৱা 6 জন ইতিমধ্যে টেনিছৰ মুঠৰ ভিতৰত আছে, গতিকে এবাৰ বিয়োগ কৰিলেই হয়।")
T[62] = ("সংযোগ 43 আৰু দল 48, গতিকে পাঁচজন লোক দুয়ো বৃত্তৰ বাহিৰত আছে।")

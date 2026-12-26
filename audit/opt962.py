# Batch 962 repairs.
#
# Row 5 - the Vice President changed in September 2025 (Vice President of India page:
#   incumbent C. P. Radhakrishnan, incumbent_since 12 September 2025), so Dhankhar's
#   slot becomes Radhakrishnan and the key moves with it.
# Row 211 - B. V. R. Subrahmanyam was CEO "from 2023 to 2026"; the NITI Aayog page lists
#   Anurag Jain as CEO, so the Ahluwalia slot becomes Jain and the key moves to it.
# Row 35 - "L1" was printed in the stem through the mission name Aditya-L1.
# Row 36 - the undated "chairman of ISRO" question went stale in January 2025 (V. Narayanan,
#   see row 249); it now asks who held the chair when Chandrayaan-3 landed.
# Row 42 - "4" was printed in the stem through "2024".
# Row 97/259 - India was fifth by nominal GDP in 2022 and fourth in 2025 (Nirmala Sitharaman
#   page), so 97 is dated to 2022 and 259 moves to the Fourth slot for 2025.
# Row 167 - the stem named Assam while asking for Assam.
# Row 168 - no page states the name of a universal state health scheme, so the row asks the
#   oldest medical college of Assam instead (Assam Medical College, 1900, Dibrugarh).
# Row 174 - the stem printed Guwahati; it now asks the city of the IIT.
# Row 182 - Lepetkata is in Dibrugarh, not Golaghat (Brahmaputra Cracker and Polymer page:
#   "situated at Lepetkata, Dibrugarh City"), so the option text is corrected.
# Row 204 - Bawendi is Tunisian-French-American, not Indian-American (his page), so the stem
#   asks the fact the page states.
KEY = {5: 3, 97: 1, 211: 3, 259: 0}
OPT = {
5: [(3, 'C. P. Radhakrishnan', 'চি. পি. ৰাধাকৃষ্ণন')],
182: [(1, 'Dibrugarh (Lepetkata)', 'ডিব্ৰুগড় (লেপেটকাটা)')],
168: [(0, 'Assam Medical College', 'অসম মেডিকেল কলেজ'),
      (1, 'Gauhati Medical College', 'গুৱাহাটী মেডিকেল কলেজ'),
      (2, 'Silchar Medical College', 'শিলচৰ মেডিকেল কলেজ'),
      (3, 'Tezpur Medical College', 'তেজপুৰ মেডিকেল কলেজ')],
211: [(3, 'Anurag Jain', 'অনুৰাগ জৈন')],
}
STEM = {
35: ("India's first solar observatory was placed in a halo orbit around which Lagrange point?",
     "ভাৰতৰ প্ৰথম সৌৰ পৰ্যবেক্ষণ কেন্দ্ৰটো কোন লেগ্ৰাঞ্জ বিন্দুৰ চাৰিওফালে হেল' কক্ষপথত ৰখা হৈছিল?"),
36: ('Who was the chairman of ISRO when Chandrayaan-3 landed in 2023?',
     '২০২৩ চনত চন্দ্ৰযান-৩ অৱতৰণৰ সময়ত ইছৰ\'ৰ অধ্যক্ষ কোন আছিল?'),
42: ('How many astronaut-designates were introduced for the Gaganyaan mission by the Prime Minister?',
     'প্ৰধানমন্ত্ৰীয়ে গগনযান অভিযানৰ বাবে কিজন মহাকাশচাৰী বাছনি কৰি ঘোষণা কৰিছিল?'),
97: ('By 2022 India had become which largest economy in the world by nominal GDP?',
     '২০২২ চনলৈ ভাৰত নামমাত্ৰ জিডিপিত বিশ্বৰ কিমান সংখ্যক বৃহৎ অৰ্থনীতি হৈছিল?'),
167: ('Which Indian state is the largest producer of tea?',
      'ভাৰতৰ কোন ৰাজ্য সৰ্বাধিক চাহ উৎপাদন কৰে?'),
168: ('Which is the oldest medical college of Assam?',
      'অসমৰ আটাইতকৈ পুৰণি মেডিকেল কলেজ কোনটো?'),
174: ('In which city of Assam is the Indian Institute of Technology located?',
      'অসমৰ কোন নগৰত ভাৰতীয় প্ৰযুক্তি প্ৰতিষ্ঠান অৱস্থিত?'),
204: ('Which 2023 Nobel laureate in Chemistry was born in Paris to a Tunisian mathematician?',
      '২০২৩ চনৰ কোন ৰসায়ন ন\'বেল বিজয়ী টিউনিছিয়ান গণিতজ্ঞৰ সন্তান হিচাপে পেৰিছত জন্মিছিল?'),
259: ('India became which largest economy in the world by nominal GDP in 2025?',
      '২০২৫ চনত ভাৰত নামমাত্ৰ জিডিপিত বিশ্বৰ কিমান সংখ্যক বৃহৎ অৰ্থনীতি হয়?'),
}

# Batch 956 repairs: four wrong keys, four self-answering stems, and the silly
# option pools on the four economy rows.

# Row 17: the Ganga and the Brahmaputra join to form the Padma; the Meghna joins
# the Padma lower down. The key was on Meghna, which is the estuary, not the join.
# Row 56: the Kopili page says it is "the largest south bank tributary of the
# Brahmaputra in Assam", so the key moves to Kopili, which was not an option.
# Row 95: near its source in Manipur the Barak is called the Vourei, not "Liyai".
# Row 97: the Kopili project stands across Dima Hasao and the Jaintia Hills, not
# in Nagaon district.
KEY = {17: 0, 56: 0, 95: 1, 97: 1}

OPT = {
56: [(0, 'Kopili', 'কপিলী')],
17: [],
95: [(1, 'Vourei', 'ভৌৰেই')],
97: [(1, 'Dima Hasao', 'ডিমা হাছাও')],
131: [(0, 'Shipping only', 'কেৱল জাহাজ চলাচল'),
      (1, 'Irrigation only', 'কেৱল জলসিঞ্চন'),
      (3, 'Fishing only', 'কেৱল মাছ ধৰা')],
135: [(0, 'Sericulture', 'পাট-পলু পোহা'),
      (2, 'Ferry service', 'ফেৰী চলোৱা'),
      (3, 'Sand quarrying', 'বালি খনন')],
139: [(0, 'Oil refining', 'তেল শোধন'),
      (1, 'Cement making', 'চিমেণ্ট বনোৱা'),
      (2, 'Paper making', 'কাগজ বনোৱা')],
147: [(1, 'It is used for ferries only', 'কেৱল ফেৰীৰ বাবে ব্যৱহৃত'),
      (3, 'It has no navigation', 'ইয়াত নৌচলাচল নাই')],
}

STEM = {
29: ("Which is the longest bridge over the Brahmaputra?", "ব্ৰহ্মপুত্ৰৰ ওপৰত আটাইতকৈ দীঘল দলং কোনখন?"),
40: ("The 2000 MW project at Gerukamukh is built on which river?",
     "গেৰুকামুখত 2000 মেগাৱাটৰ প্ৰকল্প কোনখন নদীত নিৰ্মিত?"),
108: ("Which district of Assam lies on the north bank in the far west, with a refinery and a thermal plant?",
      "অসমৰ কোনখন জিলা দূৰ পশ্চিমে উত্তৰ পাৰত, শোধনাগাৰ আৰু তাপবিদ্যুৎ কেন্দ্ৰৰ সৈতে?"),
109: ("Which town on the south bank gives its name to a district of western Assam?",
      "দক্ষিণ পাৰৰ কোনখন নগৰে পশ্চিম অসমৰ এখন জিলাক নাম দিছে?"),
134: ("Which river is the lifeline of the southern valley of Assam?",
      "অসমৰ দক্ষিণ উপত্যকাৰ জীৱনৰেখা কোনখন নদী?"),
}

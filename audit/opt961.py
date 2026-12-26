# Batch 961 repairs.
#
# Row 28 asked which Burmese city the British had captured before Yandabo and gave
# Ava. The First Anglo-Burmese War page puts the British assault on Rangoon on
# 11 May 1824, and the treaty page has the Burmese accept terms "with the British
# army advancing on the capital Ava" - Ava itself was never taken. The key moves to
# the Rangoon slot; the stem stands.
#
# Row 101 asked which two ends of Assam the Assam Trunk Road joined. No page states
# its termini, so the stem now asks a documented fact of the same province - the
# district that came under British rule in 1765 with the Dewani of Bengal, which the
# British rule in Assam page records for undivided Goalpara - and the option set is
# replaced with four districts.
KEY = {28: 1, 101: 0}
OPT = {
101: [(0, 'Goalpara', 'গোৱালপাৰা'),
      (1, 'Kamrup', 'কামৰূপ'),
      (2, 'Nagaon', 'নগাঁও'),
      (3, 'Sibsagar', 'শিৱসাগৰ')],
}
STEM = {
101: ('Which part of present-day Assam came under British rule in 1765 with the Dewani of Bengal?',
      'বংগৰ দেৱানীৰ সৈতে 1765 চনত অসমৰ কোন অঞ্চল ব্ৰিটিছৰ অধীনলৈ আহিছিল?'),
153: ('In which year were the first elections to the Assam legislature held under provincial autonomy?',
      'প্ৰাদেশিক স্বায়ত্তশাসনৰ অধীনত অসম বিধানসভাৰ প্ৰথম নিৰ্বাচন কোন বছৰত অনুষ্ঠিত হৈছিল?'),
}

# Batch 960 repairs: one unverifiable stem (row 68) and one figure made explicit (row 19).
#
# Row 68 asked where the 1926 Assam Provincial Congress session was held, and no page
# carries the venue. It now asks the documented founding place of the Asam Sahitya
# Sabha (26 Dec 1917, Sivasagar), so the key moves to the Sivasagar slot that
# Dibrugarh held.
# Row 19 asks for the Patharughat toll; official Raj records give 15 and local
# accounts 140, so the stem now says "according to local accounts".
KEY = {68: 3}
OPT = {
68: [(3, 'Sivasagar', 'শিৱসাগৰ')],
}
STEM = {
19: ('According to local accounts, about how many peasants were killed in the Patharughat firing?',
     'স্থানীয় বিৱৰণ অনুসৰি, পথৰুঘাটৰ গুলিত প্ৰায় কিমান কৃষক নিহত হৈছিল?'),
68: ('The Asam Sahitya Sabha was founded in 1917 at which town?',
     'অসম সাহিত্য সভা 1917 চনত কোনখন নগৰত প্ৰতিষ্ঠা হৈছিল?'),
}

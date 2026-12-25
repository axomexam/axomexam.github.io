# Batch 958 repairs: two wrong keys, one stem premise, two unverifiable stems.

# Row 35: the Varman dynasty page says Mahendravarman (470-494) "performed two
# horse sacrifices", not Pushyavarman, so the key moves to Mahendravarman and he
# takes the slot Avanti Varman held.
# Row 89: Ramapala was the Pala king of Bengal who invaded Kamarupa; the Kamarupa
# page names Jaya Pala (r. 1075-1100) as the last known ruler of the Kamarupa line.
KEY = {35: 2, 89: 2}

OPT = {
35: [(2, 'Mahendravarman', 'মহেন্দ্ৰৱৰ্মন')],
89: [(2, 'Jaya Pala', 'জয়পাল')],
}

STEM = {
80: ('The performance of Ashwamedha sacrifices by Mahendravarman indicates the influence of which tradition?',
     'মহেন্দ্ৰৱৰ্মনে কৰা অশ্বমেধ যজ্ঞই কোন পৰম্পৰাৰ প্ৰভাৱ দেখুৱায়?'),
108: ('Which Varman king ruled from 518 to 542 CE, between Narayanavarman and Chandramukhavarman?',
      'কোনজন বৰ্মন ৰজাই 518 ৰ পৰা 542 খ্ৰীষ্টাব্দলৈ, নাৰায়ণৱৰ্মন আৰু চন্দ্ৰমুখৱৰ্মনৰ মাজত শাসন কৰিছিল?'),
109: ('Which Varman king was the father of Mahendravarman, the king of the Umachal inscription?',
      'উমাচল শিলালিপিৰ ৰজা মহেন্দ্ৰৱৰ্মনৰ পিতা কোনজন বৰ্মন ৰজা আছিল?'),
}

# Batch 966 repairs.
# 97 and 210 asked the same Satpura question; 210 now asks the state Dhupgarh stands in.
# 236 and 277 both asked for Kerala's longest river; 277 now asks the Nila name.
# 251 gave Amazon as the world's longest river, which the Nile pages dispute for Africa; it now
# asks Africa's longest river, the Nile.
# 208 printed its own answer (Ganga) in the stem, so the stem now gives the length instead.
# 196, 222, 246, 272 and 273 asked things their keys do not answer precisely (a border river, the
# 1956 reorganisation, an east border river, the largest delta river, the highest plateau); each
# now asks the fact written in the verified statement.
STEM = {
196: ('From which district of Assam does the Brahmaputra enter Bangladesh?',
      'ব্ৰহ্মপুত্ৰ অসমৰ কোন জিলাৰ পৰা বাংলাদেশত প্ৰৱেশ কৰে?'),
208: ('Which river is 2,525 km long, the longest in India?',
      'কোন নদী ২,৫২৫ কিলোমিটাৰ দীঘল, ভাৰতত আটাইতকৈ দীঘল?'),
210: ('In which state is Dhupgarh, the highest peak of the Satpura range?',
      'সৎপুৰাৰ আটাইতকৈ ওখ শৃংগ ধূপগঢ় কোন ৰাজ্যত?'),
222: ('The States Reorganisation Act of 1956 created which state, renamed from Mysore in 1973?',
      '১৯৫৬ চনৰ ৰাজ্য পুনৰ্গঠন আইনে কোন ৰাজ্য গঠন কৰে, ১৯৭৩ চনত মহীশূৰৰ পৰা নাম সলনি হয়?'),
246: ('The Teesta enters Bangladesh from Sikkim through which state?',
      'তিস্তা ছিক্কিমৰ পৰা কোন ৰাজ্যৰ জৰিয়তে বাংলাদেশত প্ৰৱেশ কৰে?'),
251: ('Which is the longest river of Africa?', 'আফ্ৰিকাৰ আটাইতকৈ দীঘল নদী কোন?'),
272: ('On which coast does the Godavari form its delta?',
      'গোদাবৰীয়ে কোন উপকূলত বদ্বীপ গঠন কৰে?'),
273: ('Which plateau of India is known as the storehouse of minerals?',
      'ভাৰতৰ কোন মালভূমিক খনিজৰ ভঁৰাল বোলা হয়?'),
277: ('Which river of Kerala is also called the Nila?',
      'কেৰালাৰ কোন নদীক নীলা বুলিও জনা যায়?'),
}
OPT = {
196: [(0, 'Dhubri', 'ধুবুৰী'), (1, 'Cachar', 'কাছাৰ'), (2, 'Goalpara', 'গোৱালপাৰা'),
      (3, 'Nagaon', 'নগাঁও')],
210: [(0, 'Madhya Pradesh', 'মধ্যপ্ৰদেশ'), (1, 'Maharashtra', 'মহাৰাষ্ট্ৰ'),
      (2, 'Chhattisgarh', 'ছত্তীশগঢ়'), (3, 'Rajasthan', 'ৰাজস্থান')],
222: [(0, 'Maharashtra', 'মহাৰাষ্ট্ৰ'), (1, 'Haryana', 'হাৰিয়ানা'),
      (2, 'Gujarat', 'গুজৰাট'), (3, 'Karnataka', 'কৰ্ণাটক')],
246: [(0, 'Meghalaya', 'মেঘালয়'), (1, 'Ganga', 'গংগা'),
      (2, 'West Bengal', 'পশ্চিম বংগ'), (3, 'Assam', 'অসম')],
272: [(0, 'East coast', 'পূব উপকূল'), (1, 'West coast', 'পশ্চিম উপকূল'),
      (2, 'Gulf of Khambhat', 'খাম্ভাট উপসাগৰ'), (3, 'Gulf of Kutch', 'কচ্ছ উপসাগৰ')],
}
KEY = {196: 0, 210: 0, 222: 3, 246: 2, 251: 1, 272: 0}
GLOSS = {
'Dhubri': ('the western district where the river leaves Assam', 'নদী অসম এৰি যোৱা পশ্চিম জিলা'),
'Cachar': ('a Barak valley district', 'বৰাক উপত্যকাৰ জিলা'),
'Goalpara': ('a district on the north bank', 'উত্তৰ পাৰৰ জিলা'),
'Nagaon': ('a central Assam district', 'মধ্য অসমৰ জিলা'),
'Madhya Pradesh': ('the state of Pachmarhi', 'পাচমঢ়িৰ ৰাজ্য'),
'Chhattisgarh': ('a state to the south east', 'দক্ষিণ-পূবৰ ৰাজ্য'),
'Rajasthan': ('the desert state', 'মৰু ৰাজ্য'),
'West Bengal': ('the state between Sikkim and Bangladesh', 'ছিক্কিম আৰু বাংলাদেশৰ মাজৰ ৰাজ্য'),
'Meghalaya': ('the state south of Assam', 'অসমৰ দক্ষিণৰ ৰাজ্য'),
'East coast': ('the Bay of Bengal side', 'বংগোপসাগৰৰ ফাল'),
'West coast': ('the Arabian Sea side', 'আৰৱ সাগৰৰ ফাল'),
'Gulf of Khambhat': ('a Gujarat gulf', 'গুজৰাটৰ উপসাগৰ'),
'Gulf of Kutch': ('another Gujarat gulf', 'গুজৰাটৰ আন উপসাগৰ'),
'Maharashtra': ('the Deccan state of the Marathas', 'মাৰাঠাৰ ডেক্কান ৰাজ্য'),
'Haryana': ('a north Indian state', 'উত্তৰ ভাৰতৰ ৰাজ্য'),
'Gujarat': ('the western coastal state', 'পশ্চিম উপকূলীয় ৰাজ্য'),
'Karnataka': ('the Kannada state of the south', 'দক্ষিণৰ কন্নড় ৰাজ্য'),
'Nile': ('the river of Egypt', 'ইজিপ্তৰ নদী'),
}

STEM[193] = ('Which state of India has the largest area under desert?',
             'ভাৰতৰ কোন ৰাজ্যত মৰুভূমিৰ আটাইতকৈ বেছি এলেকা আছে?')
OPT[193] = [(0, 'Rajasthan', 'ৰাজস্থান'), (1, 'Gujarat', 'গুজৰাট'),
            (2, 'Madhya Pradesh', 'মধ্যপ্ৰদেশ'), (3, 'Maharashtra', 'মহাৰাষ্ট্ৰ')]
KEY[193] = 0
GLOSS['Barmer district'] = ('a desert district of Rajasthan', 'ৰাজস্থানৰ মৰু জিলা')

STEM[220] = ('Which is the most populous state of Northeast India?',
             'উত্তৰ-পূব ভাৰতৰ আটাইতকৈ জনবহুল ৰাজ্য কোন?')
OPT[220] = [(0, 'Assam', 'অসম'), (1, 'Arunachal Pradesh', 'অৰুণাচল প্ৰদেশ'),
            (2, 'Tripura', 'ত্ৰিপুৰা'), (3, 'Manipur', 'মণিপুৰ')]
KEY[220] = 0
GLOSS['Arunachal Pradesh'] = ('the largest but emptiest NE state', 'আটাইতকৈ ডাঙৰ কিন্তু কম জনবহুল ৰাজ্য')
GLOSS['Tripura'] = ('a small NE state', 'সৰু উত্তৰ-পূব ৰাজ্য')
GLOSS['Manipur'] = ('a NE state of the Imphal valley', 'ইম্ফাল উপত্যকাৰ ৰাজ্য')

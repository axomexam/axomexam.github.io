# Batch 963 repairs.
#
# Rows 1 and 6 carried a figure no page states (the Orunodoi monthly amount and the Atal
# Amrit Abhiyan cover), so they now ask a fact the pages do state: the magazine that first
# used the name Orunodoi (page: first Assamese monthly, Sibsagar, 1846) and which Assam
# scheme is the critical-illness one.
# Rows 192-205 repeated an earlier question word for word and rows 188 and 190 repeated one
# in substance. They now ask a different fact about the same scheme, each settled on a page:
# Mission Indradhanush 2014, JSY under the National Health Mission, PMMVY renamed 2017,
# KCC 1998, Soil Health Card 2015, e-NAM 14 April 2016, PMKSY 2015, PMMSY 2020, Blue
# Revolution as the Neel Kranti Mission, Saubhagya 2017, PM Gati Shakti 2021, the first
# UDAN flights to Shimla in 2017, and Bharat Net for rural broadband.
KEY = {1: 2, 6: 1, 188: 0, 190: 3, 192: 1, 193: 2, 194: 0, 195: 3, 196: 2, 197: 1,
       198: 0, 199: 3, 200: 2, 201: 1, 202: 0, 203: 3, 204: 2, 205: 1}
STEM = {
1: ('Orunodoi was also the name of Assam\'s first Assamese monthly magazine, which began '
    'publication from Sibsagar in which year?',
    'অৰুণোদয় অসমৰ প্ৰথম অসমীয়া মাহিলী আলোচনীখনৰো নাম আছিল, যিখন শিৱসাগৰৰ পৰা কোন বছৰত প্ৰকাশ আৰম্ভ কৰিছিল?'),
6: ('Which of these Assam schemes gives BPL families cashless treatment for critical illnesses?',
    'অসমৰ কোন আঁচনিয়ে বিপিএল পৰিয়ালক গুৰুতৰ ৰোগৰ নগদবিহীন চিকিৎসা দিয়ে?'),
188: ('The Bharat Net project is related to —',
      'ভাৰত নেট প্ৰকল্প কেৱল আঁচনিৰ সৈতে জড়িত —'),
190: ('The anganwadi centres, the delivery points of the child care programme, work under which scheme?',
      'শিশু পৰিচৰ্যা কাৰ্যসূচীৰ যোগান কেন্দ্ৰ অঙ্গনবাদীয়ে কোন আঁচনিৰ অধীনত কাম কৰে?'),
192: ('In which year was Mission Indradhanush launched?',
      'মিছন ইন্দ্ৰধনুষ কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
193: ('The Janani Suraksha Yojana is a component of which mission?',
      'জননী সুৰক্ষা যোজনা কোন মিছনৰ এটা অংশ?'),
194: ('In which year was the Pradhan Mantri Matru Vandana Yojana launched under its present name?',
      'প্ৰধানমন্ত্ৰী মাতৃত্ব বন্দন আঁচনি বৰ্তমান নামেৰে কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
195: ('The Kisan Credit Card scheme was introduced in which year?',
      'কিষাণ ক্ৰেডিট কাৰ্ড আঁচনি কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
196: ('In which year was the Soil Health Card Scheme launched?',
      'মাটি স্বাস্থ্য কাৰ্ড আঁচনি কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
197: ('In which year was the e-NAM platform launched?',
      'ই-নাম প্লেটফৰ্ম কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
198: ('The Pradhan Mantri Krishi Sinchai Yojana was approved in which year?',
      'প্ৰধানমন্ত্ৰী কৃষি সিঞ্চাই আঁচনি কোন বছৰত অনুমোদিত হৈছিল?'),
199: ('Which scheme promotes organic farming through clusters of farmers and was launched in 2015?',
      'কোন আঁচনিয়ে কৃষকৰ গোটৰ জৰিয়তে জৈৱিক কৃষি আগবঢ়ায় আৰু ২০১৫ চনত আৰম্ভ কৰা হৈছিল?'),
200: ('In which year was the Pradhan Mantri Matsya Sampada Yojana launched?',
      'প্ৰধানমন্ত্ৰী মৎস্য সম্পদ আঁচনি কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
201: ('The Blue Revolution is also known as which mission?',
      'নীলা বিপ্লৱক কোন মিছন বুলিও জনা যায়?'),
202: ('In which year was the PM SVANidhi scheme launched?',
      'পিএম স্বনিধি আঁচনি কোন বছৰত আৰম্ভ কৰা হৈছিল?'),
203: ('In which year was the Saubhagya Yojana announced?',
      'সৌভাগ্য আঁচনি কোন বছৰত ঘোষণা কৰা হৈছিল?'),
204: ('In which year was the PM Gati Shakti master plan formed?',
      'পিএম গতি শক্তি মূল পৰিকল্পনা কোন বছৰত গঠন কৰা হৈছিল?'),
205: ('The first UDAN flights in 2017 connected Delhi with which city?',
      '২০১৭ চনৰ প্ৰথম উদান উৰণে দিল্লীক কোন নগৰৰ সৈতে সংযোগ কৰিছিল?'),
}
OPT = {
1: [(0, '1846', '1846'), (1, '1857', '1857'), (2, '1873', '1873'), (3, '1882', '1882')],
6: [(0, 'Atal Amrit Abhiyan', 'অটল অমৃত অভিযান'), (1, 'Orunodoi', 'অৰুণোদয়'),
    (2, 'Nijut Moina', 'নিজুত মইনা'), (3, 'Banasree', 'বনশ্ৰী')],
188: [(0, 'Rural broadband connectivity', 'গ্ৰাম্য ব্ৰডবেণ্ড সংযোগ'),
      (1, 'Rural roads', 'গ্ৰাম্য পথ'), (2, 'Rural housing', 'গ্ৰাম্য আৱাস'),
      (3, 'Rural gas supply', 'গ্ৰাম্য গেছ যোগান')],
190: [(0, 'PM POSHAN', 'পিএম পোষণ'), (1, 'National Health Mission', 'ৰাষ্ট্ৰীয় স্বাস্থ্য মিছন'),
      (2, 'Samagra Shiksha', 'সমগ্ৰ শিক্ষা'),
      (3, 'Integrated Child Development Services', 'সমন্বিত শিশু বিকাশ সেৱা')],
192: [(0, '2016', '2016'), (1, '2014', '2014'), (2, '2018', '2018'), (3, '2020', '2020')],
193: [(0, 'National Nutrition Mission', 'ৰাষ্ট্ৰীয় পুষ্টি মিছন'),
      (1, 'Jal Jeevan Mission', 'জল জীৱন মিছন'),
      (2, 'National Health Mission', 'ৰাষ্ট্ৰীয় স্বাস্থ্য মিছন'),
      (3, 'Swachh Bharat Mission', 'স্বচ্ছ ভাৰত অভিযান')],
194: [(0, '2017', '2017'), (1, '2013', '2013'), (2, '2015', '2015'), (3, '2019', '2019')],
195: [(0, '1991', '1991'), (1, '2004', '2004'), (2, '2010', '2010'), (3, '1998', '1998')],
196: [(0, '2010', '2010'), (1, '2018', '2018'), (2, '2015', '2015'), (3, '2021', '2021')],
197: [(0, '2012', '2012'), (1, '2016', '2016'), (2, '2019', '2019'), (3, '2021', '2021')],
198: [(0, '2015', '2015'), (1, '2010', '2010'), (2, '2018', '2018'), (3, '2020', '2020')],
199: [(0, 'Pradhan Mantri Fasal Bima Yojana', 'প্ৰধানমন্ত্ৰী ফচল বীমা আঁচনি'),
      (1, 'Soil Health Card Scheme', 'মাটি স্বাস্থ্য কাৰ্ড আঁচনি'),
      (2, 'e-NAM', 'ই-নাম'),
      (3, 'Paramparagat Krishi Vikas Yojana', 'পৰম্পৰাগত কৃষি বিকাশ আঁচনি')],
200: [(0, '2014', '2014'), (1, '2017', '2017'), (2, '2020', '2020'), (3, '2023', '2023')],
201: [(0, 'Green Revolution', 'সেউজ বিপ্লৱ'), (1, 'Neel Kranti Mission', 'নীল ক্ৰান্তি মিছন'),
      (2, 'White Revolution', 'শ্বেত বিপ্লৱ'), (3, 'Golden Revolution', 'সোণালী বিপ্লৱ')],
202: [(0, '2020', '2020'), (1, '2016', '2016'), (2, '2018', '2018'), (3, '2022', '2022')],
203: [(0, '2014', '2014'), (1, '2019', '2019'), (2, '2021', '2021'), (3, '2017', '2017')],
204: [(0, '2016', '2016'), (1, '2019', '2019'), (2, '2021', '2021'), (3, '2023', '2023')],
205: [(0, 'Srinagar', 'শ্ৰীনগৰ'), (1, 'Shimla', 'ছিমলা'), (2, 'Guwahati', 'গুৱাহাটী'),
      (3, 'Goa', 'গোৱা')],
}
STEM.update({
136: ('Which scheme of the National Social Assistance Programme pays a monthly pension to poor '
      'elderly citizens?',
      'ৰাষ্ট্ৰীয় সামাজিক সহায় কাৰ্যসূচীৰ কোন আঁচনিয়ে দৰিদ্ৰ জ্যেষ্ঠ নাগৰিকক মাহিলী পেন্সন দিয়ে?'),
150: ('JNNURM, the central mission launched in 2005, was a programme for the renewal of —',
      '২০০৫ চনত আৰম্ভ কৰা কেন্দ্ৰীয় মিছন জেএনএনইউআৰএম কিহৰ পুনৰুজ্জীৱনৰ কাৰ্যসূচী আছিল —'),
151: ('DAY-NULM, the central mission started in 2013 for the cities, deals with —',
      '২০১৩ চনত নগৰৰ বাবে আৰম্ভ কৰা কেন্দ্ৰীয় মিছন ডে-নুলম কিহৰ সৈতে জড়িত —'),
})

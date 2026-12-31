"""government-schemes-initiatives: the closing rows, and four option sets that carried years instead of values."""

# row: (correct option text, three distractors) — the originals listed launch years for a premium, a count and a city
OPTIONS = {
86: ("₹436", ["₹1,436", "₹2,436", "₹5,436"]),
93: ("100 cities", ["50 cities", "60 cities", "200 cities"]),
112: ("₹19,744 crore and 5 MMT of green hydrogen by 2030", ["₹8,000 crore and 2 MMT by 2028",
                                                          "₹25,000 crore and 10 MMT by 2035",
                                                          "₹5,000 crore and 1 MMT by 2026"]),
155: ("Ranchi", ["New Delhi", "Mumbai", "Bengaluru"]),
}

R = {
66: ("The PM CARES for Children scheme supports children who lost both parents to the COVID-19 pandemic, the "
     "monthly allowance and the corpus that matures at eighteen. Children orphaned in other disasters were covered "
     "by state schemes, so the cause here is the COVID-19 pandemic. "
     "Check: 'PM CARES for Children covers children orphaned by COVID-19.'",
     "পি.এম. কেয়াৰ্ছ ফৰ চিলড্ৰেন আঁচনিয়ে ক'ভিড-১৯ মহামাৰীত দুয়ো পিতৃ-মাতৃ "
     "হেৰুওৱা শিশুক সহায় কৰে। "
     "পৰীক্ষা: 'পি.এম. কেয়াৰ্ছ ফৰ চিলড্ৰেনে ক'ভিডত এতিম শিশুক সামৰি লয়।'"),
72: ("The PM Fasal Bima Yojana is implemented by the Ministry of Agriculture and Farmers Welfare, the ministry that "
     "runs the crop insurance. The finance ministry funds it instead, so the ministry here is Agriculture and "
     "Farmers Welfare. Check: 'Fasal Bima is run by the Ministry of Agriculture and Farmers Welfare.'",
     "পি.এম. ফচল বীমা যোজনা কৃষি আৰু কৃষক কল্যাণ মন্ত্ৰালয়ে ৰূপায়ণ কৰে। "
     "পৰীক্ষা: 'ফচল বীমা কৃষি আৰু কৃষক কল্যাণ মন্ত্ৰালয়ে চলায়।'"),
76: ("The Jal Jeevan Mission comes under the Ministry of Jal Shakti, the ministry created in 2019 by merging water "
     "departments. The rural development ministry handles roads instead, so the ministry here is Jal Shakti. "
     "Check: 'Jal Jeevan Mission is under the Ministry of Jal Shakti.'",
     "জল জীৱন মিছন জল শক্তি মন্ত্ৰালয়ৰ অধীনত, ২০১৯ চনত পানী বিভাগ "
     "একত্ৰিত কৰি সজা মন্ত্ৰালয়। "
     "পৰীক্ষা: 'জল জীৱন মিছন জল শক্তি মন্ত্ৰালয়ৰ অধীনত।'"),
77: ("The Atal Bhujal Yojana is aimed at the sustainable management of groundwater, the aquifer that the tubewells "
     "drain. River cleaning belongs to Namami Gange, so the resource here is groundwater. "
     "Check: 'Atal Bhujal is about groundwater management.'",
     "অটল ভূজল যোজনা ভূ-গৰ্ভস্থ পানীৰ বহনক্ষম পৰিচালনাৰ বাবে, টিউবৱেলে "
     "শোষণ কৰা জলস্তৰ। "
     "পৰীক্ষা: 'অটল ভূজল ভূ-গৰ্ভস্থ পানীৰ পৰিচালনাৰ বিষয়ে।'"),
82: ("The Stand Up India scheme provides loans to SC, ST and women entrepreneurs, the ₹10 lakh to ₹1 crore given "
     "for a first venture. Large companies use another route, so the beneficiaries here are SC, ST and women "
     "entrepreneurs. Check: 'Stand Up India serves SC, ST and women entrepreneurs.'",
     "ষ্টেণ্ড আপ ইণ্ডিয়া আঁচনিয়ে অনুসূচিত জাতি, জনজাতি আৰু মহিলা উদ্যোগীক "
     "ঋণ দিয়ে, প্ৰথম উদ্যোগৰ বাবে ১০ লাখৰ পৰা ১ কোটি টকা। "
     "পৰীক্ষা: 'ষ্টেণ্ড আপ ইণ্ডিয়াই অনুসূচিত জাতি, জনজাতি আৰু মহিলা উদ্যোগীক সেৱা দিয়ে।'"),
84: ("The Atal Pension Yojana guarantees a minimum monthly pension after the subscriber attains 60 years, the age "
     "at which the corpus starts paying. Sixty-five is the upper slab of the pension, so the age here is 60 years. "
     "Check: 'Atal Pension Yojana pays from 60 years.'",
     "অটল পেন্সন যোজনাই গ্ৰাহকে ৬০ বছৰ লাভ কৰাৰ পিছত ন্যূনতম মাহিলী "
     "পেন্সনৰ গেৰাণ্টি দিয়ে। "
     "পৰীক্ষা: 'অটল পেন্সন যোজনা ৬০ বছৰৰ পৰা পেন্সন দিয়ে।'"),
85: ("The Pradhan Mantri Suraksha Bima Yojana provides accident insurance cover of ₹2 lakh, the sum paid on death "
     "or total disability from an accident. A ₹1 lakh cover belongs to a smaller variant, so the cover here is "
     "₹2 lakh. Check: 'PMSBY gives ₹2 lakh accident cover.'",
     "প্ৰধানমন্ত্ৰী সুৰক্ষা বীমা যোজনাই ২ লাখ টকাৰ দুৰ্ঘটনা বীমা সুৰক্ষা দিয়ে। "
     "পৰীক্ষা: 'পি.এম.এছ.বি.ৱাই ২ লাখ টকাৰ দুৰ্ঘটনা সুৰক্ষা দিয়ে।'"),
86: ("The annual premium payable under the PM Jeevan Jyoti Bima Yojana is ₹436, the small sum auto-debited from the "
     "account. The ₹2 lakh figure is the cover, not the premium, so the premium here is ₹436. "
     "Check: 'The PMJJBY premium is ₹436 a year.'",
     "পি.এম. জীৱন জ্যোতি বীমা যোজনাত বছৰি দিবলগীয়া প্ৰিমিয়াম ৪৩৬ টকা, "
     "একাউণ্টৰ পৰা স্বয়ংক্ৰিয়ভাৱে কটা সৰু ধন। "
     "পৰীক্ষা: 'পি.এম.জে.জে.বি.ৱাই.ৰ প্ৰিমিয়াম বছৰি ৪৩৬ টকা।'"),
93: ("Under the Smart Cities Mission 100 cities were selected for development, the count announced in rounds from "
     "2015. A thousand cities was never the target, so the number here is 100 cities. "
     "Check: 'The Smart Cities Mission selected 100 cities.'",
     "স্মাৰ্ট চিটিজ মিছনত উন্নয়নৰ বাবে ১০০ খন নগৰ বাছনি কৰা হয়, ২০১৫ "
     "চনৰ পৰা পৰ্যায়ক্ৰমে ঘোষিত সংখ্যা। "
     "পৰীক্ষা: 'স্মাৰ্ট চিটিজ মিছনে ১০০ নগৰ বাছনি কৰে।'"),
95: ("The PM e-Bus Sewa scheme was launched in 2023, the year the payment security mechanism for electric buses "
     "was approved. A 2021 pilot ran earlier, so the year here is 2023. "
     "Check: 'PM e-Bus Sewa was launched in 2023.'",
     "পি.এম. ই-বাছ সেৱা আঁচনি ২০২৩ চনত আৰম্ভ হয়, বৈদ্যুতিক বাছৰ "
     "পৰিশোধ সুৰক্ষা ব্যৱস্থা অনুমোদনৰ বছৰত। "
     "পৰীক্ষা: 'পি.এম. ই-বাছ সেৱা ২০২৩ চনত আৰম্ভ হয়।'"),
97: ("The Namami Gange Programme is implemented by the National Mission for Clean Ganga, the authority under the "
     "Jal Shakti ministry. A river board for the Yamuna does not exist, so the authority here is the National "
     "Mission for Clean Ganga. Check: 'Namami Gange is run by the National Mission for Clean Ganga.'",
     "নমামী গংগে কাৰ্যসূচী ৰাষ্ট্ৰীয় গংগা পৰিষ্কাৰ মিছনে ৰূপায়ণ কৰে, জল "
     "শক্তি মন্ত্ৰালয়ৰ অধীনৰ সংস্থা। "
     "পৰীক্ষা: 'নমামী গংগে ৰাষ্ট্ৰীয় গংগা পৰিষ্কাৰ মিছনে চলায়।'"),
107: ("The Pradhan Mantri Awas Yojana (Urban) is aimed at providing pucca houses to the urban poor, the "
      "all-weather home with a toilet and power. Farm land is another scheme, so the benefit here is a pucca "
      "house. Check: 'PMAY (Urban) gives pucca houses to the urban poor.'",
      "প্ৰধানমন্ত্ৰী আৱাস যোজনা (চহৰ)ৰ লক্ষ্য চহৰৰ দৰিদ্ৰক পকী ঘৰ দিয়া, "
      "শৌচালয় আৰু বিদ্যুৎসহ সৰ্বকালৰ ঘৰ। "
      "পৰীক্ষা: 'পি.এম.এ.ৱাই. (চহৰ)য়ে চহৰৰ দৰিদ্ৰক পকী ঘৰ দিয়ে।'"),
111: ("The Atal Mission for Rejuvenation and Urban Transformation was launched in 2015, the year the urban water "
      "and sewerage mission began. The Smart Cities Mission started the same year, so the year here is 2015. "
      "Check: 'AMRUT was launched in 2015.'",
      "অটল মিছন ফৰ ৰিজুভেনেশ্যন এণ্ড আৰবান ট্ৰেন্সফৰ্মেশ্যন ২০১৫ চনত আৰম্ভ "
      "হয়, চহৰৰ পানী আৰু পয়ঃনিষ্কাশন মিছনৰ বছৰত। "
      "পৰীক্ষা: 'এ.এম.আৰ.ইউ.টি. ২০১৫ চনত আৰম্ভ হয়।'"),
112: ("The National Green Hydrogen Mission targets ₹19,744 crore of investment and 5 MMT of green hydrogen a year "
      "by 2030, the electrolyser capacity included. A one-megatonne pilot came earlier, so the target here is "
      "₹19,744 crore and 5 MMT by 2030. "
      "Check: 'The Green Hydrogen Mission targets ₹19,744 crore and 5 MMT by 2030.'",
      "ৰাষ্ট্ৰীয় সেউজ হাইড্ৰ'জেন মিছনে ২০৩০ চনলৈ ১৯,৭৪৪ কোটি টকা বিনিয়োগ "
      "আৰু বছৰি ৫০ লাখ টন সেউজ হাইড্ৰ'জেনৰ লক্ষ্য ৰাখে। "
      "পৰীক্ষা: 'সেউজ হাইড্ৰ'জেন মিছনে ২০৩০ লৈ ১৯,৭৪৪ কোটি টকা আৰু ৫০ লাখ টন লক্ষ্য ৰাখে।'"),
117: ("The UPI digital payment system was developed by the National Payments Corporation of India, the body that "
      "runs the retail payment rails. The Reserve Bank designs monetary policy instead, so the developer here is "
      "the National Payments Corporation of India. "
      "Check: 'NPCI developed UPI.'",
      "ইউ.পি.আই. ডিজিটেল পৰিশোধ ব্যৱস্থা ভাৰতীয় ৰাষ্ট্ৰীয় পৰিশোধ নিগমে "
      "বিকশিত কৰে, খুচুৰা পৰিশোধৰ পথ চলোৱা সংস্থা। "
      "পৰীক্ষা: 'এন.পি.চি.আই.য়ে ইউ.পি.আই. বিকশিত কৰে।'"),
123: ("The National Education Policy framed in the first Modi government replaced the National Policy on Education, "
      "1986, the framework that had run for three decades. The 1968 policy came before it, so the policy replaced "
      "here is the one of 1986. Check: 'NEP 2020 replaced the National Policy on Education, 1986.'",
      "প্ৰথম মোদী চৰকাৰত প্ৰস্তুত ৰাষ্ট্ৰীয় শিক্ষা নীতিয়ে ৰাষ্ট্ৰীয় শিক্ষা "
      "নীতি, ১৯৮৬ৰ সলনি লয়। "
      "পৰীক্ষা: 'এন.ই.পি. ২০২০এ ৰাষ্ট্ৰীয় শিক্ষা নীতি, ১৯৮৬ৰ সলনি লয়।'"),
130: ("The Good Governance Day in India is observed on 25 December, marking the birth anniversary of Atal Bihari "
      "Vajpayee. Gandhi Jayanti falls in October, so the date here is 25 December. "
      "Check: 'Good Governance Day is observed on 25 December.'",
      "ভাৰতত সুশাসন দিৱস ২৫ ডিচেম্বৰত পালন কৰা হয়, অটল বিহাৰী বাজপেয়ীৰ "
      "জন্মজয়ন্তীত। "
      "পৰীক্ষা: 'সুশাসন দিৱস ২৫ ডিচেম্বৰত পালন কৰা হয়।'"),
134: ("The BharatNet project aims to provide broadband connectivity to Gram Panchayats, the village councils that "
      "anchor the rural fibre. Individual homes are reached by other schemes, so the unit here is the Gram "
      "Panchayat. Check: 'BharatNet connects Gram Panchayats.'",
      "ভাৰতনেট প্ৰকল্পে গাঁও পঞ্চায়তলৈ ব্ৰডবেণ্ড সংযোগ দিব বিচাৰে, গ্ৰাম্য "
      "আঁহৰ কেন্দ্ৰ। "
      "পৰীক্ষা: 'ভাৰতনেটে গাঁও পঞ্চায়ত সংযোগ কৰে।'"),
143: ("Under the PM Vishwakarma scheme artisans are given a daily training stipend of ₹500, the wage support during "
      "the skill course. A ₹1,000 stipend belongs to another programme, so the amount here is ₹500. "
      "Check: 'The Vishwakarma training stipend is ₹500 a day.'",
      "পি.এম. বিশ্বকৰ্মা আঁচনিত কাৰিকৰক দিনে ৫০০ টকা প্ৰশিক্ষণ বৃত্তি দিয়া "
      "হয়। "
      "পৰীক্ষা: 'বিশ্বকৰ্মা প্ৰশিক্ষণ বৃত্তি দিনে ৫০০ টকা।'"),
144: ("Under the PM Vishwakarma scheme the one-time toolkit incentive given to artisans is ₹15,000, the grant for "
      "buying tools. A ₹5,000 grant belongs to another scheme, so the incentive here is ₹15,000. "
      "Check: 'The Vishwakarma toolkit incentive is ₹15,000.'",
      "পি.এম. বিশ্বকৰ্মা আঁচনিত কাৰিকৰক এবাৰতে দিয়া সঁজুলি প্ৰৰোচনা ১৫,০০০ "
      "টকা। "
      "পৰীক্ষা: 'বিশ্বকৰ্মা সঁজুলি প্ৰৰোচনা ১৫,০০০ টকা।'"),
151: ("The PM Poshan scheme was renamed in 2021 from the Mid-Day Meal Scheme, the school lunch programme. The "
      "Balwadi scheme is a pre-school programme, so the earlier name here is the Mid-Day Meal Scheme. "
      "Check: 'PM Poshan was renamed from the Mid-Day Meal Scheme.'",
      "পি.এম. পোষণ আঁচনি ২০২১ চনত মধ্যাহ্ন ভোজন আঁচনিৰ পৰা নাম সলনি কৰা হয়। "
      "পৰীক্ষা: 'পি.এম. পোষণৰ আগৰ নাম মধ্যাহ্ন ভোজন আঁচনি আছিল।'"),
155: ("Ayushman Bharat PM-JAY was launched from Ranchi in Jharkhand, the city chosen for the national rollout in "
      "September 2018. Mumbai hosted no such launch, so the city here is Ranchi. "
      "Check: 'PM-JAY was launched from Ranchi.'",
      "আয়ুষ্মান ভাৰত পি.এম.-জে.এ.ৱাই ঝাৰখণ্ডৰ ৰাঁচীৰ পৰা ২০১৮ চনৰ ছেপ্তেম্বৰত "
      "আৰম্ভ হয়। "
      "পৰীক্ষা: 'পি.এম.-জে.এ.ৱাই ৰাঁচীৰ পৰা আৰম্ভ হয়।'"),
}

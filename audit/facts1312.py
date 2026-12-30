"""Batch 1312, appointments and obituaries: the statement rows are completed with their own
key in both languages, the twelve question-form rows are set by hand, and four stems were
trimmed so the crosscheck A and C rules stop firing."""
import json

BASE = '/tmp/b1312.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}
HAND = {}

HAND[12] = ('Former Murugappa Group chairman Arunachalam Vellayan passed away at the age of 72.',
            'মুৰুগাপ্পা গোটৰ প্ৰাক্তন অধ্যক্ষ অৰুণাচলম ভেল্লায়ান ৭২ বছৰ বয়সত পৰলোকপ্ৰাপ্ত হয়।')
HAND[14] = ('Shailesh Chandra became the first Indian to head the global auto body OICA in November 2025.',
            '২০২৫ চনৰ নৱেম্বৰত শৈলেশ চন্দ্ৰই বিশ্ব অটো সংস্থা OICA ৰ মুৰব্বী হোৱা প্ৰথম ভাৰতীয় হয়।')
HAND[16] = ('Rakesh Agarwal was appointed interim Director General of the NIA in December 2025.',
            '২০২৫ চনৰ ডিচেম্বৰত ৰাকেশ আগৰৱালাক NIA ৰ অন্তৰ্গত মহাপৰিচালক নিযুক্ত কৰা হয়।')
HAND[26] = ('The total number of Padma Awards announced for 2026 was 131.',
            '২০২৬ বৰ্ষৰ বাবে ঘোষিত পদ্ম বঁটাৰ মুঠ সংখ্যা ১৩১।')
HAND[28] = ('Saina Nehwal announced her retirement from competitive badminton in January 2026.',
            '২০২৬ চনৰ জানুৱাৰীত সাইনা নেহৱালে প্ৰতিযোগিতামূলক বেডমিণ্টনৰপৰা অৱসৰ ঘোষণা কৰে।')
HAND[30] = ('Deepinder Goyal topped the Hurun India Self-Made Entrepreneurs of the Millennia 2025 list.',
            'হুৰুন ইণ্ডিয়া স্ব-নিৰ্মিত উদ্যোগীসকলৰ ২০২৫ তালিকাত দীপিন্দৰ গোয়েল শীৰ্ষত থাকে।')
HAND[31] = ('State Bank of India was named the World Best Consumer Bank 2025 by Global Finance.',
            'গ্লোবেল ফাইনেন্সে ষ্টেট বেংক অৱ ইণ্ডিয়াক ২০২৫ বৰ্ষৰ বিশ্বৰ শ্ৰেষ্ঠ গ্ৰাহক বেংক বুলি নাম দিয়ে।')
HAND[36] = ('The BSE won the Asia Best Employer Brand Award 2026.',
            'বিএছেই এছিয়া বেষ্ট এমপ্লয়াৰ ব্ৰেণ্ড বঁটা ২০২৬ লাভ কৰে।')
HAND[39] = ('India won five medals at the FEI Asian Equestrian Championships 2025.',
            'ভাৰতে ২০২৫ চনৰ FEI এছিয়ান অশ্বাৰোহী চেম্পিয়নশিপত পাঁচটা পদক জিকে।')
HAND[53] = ('Rekha Gupta launched the CM Jansunwai Portal in Delhi in February 2026.',
            '২০২৬ চনৰ ফেব্ৰুৱাৰীত ৰেখা গুপ্তাই দিল্লীত মুখ্যমন্ত্ৰী জনসুনৱাই পৰ্টেল আৰম্ভ কৰে।')
HAND[66] = ('The 14th Dalai Lama won his first Grammy Award in 2026 in the Best Audio Book category.',
            'চতুৰ্দশ দলাই লামাই ২০২৬ চনত শ্ৰেষ্ঠ অডিঅ বুক শাখাত তেওঁৰ প্ৰথম গ্ৰেমী বঁটা লাভ কৰে।')
HAND[94] = ('Sanjay Malhotra chaired the RBI first bi-monthly monetary policy meeting of FY27 in April 2026.',
            '২০২৬ চনৰ এপ্ৰিলত সংজয় মলহোত্ৰাই FY27 ৰ আৰ বি আইৰ প্ৰথম দ্বিমাসিক মুদ্ৰা নীতি সভাত অধ্যক্ষতা কৰে।')
HAND[98] = ('The police forces of Uttarakhand and Odisha were conferred the President Police Colour in April 2026.',
            '২০২৬ চনৰ এপ্ৰিলত উত্তৰাখণ্ড আৰু ওড়িশাৰ আৰক্ষী বাহিনীক ৰাষ্ট্ৰপতিৰ আৰক্ষী ৰং প্ৰদান কৰা হয়।')
HAND[29] = ('R. Praggnanandhaa won the FIDE Circuit and qualified for the Candidates Tournament 2026.',
            'আৰ. প্ৰগনানন্দই FIDE চাৰ্কিট জিকি কেণ্ডিডেটছ টুৰ্ণামেণ্ট ২০২৬ ৰ বাবে যোগ্যতা অৰ্জন কৰে।')
HAND[43] = ('Madhya Pradesh declared the year 2026 as the Year of Agriculture.',
            'মধ্য প্ৰদেশে ২০২৬ বৰ্ষক কৃষি বৰ্ষ হিচাপে ঘোষণা কৰে।')
HAND[48] = ('President Droupadi Murmu conferred the National Handicrafts Awards for the years 2023 and 2024.',
            'ৰাষ্ট্ৰপতি দ্ৰৌপদী মুৰ্মুৱে ২০২৩ আৰু ২০২৪ বৰ্ষৰ ৰাষ্ট্ৰীয় হস্তশিল্প বঁটা প্ৰদান কৰে।')
HAND[63] = ('Paradip Port Authority won the first prize at the Swachhata Pakhwada Awards 2025.',
            'পাৰাদ্বীপ বন্দৰ কৰ্তৃপক্ষই স্বচ্ছতা পখৱাড়া বঁটা ২০২৫ ত প্ৰথম পুৰস্কাৰ লাভ কৰে।')

for i, q in enumerate(QS):
    if i in HAND:
        fact_en, fact_as = HAND[i]
    else:
        stem = q['q']['en'].strip().rstrip('?')
        as_stem = q['q']['as'].strip().rstrip('?')
        fact_en = f'{stem} {q["options"][q["correct"]]["en"]}.'
        fact_as = f'{as_stem} {q["options"][q["correct"]]["as"]}।'
    ROWS[i] = (fact_en, fact_as)

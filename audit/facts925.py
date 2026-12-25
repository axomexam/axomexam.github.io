"""Per-row facts for batch 925, the adre-grade-4 time-speed-distance bank (52 rows).

Every key was recomputed from the stem by audit/recheck925.py and every one holds. Row 51 also needed a stem rebuild:
its answer "12 km" was printed in the stem as one of the two speeds, so the speeds were changed to 10 and 16 km/h and
the options were rebuilt around 24 km.
"""

STEMS = {
    51: ("Two cyclists start together and travel in the same direction at 10 km/h and 16 km/h. Find the distance between "
         "them after 4 hours.",
         "দুজন চাইকেল চলোৱাই একে সময়ত একে দিশত 10 কিমি/ঘণ্টা আৰু 16 কিমি/ঘণ্টা বেগত যায়। 4 ঘণ্টাৰ পিছত সিহঁতৰ মাজৰ "
         "দূৰত্ব কিমান?"),
}

OPTIONS = {
    51: [("6 km", "6 কিমি"), ("20 km", "20 কিমি"), ("30 km", "30 কিমি"), ("24 km", "24 কিমি")],
}

FACTS = {
    0: ("Speed is distance divided by time: 180 / 3 = 60 km/h. Check: 60 km/h for 3 hours covers 60 x 3 = 180 km, "
        "which is the distance given.",
        "গতি = দূৰত্ব / সময় = 180 / 3 = 60 কিমি/ঘণ্টা। পৰীক্ষা: 60 কিমি/ঘণ্টা বেগেৰে 3 ঘণ্টাত 60 x 3 = 180 কিমি "
        "আৱৰে, যি দিয়া দূৰত্ব।"),
    1: ("Speed is distance over time: 240 / 4 = 60 km/h. Check: four hours at 60 km/h give 60 x 4 = 240 km, so the "
        "division is right.",
        "গতি = দূৰত্ব / সময় = 240 / 4 = 60 কিমি/ঘণ্টা। পৰীক্ষা: 60 কিমি/ঘণ্টাত চাৰি ঘণ্টাত 60 x 4 = 240 কিমি, গতিকে "
        "হৰণটো শুদ্ধ।"),
    2: ("Distance is speed times time: 45 x 4 = 180 km. Check: 180 km in 4 hours is a speed of 180 / 4 = 45 km/h, "
        "which is the speed given.",
        "দূৰত্ব = গতি x সময় = 45 x 4 = 180 কিমি। পৰীক্ষা: 4 ঘণ্টাত 180 কিমি মানে গতি 180 / 4 = 45 কিমি/ঘণ্টা, যি দিয়া "
        "গতি।"),
    3: ("Time is distance divided by speed: 90 / 15 = 6 hours. Check: 15 km/h for 6 hours covers 15 x 6 = 90 km, which "
        "is the distance in the stem.",
        "সময় = দূৰত্ব / গতি = 90 / 15 = 6 ঘণ্টা। পৰীক্ষা: 15 কিমি/ঘণ্টাত 6 ঘণ্টাত 15 x 6 = 90 কিমি, যি প্ৰশ্নৰ দূৰত্ব।"),
    4: ("A speed in km/h is turned into m/s by multiplying by 5/18: 72 x 5/18 = 20 m/s. Check: 20 x 18/5 = 72, so the "
        "conversion returns the starting value.",
        "কিমি/ঘণ্টাক মি/ছে লৈ নিবলৈ 5/18 ৰে পূৰণ কৰা হয়: 72 x 5/18 = 20 মি/ছে। পৰীক্ষা: 20 x 18/5 = 72, গতিকে "
        "পৰিবৰ্তনে আৰম্ভণিৰ মান ঘূৰাই দিয়ে।"),
    5: ("A speed in m/s becomes km/h when multiplied by 18/5: 15 x 18/5 = 54 km/h. Check: 54 x 5/18 = 15, so the two "
        "forms describe the same motion.",
        "মি/ছে ক কিমি/ঘণ্টা কৰিবলৈ 18/5 ৰে পূৰণ কৰা হয়: 15 x 18/5 = 54 কিমি/ঘণ্টা। পৰীক্ষা: 54 x 5/18 = 15, গতিকে দুয়ো "
        "ৰূপে একেই গতি বুজায়।"),
    6: ("A pole has no length, so the train covers only its own length: 200 / 10 = 20 m/s. Check: 20 m/s for 10 seconds "
        "is 200 m, the length of the train.",
        "খুঁটাৰ দীঘ নাই, গতিকে ৰেলগাড়ীয়ে মাথোঁ নিজৰ দীঘ আৱৰে: 200 / 10 = 20 মি/ছে। পৰীক্ষা: 20 মি/ছে বেগেৰে 10 ছেকেণ্ডত "
        "200 মি, যি ৰেলগাড়ীৰ দীঘ।"),
    7: ("To cross a platform the train must cover its own length plus the platform: 150 + 250 = 400 m, and 400 / 10 = "
        "40 s. Check: 10 m/s for 40 seconds is 400 m, which is 150 + 250.",
        "প্লেটফৰ্ম পাৰ হ'বলৈ ৰেলগাড়ীয়ে নিজৰ দীঘ আৰু প্লেটফৰ্মৰ দীঘ আৱৰিব লাগে: 150 + 250 = 400 মি, আৰু 400 / 10 = 40 "
        "ছে। পৰীক্ষা: 10 মি/ছে বেগেৰে 40 ছেকেণ্ডত 400 মি, যি 150 + 250।"),
    8: ("In opposite directions the relative speed is the sum: 40 + 50 = 90 km/h. Check: each train moves towards the "
        "other, so the gap closes at 90 km/h, faster than either alone.",
        "বিপৰীত দিশত আপেক্ষিক গতি যোগফল: 40 + 50 = 90 কিমি/ঘণ্টা। পৰীক্ষা: দুয়ো ৰেলগাড়ী ইটোৱে সিটোৰ ফালে যায়, "
        "গতিকে ব্যৱধান ঘণ্টাত 90 কিমি হাৰে কমে, যি এটাকৈ বেগতকৈ বেছি।"),
    9: ("In the same direction the relative speed is the difference: 60 - 45 = 15 km/h. Check: the faster car gains 15 "
        "km every hour on the slower one.",
        "একে দিশত আপেক্ষিক গতি পাৰ্থক্য: 60 - 45 = 15 কিমি/ঘণ্টা। পৰীক্ষা: দ্ৰুতগামী গাড়ীয়ে লেহেমীয়া গাড়ীতকৈ ঘণ্টাত 15 "
        "কিমি আগুৱায়।"),
    10: ("Speed is distance over time, and 1.5 hours is three halves: 6 / 1.5 = 4 km/h. Check: 4 km/h for 1.5 hours "
         "covers 4 x 1.5 = 6 km, the distance given.",
         "গতি = দূৰত্ব / সময়, আৰু 1.5 ঘণ্টা মানে তিনিটা আধা: 6 / 1.5 = 4 কিমি/ঘণ্টা। পৰীক্ষা: 4 কিমি/ঘণ্টাত 1.5 "
         "ঘণ্টাত 4 x 1.5 = 6 কিমি, যি দিয়া দূৰত্ব।"),
    11: ("Each leg is worked out on its own and the legs are added: 40 x 2 = 80 and 60 x 3 = 180, so 80 + 180 = 260 km. "
         "Check: 260 km in 5 hours is an average of 52 km/h, between 40 and 60.",
         "প্ৰতিটো অংশ সুকীয়াকৈ উলিয়াই যোগ কৰা হয়: 40 x 2 = 80 আৰু 60 x 3 = 180, গতিকে 80 + 180 = 260 কিমি। পৰীক্ষা: 5 "
         "ঘণ্টাত 260 কিমি মানে গড় 52 কিমি/ঘণ্টা, যি 40 আৰু 60 ৰ মাজত।"),
    12: ("Equal distances need the harmonic mean: 2 x 30 x 60 / 90 = 40 km/h. Check: the 60 km at 30 km/h takes 2 hours "
         "and at 60 km/h takes 1 hour, so 120 km in 3 hours is 40 km/h.",
         "সমান দূৰত্বত হাৰ্মনিক গড় লাগে: 2 x 30 x 60 / 90 = 40 কিমি/ঘণ্টা। পৰীক্ষা: 30 কিমি/ঘণ্টাত 60 কিমি 2 ঘণ্টাত আৰু "
         "60 কিমি/ঘণ্টাত 1 ঘণ্টাত, গতিকে 3 ঘণ্টাত 120 কিমি = 40 কিমি/ঘণ্টা।"),
    13: ("Going with the stream the water helps, so the speeds add: 10 + 2 = 12 km/h. Check: 12 km/h downstream minus "
         "the 2 km/h stream gives back the 10 km/h of the boat.",
         "সোঁতৰ লগত যাওঁতে পানীয়ে সহায় কৰে, গতিকে বেগ যোগ হয়: 10 + 2 = 12 কিমি/ঘণ্টা। পৰীক্ষা: 12 কিমি/ঘণ্টাৰ পৰা 2 "
         "কিমি/ঘণ্টা সোঁত বাদ দিলে নাৱৰ 10 কিমি/ঘণ্টা ঘূৰি আহে।"),
    14: ("Going against the stream the water holds the boat back, so the speeds subtract: 10 - 2 = 8 km/h. Check: 8 km/h "
         "upstream plus the 2 km/h stream gives the 10 km/h of the boat.",
         "সোঁতৰ বিপৰীতে যাওঁতে পানীয়ে নাৱক ৰখায়, গতিকে বেগ বিয়োগ হয়: 10 - 2 = 8 কিমি/ঘণ্টা। পৰীক্ষা: 8 কিমি/ঘণ্টাৰ "
         "লগত 2 কিমি/ঘণ্টা সোঁত যোগ দিলে নাৱৰ 10 কিমি/ঘণ্টা পোৱা যায়।"),
    15: ("Distance is speed times time: 60 x 5 = 300 km. Check: 300 km in 5 hours is 300 / 5 = 60 km/h, the speed "
         "given in the stem.",
         "দূৰত্ব = গতি x সময় = 60 x 5 = 300 কিমি। পৰীক্ষা: 5 ঘণ্টাত 300 কিমি মানে 300 / 5 = 60 কিমি/ঘণ্টা, যি প্ৰশ্নত "
         "দিয়া গতি।"),
    16: ("54 km/h becomes m/s when multiplied by 5/18: 54 x 5/18 = 15 m/s. Check: 15 x 18/5 = 54, so the conversion is "
         "consistent both ways.",
         "54 কিমি/ঘণ্টাক 5/18 ৰে পূৰণ কৰিলে মি/ছে হয়: 54 x 5/18 = 15 মি/ছে। পৰীক্ষা: 15 x 18/5 = 54, গতিকে পৰিবৰ্তন "
         "দুয়ো ফালৰ পৰা মিলে।"),
    17: ("Speed is distance over time, and both are already in metres and seconds: 500 / 25 = 20 m/s. Check: 20 m/s for "
         "25 seconds is 20 x 25 = 500 m.",
         "গতি = দূৰত্ব / সময়, আৰু দুয়ো মিটাৰ আৰু ছেকেণ্ডতেই আছে: 500 / 25 = 20 মি/ছে। পৰীক্ষা: 20 মি/ছে বেগেৰে 25 "
         "ছেকেণ্ডত 20 x 25 = 500 মি।"),
    18: ("Time is distance divided by speed: 450 / 50 = 9 hours. Check: 50 km/h for 9 hours covers 50 x 9 = 450 km, "
         "which is the distance given.",
         "সময় = দূৰত্ব / গতি = 450 / 50 = 9 ঘণ্টা। পৰীক্ষা: 50 কিমি/ঘণ্টাত 9 ঘণ্টাত 50 x 9 = 450 কিমি, যি দিয়া দূৰত্ব।"),
    19: ("72 km/h is 20 m/s, and the length is speed times time: 20 x 8 = 160 m. Check: 160 m at 20 m/s takes 8 "
         "seconds, the time given.",
         "72 কিমি/ঘণ্টা মানে 20 মি/ছে, আৰু দীঘ = গতি x সময় = 20 x 8 = 160 মি। পৰীক্ষা: 20 মি/ছে বেগেৰে 160 মি যাবলৈ 8 "
         "ছেকেণ্ড লাগে, যি দিয়া সময়।"),
    20: ("Two hours thirty minutes is 2.5 hours, so the distance is 5 x 2.5 = 12.5 km. Check: 12.5 km in 2.5 hours is "
         "12.5 / 2.5 = 5 km/h, the speed given.",
         "দুই ঘণ্টা ত্ৰিশ মিনিট মানে 2.5 ঘণ্টা, গতিকে দূৰত্ব = 5 x 2.5 = 12.5 কিমি। পৰীক্ষা: 2.5 ঘণ্টাত 12.5 কিমি মানে "
         "12.5 / 2.5 = 5 কিমি/ঘণ্টা, যি দিয়া গতি।"),
    21: ("Speed is distance over time: 300 / 4 = 75 km/h. Check: 75 km/h for 4 hours covers 75 x 4 = 300 km, which is "
         "the distance in the stem.",
         "গতি = দূৰত্ব / সময় = 300 / 4 = 75 কিমি/ঘণ্টা। পৰীক্ষা: 75 কিমি/ঘণ্টাত 4 ঘণ্টাত 75 x 4 = 300 কিমি, যি প্ৰশ্নৰ "
         "দূৰত্ব।"),
    22: ("Moving towards each other, the gap closes at the sum of the speeds: 200 / (60 + 40) = 2 hours. Check: in 2 "
         "hours they cover 120 and 80 km, and 120 + 80 = 200.",
         "ইটোৱে সিটোৰ ফালে যাওঁতে ব্যৱধান বেগৰ যোগফল হাৰে কমে: 200 / (60 + 40) = 2 ঘণ্টা। পৰীক্ষা: 2 ঘণ্টাত সিহঁতে "
         "120 আৰু 80 কিমি আৱৰে, আৰু 120 + 80 = 200।"),
    23: ("Distance is speed times time: 12 x 3 = 36 km. Check: 36 km in 3 hours is 36 / 3 = 12 km/h, the speed given.",
         "দূৰত্ব = গতি x সময় = 12 x 3 = 36 কিমি। পৰীক্ষা: 3 ঘণ্টাত 36 কিমি মানে 36 / 3 = 12 কিমি/ঘণ্টা, যি দিয়া গতি।"),
    24: ("In 15 seconds at 20 m/s the train covers 300 m, and that is its own length plus the bridge: 300 - 120 = 180 m. "
         "Check: 120 + 180 = 300 m, and 300 / 20 = 15 seconds.",
         "20 মি/ছে বেগেৰে 15 ছেকেণ্ডত ৰেলগাড়ীয়ে 300 মি আৱৰে, যি তাৰ নিজৰ দীঘ আৰু দলং একেলগে: 300 - 120 = 180 মি। "
         "পৰীক্ষা: 120 + 180 = 300 মি, আৰু 300 / 20 = 15 ছেকেণ্ড।"),
    25: ("The still-water speed is the average of the two: (15 + 9) / 2 = 12 km/h. Check: 12 + 3 = 15 downstream and 12 "
         "- 3 = 9 upstream, with a stream of 3 km/h.",
         "স্থিৰ পানীৰ গতি দুয়োটাৰ গড়: (15 + 9) / 2 = 12 কিমি/ঘণ্টা। পৰীক্ষা: 12 + 3 = 15 সোঁতৰ লগত আৰু 12 - 3 = 9 "
         "সোঁতৰ বিপৰীতে, সোঁত 3 কিমি/ঘণ্টা ধৰি।"),
    26: ("The stream is half the difference of the two speeds: (15 - 9) / 2 = 3 km/h. Check: 12 + 3 = 15 and 12 - 3 = 9, "
         "so a stream of 3 km/h explains both speeds.",
         "সোঁতৰ গতি দুয়ো বেগৰ পাৰ্থক্যৰ আধা: (15 - 9) / 2 = 3 কিমি/ঘণ্টা। পৰীক্ষা: 12 + 3 = 15 আৰু 12 - 3 = 9, গতিকে 3 "
         "কিমি/ঘণ্টা সোঁতে দুয়ো বেগ ব্যাখ্যা কৰে।"),
    27: ("Speed is distance over time: 150 / 2.5 = 60 km/h. Check: 60 km/h for 2.5 hours covers 60 x 2.5 = 150 km, the "
         "distance given.",
         "গতি = দূৰত্ব / সময় = 150 / 2.5 = 60 কিমি/ঘণ্টা। পৰীক্ষা: 60 কিমি/ঘণ্টাত 2.5 ঘণ্টাত 60 x 2.5 = 150 কিমি, যি "
         "দিয়া দূৰত্ব।"),
    28: ("In 25 seconds at 20 m/s the train covers 500 m, and that is its length plus the platform: 500 - 300 = 200 m. "
         "Check: 200 + 300 = 500 m, and 500 / 20 = 25 seconds.",
         "20 মি/ছে বেগেৰে 25 ছেকেণ্ডত ৰেলগাড়ীয়ে 500 মি আৱৰে, যি তাৰ দীঘ আৰু প্লেটফৰ্ম একেলগে: 500 - 300 = 200 মি। "
         "পৰীক্ষা: 200 + 300 = 500 মি, আৰু 500 / 20 = 25 ছেকেণ্ড।"),
    29: ("Twenty minutes is one third of an hour, so the distance is 6 x 1/3 = 2 km. Check: 2 km in 20 minutes is 2 / "
         "(1/3) = 6 km/h, the speed given.",
         "বিশ মিনিট মানে এক তৃতীয়াংশ ঘণ্টা, গতিকে দূৰত্ব = 6 x 1/3 = 2 কিমি। পৰীক্ষা: 20 মিনিটত 2 কিমি মানে 2 / (1/3) "
         "= 6 কিমি/ঘণ্টা, যি দিয়া গতি।"),
    30: ("Three hours twelve minutes is 3.2 hours, and 240 / 3.2 = 75 km/h. Check: 75 x 3.2 = 240 km, so the speed "
         "returns the distance given.",
         "তিনি ঘণ্টা বাৰ মিনিট মানে 3.2 ঘণ্টা, আৰু 240 / 3.2 = 75 কিমি/ঘণ্টা। পৰীক্ষা: 75 x 3.2 = 240 কিমি, গতিকে "
         "গতিটোৱে দিয়া দূৰত্ব ঘূৰাই দিয়ে।"),
    31: ("90 km/h is 25 m/s, and the length is speed times time: 25 x 12 = 300 m. Check: 300 m at 25 m/s takes 12 "
         "seconds, the time given.",
         "90 কিমি/ঘণ্টা মানে 25 মি/ছে, আৰু দীঘ = গতি x সময় = 25 x 12 = 300 মি। পৰীক্ষা: 25 মি/ছে বেগেৰে 300 মি যাবলৈ "
         "12 ছেকেণ্ড লাগে, যি দিয়া সময়।"),
    32: ("Moving apart, the gap grows at the sum of the speeds: (5 + 4) x 3 = 27 km. Check: 27 / 3 = 9 km/h, which is "
         "5 + 4, so the separation is right.",
         "আঁতৰি যাওঁতে ব্যৱধান বেগৰ যোগফল হাৰে বাঢ়ে: (5 + 4) x 3 = 27 কিমি। পৰীক্ষা: 27 / 3 = 9 কিমি/ঘণ্টা, যি 5 + 4, "
         "গতিকে দূৰত্ব শুদ্ধ।"),
    33: ("The speed in m/s is 200 / 40 = 5, and 5 x 18/5 = 18 km/h. Check: 18 km/h is 18 x 5/18 = 5 m/s, and 5 x 40 = "
         "200 m.",
         "মি/ছে ত গতি = 200 / 40 = 5, আৰু 5 x 18/5 = 18 কিমি/ঘণ্টা। পৰীক্ষা: 18 কিমি/ঘণ্টা মানে 18 x 5/18 = 5 মি/ছে, "
         "আৰু 5 x 40 = 200 মি।"),
    34: ("One second of travel is the speed itself in m/s: 54 x 5/18 = 15 m. Check: 15 m every second is 15 x 3600 = "
         "54000 m an hour, which is 54 km/h.",
         "এক ছেকেণ্ডত যোৱা দূৰত্বয়েই মি/ছে ত গতি: 54 x 5/18 = 15 মি। পৰীক্ষা: প্ৰতি ছেকেণ্ডে 15 মি মানে ঘণ্টাত 15 x "
         "3600 = 54000 মি, যি 54 কিমি/ঘণ্টা।"),
    35: ("Time is distance over speed: 10 / 4 = 2.5 hours, which is 2 hours 30 minutes. Check: 4 km/h for 2.5 hours "
         "covers 4 x 2.5 = 10 km.",
         "সময় = দূৰত্ব / গতি = 10 / 4 = 2.5 ঘণ্টা, অৰ্থাৎ 2 ঘণ্টা 30 মিনিট। পৰীক্ষা: 4 কিমি/ঘণ্টাত 2.5 ঘণ্টাত 4 x 2.5 = "
         "10 কিমি।"),
    36: ("Distance is speed times time: 65 x 4 = 260 km. Check: 260 km in 4 hours is 260 / 4 = 65 km/h, the average "
         "speed given.",
         "দূৰত্ব = গতি x সময় = 65 x 4 = 260 কিমি। পৰীক্ষা: 4 ঘণ্টাত 260 কিমি মানে 260 / 4 = 65 কিমি/ঘণ্টা, যি দিয়া "
         "গড় গতি।"),
    37: ("A speed in km/h becomes m/s by multiplying by 5/18: 36 x 5/18 = 10 m/s. Check: 10 x 18/5 = 36, so the two "
         "forms agree.",
         "কিমি/ঘণ্টাক 5/18 ৰে পূৰণ কৰিলে মি/ছে হয়: 36 x 5/18 = 10 মি/ছে। পৰীক্ষা: 10 x 18/5 = 36, গতিকে দুয়ো ৰূপ মিলে।"),
    38: ("A speed in m/s becomes km/h by multiplying by 18/5: 25 x 18/5 = 90 km/h. Check: 90 x 5/18 = 25, so the "
         "conversion is right both ways.",
         "মি/ছে ক 18/5 ৰে পূৰণ কৰিলে কিমি/ঘণ্টা হয়: 25 x 18/5 = 90 কিমি/ঘণ্টা। পৰীক্ষা: 90 x 5/18 = 25, গতিকে পৰিবৰ্তন "
         "দুয়ো ফালৰ পৰা শুদ্ধ।"),
    39: ("Equal halves need the harmonic mean: 2 x 30 x 20 / 50 = 24 km/h. Check: 60 km at 30 km/h takes 2 hours and at "
         "20 km/h takes 3 hours, so 120 km in 5 hours is 24 km/h.",
         "সমান আধাত হাৰ্মনিক গড় লাগে: 2 x 30 x 20 / 50 = 24 কিমি/ঘণ্টা। পৰীক্ষা: 30 কিমি/ঘণ্টাত 60 কিমি 2 ঘণ্টাত আৰু "
         "20 কিমি/ঘণ্টাত 3 ঘণ্টাত, গতিকে 5 ঘণ্টাত 120 কিমি = 24 কিমি/ঘণ্টা।"),
    40: ("The train covers its own length plus the platform in 20 seconds: (180 + 220) / 20 = 20 m/s. Check: 20 m/s for "
         "20 seconds is 400 m, which is 180 + 220.",
         "ৰেলগাড়ীয়ে 20 ছেকেণ্ডত নিজৰ দীঘ আৰু প্লেটফৰ্ম আৱৰে: (180 + 220) / 20 = 20 মি/ছে। পৰীক্ষা: 20 মি/ছে বেগেৰে "
         "20 ছেকেণ্ডত 400 মি, যি 180 + 220।"),
    41: ("Each part of the journey is timed separately: 600 / 80 = 7.5 hours and 300 / 60 = 5 hours, so 12.5 hours in "
         "all. Check: 7.5 + 5 = 12.5, and the longer leg is the slower one.",
         "যাত্ৰাৰ প্ৰতিটো অংশ সুকীয়াকৈ সময় কৰা হয়: 600 / 80 = 7.5 ঘণ্টা আৰু 300 / 60 = 5 ঘণ্টা, গতিকে মুঠ 12.5 ঘণ্টা। "
         "পৰীক্ষা: 7.5 + 5 = 12.5, আৰু দীঘল অংশটোৱেই লেহেমীয়া।"),
    42: ("Distance is speed times time: 8 x 30 = 240 m. Check: 240 m in 30 seconds is 240 / 30 = 8 m/s, the speed given.",
         "দূৰত্ব = গতি x সময় = 8 x 30 = 240 মি। পৰীক্ষা: 30 ছেকেণ্ডত 240 মি মানে 240 / 30 = 8 মি/ছে, যি দিয়া গতি।"),
    43: ("Ninety minutes is 1.5 hours, so the distance is 72 x 1.5 = 108 km. Check: 108 km in 1.5 hours is 108 / 1.5 = "
         "72 km/h, the speed given.",
         "নব্বৈ মিনিট মানে 1.5 ঘণ্টা, গতিকে দূৰত্ব = 72 x 1.5 = 108 কিমি। পৰীক্ষা: 1.5 ঘণ্টাত 108 কিমি মানে 108 / 1.5 = "
         "72 কিমি/ঘণ্টা, যি দিয়া গতি।"),
    44: ("The relative speed of trains in opposite directions is the sum, so the other train runs at 120 - 70 = 50 km/h. "
         "Check: 70 + 50 = 120 km/h, the relative speed given.",
         "বিপৰীত দিশৰ ৰেলগাড়ীৰ আপেক্ষিক গতি যোগফল, গতিকে আনখনৰ গতি 120 - 70 = 50 কিমি/ঘণ্টা। পৰীক্ষা: 70 + 50 = 120 "
         "কিমি/ঘণ্টা, যি দিয়া আপেক্ষিক গতি।"),
    45: ("Downstream speed is 20 / 2 = 10 km/h, and the boat alone is that minus the stream: 10 - 2 = 8 km/h. Check: 8 + "
         "2 = 10 km/h, and 10 x 2 = 20 km in two hours.",
         "সোঁতৰ লগত গতি = 20 / 2 = 10 কিমি/ঘণ্টা, আৰু নাৱৰ নিজৰ গতি = 10 - 2 = 8 কিমি/ঘণ্টা। পৰীক্ষা: 8 + 2 = 10 "
         "কিমি/ঘণ্টা, আৰু 10 x 2 = 20 কিমি দুই ঘণ্টাত।"),
    46: ("The outward walk takes 3 hours, and the 15 km ride at 15 km/h takes 1 hour, so 3 + 1 = 4 hours. Check: 15 / 15 "
         "= 1 hour, and 15 / 3 = 5 km/h on foot.",
         "যোৱা খোজত 3 ঘণ্টা লাগে, আৰু 15 কিমি চাইকেলে 15 কিমি/ঘণ্টাত 1 ঘণ্টা, গতিকে 3 + 1 = 4 ঘণ্টা। পৰীক্ষা: 15 / 15 = "
         "1 ঘণ্টা, আৰু খোজেৰে 15 / 3 = 5 কিমি/ঘণ্টা।"),
    47: ("The train covers its own length plus the tunnel: 240 + 360 = 600 m, and 600 / 20 = 30 s. Check: 20 m/s for 30 "
         "seconds is 600 m, which is 240 + 360.",
         "ৰেলগাড়ীয়ে নিজৰ দীঘ আৰু সুৰংগ আৱৰে: 240 + 360 = 600 মি, আৰু 600 / 20 = 30 ছে। পৰীক্ষা: 20 মি/ছে বেগেৰে 30 "
         "ছেকেণ্ডত 600 মি, যি 240 + 360।"),
    48: ("One hour twenty minutes is 4/3 of an hour, so the speed is 72 / (4/3) = 54 km/h. Check: 54 x 4/3 = 72 km, "
         "which is the distance given.",
         "এক ঘণ্টা বিশ মিনিট মানে ঘণ্টাৰ 4/3, গতিকে গতি = 72 / (4/3) = 54 কিমি/ঘণ্টা। পৰীক্ষা: 54 x 4/3 = 72 কিমি, যি "
         "দিয়া দূৰত্ব।"),
    49: ("Each stretch is worked out and added: 5 x 2 = 10 and 4 x 3 = 12, so 10 + 12 = 22 km. Check: 22 km in 5 hours "
         "is an average of 4.4 km/h, between 4 and 5.",
         "প্ৰতিটো অংশ উলিয়াই যোগ কৰা হয়: 5 x 2 = 10 আৰু 4 x 3 = 12, গতিকে 10 + 12 = 22 কিমি। পৰীক্ষা: 5 ঘণ্টাত 22 কিমি "
         "মানে গড় 4.4 কিমি/ঘণ্টা, যি 4 আৰু 5 ৰ মাজত।"),
    50: ("A signal post has no length, so the length is speed times time: 18 x 15 = 270 m. Check: 270 m at 18 m/s takes "
         "270 / 18 = 15 seconds, the time given.",
         "সংকেত স্তম্ভৰ দীঘ নাই, গতিকে দীঘ = গতি x সময় = 18 x 15 = 270 মি। পৰীক্ষা: 18 মি/ছে বেগেৰে 270 মি যাবলৈ 270 / "
         "18 = 15 ছেকেণ্ড লাগে, যি দিয়া সময়।"),
    51: ("In the same direction the gap grows at the difference of the speeds: 16 - 10 = 6 km/h, and 6 x 4 = 24 km. "
         "Check: 16 x 4 = 64 km and 10 x 4 = 40 km, and 64 - 40 = 24 km.",
         "একে দিশত ব্যৱধান বেগৰ পাৰ্থক্য হাৰে বাঢ়ে: 16 - 10 = 6 কিমি/ঘণ্টা, আৰু 6 x 4 = 24 কিমি। পৰীক্ষা: 16 x 4 = 64 "
         "কিমি আৰু 10 x 4 = 40 কিমি, আৰু 64 - 40 = 24 কিমি।"),
}

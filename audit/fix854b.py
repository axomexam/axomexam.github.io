"""Batch 854 part 2: give the bank a realistic mix of answer types and balance the key positions.

44 of 50 rows were "both true and R explains A" and 42% of the keys sat on D. Eleven rows get a
false assertion or a false reason (the classic distractors of an assertion-reason paper), and every
row's options are reordered so A, B, C and D each carry about a quarter of the keys.
"""
import json
import random

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/assertion-reason/question-001.json'
d = json.load(open(P, encoding='utf8'))

RE = 'Both A and R are true and R explains A'
RT = 'Both are true but R does not explain A'
ARF = 'A is true but R is false'
AFR = 'A is false but R is true'

# index: (A_en, A_as, R_en, R_as, kind, why_en, why_as)
CONVERT = {
    3: ("Ice floats on water.", "বৰফ পানীত উটে।",
        "Ice is denser than water.", "বৰফ পানীতকৈ ঘন।", ARF,
        "Water expands when it freezes, so a block of ice is lighter than the same volume of water and floats; the reason says the opposite of this, so it is false while the assertion holds.",
        "পানী জমিলে প্ৰসাৰিত হয়, সেয়ে বৰফৰ টুকুৰা সমান আয়তনৰ পানীতকৈ পাতল আৰু উটে; কাৰণটোৱে ইয়াৰ বিপৰীত কথা কয়, সেয়ে কাৰণ অসঁচা কিন্তু দাবী সঁচা।"),
    5: ("We see lightning before we hear thunder.", "আমি বিজুলী চমকণি দেখি তাৰ পিছতহে বজ্ৰৰ শব্দ শুনো।",
        "Sound travels faster than light.", "শব্দ পোহৰতকৈ দ্ৰুত গতি কৰে।", ARF,
        "Light covers about three lakh kilometres a second against some 340 metres for sound, which is why the flash arrives first; the reason reverses the two speeds and is false.",
        "পোহৰে ছেকেণ্ডত প্ৰায় তিনিলাখ কিলোমিটাৰ আৰু শব্দই প্ৰায় 340 মিটাৰ যায়, সেয়ে চমকণি আগে পায়; কাৰণটোৱে দুয়োৰে গতি ওলোটাই কয়, সেয়ে অসঁচা।"),
    15: ("Sound cannot travel in a vacuum.", "শূন্যত শব্দ চলিব নোৱাৰে।",
         "Sound can travel through empty space.", "শব্দই শূন্যৰ মাজেৰেও যাত্ৰা কৰিব পাৰে।", ARF,
         "Sound is a vibration handed from particle to particle, and a vacuum holds no particles, so nothing carries the wave; the reason denies exactly this and is false.",
         "শব্দ হ'ল কণাৰ পৰা কণালৈ যোৱা কম্পন, আৰু শূন্যত কণা নাথাকে, সেয়ে তৰংগ কঢ়িয়াবলৈ একো নাই; কাৰণটোৱে ইয়াকেই অস্বীকাৰ কৰে, সেয়ে অসঁচা।"),
    21: ("Bells are made of wood.", "ঘণ্টা কাঠেৰে বনোৱা হয়।",
         "Metals are sonorous.", "ধাতু সুমিষ্ট (sonorous)।", AFR,
         "Temple and church bells are cast in bronze or brass because metals keep ringing after a strike, while wood damps the note at once; the assertion is false and the reason true.",
         "মন্দিৰ আৰু গীৰ্জাৰ ঘণ্টা ব্ৰঞ্জ বা পিতলেৰে ঢলা হয় কাৰণ ধাতুৱে আঘাতৰ পিছত দীঘলীয়া সময় বাজি থাকে, কাঠে শব্দ লগে লগে চেপি ধৰে; সেয়ে দাবী অসঁচা কিন্তু কাৰণ সঁচা।"),
    24: ("The moon produces its own light.", "চন্দ্ৰই নিজেই পোহৰ উৎপন্ন কৰে।",
         "The moon reflects sunlight.", "চন্দ্ৰই সূৰ্যৰ পোহৰ প্ৰতিফলিত কৰে।", AFR,
         "The moon is a rocky body with no source of energy for light and only scatters sunlight from its surface, which is why its phases follow the sun; the assertion is false and the reason true.",
         "চন্দ্ৰ এটা শিলাময় বস্তু, পোহৰৰ বাবে ইয়াৰ নিজস্ব শক্তিৰ উৎস নাই আৰু ই কেৱল সূৰ্যৰ পোহৰ বিচ্ছুৰিত কৰে, সেয়ে কলা সূৰ্য অনুসৰি হয়; দাবী অসঁচা কিন্তু কাৰণ সঁচা।"),
    28: ("A cactus has large broad leaves.", "কেক্টাছত ডাঙৰ বহল পতা থাকে।",
         "Spines reduce water loss.", "কাঁইটে পানীৰ ক্ষয় কমায়।", AFR,
         "A cactus carries spines instead of broad leaves because a wide leaf would lose water fast in desert heat; the assertion is false and the reason true.",
         "মৰুভূমিৰ গৰমত বহল পতাই পানী দ্ৰুত হেৰুৱাব বাবে কেক্টাছত বহল পতাৰ সলনি কাঁইট থাকে; সেয়ে দাবী অসঁচা কিন্তু কাৰণ সঁচা।"),
    29: ("Polar bears have thin fur.", "মেৰু ভালুকৰ নোম পাতল।",
         "Thick fur keeps the body warm.", "ডাঠ নোমে শৰীৰ উষ্ণ ৰাখে।", AFR,
         "Polar bears carry dense fur over a thick fat layer to survive Arctic cold, so thin fur is wrong; the assertion is false and the reason true.",
         "মেৰু অঞ্চলৰ শীত সহিবলৈ মেৰু ভালুকৰ ডাঠ চৰ্বিৰ ওপৰত ঘন নোম থাকে, সেয়ে পাতল নোম ভুল; দাবী অসঁচা কিন্তু কাৰণ সঁচা।"),
    30: ("A rocket can move in space.", "ৰকেট মহাকাশত চলিব পাৰে।",
         "A rocket pushes against the air to move forward.", "ৰকেটে আগবাঢ়িবলৈ বায়ুত ঠেলা মাৰে।", ARF,
         "A rocket moves by throwing hot gas backwards and the reaction drives it forward, which works better in vacuum; the reason describes a popular myth and is false.",
         "ৰকেটে গৰম গেছ পিছলৈ পেলাই প্ৰতিক্ৰিয়াৰে আগবাঢ়ে, আৰু শূন্যত ই আৰু ভালকৈ চলে; কাৰণটো এটা জনপ্ৰিয় ভুল ধাৰণা, সেয়ে অসঁচা।"),
    37: ("A mirror shows our face.", "আইনাত আমাৰ মুখ দেখা যায়।",
         "Light passes straight through the mirror.", "পোহৰ আইনাখনৰ মাজেৰে পোনেই পাৰ হয়।", ARF,
         "The silvered back of a mirror returns light in an ordered way instead of letting it through, which is why an image forms; the reason is false while the assertion holds.",
         "আইনাৰ ৰূপালী আৱৰণে পোহৰ পাৰ হ'বলৈ নিদি নিয়মিতভাৱে ঘূৰাই পঠিয়ায়, সেয়ে প্ৰতিবিম্ব গঢ়ে; কাৰণ অসঁচা কিন্তু দাবী সঁচা।"),
    40: ("A thermometer is used to measure temperature.", "উষ্ণতা জুখিবলৈ থাৰ্ম'মিটাৰ ব্যৱহাৰ কৰো।",
         "Mercury contracts when the temperature rises.", "উষ্ণতা বাঢ়িলে পাৰা সংকুচিত হয়।", ARF,
         "Mercury expands as it warms and the lengthening thread climbs the scale, so the reason reverses the behaviour and is false.",
         "পাৰা গৰম হ'লে প্ৰসাৰিত হয় আৰু দীঘল হোৱা সূতাই স্কেলত উঠে, সেয়ে কাৰণে আচৰণ ওলোটাই কৈছে আৰু অসঁচা।"),
    45: ("We can hear sound on the moon.", "চন্দ্ৰত আমি শব্দ শুনিব পাৰো।",
         "The moon has no atmosphere.", "চন্দ্ৰৰ বায়ুমণ্ডল নাই।", AFR,
         "With no air on the moon there are no particles to pass a vibration on, so a shout there is silent; the assertion is false and the reason true.",
         "চন্দ্ৰত বায়ু নথকাত কম্পন আগবঢ়োৱা কণা নাই, সেয়ে তাত চিঞৰো নীৰৱ; দাবী অসঁচা কিন্তু কাৰণ সঁচা।"),
}

VERDICT_EN = {RE: "Both statements are true and the reason is the mechanism behind the assertion.",
              RT: "Both statements are true, but the reason is a separate fact and does not produce the assertion.",
              ARF: "The assertion is true while the reason is false.",
              AFR: "The assertion is false while the reason is true."}
VERDICT_AS = {RE: "দুয়োটা উক্তি সঁচা আৰু কাৰণটোৱেই দাবীটোৰ কাৰ্যপ্ৰণালী।",
              RT: "দুয়োটা উক্তি সঁচা, কিন্তু কাৰণটো সুকীয়া তথ্য আৰু সি দাবীটোৰ সৃষ্টি নকৰে।",
              ARF: "দাবীটো সঁচা কিন্তু কাৰণটো অসঁচা।",
              AFR: "দাবীটো অসঁচা কিন্তু কাৰণটো সঁচা।"}

for i, (a_en, a_as, r_en, r_as, kind, why_en, why_as) in CONVERT.items():
    q = d[i]
    q['q']['en'] = f"Assertion (A): {a_en}\nReason (R): {r_en}"
    q['q']['as'] = f"দাবী (A): {a_as}\nকাৰণ (R): {r_as}"
    q['correct'] = next(j for j, o in enumerate(q['options']) if o['en'] == kind)
    q['explanation']['en'] = f"{why_en} {VERDICT_EN[kind]}"
    q['explanation']['as'] = f"{why_as} {VERDICT_AS[kind]}"

rng = random.Random(854)
for i, q in enumerate(d):
    key = q['options'][q['correct']]
    others = [o for j, o in enumerate(q['options']) if j != q['correct']]
    rng.shuffle(others)
    target = i % 4
    q['options'] = others[:target] + [key] + others[target:]
    q['correct'] = target

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
print('11 rows retyped, 50 rows reshuffled')

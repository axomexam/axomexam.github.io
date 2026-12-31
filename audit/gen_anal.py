"""Write the analogy explanations: the numeric families from their own rule, the word rows from their relation."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/analogy/question-001.json'
LETTER = 'ABCD'

FAM = {
 (5, 25): ('squares the number', lambda n: n * n, 'n²'),
 (2, 8): ('cubes the number', lambda n: n ** 3, 'n³'),
 (3, 7): ('doubles the number and adds one', lambda n: 2 * n + 1, '2n + 1'),
 (2, 5): ('multiplies by three and takes one away', lambda n: 3 * n - 1, '3n − 1'),
 (3, 12): ('multiplies the number by the next number', lambda n: n * (n + 1), 'n(n + 1)'),
 (3, 10): ('squares the number and adds one', lambda n: n * n + 1, 'n² + 1'),
 (4, 15): ('squares the number and takes one away', lambda n: n * n - 1, 'n² − 1'),
 (3, 14): ('multiplies by four and adds two', lambda n: 4 * n + 2, '4n + 2'),
 (2, 7): ('squares the number, adds the number and adds one', lambda n: n * n + n + 1, 'n² + n + 1'),
 (5, 30): ('multiplies the number by the next number', lambda n: n * (n + 1), 'n(n + 1)'),
 (2, 10): ('multiplies the number by five', lambda n: n * 5, '5n'),
}

# relation, answer, and why each wrong option fails — one entry per word row
WORD = {
 0: ('a cow gives milk', 'Hen', {'Nest': 'a nest is where the hen sits, not the animal that lays the egg',
                                 'Chick': 'a chick comes out of the egg, it does not lay it',
                                 'Farm': 'a farm is a place, and the pair names a source and its product'}),
 1: ('a cup holds tea', 'Soup', {'Spoon': 'a spoon is a tool for eating, not a container that holds the liquid',
                                 'Plate': 'a plate is flat and holds solids',
                                 'Water glass': 'a glass is another cup, not the wide vessel a bowl is'}),
 2: ('an hour is made of sixty minutes, so the second pair must name the unit below a minute',
     'Second', {'Day': 'a day is larger than an hour, so the order of size runs the wrong way',
                'Week': 'a week is larger still', 'Year': 'a year is the largest unit in the list'}),
 3: ('a sculptor creates a statue, so the pair is maker to the thing made', 'Poem',
     {'Pen': 'a pen is the tool, not the work the poet creates',
      'Library': 'a library stores books, it is not what a poet makes',
      'Stage': 'a stage is where a poem may be read, not the poem itself'}),
 4: ('the moon rules the night, so the sun rules the day', 'Day',
     {'Star': 'the sun is a star, but the pair is about the time each body governs',
      'Heat': 'heat is given off by the sun, not the period it governs',
      'Sky': 'the sky is where the sun sits, not what it governs'}),
 5: ('a key opens a lock, so an answer opens a question', 'Answer',
     {'Exam': 'an exam contains questions, it does not open one',
      'Book': 'a book may hold questions, it does not open one',
      'Doubt': 'a doubt is the state that needs an answer, not the answer'}),
 6: ('thread passes through a needle, so ink goes into a pen', 'Ink',
     {'Cap': 'a cap covers the pen, it is not what the pen carries',
      'Write': 'write is the action, not the material',
      'Nib': 'a nib is part of the pen itself, not what is drawn into it'}),
 7: ('water removes thirst, so food removes hunger', 'Hunger',
     {'Taste': 'taste is a sensation food gives, not the need it removes',
      'Cook': 'cook is the action of preparing food',
      'Plate': 'a plate is what food is served on'}),
 8: ('a farmer works in a field, so a sailor works on a ship', 'Ship',
     {'Net': 'a net is a sailor\'s tool, not the place he works',
      'Fish': 'fish are what he catches, not where he works',
      'Port': 'a port is where the ship waits, not where the sailor works'}),
 9: ('a doctor works in a hospital, so a teacher works in a school', 'Teacher',
     {'Student': 'a student learns there, he does not practise the profession',
      'Book': 'a book is a tool of the trade, not the person who works there',
      'Class': 'a class is a group of students, not the professional'}),
 10: ('smoke comes from fire, so rain comes from a cloud', 'Cloud',
      {'Water': 'water is what rain is made of, not its source in the sky',
       'Umbrella': 'an umbrella is used against rain, it does not produce it',
       'River': 'a river collects the rain, it does not send it down'}),
 11: ('the tongue is the organ of taste, so the nose is the organ of smell', 'Smell',
      {'Hear': 'hearing belongs to the ear', 'See': 'sight belongs to the eye',
       'Speak': 'speaking belongs to the mouth and throat'}),
 12: ('a camera produces a photograph, so an oven produces cooked food', 'Bake / food cooked',
      {'Baker': 'a baker is the person, not the thing the oven makes',
       'Kitchen': 'a kitchen is the room, not the output',
       'Gas': 'gas is the fuel the oven burns, not its product'}),
 13: ('a river is held in by its bank, so a road is edged by its footpath', 'Footpath / kerb',
      {'Car': 'a car runs on the road, it does not edge it',
       'Bridge': 'a bridge crosses water, it does not edge a road',
       'Traffic': 'traffic is what moves on the road, not its edge'}),
 14: ('a thermometer measures temperature, so a barometer measures pressure', 'Pressure',
      {'Rain': 'rain is weather that a barometer helps to forecast, it is not what it measures',
       'Wind': 'wind speed is measured by an anemometer',
       'Humidity': 'humidity is measured by a hygrometer'}),
 97: ('a doctor works in a hospital, so a teacher works in a school', 'School',
      {'Library': 'a library is not where a teacher works', 'Court': 'a court belongs to the law',
       'Factory': 'a factory belongs to industry'}),
 98: ('a pen is used to write, so a knife is used to cut', 'Cut',
      {'Sharpen': 'a knife may be sharpened, but that is done to it, not with it',
       'Hold': 'a handle holds, a knife acts', 'Draw': 'drawing is done with a pen'}),
 99: ('a bird lives in a nest, so a bee lives in a hive', 'Hive',
      {'Burrow': 'a burrow belongs to a rabbit', 'Den': 'a den belongs to a lion or a fox',
       'Web': 'a web is a spider\'s trap, not a bee\'s home'}),
 100: ('a book is kept in a library, so a painting is kept in a museum', 'Museum',
       {'Gallery': 'a gallery displays paintings, but the pair is about where such works are kept, and a library keeps books as a museum keeps paintings',
        'Stage': 'a stage is for performance', 'Studio': 'a studio is where a painting is made, not kept'}),
 101: ('hot and cold are opposites, so light and dark are opposites', 'Dark',
       {'Bright': 'bright means the same as light', 'Warm': 'warm belongs to heat, not light',
        'Soft': 'soft is a touch word'}),
 102: ('a glove is worn on the hand, so a sock is worn on the foot', 'Sock',
       {'Shoe': 'a shoe is worn over a sock, and the pair names the garment that touches the limb',
        'Hat': 'a hat belongs to the head', 'Belt': 'a belt belongs to the waist'}),
 103: ('an author writes a book, so an architect designs a building', 'Building',
       {'Painting': 'a painting belongs to a painter', 'Machine': 'a machine belongs to an engineer',
        'Song': 'a song belongs to a composer'}),
 104: ('a fish lives in water, so a camel lives in the desert', 'Desert',
       {'Forest': 'a forest is where a tiger lives', 'Mountain': 'a mountain is the home of a goat or a snow leopard',
        'Sky': 'the sky belongs to birds'}),
 105: ('the eye sees, so the ear hears', 'Hear',
       {'Smell': 'smell belongs to the nose', 'Taste': 'taste belongs to the tongue',
        'Touch': 'touch belongs to the skin'}),
 106: ('a cow\'s young one is a calf, so a dog\'s young one is a puppy', 'Puppy',
       {'Kitten': 'a kitten is a cat\'s young one', 'Cub': 'a cub belongs to a lion or a bear',
        'Foal': 'a foal is a horse\'s young one'}),
 107: ('day and night are opposites, so summer and winter are opposites', 'Winter',
       {'Spring': 'spring follows winter, it is not its opposite',
        'Monsoon': 'the monsoon is a rainy season, not the opposite of summer',
        'Autumn': 'autumn follows summer, it is not its opposite'}),
 108: ('a carpenter works in wood, so a blacksmith works in iron', 'Iron',
       {'Gold': 'a goldsmith works in gold', 'Clay': 'a potter works in clay',
        'Cloth': 'a tailor works in cloth'}),
 109: ('a teacher teaches a student, so a doctor treats a patient', 'Patient',
       {'Nurse': 'a nurse assists the doctor, she is not the one treated',
        'Chemist': 'a chemist sells medicine', 'Ward': 'a ward is the room, not the person'}),
 110: ('a seed grows into a tree, so an egg grows into a bird', 'Bird',
       {'Nest': 'a nest holds the egg, it is not what the egg becomes',
        'Feather': 'a feather is part of the bird, not the whole of it',
        'Wing': 'a wing is part of the bird too'}),
 111: ('a clock measures time, so a thermometer measures temperature', 'Temperature',
       {'Speed': 'speed is measured by a speedometer', 'Weight': 'weight is measured by a balance',
        'Length': 'length is measured by a rule'}),
}

AS_WHY = {
 'a nest is where the hen sits, not the animal that lays the egg': 'বাহ হ\'ল কুকুৰাৰ বহা ঠাই, কণী পৰা জন্তু নহয়',
 'a chick comes out of the egg, it does not lay it': 'পোৱালি কণীৰ পৰা ওলায়, কণী পাৰে নহয়',
 'a farm is a place, and the pair names a source and its product': 'পাম এখন ঠাই, যোৰটোৱে উৎস আৰু উৎপাদ দেখুৱায়',
 'a spoon is a tool for eating, not a container that holds the liquid': 'চামুচ খোৱাৰ সঁজুলি, জুলীয়া ধৰি ৰখা পাত্ৰ নহয়',
 'a plate is flat and holds solids': 'প্লেট সমতল আৰু গোটা বস্তু ধৰে',
 'a glass is another cup, not the wide vessel a bowl is': 'গিলাচ আন এটা কাপ, বাটিৰ দৰে বহল পাত্ৰ নহয়',
 'a day is larger than an hour, so the order of size runs the wrong way': 'দিন ঘণ্টাতকৈ ডাঙৰ, গতিকে ক্ৰম ওলোটা হৈ যায়',
 'a week is larger still': 'সপ্তাহ আৰু ডাঙৰ', 'a year is the largest unit in the list': 'বছৰ তালিকাৰ আটাইতকৈ ডাঙৰ একক',
 'a pen is the tool, not the work the poet creates': 'কলম সঁজুলি, কবিয়ে সজা ৰচনা নহয়',
 'a library stores books, it is not what a poet makes': 'পুথিভঁৰালে কিতাপ ৰাখে, কবিয়ে সজা বস্তু নহয়',
 'a stage is where a poem may be read, not the poem itself': 'মঞ্চত কবিতা পঢ়া হয়, মঞ্চই কবিতা নহয়',
 'the sun is a star, but the pair is about the time each body governs': 'সূৰ্যও তৰা, কিন্তু যোৰটোৱে শাসন কৰা সময় দেখুৱায়',
 'heat is given off by the sun, not the period it governs': 'তাপ সূৰ্যই দিয়ে, শাসন কৰা সময় নহয়',
 'the sky is where the sun sits, not what it governs': 'আকাশ সূৰ্য থকা ঠাই, শাসন কৰা সময় নহয়',
 'an exam contains questions, it does not open one': 'পৰীক্ষাই প্ৰশ্ন ধৰি ৰাখে, খোলে নহয়',
 'a book may hold questions, it does not open one': 'কিতাপে প্ৰশ্ন ধৰি ৰাখিব পাৰে, খোলে নহয়',
 'a doubt is the state that needs an answer, not the answer': 'সন্দেহ হ\'ল উত্তৰ বিচৰা অৱস্থা, উত্তৰ নহয়',
 'a cap covers the pen, it is not what the pen carries': 'ঢাকনিয়ে কলম ঢাকে, কলমে ধৰি ৰখা বস্তু নহয়',
 'write is the action, not the material': 'লিখা হ\'ল কাৰ্য, সামগ্ৰী নহয়',
 'a nib is part of the pen itself, not what is drawn into it': 'নিব কলমৰে অংশ, ভৰোৱা বস্তু নহয়',
 'taste is a sensation food gives, not the need it removes': 'সোৱাদ খাদ্যই দিয়া অনুভূতি, আঁতৰোৱা প্ৰয়োজন নহয়',
 'cook is the action of preparing food': 'ৰন্ধা হ\'ল খাদ্য সজা কাৰ্য',
 'a plate is what food is served on': 'প্লেটত খাদ্য পৰিৱেশন কৰা হয়',
 'a net is a sailor\'s tool, not the place he works': 'জাল নাবিকৰ সঁজুলি, কৰ্মস্থান নহয়',
 'fish are what he catches, not where he works': 'মাছ তেওঁ ধৰা বস্তু, কৰ্মস্থান নহয়',
 'a port is where the ship waits, not where the sailor works': 'বন্দৰ জাহাজ ৰোৱা ঠাই, নাবিকৰ কৰ্মস্থান নহয়',
 'a student learns there, he does not practise the profession': 'শিক্ষাৰ্থীয়ে তাত শিকে, পেছা চলায় নহয়',
 'a book is a tool of the trade, not the person who works there': 'কিতাপ সঁজুলি, কৰ্মৰত ব্যক্তি নহয়',
 'a class is a group of students, not the professional': 'শ্ৰেণী শিক্ষাৰ্থীৰ দল, পেছাদাৰী নহয়',
 'water is what rain is made of, not its source in the sky': 'পানী বৰষুণৰ উপাদান, আকাশৰ উৎস নহয়',
 'an umbrella is used against rain, it does not produce it': 'ছাতি বৰষুণৰ পৰা ৰক্ষা কৰে, সৃষ্টি নকৰে',
 'a river collects the rain, it does not send it down': 'নদীয়ে বৰষুণ সংগ্ৰহ কৰে, নমাই নিদিয়ে',
 'hearing belongs to the ear': 'শ্ৰৱণ কৰ্ণৰ', 'sight belongs to the eye': 'দৰ্শন চকুৰ',
 'speaking belongs to the mouth and throat': 'কথা কোৱা মুখ আৰু ডিঙিৰ',
 'a baker is the person, not the thing the oven makes': 'পিষ্টককাৰ ব্যক্তি, চৌকাই সজা বস্তু নহয়',
 'a kitchen is the room, not the output': 'ৰান্ধনীঘৰ ৰুম, উৎপাদ নহয়',
 'gas is the fuel the oven burns, not its product': 'গেছ চৌকাৰ ইন্ধন, উৎপাদ নহয়',
 'a car runs on the road, it does not edge it': 'গাড়ী পথত চলে, পথৰ কিনাৰ নহয়',
 'a bridge crosses water, it does not edge a road': 'দলং পানীৰ ওপৰেৰে যায়, পথৰ কিনাৰ নহয়',
 'traffic is what moves on the road, not its edge': 'যান-বাহন পথত চলে, কিনাৰ নহয়',
 'rain is weather that a barometer helps to forecast, it is not what it measures': 'বৰষুণৰ পূৰ্বানুমানত বাৰমিটাৰে সহায় কৰে, জুখি নহয়',
 'wind speed is measured by an anemometer': 'বতাহৰ গতি এনিমমিটাৰেৰে জোখা হয়',
 'humidity is measured by a hygrometer': 'আৰ্দ্ৰতা হাইগ্ৰমিটাৰেৰে জোখা হয়',
 'a library is not where a teacher works': 'পুথিভঁৰাল শিক্ষকৰ কৰ্মস্থান নহয়',
 'a court belongs to the law': 'আদালত আইনৰ', 'a factory belongs to industry': 'কাৰখানা উদ্যোগৰ',
 'a knife may be sharpened, but that is done to it, not with it': 'ছুৰী ধাৰ দিয়া হয়, কিন্তু সেয়া ছুৰীৰ ওপৰত কৰা কাম',
 'a handle holds, a knife acts': 'হেণ্ডেলে ধৰি ৰাখে, ছুৰীয়ে কাটে', 'drawing is done with a pen': 'অঁকা কলমেৰে কৰা হয়',
 'a burrow belongs to a rabbit': 'গাঁত খৰগোঁসৰ', 'a den belongs to a lion or a fox': 'গুহা সিংহ বা শিয়ালৰ',
 'a web is a spider\'s trap, not a bee\'s home': 'জাল মকৰাৰ ফান্দ, মৌমাখিৰ ঘৰ নহয়',
 'a gallery displays paintings, but the pair is about where such works are kept, and a library keeps books as a museum keeps paintings': 'গেলেৰীয়ে চিত্ৰ দেখুৱায়, কিন্তু পুথিভঁৰালে যেনেকৈ কিতাপ ৰাখে মিউজিয়ামে চিত্ৰ ৰাখে',
 'a stage is for performance': 'মঞ্চ অনুষ্ঠানৰ বাবে', 'a studio is where a painting is made, not kept': 'ষ্টুডিঅ\'ত চিত্ৰ সজা হয়, ৰখা নহয়',
 'bright means the same as light': 'উজ্জ্বলৰ অৰ্থ পোহৰৰ দৰেই', 'warm belongs to heat, not light': 'গৰম তাপৰ, পোহৰৰ নহয়',
 'soft is a touch word': 'কোমল স্পৰ্শৰ শব্দ',
 'a shoe is worn over a sock, and the pair names the garment that touches the limb': 'জোতাই মোজাৰ ওপৰত পিন্ধে, যোৰটোৱে অংগ স্পৰ্শ কৰা বস্তু দেখুৱায়',
 'a hat belongs to the head': 'টুপী মূৰৰ', 'a belt belongs to the waist': 'বেল্ট কঁকালৰ',
 'a painting belongs to a painter': 'চিত্ৰ চিত্ৰকৰৰ', 'a machine belongs to an engineer': 'যন্ত্ৰ অভিযন্তাৰ',
 'a song belongs to a composer': 'গীত সুৰকাৰৰ',
 'a forest is where a tiger lives': 'হাবিত বাঘ থাকে', 'a mountain is the home of a goat or a snow leopard': 'পৰ্বত ছাগলী বা হিম চিতা থকা ঠাই',
 'the sky belongs to birds': 'আকাশ চৰাইৰ',
 'smell belongs to the nose': 'গোন্ধ নাকৰ', 'taste belongs to the tongue': 'সোৱাদ জিভাৰ', 'touch belongs to the skin': 'স্পৰ্শ ছালৰ',
 'a kitten is a cat\'s young one': 'পোৱালি মেকুৰীৰ', 'a cub belongs to a lion or a bear': 'শাবক সিংহ বা ভালুকৰ',
 'a foal is a horse\'s young one': 'ঘোঁৰাৰ পোৱালি',
 'spring follows winter, it is not its opposite': 'বসন্তে শীতৰ পিছত আহে, বিপৰীত নহয়',
 'the monsoon is a rainy season, not the opposite of summer': 'বৰ্ষা বৰষুণৰ ঋতু, গ্ৰীষ্মৰ বিপৰীত নহয়',
 'autumn follows summer, it is not its opposite': 'শৰৎ গ্ৰীষ্মৰ পিছত আহে, বিপৰীত নহয়',
 'a goldsmith works in gold': 'সোণাৰীয়ে সোণেৰে কাম কৰে', 'a potter works in clay': 'কুমাৰে মাটিৰে কাম কৰে',
 'a tailor works in cloth': 'দৰ্জীয়ে কাপোৰেৰে কাম কৰে',
 'a nurse assists the doctor, she is not the one treated': 'নাৰ্ছে ডাক্তৰক সহায় কৰে, চিকিৎসা গ্ৰহণ নকৰে',
 'a chemist sells medicine': 'ঔষধ বিক্ৰেতাই ঔষধ বিক্ৰী কৰে', 'a ward is the room, not the person': 'ৱাৰ্ড ৰুম, ব্যক্তি নহয়',
 'a nest holds the egg, it is not what the egg becomes': 'বাহে কণী ধৰি ৰাখে, কণীৰ পৰা হোৱা বস্তু নহয়',
 'a feather is part of the bird, not the whole of it': 'পাখি চৰাইৰ অংশ, গোটেইটো নহয়',
 'a wing is part of the bird too': 'ডেউকাও চৰাইৰ অংশ',
 'speed is measured by a speedometer': 'গতি স্পিডমিটাৰেৰে জোখা হয়', 'weight is measured by a balance': 'ওজন তুলাচনীত জোখা হয়',
 'length is measured by a rule': 'দৈৰ্ঘ্য স্কেলৰে জোখা হয়',
}


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        K = LETTER[q['correct']]
        m = re.match(r'(\d+) : (\d+) :: (\d+) : \?$', q['q']['en'].strip())
        if m:
            a, b, n = [int(x) for x in m.groups()]
            rule, fn, form = FAM[(a, b)]
            val = fn(n)
            wrong = []
            wa = []
            for j, o in enumerate(q['options']):
                if j == q['correct']:
                    continue
                wrong.append('option %s gives %s, and the pair %d : %d settles the rule as %s, which turns %d into %d'
                             % (LETTER[j], o['en'], a, b, form, n, val))
                wa.append('বিকল্প %s ত %s, কিন্তু %d : %d যোৰে নিয়ম %s নিৰ্ধাৰণ কৰে, যিয়ে %d ক %d কৰে'
                          % (LETTER[j], o['en'], a, b, form, n, val))
            q['explanation'] = {
                'en': ('The first pair %d : %d %s, so the rule is %s. Applying it to %d gives %d, option %s. The other '
                       'options are other quantities of this row: %s.' % (a, b, rule, form, n, val, K, ', '.join(wrong))),
                'as': ('প্ৰথম যোৰ %d : %d ত সংখ্যাটো %s, গতিকে নিয়ম %s। %d ত প্ৰয়োগ কৰিলে %d পোৱা যায়, বিকল্প %s। আন '
                       'বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % (a, b, rule, form, n, val, K, ', '.join(wa))),
            }
            continue
        ml = re.match(r'([A-Z]) : ([A-Z]) :: ([A-Z]) : \?$', q['q']['en'].strip())
        if ml:
            x, y, n = ml.groups()
            step = ord(y) - ord(x)
            want = chr(ord(n) + step)
            wrong, wa = [], []
            for j, o in enumerate(q['options']):
                if j == q['correct']:
                    continue
                got = o['en']
                if got == want:
                    continue
                delta = ord(got) - ord(n)
                wrong.append('option %s gives %s, which is a step of %+d letters from %s instead of %+d'
                             % (LETTER[j], got, delta, n, step))
                wa.append('বিকল্প %s ত %s, যি %s ৰ পৰা %+d আখৰ, %+d নহয়' % (LETTER[j], got, n, delta, step))
            q['explanation'] = {
                'en': ('The first pair %s : %s moves %+d places along the alphabet, so %s must move the same %+d places '
                       'and reach %s, option %s. %s.' % (x, y, step, n, step, want, K, '; '.join(wrong))),
                'as': ('প্ৰথম যোৰ %s : %s বৰ্ণমালাত %+d ঠাই আগবাঢ়ে, গতিকে %s য়েও একেই %+d ঠাই আগবাঢ়ি %s লৈ যাব, '
                       'বিকল্প %s। %s।' % (x, y, step, n, step, want, K, '; '.join(wa))),
            }
            continue
        rel, ans, whys = WORD[i]
        wrong, wa = [], []
        for j, o in enumerate(qs[i]['options']):
            if j == q['correct']:
                continue
            w = whys.get(o['en'], 'it does not fit the relation')
            wrong.append('option %s is %s, because %s' % (LETTER[j], o['en'], w))
            wa.append('বিকল্প %s হ\'ল %s, কাৰণ %s' % (LETTER[j], o['en'], AS_WHY.get(w, 'ই সম্পৰ্কটো নিমিলে')))
        q['explanation'] = {
            'en': ('The pair works because %s, so the second pair must repeat that relation: %s, option %s. %s.'
                   % (rel, ans, K, '; '.join(wrong))),
            'as': ('যোৰটো সত্য কাৰণ %s, গতিকে দ্বিতীয় যোৰেও একেই সম্পৰ্ক দোহৰাব লাগে: %s, বিকল্প %s। %s।'
                   % (rel, ans, K, '; '.join(wa))),
        }
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main('--write' in sys.argv)

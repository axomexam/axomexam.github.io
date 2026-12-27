"""Batch 1064: term lexicon and the repair table for the venn-diagrams bank."""
AS_NEW = {'Dancers': 'নৃত্যশিল্পী', 'Editors': 'সম্পাদক', 'Adults': 'প্ৰাপ্তবয়স্ক',
          'Teachers': 'শিক্ষক', 'Doctors': 'চিকিৎসক'}

# row -> (term to replace, replacement) ; repairs so that the keyed picture is literally true
STEM_SWAP = {
    15: ('Teachers', 'Doctors'), 25: ('Teachers', 'Doctors'), 45: ('Teachers', 'Doctors'),
    61: ('Artists', 'Dancers'), 71: ('Artists', 'Dancers'),
    65: ('Poets', 'Editors'), 76: ('Poets', 'Editors'),
    81: ('Performers', 'Teachers'), 85: ('Artists', 'Teachers'), 87: ('Researchers', 'Teachers'),
    62: ('Graduates', 'Adults'), 63: ('Workers', 'Adults'), 66: ('Workers', 'Adults'),
    68: ('Graduates', 'Adults'), 69: ('Artists', 'Adults'), 67: ('Researchers', 'Adults'),
}

# row -> (inner term, outer term, third term, english example, assamese example)
INNER = {
    30: ('Flowers', 'Plants', 'Red things', 'red flowers exist', 'ৰঙা ফুল আছে'),
    31: ('Cars', 'Vehicles', 'Red things', 'red cars exist', 'ৰঙা গাড়ী আছে'),
    32: ('Fruits', 'Foods', 'Yellow things', 'a banana is a yellow fruit', 'কল এখন হালধীয়া ফল'),
    33: ('Books', 'Printed materials', 'Red things', 'many books have red covers', 'অনেক কিতাপৰ ৰঙা বকলা থাকে'),
    34: ('Birds', 'Animals', 'Small things', 'a sparrow is a small bird', 'চৰাই এটা সৰু জীৱ'),
    35: ('Students', 'People', 'Women', 'many students are women', 'অনেক ছাত্ৰী আছে'),
    36: ('Chairs', 'Furniture', 'Wooden things', 'many chairs are wooden', 'অনেক চকী কাঠৰ'),
    37: ('Rivers', 'Water bodies', 'Polluted things', 'some rivers are polluted', 'কিছু নদী প্ৰদূষিত'),
    38: ('Trees', 'Plants', 'Green things', 'trees are green', 'গছ সেচা'),
    39: ('Doctors', 'Humans', 'Patients', 'a doctor may also be a patient', 'চিকিৎসকো ৰোগী হ’ব পাৰে'),
    40: ('Roses', 'Flowers', 'Pink things', 'roses are often pink', 'গোলাপ প্ৰায়ে গোলাপী'),
    41: ('Cars', 'Vehicles', 'Blue things', 'some cars are blue', 'কিছু গাড়ী নীলা'),
    42: ('Mangoes', 'Fruits', 'Sweet things', 'a mango is sweet', 'আম মিঠা'),
    43: ('Squares', 'Rectangles', 'Blue things', 'some squares are blue', 'কিছু বৰ্গ নীলা'),
    44: ('Sparrows', 'Birds', 'Brown things', 'a sparrow is brown', 'চৰাই মটিয়া'),
    45: ('Teachers', 'Graduates', 'Women', 'many teachers are women', 'অনেক শিক্ষিকা আছে'),
    46: ('Novels', 'Books', 'Long things', 'a novel is long', 'উপন্যাস দীঘল'),
    47: ('Apples', 'Fruits', 'Green things', 'green apples exist', 'সেচা আপেল আছে'),
    48: ('Tables', 'Furniture', 'Wooden things', 'tables are usually wooden', 'মেজ সাধাৰণতে কাঠৰ'),
    49: ('Coins', 'Money', 'Metal things', 'coins are metal', 'মুদ্ৰা ধাতুৰ'),
}

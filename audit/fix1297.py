#!/usr/bin/env python3
"""Batch 1297, MS Office: repair three stems, translate options, rebuild explanations.

Three stems printed their own answer (rows 18, 37 and 77), which the crosscheck flags;
they are reworded without touching the answer. Fifty-three rows had options left in
English in the Assamese slot. Every explanation now carries its own row's fact and its
own wrong choices, closing with the finished statement.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1297
import render

P = 'data/exams/dhs-dme/computer-knowledge/ms-office/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEM_FIX = {
 18: ('Which tab holds the commands to start, set up and rehearse a presentation?',
      'উপস্থাপন আৰম্ভ, ছেটআপ আৰু ৰিহাৰ্ছৰ আদেশ কোন টেবত থাকে?'),
 37: ('Which tab is used to add pictures and charts to a slide in PowerPoint?',
      'পাৱাৰপইণ্টত স্লাইডত ছবি আৰু চাৰ্ট যোগ কৰিবলৈ কোন টেব ব্যৱহাৰ হয়?'),
 77: ('Which tab is used to add headers and footers?',
      'হেডাৰ আৰু ফুটাৰ যোগ কৰিবলৈ কোন টেব ব্যৱহাৰ হয়?'),
}

WORDS = {
 'MS Word': 'এম এছ ৱৰ্ড', 'MS PowerPoint': 'এম এছ পাৱাৰপইণ্ট', 'MS Access': 'এম এছ এক্সেছ',
 'MS Excel': 'এম এছ এক্সেল', 'MS Outlook': 'এম এছ আউটলুক', 'Google Chrome': 'গুগল ক্ৰম',
 'VLC Media Player': 'ভিএলচি মিডিয়া প্লেয়াৰ', 'Adobe Photoshop': 'এড’বি ফটোশ্বপ',
 'IF': 'IF (যদি)', 'SUM': 'SUM (যোগ)', 'COUNT': 'COUNT (গণনা)', 'COUNTIF': 'COUNTIF (চৰ্তসহ গণনা)',
 'COUNTA': 'COUNTA (সকলো গণনা)', 'NOW': 'NOW (এতিয়া)', 'NOW()': 'NOW() (এতিয়া)',
 'TODAY()': 'TODAY() (আজি)', 'DATEVALUE': 'DATEVALUE (তাৰিখ মান)', 'DAY': 'DAY (দিন)',
 'DATE()': 'DATE() (তাৰিখ)', 'TIME()': 'TIME() (সময়)', 'MIN': 'MIN (সৰু)', 'MAX': 'MAX (ডাঙৰ)',
 'SMALL': 'SMALL (সৰু ক্ৰম)', 'AVERAGE': 'AVERAGE (গড়)', 'CONCATENATE': 'CONCATENATE (সংযোজন)',
 'JOIN': 'JOIN (জোৰা)', 'MERGE': 'MERGE (মিলোৱা)', 'Undo': 'আণ্ডু', 'Redo': 'ৰিডু',
 'Zoom': 'জুম', 'Close': 'বন্ধ কৰা', 'Landscape': 'লেণ্ডস্কেপ', 'Portrait': 'পৰ্ট্ৰেইট',
 'Square': 'স্কোয়াৰ', 'Custom': 'কাষ্টম', 'Animation': 'এনিমেচন', 'Crop': 'ক্ৰপ',
 'Transition': 'ট্ৰেনজিশ্যন', 'Footnote': 'ফুটনোট', 'Comment': 'মন্তব্য', 'Hyperlink': 'হাইপাৰলিংক',
 'Endnote': 'এণ্ডনোট', 'Filter': 'ফিল্টাৰ', 'Sort': 'চৰ্ট', 'Format': 'ফৰ্মেট', 'Merge': 'মাৰ্জ',
 'Track Changes': 'পৰিৱৰ্তন অনুসৰণ', 'Protect': 'সুৰক্ষা', 'Word Count': 'শব্দ গণনা',
 'Compare': 'তুলনা', 'Home': 'হোম', 'View': 'ভিউ', 'Design': 'ডিজাইন', 'Insert': 'ইনছাৰ্ট',
 'Slide Show': 'স্লাইড শ্ব’', 'Layout': 'লে’আউট', 'Review': 'ৰিভিউ',
 'Mail Merge': 'মেইল মাৰ্জ', 'Merge Cells': 'ঘৰ মাৰ্জ', 'Data Sort': 'তথ্য চৰ্ট',
 'Tab': 'টেব', 'Enter': 'এণ্টাৰ', 'Shift': 'শ্বিফ্ট', 'Esc': 'এস্ক', 'Escape': 'এস্কেপ',
 'Spacebar': 'স্পেচবাৰ', 'Insert key': 'ইনছাৰ্ট কি', 'Delete': 'ডিলিট', 'Backspace': 'বেকস্পেছ',
 'Pie chart': 'পাই চাৰ্ট', 'Scatter chart': 'স্কেটাৰ চাৰ্ট', 'Area chart': 'এৰিয়া চাৰ্ট',
 'Line chart': 'লাইন চাৰ্ট', 'Column chart': 'কলাম চাৰ্ট', 'Doughnut chart': 'ড’নাট চাৰ্ট',
 'Radar chart': 'ৰাডাৰ চাৰ্ট', 'Cell': 'ঘৰ', 'Range': 'পৰিসৰ', 'Sheet': 'শ্বীট',
 'Workbook': 'ৱৰ্কবুক', 'Exit': 'এক্সিট', 'Entrance': 'এণ্ট্ৰেন্স', 'Emphasis': 'এমফাছিছ',
 'Motion Path': 'ম’শ্যন পাঠ', 'Notes Page view': 'নোটছ পেজ ভিউ', 'Reading view': 'ৰিডিং ভিউ',
 'Outline view': 'আউটলাইন ভিউ', 'Slide Sorter view': 'স্লাইড চৰ্টাৰ ভিউ',
 'Slide Master': 'স্লাইড মাষ্টাৰ', 'Normal': 'নৰ্মেল', 'Reading': 'ৰিডিং',
 'Slide Sorter': 'স্লাইড চৰ্টাৰ', 'Sent Items': 'চেণ্ট আইটেমছ', 'Inbox': 'ইনবক্স',
 'Outbox': 'আউটবক্স', 'Drafts': 'ড্ৰাফ্টছ', 'Status bar': 'ষ্টেটাছ বাৰ', 'Notes pane': 'নোটছ পেন',
 'Task pane': 'টাস্ক পেন', 'Slide pane': 'স্লাইড পেন', 'Letters': 'আখৰ', 'Numbers': 'সংখ্যা',
 'Colors': 'ৰং', 'Symbols': 'চিহ্ন', 'Tabs': 'টেব', 'Sections': 'ছেকশ্যন', 'Sheets': 'শ্বীট',
 'Pages': 'পৃষ্ঠা', 'Columns': 'কলাম', 'Borders': 'বৰ্ডাৰ', 'Shading': 'শ্বেডিং', 'Styles': 'ষ্টাইল',
 'Style': 'ষ্টাইল', 'Macro': 'মেক্ৰ’', 'Theme': 'থীম', 'Template': 'টেমপ্লেট',
 'Absolute reference': 'নিৰপেক্ষ উল্লেখ', 'Relative reference': 'আপেক্ষিক উল্লেখ',
 'Currency': 'মুদ্ৰা', 'Text': 'লিখা', 'A4': 'A4 (কাগজৰ আকাৰ)', 'B5': 'B5 (কাগজৰ আকাৰ)',
 'M5': 'M5', 'Z5': 'Z5', '=': '= (সমান চিহ্ন)', '+': '+ (যোগ চিহ্ন)', '#': '# (হেশ চিহ্ন)',
 '@': '@ (এট চিহ্ন)', '.potx': '.potx (টেমপ্লেট)', '.pptx': '.pptx (উপস্থাপন)',
 '.ppsx': '.ppsx (শ্ব’)', '.docx': '.docx (ৱৰ্ড নথি)', '.xlsx': '.xlsx (এক্সেল ৱৰ্কবুক)',
 '.txt': '.txt (সাধাৰণ লিখা)', '.mdb': '.mdb (ডাটাবেছ)',
 'Remove Duplicates': 'নকল আঁতৰোৱা', 'Freeze Panes': 'ফ্ৰিজ পেন',
 'Setting margins and indents': 'হাশিয়া আৰু ইণ্ডেণ্ট ঠিক কৰা', 'Printing': 'প্ৰিণ্ট কৰা',
 'Zooming': 'জুম কৰা', 'Saving the file': 'ফাইল চয় কৰা',
 'The number of words and characters': 'শব্দ আৰু আখৰৰ সংখ্যা',
 'The number of pages only': 'কেৱল পৃষ্ঠাৰ সংখ্যা', 'The number of pictures': 'ছবিৰ সংখ্যা',
 'The number of fonts': 'ফণ্টৰ সংখ্যা', 'At the bottom of the page': 'পৃষ্ঠাৰ তলত',
 'In the middle of the page': 'পৃষ্ঠাৰ মাজত', 'Only on the first page': 'কেৱল প্ৰথম পৃষ্ঠাত',
 'At the top of the page': 'পৃষ্ঠাৰ ওপৰত',
 'To find synonyms of a word': 'শব্দৰ সমাৰ্থক বিচৰা', 'To print the document': 'নথি প্ৰিণ্ট কৰা',
 'To check spelling': 'বানান পৰীক্ষা কৰা', 'To count words': 'শব্দ গণনা কৰা',
 'Skips the slide during a slide show': 'শ্ব’ চলি থাকোঁতে স্লাইড এৰি দিয়ে',
 'Deletes the slide': 'স্লাইড মচে', 'Prints the slide': 'স্লাইড প্ৰিণ্ট কৰে',
 'Copies the slide': 'স্লাইড কপি কৰে',
 'To list and open database objects': 'ডাটাবেছৰ বস্তু তালিকাভুক্ত কৰি খোলা',
 'To send emails': 'ইমেইল পঠিওৱা', 'To print reports': 'ৰিপৰ্ট প্ৰিণ্ট কৰা',
 'To create charts': 'চাৰ্ট বনোৱা',
 'Reduces file size and fixes database problems': 'ফাইলৰ আকাৰ কমায় আৰু ডাটাবেছৰ সমস্যা ঠিক কৰে',
 'Prints a report': 'ৰিপৰ্ট প্ৰিণ্ট কৰে', 'Sends an email': 'ইমেইল পঠিয়ায়',
 'Creates a new table': 'নতুন টেবুল বনায়',
 'To link tables using a common field': 'সাধাৰণ ক্ষেত্ৰৰে টেবুল জোৰা',
 'To print tables': 'টেবুল প্ৰিণ্ট কৰা', 'To delete records': 'ৰেকৰ্ড মচা',
 'To create forms': 'ফৰ্ম বনোৱা',
 'Attaches a file to the email': 'ইমেইলৰ লগত ফাইল জোৰে', 'Prints the email': 'ইমেইল প্ৰিণ্ট কৰে',
 'Sends the email': 'ইমেইল পঠিয়ায়', 'Deletes the email': 'ইমেইল মচে',
 'To show information about the current document': 'চলিত নথিৰ তথ্য দেখুওৱা',
 'To open the File tab': 'ফাইল টেব খোলা', 'To change the font': 'ফণ্ট সলনি কৰা',
 'The active cell': 'চলিত ঘৰ', 'The toolbar': 'টুলবাৰ', 'The whole sheet': 'গোটেই শ্বীট',
 'Bottom of the window': 'উইণ্ড’ৰ তল', 'Left side': 'বাওঁফাল', 'Right side': 'সোঁফাল',
 'Top of the window': 'উইণ্ড’ৰ ওপৰ',
 'Undo': 'আণ্ডু', 'Underlines the text': 'লিখাৰ তলত ৰেখা টানে', 'Makes the text bold': 'লিখা ব’ল্ড কৰে',
 'Makes the text italic': 'লিখা ইটালিক কৰে', 'Centres the text': 'লিখা কেন্দ্ৰ কৰে',
 'Setting margins and indents': 'হাশিয়া আৰু ইণ্ডেণ্ট ঠিক কৰা',
 'Toggles absolute and relative references': 'নিৰপেক্ষ-আপেক্ষিক উল্লেখ সলায়',
 'Opens the print dialog': 'প্ৰিণ্ট ডায়লগ খোলে', 'Saves the workbook': 'ৱৰ্কবুক চয় কৰে',
 'Inserts a new worksheet': 'নতুন ৱৰ্কশ্বীট দিয়ে',
 'Spreadsheet and calculations': 'স্প্ৰেডশ্বীট আৰু গণনা', 'Making presentations': 'উপস্থাপন বনোৱা',
 'Browsing the internet': 'ইণ্টাৰনেট চোৱা', 'Sending email only': 'কেৱল ইমেইল পঠিওৱা',
 'Presentations': 'উপস্থাপন', 'Databases only': 'কেৱল ডাটাবেছ',
 'Operating systems': 'অপাৰেটিং চিষ্টেম', 'Computer chips': 'কম্পিউটাৰ চিপ',
 'Save': 'চয় কৰা', 'Cut': 'কাটা', 'Print': 'প্ৰিণ্ট কৰা', 'Copy': 'কপি কৰা',
 'Select all': 'সকলো বাছনি', 'Align left': 'বাওঁ শাৰী', 'Open a file': 'ফাইল খোলা',
 'Close window': 'উইণ্ড’ বন্ধ কৰা',
 'End': 'এণ্ড', 'Ctrl + End': 'কণ্ট্ৰোল + এণ্ড',
 'Ctrl + Home': 'কণ্ট্ৰোল + হোম', 'Alt + End': 'আল্ট + এণ্ড',
}


def translate(text):
    if text in WORDS:
        return WORDS[text]
    m = re.fullmatch(r'Ctrl \+ ([A-Z])', text)
    if m:
        return f'কণ্ট্ৰোল + {m.group(1)}'
    m = re.fullmatch(r'Alt \+ F(\d+)', text)
    if m:
        return f'আল্ট + F{m.group(1)}'
    m = re.fullmatch(r'Ctrl \+ F(\d+)', text)
    if m:
        return f'কণ্ট্ৰোল + F{m.group(1)}'
    m = re.fullmatch(r'Shift \+ F(\d+)', text)
    if m:
        return f'শ্বিফ্ট + F{m.group(1)}'
    m = re.fullmatch(r'F(\d+)', text)
    if m:
        return f'এফ{m.group(1)}'
    return None


def main():
    qs = json.load(open('/tmp/b1297.json', encoding='utf8'))
    missing = set()
    filled = 0
    for i, q in enumerate(qs):
        if i in STEM_FIX:
            q['q']['en'], q['q']['as'] = STEM_FIX[i]
        for o in q['options']:
            if o['as'] == o['en']:
                got = translate(o['en'])
                if got:
                    o['as'] = got
                    filled += 1
                else:
                    missing.add(o['en'])
        fact_en, fact_as, wrong_en, wrong_as = facts1297.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    if missing:
        print('UNTRANSLATED', sorted(missing))
    render.save(P, qs)
    print('wrote', len(qs), 'rows, filled', filled, 'option translations, stems fixed', len(STEM_FIX))


if __name__ == '__main__':
    main()

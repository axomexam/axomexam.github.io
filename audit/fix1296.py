#!/usr/bin/env python3
"""Batch 1296, computer fundamentals: rebuild the explanations and fill the untranslated options.

All 80 keys were read against their option sets and stood. Twenty-four options carried
English text in the Assamese field; those are transliterated here. Each explanation now
carries the fact of its own row, a note on its own wrong choices, and the finished
statement in the Check line.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1296
import render

P = 'data/exams/dhs-dme/computer-knowledge/computer-fundamentals/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
OPTION_AS = {
 'CPU': 'চি পি ইউ', 'RAM': 'ৰেম', 'ROM': 'ৰম', 'CD-ROM': 'চি ডি ৰম',
 'MS Excel': 'এম এছ এক্সেল', 'Linux': 'লিনাক্স', 'Google Chrome': 'গুগল ক্ৰম',
 'Enter': 'এণ্টাৰ', 'Shift': 'শ্বিফ্ট', 'Backspace': 'বেকস্পেছ', 'Tab': 'টেব',
 'Ctrl + V': 'কণ্ট্ৰোল + V', 'Ctrl + X': 'কণ্ট্ৰোল + X', 'Ctrl + C': 'কণ্ট্ৰোল + C',
 'Ctrl + Z': 'কণ্ট্ৰোল + Z', 'Ctrl + A': 'কণ্ট্ৰোল + A', 'Ctrl + S': 'কণ্ট্ৰোল + S',
 'MS PowerPoint': 'এম এছ পাৱাৰপইণ্ট', 'Adobe Photoshop': 'এড’বি ফটোশ্বপ',
 'CMOS': 'চি এম অ’ এছ', '@': 'এট চিহ্ন (@)', '#': 'হেশ চিহ্ন (#)',
 '$': 'ডলাৰ চিহ্ন ($)', '%': 'শতাংশ চিহ্ন (%)',
 'F1': 'এফ1', 'F2': 'এফ2', 'F3': 'এফ3', 'F5': 'এফ5',
 'Recycle Bin': 'ৰিচাইকেল বিন', 'Control Panel': 'কণ্ট্ৰোল পেনেল',
 'Task Manager': 'টাস্ক মেনেজাৰ', 'My Computer': 'মাই কম্পিউটাৰ',
 'Esc': 'এস্ক', 'Home': 'হোম', 'Insert': 'ইনছাৰ্ট', 'End': 'এণ্ড',
 'Page Up': 'পেজ আপ', 'Delete': 'ডিলিট',
 'MS Word': 'এম এছ ৱৰ্ড', 'MS Access': 'এম এছ এক্সেছ', 'Notepad': 'নোটপেড',
 'Photoshop': 'ফটোশ্বপ', 'Facebook': 'ফেচবুক', 'YouTube': 'ইউটিউব',
 'Google': 'গুগল', 'WhatsApp': 'হোৱাটছএপ',
 'HTML': 'এইচ টি এম এল', 'Java': 'জাভা', 'Python': 'পাইথন', 'C': 'চি',
 'CSS': 'চি এছ এছ', 'SQL': 'এছ কিউ এল', 'JavaScript': 'জাভাস্ক্ৰিপ্ট',
 '1024 GB': '1024 জিবি', '1024 KB': '1024 কেবি', '1024 MB': '1024 এমবি',
 'Windows 10': 'ৱিণ্ড’জ 10', 'LAN': 'লেন', 'WAN': 'ৱান',
}


def main():
    qs = json.load(open('/tmp/b1296.json', encoding='utf8'))
    filled = 0
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en'] and o['en'] in OPTION_AS:
                o['as'] = OPTION_AS[o['en']]
                filled += 1
        fact_en, fact_as, wrong_en, wrong_as = facts1296.ROWS[i]
        q['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': f'{fact_as} {wrong_as} পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS),
        }
    render.save(P, qs)
    print('wrote', len(qs), 'rows, filled', filled, 'option translations')


if __name__ == '__main__':
    main()

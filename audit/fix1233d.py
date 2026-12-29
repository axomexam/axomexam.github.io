#!/usr/bin/env python3
"""Batch 1233 part D, RRB NTPC alphabet series: rows 49-64 (word handling, counting and closing runs)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json'

EXPL = {
 49: ("In EXAMINATION the vowels are E, A, I, A, I and O, which comes to six, while the consonants are "
      "X, M, N, T and N. Seven would count a consonant and four or five would miss the repeated A and "
      "I. Check: 'EXAMINATION has six vowels.'",
      "EXAMINATION ত স্বৰবৰ্ণ E, A, I, A, I আৰু O, সেয়ে মুঠ ছয়টা, আনহাতে ব্যঞ্জনবৰ্ণ "
      "X, M, N, T আৰু N। সাতে এটা ব্যঞ্জন ধৰিব আৰু চাৰি বা পাঁচে পুনৰ থকা A আৰু I "
      "এৰি দিব। "
      "পৰীক্ষা: 'EXAMINATION ত ছয়টা স্বৰবৰ্ণ।'"),
 50: ("Reading SMILE from the last letter to the first gives E, L, I, M, S, which is ELIMS. ELMIS would "
      "swap the third and fourth letters and ELISM would move the I to the second place, so neither is "
      "the true reverse. Check: 'SMILE reversed is ELIMS.'",
      "SMILE ক শেষ আখৰৰপৰা প্ৰথমলৈ পঢ়িলে E, L, I, M, S পোৱা যায়, অৰ্থাৎ ELIMS। ELMIS য়ে "
      "তৃতীয় আৰু চতুৰ্থ আখৰ সলনি কৰিব আৰু ELISM এ I ক দ্বিতীয় স্থানলৈ নিব, সেয়ে এটাও "
      "প্ৰকৃত ওলোটা নহয়। "
      "পৰীক্ষা: 'SMILE ওলোটালে ELIMS।'"),
 51: ("In ALMOST the letters run A, L, M, O, S, T, and each one comes after the letter before it, so "
      "the word is in alphabetical order. CHAIN drops from I to N, BLANK rises then falls and STONE "
      "rises then falls, so none of them is in order. Check: 'ALMOST has its letters in alphabetical "
      "order.'",
      "ALMOST ত আখৰবোৰ A, L, M, O, S, T, আৰু প্ৰতিটোৱে আগৰটোৰ পিছত আহে, সেয়ে শব্দটো "
      "বৰ্ণমালাৰ ক্ৰমত। CHAIN ত I ৰপৰা N লৈ নামে, BLANK উঠি নামে আৰু STONE উঠি নামে, "
      "সেয়ে এটাও ক্ৰমত নাই। "
      "পৰীক্ষা: 'ALMOST ৰ আখৰবোৰ বৰ্ণমালাৰ ক্ৰমত।'"),
 52: ("With A as one, C stands for three, A for one and B for two, and three plus one plus two gives "
      "six. Seven would come from counting C as four and five would drop the B, so both misvalue one "
      "letter of the word. Check: 'The letters of CAB add up to 6.'",
      "A ক এক ধৰিলে C ৰ মান তিনি, A ৰ এক আৰু B ৰ দুই, আৰু তিনি যোগ এক যোগ দুইয়ে ছয় দিয়ে। "
      "সাতে C ক চাৰি ধৰিলে আৰু পাঁচে B এৰি দিলে পোৱা যায়, সেয়ে দুয়োটাই শব্দৰ এটা আখৰৰ "
      "মান ভুল ধৰে। "
      "পৰীক্ষা: 'CAB ৰ আখৰবোৰৰ যোগফল 6।'"),
 53: ("The consecutive pairs in ABCDEF are AB, BC, CD, DE and EF, which makes five pairs. Six would "
      "count one pair too many and three or four would stop before the end of the word, so neither "
      "matches the count. Check: 'ABCDEF holds five consecutive pairs.'",
      "ABCDEF ত পৰস্পৰ লগা যোৰবোৰ AB, BC, CD, DE আৰু EF, সেয়ে মুঠ পাঁচটা যোৰ। ছয়ে এটা "
      "যোৰ বেছি গণিব আৰু তিনি বা চাৰিয়ে শব্দৰ শেষৰ আগতে ৰ'ব, সেয়ে দুয়োটাই গণনাত "
      "নামিলে। "
      "পৰীক্ষা: 'ABCDEF ত পাঁচটা পৰস্পৰ লগা যোৰ।'"),
 54: ("Each letter of GOAT moves three places forward: G becomes J, O becomes R, A becomes D and T "
      "becomes W, which gives JRDW. JQDW would move the second letter only two places and JRDU would "
      "leave the last letter short. Check: 'GOAT shifted three places forward is JRDW.'",
      "GOAT ৰ প্ৰতিটো আখৰ তিনি ঠাই আগবাঢ়ে: G এ J হয়, O এ R হয়, A এ D হয় আৰু T এ W হয়, "
      "যাৰ ফলত JRDW পোৱা যায়। JQDW য়ে দ্বিতীয় আখৰ মাত্ৰ দুটা ঠাই নিব আৰু JRDU য়ে শেষ "
      "আখৰ কম ৰাখিব। "
      "পৰীক্ষা: 'GOAT তিনি ঠাই আগবঢ়ালে JRDW।'"),
 55: ("The numbers 3, 1, 2 and 5 stand for C, A, B and E, because C is third, A first, B second and E "
      "fifth, which spells CABE. CABD would use four for the last letter and BACE would put B first, "
      "so both misread the code. Check: 'The code 3-1-2-5 gives CABE.'",
      "সংখ্যা 3, 1, 2 আৰু 5 য়ে C, A, B আৰু E বুজায়, কাৰণ C তৃতীয়, A প্ৰথম, B দ্বিতীয় "
      "আৰু E পঞ্চম, যাৰ ফলত CABE হয়। CABD য়ে শেষ আখৰলৈ চাৰি ল'ব আৰু BACE য়ে B ক "
      "প্ৰথমত ৰাখিব, সেয়ে দুয়োটাই সংকেত ভুল পঢ়ে। "
      "পৰীক্ষা: '3-1-2-5 সংকেতে CABE দিয়ে।'"),
 56: ("The letters of ALPHABET that come after M in the alphabet are P and T, so there are two of them. "
      "Three would count a letter before M and four or five would count letters that sit earlier in the "
      "alphabet. Check: 'Two letters of ALPHABET come after M.'",
      "ALPHABET ৰ বৰ্ণমালাত M ৰ পিছত অহা আখৰ P আৰু T, সেয়ে দুটা। তিনিয়ে M ৰ আগৰ আখৰ "
      "গণিব আৰু চাৰি বা পাঁচে বৰ্ণমালাত আগতে থকা আখৰ গণিব। "
      "পৰীক্ষা: 'ALPHABET ৰ দুটা আখৰ M ৰ পিছত।'"),
 57: ("The letters step four places forward each time: A to E, E to I and I to M each cover four "
      "places, so the next term is Q. A step of three would give P and a step of five would give R, so "
      "both break the four place run. Check: 'A, E, I, M, Q.'",
      "আখৰবোৰ প্ৰতিবাৰে চাৰিটা ঠাই আগবাঢ়ে: A ৰপৰা E, E ৰপৰা I আৰু I ৰপৰা M লৈ "
      "প্ৰতিবাৰে চাৰিটা ঠাই যায়, সেয়ে পৰৱৰ্তী পদ Q। তিনিৰ খোজে P আৰু পাঁচৰ খোজে R দিয়ে, "
      "সেয়ে দুয়োটাই চাৰি ঠাইৰ শৃংখলা ভাঙে। "
      "পৰীক্ষা: 'A, E, I, M, Q.'"),
 58: ("The series drops three places at each step: Z to W, W to T and T to Q, so the next term is N. A "
      "step of two would give O and a step of four would give M, so neither keeps the three place fall. "
      "Check: 'Z, W, T, Q, N.'",
      "শৃংখলা প্ৰতিটো খোজত তিনিটা ঠাই নামে: Z ৰপৰা W, W ৰপৰা T আৰু T ৰপৰা Q, সেয়ে "
      "পৰৱৰ্তী পদ N। দুইৰ খোজে O আৰু চাৰিৰ খোজে M দিয়ে, সেয়ে দুয়োটাই তিনি ঠাইৰ পতন ৰখা "
      "নাই। "
      "পৰীক্ষা: 'Z, W, T, Q, N.'"),
 59: ("The letter and the number each rise by one: A1, B2, C3, D4, so the next term is E5. E4 would "
      "keep the number and D5 would keep the letter, so both break one of the two steps. "
      "Check: 'A1, B2, C3, D4, E5.'",
      "আখৰ আৰু সংখ্যা দুয়োটাই এটাৰে বাঢ়ে: A1, B2, C3, D4, সেয়ে পৰৱৰ্তী পদ E5। E4 য়ে "
      "সংখ্যা ৰাখিব আৰু D5 য়ে আখৰ ৰাখিব, সেয়ে দুয়োটাই দুটা খোজৰ এটা ভাঙে। "
      "পৰীক্ষা: 'A1, B2, C3, D4, E5।'"),
 60: ("Each group repeats one letter and the next group uses the following letter one more time than "
      "the last: A, then BB, then CCC, so the next group is DDDD. DDD would repeat C's count and CCCC "
      "would repeat the same letter, so both break the growth. Check: 'A, BB, CCC, DDDD.'",
      "প্ৰতিটো গোটে এটা আখৰ পুনৰায় লিখে আৰু পৰৱৰ্তী গোটে পৰৱৰ্তী আখৰ আগৰটোতকৈ এটা "
      "বাৰ বেছি লয়: A, তাৰপিছত BB, তাৰপিছত CCC, সেয়ে পৰৱৰ্তী গোট DDDD। DDD য়ে C ৰ "
      "সংখ্যা পুনৰ দিব আৰু CCCC য়ে একে আখৰ পুনৰ দিব, সেয়ে দুয়োটাই বৃদ্ধি ভাঙে। "
      "পৰীক্ষা: 'A, BB, CCC, DDDD.'"),
 61: ("The gaps between the letters grow by one each time: B to D is two, D to G is three and G to K is "
      "four, so the next gap of five gives P. O would come from a gap of four and Q from a gap of six, "
      "so both break the growing step. Check: 'B, D, G, K, P.'",
      "আখৰবোৰৰ মাজৰ ব্যৱধান প্ৰতিবাৰে এটাৰে বাঢ়ে: B ৰপৰা D দুটা, D ৰপৰা G তিনি আৰু "
      "G ৰপৰা K চাৰিটা, সেয়ে পৰৱৰ্তী পাঁচৰ ব্যৱধানে P দিয়ে। O চাৰিৰ ব্যৱধানৰপৰা আৰু Q "
      "ছয়ৰ ব্যৱধানৰপৰা আহিব, সেয়ে দুয়োটাই বাঢ়ি যোৱা খোজ ভাঙে। "
      "পৰীক্ষা: 'B, D, G, K, P.'"),
 62: ("The gaps here grow by one as well: C to D is one, D to F is two and F to I is three, so the next "
      "gap of four from I gives N. M would come from a gap of three and O from a gap of five, so both "
      "miss the growing step. Check: 'C, D, F, I, N.'",
      "ইয়াতো ব্যৱধান এটাৰে বাঢ়ে: C ৰপৰা D এটা, D ৰপৰা F দুটা আৰু F ৰপৰা I তিনিটা, "
      "সেয়ে I ৰপৰা পৰৱৰ্তী চাৰিৰ ব্যৱধানে N দিয়ে। M তিনিৰ ব্যৱধানৰপৰা আৰু O পাঁচৰ "
      "ব্যৱধানৰপৰা আহিব, সেয়ে দুয়োটাই বাঢ়ি যোৱা খোজ হেৰুৱায়। "
      "পৰীক্ষা: 'C, D, F, I, N.'"),
 63: ("Two runs alternate: A, C, E climb forward two letters at a time, while Z, X fall backward two at "
      "a time, so the sixth term continues the backward run with V. W would need a step of one and U "
      "would need a step of three, so both break the twin steps. Check: 'A, Z, C, X, E, V.'",
      "দুটা শৃংখলাৰ সালসলনি: A, C, E দুটা আখৰকৈ আগবাঢ়ে, আনহাতে Z, X দুটা আখৰকৈ পিছলৈ "
      "নামে, সেয়ে ষষ্ঠ পদে পিছলৈ যোৱা শৃংখলা V ৰে আগবঢ়ায়। W ৰ বাবে এটাৰ খোজ আৰু U ৰ "
      "বাবে তিনিৰ খোজ লাগিব, সেয়ে দুয়োটাই যুগ্ম খোজ ভাঙে। "
      "পৰীক্ষা: 'A, Z, C, X, E, V.'"),
 64: ("The number falls by two and the letter falls by two at every step: 9I, 7G, 5E, 3C, so the next "
      "term is 1A. 1B would keep the number but stop the letter and 2A would leave the number one high, "
      "so neither fits. Check: '9I, 7G, 5E, 3C, 1A.'",
      "সংখ্যা দুটাৰে আৰু আখৰ দুটাৰে প্ৰতিটো খোজত নামে: 9I, 7G, 5E, 3C, সেয়ে পৰৱৰ্তী পদ "
      "1A। 1B য়ে সংখ্যা ৰাখি আখৰ ৰখাই দিব আৰু 2A য়ে সংখ্যা এটা ওখ এৰি যাব, সেয়ে "
      "দুয়োটাই নাখায়। "
      "পৰীক্ষা: '9I, 7G, 5E, 3C, 1A।'"),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    assert len(qs) == 65
    for row, (en, as_) in EXPL.items():
        qs[row]['explanation'] = {'en': en, 'as': as_}
    inline, newline = render.save(P, qs)
    print(f'part D rows {sorted(EXPL)} | inline={inline}')


if __name__ == '__main__':
    main()

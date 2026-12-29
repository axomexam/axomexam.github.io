"""Batch 1296, computer fundamentals: a fact and a wrong-choice note for each row."""

ROWS = {}

ROWS[0] = ('CPU stands for Central Processing Unit, the chip that fetches and executes the instructions of a program.',
 'CPU ৰ সম্পূৰ্ণ ৰূপ চেণ্ট্ৰেল প্ৰচেছিং ইউনিট, যি চিপে প্ৰগ্ৰামৰ নিৰ্দেশ লৈ কাৰ্যকৰী কৰে।',
 '«Central Program Unit», «Computer Personal Unit» and «Control Processing Unit» reuse the same words but give the wrong expansion.',
 '«Central Program Unit», «Computer Personal Unit» আৰু «Control Processing Unit» য়ে একে শব্দেৰে ভুল ৰূপ দিয়ে।')
ROWS[1] = ('The CPU is called the brain of the computer because every calculation and every instruction passes through it.',
 'CPU ক কম্পিউটাৰৰ মগজু বোলা হয়, কাৰণ প্ৰতিটো গণনা আৰু নিৰ্দেশ তাৰ মাজেৰে যায়।',
 'A monitor only shows output, a keyboard only sends input and a mouse only points, so none of them computes anything.',
 'মনিটৰে কেৱল দেখুৱায়, কীব’ৰ্ডে কেৱল ইনপুট দিয়ে আৰু মাউছে কেৱল দেখুৱাই যায়।')
ROWS[2] = ('A keyboard is an input device because it sends data from the user into the computer.',
 'কীব’ৰ্ড এটা ইনপুট সঁজুলি, কাৰণ ই ব্যৱহাৰকাৰীৰ পৰা তথ্য কম্পিউটাৰলৈ পঠিয়ায়।',
 'A printer, a speaker and a monitor all carry results out of the computer, which makes them output devices.',
 'প্ৰিণ্টাৰ, স্পীকাৰ আৰু মনিটৰে ফল কম্পিউটাৰৰ পৰা বাহিৰলৈ লৈ যায়।')
ROWS[3] = ('A printer is an output device because it brings the result out of the computer in a form a person can read.',
 'প্ৰিণ্টাৰ এটা আউটপুট সঁজুলি, কাৰণ ই ফল পঢ়িব পৰা ৰূপত কম্পিউটাৰৰ পৰা বাহিৰলৈ আনে।',
 'A scanner, a mouse and a microphone all carry information into the machine, so they are input devices.',
 'স্কেনাৰ, মাউছ আৰু মাইক্ৰ’ফোনে তথ্য ভিতৰলৈ নিয়ে।')
ROWS[4] = ('RAM stands for Random Access Memory, the working memory whose cells can be reached in any order.',
 'RAM ৰ সম্পূৰ্ণ ৰূপ ৰেণ্ডম এক্সেছ মেম’ৰি, যাৰ যিকোনো ঘৰত যিকোনো সময়ত পোনপটীয়াকৈ পাব পাৰি।',
 '«Read Access Memory», «Ready Application Module» and «Run All Memory» are made-up expansions that match no standard term.',
 '«Read Access Memory», «Ready Application Module» আৰু «Run All Memory» বনোৱা নাম।')
ROWS[5] = ('ROM stands for Read Only Memory, memory whose contents are written at manufacture and normally only read.',
 'ROM ৰ সম্পূৰ্ণ ৰূপ ৰিড অনলি মেম’ৰি, যি মেম’ৰিৰ ভিতৰ নিৰ্মাণৰ সময়ত লিখা হয় আৰু সাধাৰণতে কেৱল পঢ়া হয়।',
 '«Random Only Memory», «Run Only Memory» and «Rapid Open Memory» reverse or invent words and name no real memory.',
 '«Random Only Memory», «Run Only Memory» আৰু «Rapid Open Memory» য়ে শব্দ সলনি কৰি ভুল ৰূপ দিয়ে।')
ROWS[6] = ('RAM is volatile because its contents vanish the moment the power is switched off.',
 'RAM উদ্বায়ী, কাৰণ বিদ্যুৎ বন্ধ কৰাৰ লগে লগে ইয়াৰ ভিতৰৰ তথ্য মোহোৰ মাৰ যায়।',
 'ROM keeps its contents without power, and a hard disk and a CD-ROM store data permanently on a magnetic or optical surface.',
 'ROM বিদ্যুৎ নোহোৱাকৈ থাকে, আৰু হাৰ্ড ডিস্ক আৰু চিডি-ৰমে তথ্য স্থায়ীভাৱে ৰাখে।')
ROWS[7] = ('One byte is eight bits, the group that represents a single character such as a letter or a digit.',
 'এক বাইটত আঠ বিট থাকে, যি এটা আখৰ বা অংক প্ৰকাশ কৰে।',
 'Four bits make a nibble, two bits are half of that and sixteen bits make two bytes, so none of them is a byte.',
 'চাৰি বিটত নিবল, দুই বিট তাতোকৈ আধা আৰু ষোল্ল বিটত দুই বাইট হয়।')
ROWS[8] = ('One kilobyte is 1024 bytes in the binary counting that computers use, since 1024 is two to the power ten.',
 'এক কিল’বাইট 1024 বাইট, কাৰণ কম্পিউটাৰে দুইৰ ঘাতত গণনা কৰে আৰু 1024 হৈছে দুইৰ দশম ঘাত।',
 '1000 bytes is the decimal rounded value, 1024 bits is a unit of bits and not of bytes, and 100 bytes is far too small.',
 '1000 বাইট দশমিকৰ নিকট মান, 1024 বিট বিটৰ একক আৰু 100 বাইট বহুত কম।')
ROWS[9] = ('A bit is the smallest unit of data, holding a single 0 or 1.',
 'বিট হৈছে তথ্যৰ আটাইতকৈ সৰু একক, যি এটা 0 বা 1 ধৰি ৰাখে।',
 'A byte is eight bits, a nibble is four and a word is a group of bytes, so all three are built out of bits.',
 'বাইট আঠ বিট, নিবল চাৰি আৰু ৱৰ্ড কেইবাটাও বাইটৰ সমষ্টি।')
ROWS[10] = ('MS Word is application software because it is written to do one job for the user, here preparing documents.',
 'এম এছ ৱৰ্ড এপ্লিকেচন ছফ্টৱেৰ, কাৰণ ই ব্যৱহাৰকাৰীৰ এটা নিৰ্দিষ্ট কাম, অৰ্থাৎ নথি প্ৰস্তুত কৰিবলৈ লিখা।',
 'An operating system runs the machine itself, hardware is the physical part and a compiler translates code, so none of them is a word processor.',
 'অপাৰেটিং চিষ্টেমে যন্ত্ৰ চলায়, হাৰ্ডৱেৰ ভৌতিক অংশ আৰু কম্পাইলাৰে কোড অনুবাদ কৰে।')
ROWS[11] = ('Windows is an operating system because it manages the hardware, the files and the programs that run on the machine.',
 'ৱিণ্ড’জ এটা অপাৰেটিং চিষ্টেম, কাৰণ ই হাৰ্ডৱেৰ, ফাইল আৰু চলি থকা প্ৰগ্ৰাম পৰিচালনা কৰে।',
 'Application software does a user job, a programming language writes code and hardware is the physical machine, none of which describes Windows.',
 'এপ্লিকেচন ছফ্টৱেৰে ব্যৱহাৰকাৰীৰ কাম কৰে, প্ৰগ্ৰামিং ভাষাই কোড লিখে আৰু হাৰ্ডৱেৰ ভৌতিক অংশ।')
ROWS[12] = ('A mouse is hardware because it is a physical object you can hold and plug in.',
 'মাউছ হাৰ্ডৱেৰ, কাৰণ ই এটা ভৌতিক বস্তু যাক হাতত ধৰি সংযোগ কৰিব পাৰি।',
 'MS Excel, Linux and Google Chrome are all programs, which makes them software and not hardware.',
 'এম এছ এক্সেল, লিনাক্স আৰু গুগল ক্ৰম সকলো প্ৰগ্ৰাম, সেয়ে ছফ্টৱেৰ।')
ROWS[13] = ('ALU stands for Arithmetic Logic Unit, the part of the CPU that does the sums and the comparisons.',
 'ALU ৰ সম্পূৰ্ণ ৰূপ এৰিথমেটিক লজিক ইউনিট, যি CPU ৰ যোগ-বিয়োগ আৰু তুলনাৰ অংশ।',
 '«Application Logic Unit», «Array Logic Unit» and «Advanced Logic Unit» replace the word arithmetic with something else and so name nothing real.',
 '«Application Logic Unit», «Array Logic Unit» আৰু «Advanced Logic Unit» য়ে এৰিথমেটিকৰ সলনি আন শব্দ লয়।')
ROWS[14] = ('The Backspace key removes the character just to the left of the cursor.',
 'বেকস্পেছ কি য়ে কাৰ্ছৰৰ ঠিক বাওঁফালে থকা আখৰটো মচে।',
 'Enter starts a new line, Shift changes the case of a letter and Tab jumps to the next stop, so none of them deletes.',
 'এণ্টাৰে নতুন শাৰী আৰম্ভ কৰে, শ্বিফ্টে আখৰৰ ৰূপ সলায় আৰু টেবে পৰৱৰ্তী স্থানলৈ যায়।')
ROWS[15] = ('Ctrl + C copies the selected item into the clipboard without removing it from its place.',
 'Ctrl + C য়ে বাছনি কৰা বস্তু ক্লিপব’ৰ্ডলৈ কপি কৰে, কিন্তু মূল ঠাইৰ পৰা নমচে।',
 'Ctrl + V pastes, Ctrl + X cuts the item away and Ctrl + Z undoes the last action, so none of them copies.',
 'Ctrl + V এ পেষ্ট কৰে, Ctrl + X এ কাটি লয় আৰু Ctrl + Z এ শেহতীয়া কাম ঘূৰাই দিয়ে।')
ROWS[16] = ('Ctrl + V pastes whatever the clipboard is holding into the place where the cursor stands.',
 'Ctrl + V য়ে ক্লিপব’ৰ্ডত থকা বস্তু কাৰ্ছৰ থকা ঠাইত পেষ্ট কৰে।',
 'Ctrl + C copies, Ctrl + A selects everything and Ctrl + S saves the file, none of which places the copied item.',
 'Ctrl + C এ কপি কৰে, Ctrl + A এ সকলো বাছে আৰু Ctrl + S এ ফাইল চয় কৰে।')
ROWS[17] = ('WWW stands for World Wide Web, the system of linked pages served over the internet.',
 'WWW ৰ সম্পূৰ্ণ ৰূপ ৱৰ্ল্ড ৱাইড ৱেব, যি ইণ্টাৰনেটত জড়িত পৃষ্ঠাৰ ব্যৱস্থা।',
 '«World Wide Wait», «Web World Wide» and «Wide World Web» shuffle the three words into an order that names nothing.',
 '«World Wide Wait», «Web World Wide» আৰু «Wide World Web» য়ে শব্দৰ ক্ৰম সলনি কৰে।')
ROWS[18] = ('HTTP stands for Hyper Text Transfer Protocol, the set of rules a browser and a server use to exchange pages.',
 'HTTP ৰ সম্পূৰ্ণ ৰূপ হাইপাৰ টেক্সট ট্ৰেন্সফাৰ প্ৰ’ট’কল, যি ব্ৰাউজাৰ আৰু চাৰ্ভাৰে পৃষ্ঠা বিনিময় কৰাৰ নিয়ম।',
 '«Hyper Text Transfer Plan», «High Text Transfer Protocol» and «Hyper Tool Transfer Protocol» swap plan, high and tool for transfer words and name no protocol.',
 '«Hyper Text Transfer Plan», «High Text Transfer Protocol» আৰু «Hyper Tool Transfer Protocol» য়ে ভুল শব্দ লয়।')
ROWS[19] = ('A computer virus is a malicious program that copies itself into other files and damages them.',
 'কম্পিউটাৰ ভাইৰাছ এটা ক্ষতিকৰ প্ৰগ্ৰাম, যি নিজকে আন ফাইলত সুমুৱাই ক্ষতি কৰে।',
 'A hardware part, a printer and an input device are all physical things, and a virus is code rather than a thing you can touch.',
 'হাৰ্ডৱেৰৰ অংশ, প্ৰিণ্টাৰ আৰু ইনপুট সঁজুলি সকলো ভৌতিক বস্তু, ভাইৰাছ হৈছে কোড।')
ROWS[20] = ('Linux is an operating system because it manages the processor, the memory, the files and the programs of the machine.',
 'লিনাক্স এটা অপাৰেটিং চিষ্টেম, কাৰণ ই প্ৰচেছৰ, মেম’ৰি, ফাইল আৰু প্ৰগ্ৰাম পৰিচালনা কৰে।',
 'PowerPoint and Photoshop are application programs and Chrome is a browser, so none of them runs the machine itself.',
 'পাৱাৰপইণ্ট আৰু ফটোশ্বপ এপ্লিকেচন আৰু ক্ৰম এটা ব্ৰাউজাৰ।')
ROWS[21] = ('USB stands for Universal Serial Bus, the standard port used to attach devices to a computer.',
 'USB ৰ সম্পূৰ্ণ ৰূপ য়ুনিভাৰ্ছেল ছিৰিয়েল বাছ, যি সঁজুলি জোৰাৰ সাধাৰণ প’ৰ্ট।',
 '«United Serial Bus», «Universal System Bus» and «Unique Serial Bus» change one word each and name no standard.',
 '«United Serial Bus», «Universal System Bus» আৰু «Unique Serial Bus» য়ে এটা শব্দ সলনি কৰে।')
ROWS[22] = ('The IP in IP address stands for Internet Protocol, the addressing rule that lets packets find their destination.',
 'IP ঠিকনাৰ IP ৰ অৰ্থ ইণ্টাৰনেট প্ৰ’ট’কল, যি পেকেটে গন্তব্য বিচাৰি পোৱাৰ নিয়ম।',
 '«Internal Protocol», «Internet Program» and «Input Protocol» sound close but none of them is the protocol that assigns addresses.',
 '«Internal Protocol», «Internet Program» আৰু «Input Protocol» শুনিবলৈ মিলে যদিও ঠিকনা নিদিয়ে।')
ROWS[23] = ('A hard disk is permanent storage because the data stays on its magnetic platters after the power goes off.',
 'হাৰ্ড ডিস্ক স্থায়ী সংৰক্ষণ, কাৰণ বিদ্যুৎ গ’লেও তথ্য ইয়াৰ চুম্বকীয় প্লেটাৰত থাকে।',
 'RAM, cache and registers all lose their contents when the power is cut, which makes them volatile.',
 'RAM, কেশ্ব আৰু ৰেজিষ্টাৰ বিদ্যুৎ গলে তথ্য হেৰুৱায়।')
ROWS[24] = ('A modem connects a computer to the internet over a telephone line by converting digital signals to analogue and back.',
 'মডেমে ডিজিটেল সংকেত এনালগলৈ আৰু ঘূৰাই সলনি কৰি টেলিফোন লাইনৰ জৰিয়তে কম্পিউটাৰ ইণ্টাৰনেটত জোৰে।',
 'A scanner copies paper into the machine, a plotter draws large drawings and a joystick plays games, none of which dials a line.',
 'স্কেনাৰে কাগজ কম্পিউটাৰলৈ নিয়ে, প্লটাৰে ডাঙৰ নক্সা আঁকে আৰু জয়ষ্টিকে খেলত চলায়।')
ROWS[25] = ('A bit is the smallest unit of data, one binary digit that is either 0 or 1.',
 'বিট তথ্যৰ আটাইতকৈ সৰু একক, এটা বাইনেৰি অংক যি 0 বা 1 হয়।',
 'A byte is eight bits, a nibble is four and a kilobyte is 1024 bytes, so each of them is built from bits.',
 'বাইট আঠ বিট, নিবল চাৰি আৰু কিল’বাইট 1024 বাইট।')
ROWS[26] = ('One kilobyte is 1024 bytes because storage is counted in powers of two and two to the tenth is 1024.',
 'এক কিল’বাইট 1024 বাইট, কাৰণ সংৰক্ষণ দুইৰ ঘাতত গণা হয় আৰু দুইৰ দশম ঘাত 1024।',
 '1000 bytes is the decimal approximation, 512 bytes is half a kilobyte and 2048 bytes is two kilobytes.',
 '1000 বাইট দশমিকৰ নিকট মান, 512 বাইট আধা কিল’বাইট আৰু 2048 বাইট দুই কিল’বাইট।')
ROWS[27] = ('A register is the fastest memory because it sits inside the processor and is read within a single clock cycle.',
 'ৰেজিষ্টাৰ আটাইতকৈ দ্ৰুত মেম’ৰি, কাৰণ ই প্ৰচেছৰৰ ভিতৰত থাকে আৰু এটা ঘড়ী চক্ৰতে পঢ়া হয়।',
 'Cache is fast but slower than a register, RAM is slower still and a hard disk is thousands of times slower.',
 'কেশ্ব ৰেজিষ্টাৰতকৈ লেহেম, RAM তাতোকৈও লেহেম আৰু হাৰ্ড ডিস্ক বহুত বেছি লেহেম।')
ROWS[28] = ('CPU stands for Central Processing Unit, the part that runs the instructions of every program.',
 'CPU ৰ সম্পূৰ্ণ ৰূপ চেণ্ট্ৰেল প্ৰচেছিং ইউনিট, যি প্ৰতিটো প্ৰগ্ৰামৰ নিৰ্দেশ চলায়।',
 '«Central Process Unit», «Computer Processing Unit» and «Central Program Unit» each drop or change a word of the real name.',
 '«Central Process Unit», «Computer Processing Unit» আৰু «Central Program Unit» য়ে এটা শব্দ বাদ বা সলনি কৰে।')
ROWS[29] = ('RAM stands for Random Access Memory, memory that any program can read or write while the machine runs.',
 'RAM ৰ সম্পূৰ্ণ ৰূপ ৰেণ্ডম এক্সেছ মেম’ৰি, যি যন্ত্ৰ চলি থকাৰ সময়ত যিকোনো প্ৰগ্ৰামে পঢ়িব বা লিখিব পাৰে।',
 '«Rapid Access Memory», «Read Access Memory» and «Random Available Memory» use a wrong first or last word and name no standard memory.',
 '«Rapid Access Memory», «Read Access Memory» আৰু «Random Available Memory» য়ে ভুল শব্দ লয়।')
ROWS[30] = ('BIOS settings are held in the CMOS chip, a small battery backed memory that keeps the clock and the boot order.',
 'BIOS ৰ ছেটিং CMOS চিপত থাকে, যি বেটাৰীৰে চলা সৰু মেম’ৰি আৰু ঘড়ী আৰু বুটৰ ক্ৰম ৰাখে।',
 'RAM is wiped when the power goes, ROM cannot be rewritten by the setup screen and cache only speeds up the processor.',
 'RAM বিদ্যুৎ গলে মোহোৰ মাৰ যায়, ROM ছেটআপৰ পৰা লিখা নাযায় আৰু কেশ্বে কেৱল প্ৰচেছৰ দ্ৰুত কৰে।')
ROWS[31] = ('A printer produces a hard copy because it puts the document on paper instead of on a screen.',
 'প্ৰিণ্টাৰে হাৰ্ড কপি ওলিয়ায়, কাৰণ ই নথিখন স্ক্ৰীণৰ সলনি কাগজত ৰাখে।',
 'A monitor shows a soft copy, a speaker gives sound and a projector throws light on a wall, so none of them leaves paper.',
 'মনিটৰে স্ক্ৰীণত দেখুৱায়, স্পীকাৰে শব্দ দিয়ে আৰু প্ৰজেক্টৰে বেৰত পোহৰ পেলায়।')
ROWS[32] = ('WWW stands for World Wide Web, the pages and links that a browser fetches over the internet.',
 'WWW ৰ সম্পূৰ্ণ ৰূপ ৱৰ্ল্ড ৱাইড ৱেব, যি পৃষ্ঠা আৰু লিংক ব্ৰাউজাৰে ইণ্টাৰনেটৰ পৰা আনে।',
 '«World Web Wide», «Wide World Web» and «Web World Wide» put the three words in an order that names no system.',
 '«World Web Wide», «Wide World Web» আৰু «Web World Wide» য়ে শব্দৰ ক্ৰম ভুল কৰে।')
ROWS[33] = ('HTTP stands for HyperText Transfer Protocol, the rule set that carries a web page from server to browser.',
 'HTTP ৰ সম্পূৰ্ণ ৰূপ হাইপাৰটেক্সট ট্ৰেন্সফাৰ প্ৰ’ট’কল, যি চাৰ্ভাৰৰ পৰা ব্ৰাউজাৰলৈ পৃষ্ঠা লৈ যায়।',
 '«HyperText Transmission Protocol», «High Transfer Text Protocol» and «Hyper Transfer Text Protocol» change transfer into transmission or reorder the words.',
 '«HyperText Transmission Protocol», «High Transfer Text Protocol» আৰু «Hyper Transfer Text Protocol» য়ে শব্দ সলায়।')
ROWS[34] = ('HTTPS stands for HyperText Transfer Protocol Secure, the same protocol wrapped in encryption.',
 'HTTPS ৰ সম্পূৰ্ণ ৰূপ হাইপাৰটেক্সট ট্ৰেন্সফাৰ প্ৰ’ট’কল ছিকিউৰ, অৰ্থাৎ একেই প্ৰ’ট’কল এনক্ৰিপশ্যনৰ সৈতে।',
 '«System», «Server» and «Standard» after the protocol name are invented endings, since the S stands for secure.',
 '«System», «Server» আৰু «Standard» বনোৱা শেষ শব্দ, কাৰণ S ৰ অৰ্থ ছিকিউৰ।')
ROWS[35] = ('IP stands for Internet Protocol, the rule that gives every device an address on the network.',
 'IP ৰ সম্পূৰ্ণ ৰূপ ইণ্টাৰনেট প্ৰ’ট’কল, যি নেটৱৰ্কত প্ৰতিটো সঁজুলিক ঠিকনা দিয়ে।',
 '«Internet Program», «Internal Protocol» and «Internet Provider» name a program, a wrong first word and a company rather than the protocol.',
 '«Internet Program», «Internal Protocol» আৰু «Internet Provider» য়ে প্ৰগ্ৰাম, ভুল শব্দ আৰু কোম্পানিহে কয়।')
ROWS[36] = ('WiFi stands for Wireless Fidelity, the radio standard that connects devices without a cable.',
 'ৱাই-ফাই ৰ সম্পূৰ্ণ ৰূপ ৱায়াৰলেছ ফিডেলিটি, যি কেবল নোহোৱাকৈ সঁজুলি জোৰা ৰেডিঅ’ মান।',
 '«Wireless Finder», «Wire Fidelity» and «Wide Fidelity» replace wireless with wire or wide, which changes the meaning.',
 '«Wireless Finder», «Wire Fidelity» আৰু «Wide Fidelity» য়ে ৱায়াৰলেছৰ সলনি ভুল শব্দ লয়।')
ROWS[37] = ('Every email address carries the @ sign between the user name and the domain, as in name@domain.',
 'প্ৰতিটো ইমেইল ঠিকনাত ব্যৱহাৰকাৰীৰ নাম আৰু ডমেইনৰ মাজত @ চিহ্ন থাকে।',
 'The hash, the dollar and the percent signs have their own jobs in code and forms, and none of them separates a name from a domain.',
 'হেশ, ডলাৰ আৰু শতাংশ চিহ্নৰ নিজৰ কাম আছে, সেয়ে সিহঁতে নাম আৰু ডমেইন নিবিচ্ছেদ কৰে।')
ROWS[38] = ('F5 reloads the page that the browser is showing, which is why it is the refresh key.',
 'F5 য়ে ব্ৰাউজাৰত দেখুওৱা পৃষ্ঠা পুনৰ লোড কৰে, সেয়ে ইয়ে ৰিফ্ৰেছ কি।',
 'F1 opens help, F2 renames the selected file and F3 opens the search box in many programs.',
 'F1 এ সহায় খোলে, F2 এ ফাইলৰ নাম সলায় আৰু F3 এ বহু প্ৰগ্ৰামত সন্ধান খোলে।')
ROWS[39] = ('F2 renames the file or folder that is selected in the file manager.',
 'F2 য়ে ফাইল মেনেজাৰত বাছনি কৰা ফাইল বা ফ’ল্ডাৰৰ নাম সলায়।',
 'F1 opens help, F3 starts a search and F5 refreshes the window, so none of them changes a name.',
 'F1 এ সহায়, F3 এ সন্ধান আৰু F5 এ উইণ্ড’ পুনৰ লোড কৰে।')
ROWS[40] = ('Ctrl + Alt + Delete opens the security screen, from which the Task Manager is started to stop a stuck program.',
 'Ctrl + Alt + Delete য়ে সুৰক্ষা স্ক্ৰীণ খোলে, যাৰ পৰা টাস্ক মেনেজাৰ আৰম্ভ কৰি আটকি যোৱা প্ৰগ্ৰাম বন্ধ কৰা হয়।',
 'The Recycle Bin holds deleted files, the Control Panel holds settings and My Computer shows drives, none of which this key opens directly.',
 'ৰিচাইকেল বিনত মচা ফাইল, কণ্ট্ৰোল পেনেলত ছেটিং আৰু মাই কম্পিউটাৰত ড্ৰাইভ থাকে।')
ROWS[41] = ('Esc cancels the operation that is under way and closes a dialog box without applying it.',
 'এস্ক য়ে চলি থকা কাম বাতিল কৰে আৰু ডায়লগ বাকচ নিয়োগ নকৰাকৈ বন্ধ কৰে।',
 'Enter confirms, Tab moves to the next field and Shift changes case, so none of them cancels anything.',
 'এণ্টাৰে নিশ্চিত কৰে, টেবে পৰৱৰ্তী ঘৰলৈ যায় আৰু শ্বিফ্টে আখৰৰ ৰূপ সলায়।')
ROWS[42] = ('End moves the cursor to the end of the current line.',
 'এণ্ড য়ে কাৰ্ছৰ চলিত শাৰীৰ শেষলৈ লৈ যায়।',
 'Home goes to the beginning of the line, Insert toggles overwrite mode and Page Up scrolls a screen upwards.',
 'হোমে শাৰীৰ আৰম্ভণিলৈ, ইনছাৰ্টে অভাৰৰাইট সলায় আৰু পেজ আপে ওপৰলৈ যায়।')
ROWS[43] = ('Backspace deletes the character to the left of the cursor, while Delete removes the one to its right.',
 'বেকস্পেছে কাৰ্ছৰৰ বাওঁফালৰ আখৰ মচে, আনহাতে ডিলিটে সোঁফালৰ আখৰ মচে।',
 'Delete removes forward, Enter breaks the line and Tab indents, so none of them deletes backwards.',
 'ডিলিটে আগলৈ মচে, এণ্টাৰে শাৰী ভাঙে আৰু টেবে ইণ্ডেণ্ট দিয়ে।')
ROWS[44] = ('MS PowerPoint is the presentation program, built for slides with text, pictures and animation.',
 'এম এছ পাৱাৰপইণ্ট উপস্থাপনৰ প্ৰগ্ৰাম, যি লিখা, ছবি আৰু এনিমেশ্যনৰ স্লাইডৰ বাবে বনোৱা।',
 'Word makes documents, Excel makes spreadsheets and Access makes databases, so none of them is meant for slides.',
 'ৱৰ্ডে নথি, এক্সেলে স্প্ৰেডশ্বীট আৰু এক্সেছে ডাটাবেছ বনায়।')
ROWS[45] = ('Photoshop is an image editing program, made for retouching photographs and building graphics.',
 'ফটোশ্বপ ছবি সম্পাদনাৰ প্ৰগ্ৰাম, যি ফটো সংশোধন আৰু গ্ৰাফিক্স বনোৱাৰ বাবে।',
 'Word and Notepad edit text, and Excel works on numbers in cells, so none of them edits a photograph.',
 'ৱৰ্ড আৰু নোটপেডে লিখা সম্পাদনা কৰে আৰু এক্সেলে ঘৰত সংখ্যা লয়।')
ROWS[46] = ('Google is a search engine because it indexes the web and returns pages that match a query.',
 'গুগল এটা সন্ধান ইঞ্জিন, কাৰণ ই ৱেব সূচীবদ্ধ কৰি প্ৰশ্নৰ লগত মিলা পৃষ্ঠা ঘূৰাই দিয়ে।',
 'Facebook is a social network, YouTube hosts videos and WhatsApp sends messages, so none of them searches the web.',
 'ফেচবুক সমাজ মাধ্যম, ইউটিউবে ভিডিঅ’ ৰাখে আৰু হোৱাটছএপে বাৰ্তা পঠিয়ায়।')
ROWS[47] = ('HTML is the markup language that gives a web page its structure through tags.',
 'HTML হৈছে মাৰ্কআপ ভাষা, যি টেগৰ জৰিয়তে ৱেব পৃষ্ঠাক গাঁথনি দিয়ে।',
 'Java, Python and C are general programming languages and none of them is used to mark up a page.',
 'জাভা, পাইথন আৰু চি সাধাৰণ প্ৰগ্ৰামিং ভাষা।')
ROWS[48] = ('CSS is the language used for styling, that is for colour, spacing, fonts and layout of a page.',
 'CSS য়ে শৈলী দিয়ে, অৰ্থাৎ পৃষ্ঠাৰ ৰং, ব্যৱধান, ফণ্ট আৰু সজ্জা নিৰ্ধাৰণ কৰে।',
 'HTML gives structure, Java is a programming language and SQL queries databases, so none of them styles a page.',
 'HTML এ গাঁথনি দিয়ে, জাভা প্ৰগ্ৰামিং ভাষা আৰু SQL এ ডাটাবেছ সোধে।')
ROWS[49] = ('JavaScript adds behaviour to a page, such as a button that responds or a form that checks itself.',
 'জাভাস্ক্ৰিপ্টে পৃষ্ঠাত আচৰণ যোগ কৰে, যেনে বুটামে সঁহাৰি দিয়া বা ফৰ্মে নিজে পৰীক্ষা কৰা।',
 'HTML is structure, CSS is style and SQL is for databases, so none of them makes the page respond.',
 'HTML গাঁথনি, CSS শৈলী আৰু SQL ডাটাবেছৰ বাবে।')
ROWS[50] = ('GUI stands for Graphical User Interface, the screen of windows, icons and menus that a mouse can use.',
 'GUI ৰ সম্পূৰ্ণ ৰূপ গ্ৰাফিকেল ইউজাৰ ইন্টাৰফেচ, যি উইণ্ড’, আইকন আৰু মেনুৰ স্ক্ৰীণ যাক মাউছে চলাব পাৰে।',
 '«General User Interface», «Graphical Universal Interface» and «Graphic Unique Input» change a word and describe no real interface.',
 '«General User Interface», «Graphical Universal Interface» আৰু «Graphic Unique Input» য়ে শব্দ সলাই ভুল ৰূপ দিয়ে।')
ROWS[51] = ('First generation computers used vacuum tubes, which were large, hot and unreliable.',
 'প্ৰথম প্ৰজন্মৰ কম্পিউটাৰত ভেকুৱাম টিউব আছিল, যি ডাঙৰ, গৰম আৰু অবিশ্বাসযোগ্য আছিল।',
 'Transistors belong to the second generation, integrated circuits to the third and microprocessors to the fourth.',
 'ট্ৰেন্সিষ্টৰ দ্বিতীয়, ইন্টিগ্ৰেটেড চাৰ্কিট তৃতীয় আৰু মাইক্ৰ’প্ৰচেছৰ চতুৰ্থ প্ৰজন্মৰ।')
ROWS[52] = ('Second generation computers used transistors, which replaced the bulky vacuum tube and made machines smaller.',
 'দ্বিতীয় প্ৰজন্মৰ কম্পিউটাৰত ট্ৰেন্সিষ্টৰ আছিল, যি ডাঙৰ ভেকুৱাম টিউবৰ ঠাই লৈ যন্ত্ৰ সৰু কৰিছিল।',
 'Vacuum tubes are the first generation, microprocessors the fourth and artificial intelligence chips come far later.',
 'ভেকুৱাম টিউব প্ৰথম প্ৰজন্ম, মাইক্ৰ’প্ৰচেছৰ চতুৰ্থ আৰু কৃত্ৰিম বুদ্ধিমত্তাৰ চিপ বহু পিছৰ।')
ROWS[53] = ('Third generation computers used integrated circuits, many transistors built on one silicon chip.',
 'তৃতীয় প্ৰজন্মৰ কম্পিউটাৰত ইন্টিগ্ৰেটেড চাৰ্কিট আছিল, অৰ্থাৎ এটা চিলিকন চিপত কেইবাটাও ট্ৰেন্সিষ্টৰ।',
 'Vacuum tubes are first generation, single transistors second and magnetic drums were storage rather than the switching part.',
 'ভেকুৱাম টিউব প্ৰথম, ট্ৰেন্সিষ্টৰ দ্বিতীয় আৰু চুম্বকীয় ড্ৰাম সংৰক্ষণৰ অংশ আছিল।')
ROWS[54] = ('Fourth generation computers are built on microprocessors, a whole processor on one chip.',
 'চতুৰ্থ প্ৰজন্মৰ কম্পিউটাৰ মাইক্ৰ’প্ৰচেছৰৰ ওপৰত গঢ়া, অৰ্থাৎ এটা চিপত গোটেই প্ৰচেছৰ।',
 'Vacuum tubes, transistors and steam engines are either earlier generations or not computing parts at all.',
 'ভেকুৱাম টিউব, ট্ৰেন্সিষ্টৰ আৰু ভাপ ইঞ্জিন হয় আগৰ প্ৰজন্ম নহয় কম্পিউটাৰৰ অংশই নহয়।')
ROWS[55] = ('Charles Babbage is called the father of the computer for the Difference Engine and the Analytical Engine.',
 'চাৰ্লছ বেবেজক কম্পিউটাৰৰ পিতৃ বোলা হয়, তেওঁৰ ডিফাৰেন্স ইঞ্জিন আৰু এনালিটিকেল ইঞ্জিনৰ বাবে।',
 'Bill Gates wrote software, Tim Berners-Lee built the web and Steve Jobs built a company, none of which designed the first computing engines.',
 'বিল গেটছে ছফ্টৱেৰ লিখিছিল, টিম বাৰ্ণাৰ্ছ-লীয়ে ৱেব বনাইছিল আৰু ষ্টিভ জবছে কোম্পানী চলাইছিল।')
ROWS[56] = ('Tim Berners-Lee is called the father of the World Wide Web because he proposed it at CERN in 1989.',
 'টিম বাৰ্ণাৰ্ছ-লীক ৱৰ্ল্ড ৱাইড ৱেবৰ পিতৃ বোলা হয়, কাৰণ তেওঁ 1989 ত চাৰ্নত ইয়াৰ প্ৰস্তাৱ দিছিল।',
 'Babbage designed computing engines, Turing worked on computability and Napier on logarithms, none of which is the web.',
 'বেবেজে গণনা যন্ত্ৰ, টুৰিঙে গণনাযোগ্যতা আৰু নেপিয়াৰে লগাৰিদম লৈ কাম কৰিছিল।')
ROWS[57] = ('MS Excel is a spreadsheet program, used for tables of numbers, formulas and charts.',
 'এম এছ এক্সেল স্প্ৰেডশ্বীট প্ৰগ্ৰাম, যি সংখ্যাৰ তালিকা, সূত্ৰ আৰু লেখচিত্ৰৰ বাবে।',
 'PowerPoint makes slides, a browser reaches the internet and email programs send mail, so none of them does arithmetic in cells.',
 'পাৱাৰপইণ্টে স্লাইড বনায়, ব্ৰাউজাৰে ইণ্টাৰনেটলৈ যায় আৰু ইমেইল প্ৰগ্ৰামে ডাক পঠিয়ায়।')
ROWS[58] = ('MS PowerPoint is used to create presentations, that is a set of slides shown one after another.',
 'এম এছ পাৱাৰপইণ্ট উপস্থাপন বনাবলৈ, অৰ্থাৎ এটাৰ পিছত এটা দেখুওৱা স্লাইডৰ সমষ্টি।',
 'A database stores records, an operating system runs the machine and a chip is hardware, so none of them makes slides.',
 'ডাটাবেছে ৰেকৰ্ড ৰাখে, অপাৰেটিং চিষ্টেমে যন্ত্ৰ চলায় আৰু চিপ হাৰ্ডৱেৰ।')
ROWS[59] = ('Ctrl + S saves the file, keeping the current work on the disk.',
 'Ctrl + S য়ে ফাইল চয় কৰে, অৰ্থাৎ চলিত কাম ডিস্কত ৰাখে।',
 'Ctrl + X cuts, Ctrl + P prints and Ctrl + Z undoes, so none of them writes the file to the disk.',
 'Ctrl + X এ কাটে, Ctrl + P এ প্ৰিণ্ট কৰে আৰু Ctrl + Z এ ঘূৰাই দিয়ে।')
ROWS[60] = ('Ctrl + Z undoes the last action, stepping the document back one change.',
 'Ctrl + Z য়ে শেহতীয়া কাম ঘূৰাই দিয়ে, নথিখন এটা পৰিৱৰ্তন পিছলৈ লৈ যায়।',
 'Ctrl + Y redoes, Ctrl + S saves and Ctrl + C copies, so none of them reverses a change.',
 'Ctrl + Y এ পুনৰ কৰে, Ctrl + S এ চয় কৰে আৰু Ctrl + C এ কপি কৰে।')
ROWS[61] = ('Ctrl + A selects everything in the current document, window or folder.',
 'Ctrl + A য়ে চলিত নথি, উইণ্ড’ বা ফ’ল্ডাৰৰ সকলো বাছনি কৰে।',
 'Left alignment, opening a file and closing a window have their own commands, none of which is Ctrl + A.',
 'বাওঁ শাৰী, ফাইল খোলা আৰু উইণ্ড’ বন্ধৰ নিজৰ আদেশ আছে।')
ROWS[62] = ('A nibble is four bits, half of a byte.',
 'নিবল চাৰি বিট, অৰ্থাৎ বাইটৰ আধা।',
 'Eight bits is a byte, sixteen bits is two bytes and two bits is half a nibble.',
 'আঠ বিট এক বাইট, ষোল্ল বিট দুই বাইট আৰু দুই বিট নিবলৰ আধা।')
ROWS[63] = ('One megabyte is 1024 kilobytes, following the same power of two step as a kilobyte.',
 'এক মেগাবাইট 1024 কিল’বাইট, কিল’বাইটৰ দৰেই দুইৰ ঘাতত গণা হয়।',
 '1024 bytes is a kilobyte, 1024 gigabytes is a terabyte and 1000 bits is a count of bits, not of kilobytes.',
 '1024 বাইট কিল’বাইট, 1024 গিগাবাইট টেৰাবাইট আৰু 1000 বিট বিটৰ গণনা।')
ROWS[64] = ('One gigabyte is 1024 megabytes, again a step of two to the power ten.',
 'এক গিগাবাইট 1024 মেগাবাইট, আকৌ দুইৰ দশম ঘাতৰ জখলা।',
 '1024 kilobytes is a megabyte, 1024 bytes is a kilobyte and 1000 megabytes is only the decimal rounding.',
 '1024 কিল’বাইট মেগাবাইট, 1024 বাইট কিল’বাইট আৰু 1000 মেগাবাইট দশমিকৰ নিকট মান।')
ROWS[65] = ('A pen drive is secondary storage because it keeps data without power and is not part of the processor.',
 'পেন ড্ৰাইভ দ্বিতীয় পৰ্যায়ৰ সংৰক্ষণ, কাৰণ বিদ্যুৎ নোহোৱাকৈ তথ্য ৰাখে আৰু প্ৰচেছৰৰ অংশ নহয়।',
 'RAM, registers and cache are all primary memory inside the machine and all lose their contents when the power goes.',
 'RAM, ৰেজিষ্টাৰ আৰু কেশ্ব প্ৰাথমিক মেম’ৰি আৰু বিদ্যুৎ গলে তথ্য হেৰুৱায়।')
ROWS[66] = ('Cache is a small very fast memory that sits between the CPU and RAM and holds the data used most often.',
 'কেশ্ব সৰু অতি দ্ৰুত মেম’ৰি, যি CPU আৰু RAM ৰ মাজত থাকে আৰু সঘনাই ব্যৱহৃত তথ্য ৰাখে।',
 'A printer, an output device and a programming language are three different kinds of thing, none of which is a memory.',
 'প্ৰিণ্টাৰ, আউটপুট সঁজুলি আৰু প্ৰগ্ৰামিং ভাষা তিনিবিধ পৃথক বস্তু।')
ROWS[67] = ('URL stands for Uniform Resource Locator, the full address of a page on the web.',
 'URL ৰ সম্পূৰ্ণ ৰূপ য়ুনিফৰ্ম ৰিছ’ৰ্ছ লোকেটৰ, যি ৱেবত পৃষ্ঠাৰ সম্পূৰ্ণ ঠিকনা।',
 '«Uniform Resource Link», «Universal Record Locator» and «Unique Resource Locator» change locator into link or record and name no standard.',
 '«Uniform Resource Link», «Universal Record Locator» আৰু «Unique Resource Locator» য়ে লোকেটৰৰ সলনি ভুল শব্দ লয়।')
ROWS[68] = ('HTML is used to create web pages, marking headings, paragraphs and links with tags.',
 'HTML ৱেব পৃষ্ঠা বনাবলৈ ব্যৱহাৰ হয়, টেগৰে শিৰোনাম, অনুচ্ছেদ আৰু লিংক চিহ্নিত কৰে।',
 'Creating databases is SQL work, compiling C is a compiler job and scanning photographs needs a scanner, so none of them is HTML.',
 'ডাটাবেছ SQL ৰ কাম, চি কম্পাইল কৰা কম্পাইলাৰৰ আৰু ফটো স্কেন কৰা স্কেনাৰৰ।')
ROWS[69] = ('Google Chrome is a web browser because it fetches pages over HTTP and displays them.',
 'গুগল ক্ৰম এটা ৱেব ব্ৰাউজাৰ, কাৰণ ই HTTP ৰ জৰিয়তে পৃষ্ঠা আনি দেখুৱায়।',
 'Word is a word processor, Windows is an operating system and the Linux kernel is the core of an operating system, none of which is a browser.',
 'ৱৰ্ড শব্দ প্ৰচেছৰ, ৱিণ্ড’জ অপাৰেটিং চিষ্টেম আৰু লিনাক্স কাৰ্ণেল চিষ্টেমৰ মূল।')
ROWS[70] = ('Email stands for electronic mail, messages sent from one computer account to another over a network.',
 'ইমেইল ৰ সম্পূৰ্ণ ৰূপ ইলেক্ট্ৰনিক মেইল, অৰ্থাৎ নেটৱৰ্কেৰে এটা একাউণ্টৰ পৰা আনটোলৈ পঠোৱা বাৰ্তা।',
 '«Emergency mail», «Electric mail» and «Engine mail» begin with the wrong word and name no service.',
 '«Emergency mail», «Electric mail» আৰু «Engine mail» য়ে ভুল শব্দেৰে আৰম্ভ হয়।')
ROWS[71] = ('The @ symbol belongs in an email address, separating the user name from the domain name.',
 '@ চিহ্ন ইমেইল ঠিকনাত থাকে, যি ব্যৱহাৰকাৰীৰ নাম আৰু ডমেইন নাম পৃথক কৰে।',
 'A postal address, printer settings and RAM chips have no use for the sign, so none of them is where it belongs.',
 'ডাক ঠিকনা, প্ৰিণ্টাৰৰ ছেটিং আৰু RAM চিপত এই চিহ্নৰ প্ৰয়োজন নাই।')
ROWS[72] = ('Computers work in binary, that is in patterns of 0 and 1, because a circuit has two stable states.',
 'কম্পিউটাৰে বাইনেৰি, অৰ্থাৎ 0 আৰু 1 ৰ আৰ্হিত কাম কৰে, কাৰণ বৰ্তনীৰ দুই স্থিৰ অৱস্থা থাকে।',
 'English and Hindi are human languages and Roman numbers are a writing system, none of which a processor executes.',
 'ইংৰাজী আৰু হিন্দী মানুহৰ ভাষা আৰু ৰোমান অংক লিখন পদ্ধতি।')
ROWS[73] = ('A compiler translates a whole high-level program into machine language before the program is run.',
 'কম্পাইলাৰে গোটেই উচ্চস্তৰীয় প্ৰগ্ৰাম চলোৱাৰ আগতে মেচিন ভাষালৈ অনুবাদ কৰে।',
 'Printing, scanning and connecting to the internet are jobs of a printer, a scanner and a modem, not of a translator.',
 'প্ৰিণ্ট, স্কেন আৰু ইণ্টাৰনেট সংযোগ প্ৰিণ্টাৰ, স্কেনাৰ আৰু মডেমৰ কাম।')
ROWS[74] = ('An interpreter translates and runs the code one line at a time, stopping at the first error it meets.',
 'ইণ্টাৰপ্ৰেটাৰে এশাৰী এশাৰীকৈ কোড অনুবাদ কৰি চলায়, প্ৰথম ভুলতে ৰৈ যায়।',
 'A fan is hardware, an input device feeds data and ROM only stores, so none of them translates code.',
 'ফেন হাৰ্ডৱেৰ, ইনপুট সঁজুলিয়ে তথ্য দিয়ে আৰু ROM এ কেৱল সংৰক্ষণ কৰে।')
ROWS[75] = ('LAN stands for Local Area Network, a network that covers one building or campus.',
 'LAN ৰ সম্পূৰ্ণ ৰূপ লোকেল এৰিয়া নেটৱৰ্ক, যি এটা ভৱন বা কেম্পাছ সামৰি লয়।',
 '«Large Area Network», «Long Area Network» and «Light Area Network» replace local with a word of the wrong meaning.',
 '«Large Area Network», «Long Area Network» আৰু «Light Area Network» য়ে লোকেলৰ সলনি ভুল অৰ্থৰ শব্দ লয়।')
ROWS[76] = ('WAN stands for Wide Area Network, a network spread over cities and countries.',
 'WAN ৰ সম্পূৰ্ণ ৰূপ ৱাইড এৰিয়া নেটৱৰ্ক, যি চহৰ আৰু দেশজুৰি বিয়পা নেটৱৰ্ক।',
 '«Wide Access Node», «Wired Area Network» and «Web Area Network» change network into node or wired, which names no standard.',
 '«Wide Access Node», «Wired Area Network» আৰু «Web Area Network» য়ে নেটৱৰ্কৰ সলনি ভুল শব্দ লয়।')
ROWS[77] = ('MAN stands for Metropolitan Area Network, a network that spans a city and its suburbs.',
 'MAN ৰ সম্পূৰ্ণ ৰূপ মেট্ৰ’পলিটান এৰিয়া নেটৱৰ্ক, যি এখন চহৰ আৰু ইয়াৰ উপকণ্ঠ সামৰি লয়।',
 '«Main Area Network», «Mini Area Network» and «Multiple Area Network» replace metropolitan with main, mini or multiple.',
 '«Main Area Network», «Mini Area Network» আৰু «Multiple Area Network» য়ে মেট্ৰ’পলিটানৰ সলনি ভুল শব্দ লয়।')
ROWS[78] = ('A LAN covers a small office or a single building, which is exactly the size it is designed for.',
 'LAN এটা সৰু কাৰ্যালয় বা এটা ভৱন সামৰি লয়, যি ইয়াৰ বাবে নিৰ্ধাৰিত আকাৰ।',
 'A WAN spans cities, the internet is the largest WAN of all and a satellite link is a WAN medium, so none of them fits one office.',
 'WAN চহৰজুৰি, ইণ্টাৰনেট আটাইতকৈ ডাঙৰ WAN আৰু চেটেলাইট লিংক WAN ৰ মাধ্যম।')
ROWS[79] = ('The internet is a WAN because it joins networks across the whole world.',
 'ইণ্টাৰনেট এটা WAN, কাৰণ ই গোটেই পৃথিৱীৰ নেটৱৰ্ক জুৰি লয়।',
 'A LAN covers one building, a PAN covers a few metres around a person and a printer is a device, so none of them is the internet.',
 'LAN এটা ভৱন, PAN এজন মানুহৰ কাষৰ কেইমিটাৰ আৰু প্ৰিণ্টাৰ এটা সঁজুলি।')

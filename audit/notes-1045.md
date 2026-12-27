# Batch 1045 work notes — national-international-current-affairs (300 q)

Data file NOT yet edited. Gates as at handoff: audit_file 150?/no — `clean 60, failing 240`
(LANG.option_0_untranslated 239, LANG.option_1_untranslated 1), crosscheck A=20, positions PASS.
971 option slots carry Latin text only (212 unique strings).

## Bank shape
300 rows = 80 event triples (Which major event / Where / Who) + 23 international events with a
"When did" and an "In which month" row. Batch number 1045.

## Sources found
- `2026 in India` (en-wiki, 178 KB) carries dated bullets with sub-bullets: the main source for all
  Indian events. Parser: `audit/check1045.py` (`bullets()`), cache `/tmp/2026inIndia.txt`.
- Dedicated pages exist for every 2026 election: Assam / Kerala / Tamil Nadu / West Bengal,
  2026 Brazilian general election, 2026 Israeli legislative election, 2026 Swedish general election,
  2026 Moroccan general election, 2026 Kosovan presidential election, 2026 Estonian presidential
  election, 2026 Zambian general election, 2026 Colombian presidential election, 2026 Peruvian general
  election, 2026 Armenian parliamentary election, 2026 Ethiopian general election,
  2026 Icelandic European Union membership negotiations referendum, 2026 Ankara NATO summit,
  52nd G7 summit, 2026 ASEAN Summits, 2026 Bishkek SCO summit, 2026 Iran war, 2026 European heatwaves,
  2026 Nepal–Tibet floods, Eighty-first session of the United Nations General Assembly,
  2026 United Nations Climate Change Conference (COP31), Mecca Defence Alliance, Nauru.

## Verified correct (page prints the bank's date)
0/3 Assam 9 Apr (2026 Assam LA election, election_date 9 Apr 2026); 3 Kerala 9 Apr;
6 TN 23 Apr; 12 Bihar 14 Apr (Nitish resigns, Choudhary succeeds); 15 Delimitation 17 Apr;
18 Sathankulam 6 Apr (Madurai special court, nine policemen sentenced to death);
21 Telangana cancer notifiable 6 Apr; 24 Suvendu 9 May; 27 Vijay 10 May; 30 Satheesan 14 May;
33 NTA 12 May; 36 CBSE on-screen 13 May; 39 rainstorms UP 96 dead 13 May; 42 Shivakumar 28 May;
45 SC/SIR 27 May; 48 Subramani CDS 31 May (office-holder table); 51 Delhi hotel fire 3 Jun (21 dead);
54 DRDO LRLACM 15 Jun Abdul Kalam Island; 57 Tiruvallur ammonia 21 Jun; 60 Lucknow fire 22 Jun;
63 Dhiraj Seth COAS 30 Jun; 66 VB G RAM G in force 1 Jul; 69 23 operatives 4 Jul; 72 MP Waqf 6 Jul;
75 India-Australia uranium 9 Jul; 78 Assam floods 19 Jul; 81 Sikkim tunnel 20 Jul (25 workers);
87 Pradhan resigns 25 Jul; 90 Sarnath UNESCO 25 Jul; 93 Anti Paper Leak Bill 30 Jul;
96 Births and Deaths Bill 31 Jul (Lok Sabha); 99 Aglawe DG GSI (31 Jul bullet);
102 ISRO launch vehicles 21 Aug; 111 Cyclone Arnab 28 Oct.
International: COP31 9-22 Nov Antalya; MINURSO dissolved 1 Nov 2026; UNGA 81st 8 Sep 2026;
NATO 7-8 Jul (Ankara NATO summit); Israel 27 Oct; Sweden 13 Sep; Morocco 23 Sep; Kosovo 6 Oct;
Estonia 2 Sep; Zambia 13 Aug; Armenia 7 Jun; Ethiopia 1 Jun; Mecca Defence Alliance 7 Aug;
Iran war ceasefire 8 Apr; heatwaves from 22 Jul; Nepal–Tibet floods 26 Aug; Nauru official name
Republic of Naoero.

## Defects found (row numbers)
| rows | defect | evidence |
|---|---|---|
| 9,10,11 | West Bengal "election result" dated 29 April 2026; 29 April is a polling day | WB election page: polling 23 & 29 April, **date of counting of votes 4 May 2026** |
| 135,136,137 | India–New Zealand FTA "signed 27 April 2026" | `2026 in India`: "28 April – The New Zealand–India Free Trade Agreement is signed in New Delhi"; the bank's earlier NZ row said 27 April |
| 69,70,71 | venue "South Block, New Delhi" for the terrorist designation of 23 operatives | the page gives only the country; MHA sits in North Block, so the venue is unsupported |
| 183,184 | Brazil election dated 25 October | page: first round 4 October, second round 25 October — the stem must say second round |
| 223,224 | Colombia 21 June | first round 31 May, second round 21 June |
| 228,229 | Peru 7 June | first round 12-13 April, second round 7 June |
| 105,108,114,117,120,123 | Blue Bond, Pashudhan Bima, 9th ISA Assembly, INS Sahyadri at Yokosuka, India-EU Horizon Europe, NSE bond-index futures | no line on `2026 in India`; need a separate source each |
| 245-249 | Nauru renamed 30 July 2026 | page confirms the name, not the date |
| 263,264 | Islamabad Memorandum 15-17 June | `2026 in Pakistan` does not print it |
| 280-284 | 11th Quad FMM 26 May, New Delhi | not on `2026 in India` |
| 268,269 | 52nd G7 15-17 June, Evian | page exists, date not yet read out |
| 243,244 | Iceland EU referendum 29 August | page exists, date not yet read out |
| 144-146 | 12-13 September New Delhi event (G20?) | not yet read |

## Next steps
1. Finish the date read-out for G7, Iceland, Quad, Islamabad, Nauru, G20 New Delhi and the six
   Indian items above; pick one source line each.
2. Fix the wrong dates (WB 4 May, NZ FTA 28 April, Brazil/Colombia/Peru "second round") in stems,
   option texts and explanations; keep option counts.
3. Translate the 212 unique Latin option strings (971 slots) into Assamese text.
4. Rebuild 300 explanations from the verified line per event.
5. Gates, verified file, ledger, deep scan, AGENTS row; then commit.

## Second pass — dates and winners confirmed (26 Dec 2026)
- West Bengal: counting 4 May 2026 (polling 23 & 29 April) -> rows 9,10,11 stem date must change.
- India–New Zealand FTA signed **28 April 2026** -> row 135 stem date must change (was 27 April).
- Nauru: parliament passed the name change 13 May 2026, the name took effect **3 August 2026**
  -> rows 245-249 (stem, the When key and the month key) must change. Page: `2026 in Nauru`.
- Brazil 25 Oct, Colombia 21 June, Peru 7 June are all **second rounds** -> relabel those events
  "…run-off" in their five rows each (180-184, 220-224, 225-229). Peru's general election poll was
  12-13 April; the 7 June vote was the presidential run-off.
- 52nd G7: 15-17 June 2026, Évian-les-Bains (infobox `date = 15–17 June 2026`) — bank correct.
- Iceland referendum: 29 August 2026, result 52.8% no — bank correct.
- 18th BRICS Summit: 12-13 September 2026, New Delhi — bank correct.
- India-UK CETA: "comes into effect" 15 July 2026 (`2026 in the United Kingdom`) — bank correct.
- Winners: Brazil Lula (after_election), Colombia Espriella (NEC confirmed 24 June), Peru Fujimori,
  Zambia Hichilema, Kosovo Justina Shiroka Pula (81 votes), Estonia Ülle Madise, Armenia Pashinyan
  (64 seats), Ethiopia Abiy Ahmed (438 seats), Morocco Fatima Ezzahra El Mansouri (PAM 97 seats),
  Israel Knesset row stays (Likud 27 seats, Netanyahu before, Eisenkot after).
- Horizon Europe: page says negotiations concluded in 2026, association expected 2027 — supports the
  7 November 2026 conclusion row only loosely.
- Still unsourced: Blue Bond (105), Pashudhan Bima (108), 9th ISA Assembly (114), INS Sahyadri at
  Yokosuka (117), NSE bond-index futures (123), Islamabad Memorandum (263), Quad 11th FMM (280).

## Option translations done
`audit/pp1045/o0.py`, `o1.py`, `o2.py` hold 212 unique Latin option strings -> Assamese
(missing [], extra [], every value carries Assamese script). 971 slots will be filled from this map.

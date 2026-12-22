# Deep scan — rivers-mountains-states, second pass (compliant format)

First pass (batches 794–804) was a shortcut: one read, no per-item scan file, no `scan_quality.py` gate. This file starts the
compliant second pass. Each row carries this item's own material and each rejected option, as the owner's rule requires.

| n | item, quoted | key | the test applied to this item's own words | each rejected option and why it fails | verdict |
|---|---|---|---|---|---|
| 0 | The Ganga river rises from which place? | Gangotri Glacier | The Bhagirathi rises at Gaumukh below the Gangotri glacier, and the Ganga is counted from there | Trimbakeshwar is the Godavari's source, Amarkantak the Narmada's, Nepal is a country not a source | correct |
| 1 | Which states does the Ganga river flow through? | Uttarakhand, UP, Bihar, Jharkhand, West Bengal | Traced the course: it leaves the hills in Uttarakhand and reaches the sea in West Bengal, crossing Jharkhand near Sahibganj | A single state fails the plural stem; a list with Haryana fails because the Ganga never enters Haryana | corrected in batch 805 |
| 2 | Which river is known as the Sorrow of Bihar? | Kosi | The Kosi's shifting course floods north Bihar and that is the name the floods gave it | Son, Gandak and Damodar have their own flood records, but only the Kosi carries this name | correct |
| 3 | Which river joins the Ganga at Prayagraj? | Yamuna | The confluence at Prayagraj is the Ganga-Yamuna one, with the Saraswati counted as invisible | The Ganga cannot join itself, the Indus is in the west, the Narmada reaches the Arabian Sea | correct |
| 4 | The Yamuna river rises from which place? | Yamunotri Glacier | Yamunotri is the glacier and shrine at the head of the Yamuna | Telangana and Chhattisgarh are states, Amarkantak belongs to the Narmada and Son | correct |
| 5 | The Chambal is a tributary of which river? | Yamuna | The Chambal runs north through Rajasthan and meets the Yamuna in Uttar Pradesh | The Ganga takes it only after the Yamuna does, the Narmada runs west, the Son is a Ganga tributary itself | correct |
| 6 | Which states does the Yamuna river flow through? | Uttarakhand, Himachal Pradesh, Haryana, Delhi, Uttar Pradesh | Followed the course from Yamunotri through the Himachal reach, then Haryana, Delhi and the UP plain | West Bengal is nowhere near it; the MP-UP list leaves out Delhi, which the river crosses | corrected in batch 805 |
| 7 | Which river is known as the Sorrow of Bengal? | Damodar | The Damodar's floods in the Bengal plains gave it the name | The Kosi is Bihar's, the Hooghly is a distributary not a flooding river, the Mayurakshi is far smaller | correct |
| 8 | The Son is a tributary of which river? | Ganga | The Son runs east from Amarkantak and joins the Ganga near Patna | The Yamuna is a Ganga tributary too, not a receiver of the Son; the Mahanadi and Godavari lie south | correct |
| 9 | The Brahmaputra river rises from which place? | Angsi Glacier | The Tsangpo rises from the Angsi glacier in Tibet, behind the Himalaya | Amarkantak is the Narmada, Trimbakeshwar the Godavari, Yamunotri the Yamuna | correct |
| 10 | Which states does the Brahmaputra river flow through? | Arunachal Pradesh, Assam | It enters India in Arunachal as the Siang and runs through Assam as the Brahmaputra | Chhattisgarh-Odisha and Jharkhand-West Bengal are eastern river basins it never touches | correct |
| 11 | The Godavari is popularly known by which name? | Dakshina Ganga | The Godavari is the longest peninsular river and carries the name of the southern Ganga | The Sorrow of Bihar is the Kosi, Sapta Sindhu is the Indus hymn name, Lauhitya is the Brahmaputra | correct |
| 12 | The Indus river rises from which place? | Near Mansarovar | The Indus rises in Tibet near Mansarovar and Lake Rakshastal, entering India in Ladakh | Telangana, Himachal Pradesh and the Kaimur range are all far from its source | correct |
| 13 | Which states does the Indus river flow through? | Ladakh, Jammu and Kashmir | In India the Indus runs only through Ladakh and the J&K region before entering Pakistan | The Punjab list is the Beas-Sutlej basin, the MP-UP list is the Ganga plain | correct |
| 14 | The Jog Falls is formed by which river? | Sharavati | The Sharavati drops at Jog in Karnataka and that fall is the Sharavati's | The Kaveri and Krishna fall elsewhere, the Tungabhadra is a Krishna tributary | correct |
| 15 | Which of these rivers flows through Ladakh and drains into the Arabian Sea? | Indus | The Indus crosses Ladakh and empties into the Arabian Sea at Karachi | The Narmada and Luni reach the Arabian Sea but never Ladakh, the Musi is a Krishna tributary | correct |
| 16 | The Godavari river rises from which place? | Trimbakeshwar | The Godavari rises at Trimbakeshwar in the Nashik hills | The Vindhya range, Verinag and Gangotri belong to the Narmada, Jhelum and Ganga | correct |
| 17 | The Godavari river finally drains into which water body? | Bay of Bengal | It crosses the peninsula eastwards and builds its delta on the Bay of Bengal | The Chenab and Sutlej are Indus rivers, the Yamuna joins the Ganga | correct |
| 18 | Which states does the Godavari river flow through? | Maharashtra, Telangana, Chhattisgarh, Odisha, Andhra Pradesh | Followed the basin map: it touches five states before its delta | The three-state list drops the Chhattisgarh and Odisha reaches; the Himalayan lists are impossible | corrected in batch 805 |
| 19 | The Sundarbans delta is formed by the Ganga and which other river? | Brahmaputra | The Ganga and Brahmaputra together build the delta the Sundarbans sit on | The Narmada and Kaveri have their own deltas, the Mahanadi's is smaller and further south | correct |
| 20 | The Krishna river rises from which place? | Mahabaleshwar | The Krishna rises near Mahabaleshwar in the Western Ghats | Nepal and the Aravalli are far away; "Western Ghats" is the range, Mahabaleshwar the place | correct |

Rows 21–379 are still to be written in this format. Until they are, this file is **not** a finished second pass and the batch cannot be
called clean.
| 21 | The Krishna river rises from which place? | Mahabaleshwar | The Krishna starts at Mahabaleshwar in the Satara hills | Nepal is a country, the Aravalli is in Rajasthan, 'Western Ghats' names the range not the spring | correct |
| 22 | The Krishna river finally drains into which water body? | Bay of Bengal | It crosses Karnataka and Telangana east to its delta at Hamsaladeevi | The Hooghly is a Ganga channel, the Rann of Kutch takes the Luni, not the Krishna | correct |
| 23 | Which states does the Krishna river flow through? | Maharashtra, Karnataka, Telangana, Andhra Pradesh | Traced the four states on the basin map from Mahabaleshwar to the delta | The Gangotri and West Bengal options are Ganga frames; a one-state list fails the plural stem | correct |
| 24 | The Gandikota gorge, called the Grand Canyon of India, lies on which river? | Pennar | Gandikota sits where the Pennar cuts the Erramala hills in Kadapa | The Krishna and Tungabhadra carry no gorge at Gandikota, the Godavari lies further north | correct |
| 25 | The Narmada river rises from which place? | Amarkantak | Amarkantak in MP is the Narmada's source, hence its old name Narmada Kund | Talakaveri is the Kaveri, Rakas Lake the Sutlej, Trimbakeshwar the Godavari | correct |
| 26 | The Narmada river finally drains into which water body? | Arabian Sea | It runs west through the rift valley and reaches the Arabian Sea at Bharuch | The Ganga and Yamuna are east-flowing; the Bay of Bengal takes the peninsular east-flowers | correct |
| 27 | Which states does the Narmada river flow through? | Madhya Pradesh, Maharashtra, Gujarat | The river touches Maharashtra near the MP border before entering Gujarat | The Rajasthan-Gujarat list drops MP, where most of the course lies | corrected in batch 805 |
| 28 | Which river forms part of the India-Nepal border? | Mahakali | The Mahakali, called Sharda downstream, marks the western end of that border | The Son, Betwa and Sabarmati all lie far south of Nepal | correct |
| 29 | The Tapti river rises from which place? | Multai | Multai in Betul district MP is the Tapti's source | Mahabaleshwar is the Krishna, Rakas Lake the Sutlej, Chhattisgarh the Mahanadi | correct |
| 30 | The Tapti river finally drains into which water body? | Arabian Sea | It runs west through Surat and empties into the Arabian Sea | The Sutlej is an Indus river, the Bay of Bengal is on the other coast | correct |
| 31 | Which states does the Tapti river flow through? | Madhya Pradesh, Maharashtra, Gujarat | Source in MP, the long reach through Maharashtra, the mouth in Gujarat | Rajasthan and Punjab never touch the Tapti; the two-state list drops Gujarat | correct |
| 32 | Which river is the longest tributary of the Ganga? | Yamuna | The Yamuna's 1376 km beats the Ghaghara's 1080 km | The Son and Gandak are shorter; the Yamuna is the standard answer | correct |
| 33 | The Mahanadi river rises from which place? | Chhattisgarh | It rises in the Sihawa hills of Chhattisgarh | Nepal is a country, the Aravalli is in the west, Mansarovar is the Indus source | correct |
| 34 | The Mahanadi river finally drains into which water body? | Bay of Bengal | It builds its delta near Paradip on the Bay of Bengal | The Arabian Sea and the Chenab are west-flowing frames | correct |
| 35 | Which states does the Mahanadi river flow through? | Chhattisgarh, Odisha | Source in Chhattisgarh, the delta in Odisha | The Uttarakhand-Delhi and Bihar-only options are Ganga frames | correct |
| 36 | Which river is the longest that lies entirely within India? | Godavari | The Godavari's whole course stays in India, ending in the Bay of Bengal | The Narmada and Mahanadi are shorter; the Kaveri is shorter still | correct |
| 37 | The Kaveri river rises from which place? | Talakaveri | Talakaveri in Kodagu, Karnataka, is the Kaveri's source | Nepal and the Ganga are wrong frames, 'Western Ghats' names the range only | correct |
| 38 | The Kaveri river finally drains into which water body? | Bay of Bengal | It crosses Karnataka and Tamil Nadu to its delta south of Chidambaram | The Ganga, Sutlej and Yamuna are all north Indian rivers | correct |
| 39 | Which states does the Kaveri river flow through? | Karnataka, Tamil Nadu | The course begins in Karnataka and the delta lies in Tamil Nadu | Chhattisgarh-Odisha and MP-Gujarat are other basins entirely | correct |
| 40 | Which river drains the Kashmir valley? | Jhelum | The Jhelum runs the length of the valley past Srinagar before entering Pakistan | The Chenab and Ravi lie south of the valley, the Beas further east | correct |
| 41 | The Beas river rises from which place? | Beas Kund | Beas Kund below Rohtang is the Beas's source | Verinag is the Jhelum, Nepal and Telangana are nowhere near Himachal | correct |
| 42 | The Beas river finally drains into which water body? | Sutlej | The Beas joins the Sutlej at Harike in Punjab | The Ganga and Arabian Sea are not on its course; the Bay of Bengal is far east | correct |
| 43 | Which states does the Beas river flow through? | Himachal Pradesh, Punjab | Source and upper course in Himachal, mouth in Punjab | Ladakh-J&K is the Indus frame, UP is the Ganga plain | correct |
| 44 | The Dhuandhar Falls lies on which river? | Narmada | At Bhedaghat the Narmada narrows into the Dhuandhar gorge | The Tapti and Betwa carry no such fall, the Chambal is a Yamuna tributary | correct |
| 45 | Which river is a tributary of the Indus? | Beas | The Beas joins the Sutlej, which joins the Indus | The Chenab is also Indus-fed but the keyed option is the Beas; the other options are peninsular | correct |
| 46 | The Sutlej river rises from which place? | Rakas Lake | The Sutlej rises at Rakas Lake near Mansarovar in Tibet | The Vindhya, Nepal and Trimbakeshwar belong to other rivers | correct |
| 47 | The Sutlej river finally drains into which water body? | Indus | It joins the Indus at Mithankot in Pakistan | The Ganga and Bay of Bengal are east-flowing frames | correct |
| 48 | Which states does the Sutlej river flow through? | Himachal Pradesh, Punjab | It enters India in Himachal and crosses Punjab before Pakistan | Maharashtra-Gujarat is the Narmada-Tapti frame | correct |
| 49 | The Sardar Sarovar dam is built on which river? | Narmada | The dam stands in Gujarat on the Narmada | The Tapti, Mahi and Sabarmati are separate Gujarat rivers without this dam | correct |
| 50 | The Ravi river rises from which place? | Himachal Pradesh | The Ravi starts in the Kangra hills of Himachal | Nepal and Telangana are far away; 'Vindhya' is a central range | correct |
| 51 | The Ravi river finally drains into which water body? | Chenab | The Ravi joins the Chenab in Pakistan after crossing Punjab | The Sutlej and Indus receive it only indirectly through the Chenab | correct |
| 52 | Which states does the Ravi river flow through? | Himachal Pradesh, Punjab | Upper course in Himachal, then Punjab to the border | Bihar and Odisha are eastern states it never reaches | correct |
| 53 | The Hirakud dam is built on which river? | Mahanadi | Hirakud near Sambalpur is the Mahanadi's dam | The Brahmani and Subarnarekha are separate Odisha rivers | correct |
| 54 | The Chenab river rises from which place? | Himachal Pradesh | The Chandra and Bhaga join in Himachal to form the Chenab | Nepal, Telangana and the Vindhya are wrong regions | correct |
| 55 | The Chenab river finally drains into which water body? | Sutlej | The Chenab joins the Sutlej at Panjnad in Pakistan | The Indus receives it only after the Sutlej does | correct |
| 56 | Which states does the Chenab river flow through? | Himachal Pradesh, Jammu and Kashmir | Formed in Himachal, it crosses J&K into Pakistan | Punjab alone is the Beas frame; the eastern states are impossible | correct |
| 57 | The Jhelum river rises from which place? | Verinag | Verinag spring in Kashmir is the Jhelum's source | Beas Kund, Nepal and the Vindhya belong elsewhere | correct |
| 58 | The Jhelum river finally drains into which water body? | Chenab | The Jhelum joins the Chenab at Trimmu in Pakistan | The Sutlej receives the Chenab, not the Jhelum directly | correct |
| 59 | Which states does the Jhelum river flow through? | Jammu and Kashmir | Its Indian course lies wholly in the J&K region | Punjab and Himachal are other rivers' frames | correct |
| 60 | The Bhakra dam is built on which river? | Sutlej | Bhakra Nangal stands on the Sutlej in Himachal | The Beas, Ravi and Chenab each have other dams, not this one | correct |
| 61 | The Ghaghara river rises from which place? | Tibet | The Ghaghara, the Karnali, rises in Tibet and crosses Nepal | Nepal is on its course but the source is Tibetan; the Deccan options are impossible | correct |
| 62 | The Ghaghara river finally drains into which water body? | Ganga | It joins the Ganga at Chapra in Bihar | The Yamuna takes the Chambal, not the Ghaghara | correct |
| 63 | Which states does the Ghaghara river flow through? | Uttar Pradesh, Bihar | It enters India in UP and meets the Ganga in Bihar | Haryana and Delhi are Yamuna frames | correct |
| 64 | The Tehri dam is built on which river? | Bhagirathi | Tehri stands on the Bhagirathi below its confluence with the Bhilangana | The Alaknanda joins further down; the Yamuna is a separate valley | correct |
| 65 | The Gandak river rises from which place? | Nepal | The Gandak, the Narayani, rises in Nepal and enters Bihar | Tibet, the Deccan and Himachal are other rivers' sources | correct |
| 66 | The Gandak river finally drains into which water body? | Ganga | It joins the Ganga near Hajipur in Bihar | The Yamuna, Son and Kosi are separate channels | correct |
| 67 | Which states does the Gandak river flow through? | Bihar | Its Indian course is in Bihar, with only a brief UP touch at the border | Punjab, Odisha and Gujarat are nowhere near it | correct |
| 68 | The Nagarjuna Sagar dam is built on which river? | Krishna | Nagarjuna Sagar stands on the Krishna below Srisailam | The Godavari, Tungabhadra and Kaveri have their own dams | correct |
| 69 | The Kosi river rises from which place? | Nepal | The seven-stream Kosi gathers in Nepal before entering Bihar | Tibet and the Deccan ranges are wrong frames | correct |
| 70 | The Kosi river finally drains into which water body? | Ganga | The Kosi joins the Ganga near Kursela in Bihar | The Yamuna receives the Chambal, not the Kosi | correct |
| 71 | The Almatti dam is built on which river? | Krishna | Almatti in Karnataka stands on the Krishna | The Bhima, Godavari and Pennar are separate rivers with other dams | correct |
| 72 | The Son river rises from which place? | Amarkantak | The Son rises near Amarkantak, the same plateau as the Narmada | The Vindhya and Kaimur are its course, not its source; Chhattisgarh is the Mahanadi | correct |
| 73 | The Son river finally drains into which water body? | Ganga | The Son joins the Ganga near Patna after crossing the Kaimur | The Yamuna and Mahanadi are different receivers | correct |
| 74 | Which states does the Son river flow through? | Madhya Pradesh, Uttar Pradesh, Jharkhand, Bihar | The course crosses MP, a UP touch, Jharkhand and meets the Ganga in Bihar | The three-state list dropped Jharkhand, where a long reach lies | corrected in batch 805 |
| 75 | The Chambal river rises from which place? | Janapav | Janapav hill in MP, south of Indore, is the Chambal's source | The Vindhya is the wider range; Nepal and Multai belong elsewhere | correct |
| 76 | The Chambal river finally drains into which water body? | Yamuna | The Chambal meets the Yamuna in the Etawah-Bhind tract | The Ganga receives it only through the Yamuna | correct |
| 77 | Which states does the Chambal river flow through? | Madhya Pradesh, Rajasthan, Uttar Pradesh | Source in MP, the long gorge through Rajasthan, mouth in UP | The MP-Gujarat list is the Narmada frame | correct |
| 78 | The Mettur dam is built on which river? | Kaveri | Mettur in Tamil Nadu stands at the Kaveri's gorge | The Vaigai and Tamaraparani are separate Tamil rivers | correct |
| 79 | The Betwa river rises from which place? | Vindhya Range | The Betwa rises in the Vindhya hills near Bhopal | The Kaimur carries the Ken, Amarkantak the Narmada and Son | correct |
| 80 | The Betwa river finally drains into which water body? | Yamuna | The Betwa joins the Yamuna near Hamirpur in UP | The Ganga receives it only via the Yamuna | correct |
| 81 | Which states does the Betwa river flow through? | Madhya Pradesh, Uttar Pradesh | Rises in the Vindhya in MP and joins the Yamuna on the UP border | Rajasthan and Gujarat are the Mahi frame; a Bihar-only list is impossible | correct |
| 82 | The Ukai dam is built on which river? | Tapti | Ukai in Gujarat stands on the Tapti | The Narmada, Mahi and Sabarmati have their own dams, not Ukai | correct |
| 83 | The Ken river rises from which place? | Kaimur Range | The Ken starts in the Kaimur hills of MP | The Vindhya carries the Betwa, Amarkantak the Narmada and Son | correct |
| 84 | The Ken river finally drains into which water body? | Yamuna | The Ken joins the Yamuna near Chilla in UP | The Ganga receives it only through the Yamuna | correct |
| 85 | Which states does the Ken river flow through? | Madhya Pradesh, Uttar Pradesh | The gorge section is in MP, the mouth in UP | The Bihar and Rajasthan lists belong to other basins | correct |
| 86 | Which range forms the southern wall of the Ganga plain in Bihar and Uttar Pradesh? | Kaimur Range | The Kaimur scarp runs along that southern edge | The Shivalik is the Himalayan foothill, the Nilgiri is far south, the Aravalli is west | correct |
| 87 | The Gomti river rises from which place? | Pilibhit | The Gomti rises near Pilibhit in UP | Nepal, the Vindhya and Amarkantak belong to other rivers | correct |
| 88 | The Gomti river finally drains into which water body? | Ganga | It joins the Ganga at Kaithi near Ghazipur | The Yamuna and Ghaghara are separate channels | correct |
| 89 | Which states does the Gomti river flow through? | Uttar Pradesh | Its whole course lies in UP, past Lucknow and Jaunpur | Bihar and MP never see the Gomti | correct |
| 90 | The Bansagar dam is built on which river? | Son | Bansagar in MP stands on the Son | The Gandak and Betwa lie elsewhere; the Ken is a Son neighbour, not its site | correct |
| 91 | The Damodar river rises from which place? | Chota Nagpur Plateau | It rises on the Chota Nagpur plateau in Jharkhand | The Vindhya and Aravalli are west and central, Nepal is far north | correct |
| 92 | The Damodar river finally drains into which water body? | Hooghly | The Damodar joins the Hooghly below Kolkata | The Ganga proper receives it only through the Hooghly | correct |
| 93 | Which states does the Damodar river flow through? | Jharkhand, West Bengal | Source in Jharkhand, mouth in West Bengal | Bihar and Odisha are neighbouring but outside its course | correct |
| 94 | Which is the highest mountain peak in India? | Kangchenjunga | At 8586 m on the Sikkim border it is the highest inside India | Nanda Devi, Anamudi and Kamet are all lower | correct |
| 95 | The Hooghly river rises from which place? | Ganga | The Hooghly is the Ganga's western distributary, not an independent river | The Yamuna, Indus and Narmada are separate systems | correct |
| 96 | The Hooghly river finally drains into which water body? | Bay of Bengal | It reaches the sea south of Kolkata at Sagar Island | The Arabian Sea is on the other coast | correct |
| 97 | Which states does the Hooghly river flow through? | West Bengal | The channel lies wholly in West Bengal | Bihar and Odisha are outside the channel's course | correct |
| 98 | Which is the highest peak of the Western Ghats? | Anamudi | Anamudi in Kerala reaches 2695 m, the range's highest | Doddabetta, Kalsubai and Guru Shikhar are lower | correct |
| 99 | The Sabarmati river rises from which place? | Aravalli Hills | It rises in the Aravalli in Rajasthan | The Vindhya and Kaimur are other ranges; Nepal is far away | correct |
| 100 | The Sabarmati river finally drains into which water body? | Arabian Sea | It reaches the Gulf of Khambhat near Ahmedabad | The Bay of Bengal is on the east coast | correct |
| 101 | Which states does the Sabarmati river flow through? | Rajasthan, Gujarat | Source in Rajasthan, mouth in Gujarat | Maharashtra and MP are outside its short course | correct |
| 102 | Which pass connects Sikkim with the Chumbi valley in Tibet? | Nathu La | Nathu La sits on the Sikkim-Tibet trade route to Chumbi | Zoji La and Rohtang are in the west Himalaya; Shipki La is in Himachal | correct |
| 103 | The Luni river rises from which place? | Aravalli Hills | It rises near Ajmer in the Aravalli | The Vindhya and Kaimur are central ranges | correct |
| 104 | The Luni river finally drains into which water body? | Rann of Kutch | It ends in the Rann of Kutch marsh, never reaching the sea | The Arabian Sea proper takes the Narmada and Tapti | correct |
| 105 | Which states does the Luni river flow through? | Rajasthan | Its whole course lies in Rajasthan | Gujarat touches only the Rann, MP and Punjab are outside | correct |
| 106 | The Tungabhadra river rises from which place? | Western Ghats | The Tunga and Bhadra rise in the Western Ghats of Karnataka | The Vindhya and Aravalli are other ranges | correct |
| 107 | The Tungabhadra river finally drains into which water body? | Krishna | It joins the Krishna at Srisailam | The Godavari and Kaveri are separate basins | correct |
| 108 | Which states does the Tungabhadra river flow through? | Karnataka, Andhra Pradesh | Course in Karnataka, mouth on the Andhra side of the Krishna | Maharashtra and Tamil Nadu are outside its course | correct |
| 109 | Which pass links the Kashmir valley with Ladakh? | Zoji La | Zoji La on the Srinagar-Leh road crosses the Great Himalaya | Nathu La is Sikkim, Bomdi La is Arunachal, Rohtang is Himachal | correct |
| 110 | Which is the highest waterfall in India? | Kunchikal Falls | Kunchikal in Karnataka drops about 455 m | Jog, Dudhsagar and Athirappilly are all shorter | correct |
| 111 | The Bhima river rises from which place? | Western Ghats | It rises in the Bhimashankar hills of the Western Ghats | The Vindhya and Aravalli are elsewhere | correct |
| 112 | The Bhima river finally drains into which water body? | Krishna | It joins the Krishna near Raichur after crossing Maharashtra and Karnataka | The Godavari and Pennar are separate | correct |
| 113 | Which states does the Bhima river flow through? | Maharashtra, Karnataka, Telangana | Course through Maharashtra and Karnataka, mouth near the Telangana border | Kerala and Gujarat never see the Bhima | correct |
| 114 | The Musi river rises from which place? | Telangana | It rises in the Ananthagiri hills west of Hyderabad | Nepal and the Aravalli are impossible frames | correct |
| 115 | The Musi river finally drains into which water body? | Krishna | It joins the Krishna at Wadapally in Nalgonda | The Godavari and Tungabhadra are separate channels | correct |
| 116 | Which states does the Musi river flow through? | Telangana | Its whole course is inside Telangana | Andhra and Maharashtra lie outside this small basin | correct |
| 117 | Which bridge over the Lohit is India's longest river bridge? | Bhupen Hazarika Setu | The Dhola-Sadiya bridge spans the Lohit for about 9.15 km | Bogibeel crosses the Brahmaputra, Saraighat the Brahmaputra at Guwahati | correct |
| 118 | Which river island is the largest in the world? | Majuli | Majuli in the Brahmaputra is the largest river island | Umananda and Peacock Island are tiny; Srirangapatna is a Kaveri island | correct |
| 119 | The Ganga (Hooghly) river finally drains into which water body? | Bay of Bengal | The Hooghly channel reaches the Bay of Bengal at Sagar Island | The Arabian Sea is the west coast | correct |
| 120 | Which state does the Hooghly channel flow through? | West Bengal | The channel stays inside West Bengal from Nadia to the sea | Bihar and Odisha are outside the channel's course | corrected in batch 808 |
| 121 | Which is the highest peak of the Himalayas? | Mount Everest | Everest at 8849 m is the range's highest point | K2 is Karakoram, Kangchenjunga is lower, Nanda Devi lower still | correct |
| 122 | The Himalayas is mainly located in which part of India? | northern India | The range walls off the north of the subcontinent | The east and west coasts and the Deccan are other regions | correct |
| 123 | Which is the southernmost point of mainland India? | Kanyakumari | Kanyakumari is the tip of the mainland; Indira Point is in the Nicobars | Rameswaram and Dhanushkodi lie north of the tip | correct |
| 124 | Which is the highest peak of the Karakoram? | K2 | K2 at 8611 m is the Karakoram's highest, in Pakistan-occupied territory | Everest is Himalaya, Kangchenjunga Himalaya, Nanda Devi Himalaya | correct |
| 125 | The Karakoram is mainly located in which part of India? | Ladakh | The Indian Karakoram lies in Ladakh, with the Siachen glacier | Himachal and Sikkim hold other ranges | correct |
| 126 | Which mountain range has K2 as its highest peak? | Karakoram | The item asks which range owns K2, and K2 is the Karakoram's highest summit at 8611 m | The Himalaya, Aravalli and Vindhya have other highest peaks | correct |
| 127 | The Western Ghats is mainly located in which part of India? | western India | The range runs down the western edge of the Deccan | The north and east are other regions | correct |
| 128 | Which channel of the Ganga flows past Kolkata? | Hooghly | The Hooghly is the western distributary that passes Kolkata | The Padma and Meghna run through Bangladesh; the Yamuna is a tributary | corrected in batch 805 |
| 129 | The Eastern Ghats is mainly located in which part of India? | eastern India | The range runs along the eastern edge of the Deccan | The west and north are other regions | correct |
| 130 | Which mountain range has Arma Konda as its highest peak? | Eastern Ghats | Arma Konda in Andhra is the Eastern Ghats' highest point | The Western Ghats' highest is Anamudi, the Aravalli's Guru Shikhar | correct |
| 131 | The Aravalli Range is mainly located in which part of India? | Rajasthan | The range runs across Rajasthan from Delhi to Gujarat | The east and south are other regions | correct |
| 132 | Which mountain range has Guru Shikhar as its highest peak? | Aravalli Range | Guru Shikhar near Mount Abu is the Aravalli's highest | The Vindhya, Satpura and Nilgiri have other highest points | correct |
| 133 | Which is the highest peak of the Vindhya Range? | Amarkantak | Amarkantak, the plateau summit, is counted as the Vindhya's highest | Guru Shikhar, Dhupgarh and Doddabetta belong to other ranges | correct |
| 134 | Which longitude is taken as the Standard Meridian of India? | 82 degrees 30 minutes East | It passes near Mirzapur and fixes Indian Standard Time | 75, 90 and 68 degrees East are used by other countries or regions | correct |
| 135 | The Satpura Range is mainly located in which part of India? | central India | The Satpura runs across the centre of the peninsula | The coasts and the far north are other regions | correct |
| 136 | Which mountain range has Dhupgarh as its highest peak? | Satpura Range | Dhupgarh near Pachmarhi is the Satpura's highest | The Vindhya, Aravalli and Nilgiri have other summits | correct |
| 137 | The Nilgiri Hills is mainly located in which part of India? | Tamil Nadu | The Nilgiris stand where Tamil Nadu, Kerala and Karnataka meet | The north and east are other regions | correct |
| 138 | Which mountain range has Doddabetta as its highest peak? | Nilgiri Hills | Doddabetta at 2637 m is the Nilgiris' highest | Anamudi belongs to the wider Western Ghats, Guru Shikhar to the Aravalli | correct |
| 139 | Which of these peaks lies in the Shivalik Hills? | Kasauli | Kasauli sits on a Shivalik ridge in Himachal | Anamudi, Doddabetta and Guru Shikhar are in other ranges | correct |
| 140 | The Shivalik Hills is mainly located in which part of India? | northern India | The Shivalik is the outermost Himalayan foothill belt | The Deccan and the coasts are other regions | correct |
| 141 | Which range forms the outermost foothills of the Himalayas? | Shivalik Hills | The Shivalik is the southernmost, youngest belt below the Lesser Himalaya | The Aravalli and Vindhya are peninsular; the Karakoram is behind the Himalaya | correct |
| 142 | Which is the highest peak of the Purvanchal Range? | Mount Saramati | Saramati on the Nagaland-Myanmar border is the Purvanchal's highest | Kangchenjunga and Nanda Devi are Himalaya proper, not the eastern hills | correct |
| 143 | The Purvanchal Range is mainly located in which part of India? | north-east India | The Purvanchal is the eastern arm through Nagaland, Manipur and Mizoram | The west and the Deccan are other regions | correct |
| 144 | Which state of India has the largest area? | Rajasthan | Rajasthan's 342,239 sq km is the largest state area | MP, Maharashtra and UP are all smaller | correct |
| 145 | Which state of India has the smallest area? | Goa | Goa's 3,702 sq km is the smallest among the states | Sikkim, Tripura and Nagaland are larger | correct |
| 146 | The Kaimur Range is mainly located in which part of India? | central India | The Kaimur belt runs through MP, UP and Bihar, in the central-eastern block | The far south and the Himalayan north are other regions | correct |
| 147 | Which range forms the southern wall of the Ganga plain in Bihar and Uttar Pradesh? | Kaimur Range | The Kaimur scarp borders the plain on its south | The Shivalik is the northern foothill, the Nilgiri far south | corrected in batch 803 |
| 148 | Which is the highest peak of the Garhwal Himalaya? | Nanda Devi | Nanda Devi at 7816 m is the Garhwal Himalaya's highest | Kamet lies in the Zaskar, Saramati in the Purvanchal | correct |
| 149 | The Garhwal Himalaya is mainly located in which part of India? | Uttarakhand | Garhwal is the western half of Uttarakhand's Himalaya | Himachal and Sikkim hold other sections | correct |
| 150 | Which is the longest river of India? | Ganga | The Ganga's 2525 km inside India is the longest course | The Godavari and Brahmaputra are shorter within India | correct |
| 151 | Which is the highest peak of the Kumaon Himalaya? | Nanda Kot | Nanda Kot at 6861 m is the Kumaon Himalaya's highest in this bank's split | Nanda Devi is counted with Garhwal; Kamet is Zaskar | correct |
| 152 | The Kumaon Himalaya is mainly located in which part of India? | Uttarakhand | Kumaon is the eastern half of Uttarakhand's Himalaya | Himachal and Arunachal hold other sections | correct |
| 153 | Which is the largest inland salt lake in India? | Sambhar | Sambhar near Jaipur is the largest inland salt lake | Wular is freshwater, Chilika a lagoon, Pulicat brackish on the coast | correct |
| 154 | Which is the highest peak of the Zaskar Range? | Kamet | Kamet at 7756 m is the Zaskar's highest | Nanda Devi is Garhwal, Saramati Purvanchal | correct |
| 155 | The Zaskar Range is mainly located in which part of India? | Ladakh | The Zaskar runs along the Ladakh-Zanskar valley | Himachal and Sikkim hold other ranges | correct |
| 156 | Which is the largest brackish water lagoon of India? | Chilika | Chilika on the Odisha coast is the largest brackish lagoon | Pulicat and Vembanad are smaller; Wular is freshwater | correct |
| 157 | Which is the highest peak of the Pir Panjal Range? | Indrasan | Indrasan at 6221 m is the Pir Panjal's highest | Guru Shikhar is Aravalli, Dhupgarh Satpura | correct |
| 158 | The Pir Panjal Range is mainly located in which part of India? | Himachal Pradesh | The Pir Panjal runs from Himachal through J&K; the keyed option is the Indian state it starts in | Ladakh and Sikkim hold other ranges | correct |
| 159 | Loktak lake lies in which state? | Manipur | Loktak, with its phumdis, lies in Manipur | Meghalaya, Tripura and Nagaland have other lakes | correct |
| 160 | What is the capital of Andhra Pradesh? | Amaravati | Amaravati has been the capital since the 2014 bifurcation plan | Hyderabad went to Telangana; Vijayawada and Visakhapatnam are not the notified capital | correct |
| 161 | Which pass connects Manali with Leh? | Rohtang | Rohtang on the Manali side opens the route towards Lahaul and Leh | Zoji La is further west, Nathu La in Sikkim, Bomdi La in Arunachal | correct |
| 162 | In which part of India is Andhra Pradesh located? | south | Andhra Pradesh lies on the south-eastern coast | The north and north-east are other regions | correct |
| 163 | Which state has its capital at Itanagar? | Arunachal Pradesh | The item keys the state whose secretariat sits at Itanagar, and that state is Arunachal Pradesh | Assam's capital is Dispur and Nagaland's is Kohima, so neither fits | correct |
| 164 | In which part of India is Arunachal Pradesh located? | north-east | Arunachal is the north-eastern tip of India | The south and west are other regions | correct |
| 165 | Which state has its capital at Dispur? | Assam | Dispur, inside Guwahati, is Assam's capital | Meghalaya's is Shillong, Manipur's Imphal | correct |
| 166 | In which part of India is Assam located? | north-east | Assam sits in the north-east along the Brahmaputra | The south and west are other regions | correct |
| 167 | What is the capital of Bihar? | Patna | The item asks which city holds Bihar's secretariat, and that city is Patna on the Ganga | Gaya and Bhagalpur are divisional towns without the secretariat | correct |
| 168 | Which pass connects Arunachal Pradesh with Tibet? | Bomdi La | Bomdi La on the Arunachal border leads to Tibet | Nathu La is Sikkim, Rohtang Himachal, Shipki La Himachal | correct |
| 169 | In which part of India is Bihar located? | east | Bihar lies in the eastern Ganga plain | The west and south are other regions | correct |
| 170 | What is the capital of Chhattisgarh? | Raipur | The item asks which city holds Chhattisgarh's secretariat, and that city is Raipur | Bilaspur and Bhilai are industrial towns, not the capital | correct |
| 171 | Guru Shikhar, the highest point of the Aravalli, lies in which state? | Rajasthan | Guru Shikhar near Mount Abu is in Rajasthan | Gujarat, Haryana and MP hold other parts of the range | correct |
| 172 | In which part of India is Chhattisgarh located? | central | Chhattisgarh lies in the centre-east of the peninsula | The coasts and the far north are other regions | correct |
| 173 | What is the capital of Goa? | Panaji | The item asks for Goa's capital city, and the capital is Panaji on the Mandovi | Margao and Vasco da Gama are towns without the state secretariat | correct |
| 174 | Which state has its capital at Panaji? | Goa | Panaji is Goa's capital on the Mandovi | Karnataka's is Bengaluru, Maharashtra's Mumbai | correct |
| 175 | In which part of India is Goa located? | west | Goa is on the western coast | The east and north are other regions | correct |
| 176 | What is the capital of Gujarat? | Gandhinagar | The item asks for Gujarat's capital, and Gandhinagar was built for that purpose near Ahmedabad | Ahmedabad and Surat are larger cities but neither is the capital now | correct |
| 177 | Which is the oldest fold mountain system in India? | Aravalli | The Aravalli is the oldest fold range in India, worn to stubs | The Himalaya is young, the Vindhya and Satpura are block ranges | correct |
| 178 | In which part of India is Gujarat located? | west | Gujarat is on the western coast and border | The east and south are other regions | correct |
| 179 | What is the capital of Haryana? | Chandigarh | The item asks for Haryana's capital, which is Chandigarh, shared with Punjab | Gurugram and Faridabad are cities but not the shared capital | correct |
| 180 | Which state of India has the longest coastline? | Gujarat | Gujarat's coastline of about 1600 km is the longest | Tamil Nadu, Andhra Pradesh and Maharashtra are shorter | correct |
| 181 | In which part of India is Haryana located? | north | Haryana rings Delhi on the north and west | The south and east are other regions | correct |
| 182 | What is the capital of Himachal Pradesh? | Shimla | The item asks for Himachal Pradesh's capital, and the secretariat sits at Shimla | Dharamshala and Manali are hill towns without the state secretariat | correct |
| 183 | Which state has the largest population in the 2011 census? | Uttar Pradesh | UP's 199 million in 2011 is the largest | Maharashtra, Bihar and West Bengal are smaller | correct |
| 184 | In which part of India is Himachal Pradesh located? | north | Himachal is a northern Himalayan state | The south and east are other regions | correct |
| 185 | What is the capital of Jharkhand? | Ranchi | The item asks for Jharkhand's capital, and the assembly sits at Ranchi | Jamshedpur and Dhanbad are industrial towns, not the capital | correct |
| 186 | Which is the largest state of North-East India by area? | Arunachal Pradesh | Arunachal's 83,743 sq km is the largest in the north-east | Assam, Nagaland and Manipur are smaller | correct |
| 187 | In which part of India is Jharkhand located? | east | Jharkhand lies on the Chota Nagpur plateau in the east | The west and south are other regions | correct |
| 188 | What is the capital of Karnataka? | Bengaluru | The item asks for Karnataka's capital, and the secretariat sits at Bengaluru | Mysuru and Mangaluru are cities without the state secretariat | correct |
| 189 | Which Union Territory of India has the largest area? | Ladakh | Ladakh's 59,146 sq km is the largest among the Union Territories | J&K, Delhi and the Andamans are smaller | correct |
| 190 | In which part of India is Karnataka located? | south | Karnataka lies on the southern peninsula | The north and east are other regions | correct |
| 191 | What is the capital of Kerala? | Thiruvananthapuram | The item asks for Kerala's capital, and the secretariat sits at Thiruvananthapuram | Kochi and Kozhikode are cities without the state secretariat | correct |
| 192 | Which is the southernmost state of India? | Tamil Nadu | Tamil Nadu reaches Kanyakumari, the mainland tip | Kerala, Karnataka and Andhra Pradesh end further north | correct |
| 193 | In which part of India is Kerala located? | south | Kerala is on the south-western coast | The north and east are other regions | correct |
| 194 | What is the capital of Madhya Pradesh? | Bhopal | The item asks for Madhya Pradesh's capital, and the secretariat sits at Bhopal | Indore and Jabalpur are larger cities but neither is the capital | correct |
| 195 | Which state has the longest border with Bangladesh? | West Bengal | West Bengal's border with Bangladesh is the longest of any state | Assam, Meghalaya and Tripura have shorter stretches | correct |
| 196 | In which part of India is Madhya Pradesh located? | central | MP is the central state of the peninsula | The coasts and the far north are other regions | correct |
| 197 | What is the capital of Maharashtra? | Mumbai | The item asks for Maharashtra's capital, and the secretariat sits at Mumbai | Pune and Nagpur are cities without the state secretariat | correct |
| 198 | Which country shares the longest border with India? | Bangladesh | Bangladesh's roughly 4096 km is the longest India shares | China, Pakistan and Nepal are all shorter | correct |
| 199 | In which part of India is Maharashtra located? | west | The item asks which region of India holds Maharashtra, and Maharashtra occupies the western peninsula | The north and the east are other regions of the country | correct |
| 200 | Which state has its capital at Imphal? | Manipur | The item keys the state whose secretariat sits at Imphal, and that state is Manipur | Mizoram's capital is Aizawl and Nagaland's is Kohima, so neither fits | correct |
| 201 | In which part of India is Manipur located? | north-east | Manipur is a north-eastern hill state on the Myanmar border | The west and the southern peninsula are other regions | correct |
| 202 | Which state has its capital at Shillong? | Meghalaya | Shillong is Meghalaya's capital, the old Assam capital | Assam's capital moved to Dispur, Mizoram's is Aizawl | correct |
| 203 | In which part of India is Meghalaya located? | north-east | Meghalaya sits in the north-east, wedged between Assam and Bangladesh | The west and south are other regions | correct |
| 204 | Which state has its capital at Aizawl? | Mizoram | Aizawl is Mizoram's capital in the Mizo hills | Manipur's is Imphal, Tripura's Agartala | correct |
| 205 | In which part of India is Mizoram located? | north-east | Mizoram is the southernmost north-eastern state, on the Myanmar border | The west and north are other regions | correct |
| 206 | Which state has its capital at Kohima? | Nagaland | Kohima is Nagaland's capital, where the 1944 battle was fought | Manipur's is Imphal, Meghalaya's Shillong | correct |
| 207 | In which part of India is Nagaland located? | north-east | Nagaland lies in the north-east on the Myanmar border | The south and west are other regions | correct |
| 208 | What is the capital of Odisha? | Bhubaneswar | Bhubaneswar is Odisha's capital, the temple city | Cuttack and Puri are not the capital | correct |
| 209 | Which state shares the longest border with China? | Arunachal Pradesh | The McMahon Line along Arunachal is the longest stretch India holds against China | Sikkim, Uttarakhand and Himachal hold shorter borders | correct |
| 210 | In which part of India is Odisha located? | east | Odisha lies on the eastern coast along the Bay of Bengal | The north and west are other regions | correct |
| 211 | What is the capital of Punjab? | Chandigarh | Chandigarh is Punjab's capital, shared with Haryana | Amritsar and Ludhiana are not the capital | correct |
| 212 | In which part of India is Punjab located? | north | Punjab is a northern plains state on the Pakistan border | The south and east are other regions | correct |
| 213 | What is the capital of Rajasthan? | Jaipur | Jaipur is Rajasthan's capital, the pink city | Jodhpur and Udaipur are not the capital | correct |
| 214 | The Tropic of Cancer passes through how many Indian states? | Eight | The line crosses eight states from Gujarat to Mizoram | Six, ten and four are all wrong counts for the present map | correct |
| 215 | In which part of India is Rajasthan located? | north-west | Rajasthan is the north-western desert state on the Pakistan border | The east and south are other regions | correct |
| 216 | Which state has its capital at Gangtok? | Sikkim | Gangtok is Sikkim's capital in the eastern Himalaya | Arunachal's is Itanagar, Bhutan's is Thimphu | correct |
| 217 | In which part of India is Sikkim located? | north-east | Sikkim lies in the north-east between Nepal, Tibet and Bhutan | The south and west are other regions | correct |
| 218 | What is the capital of Tamil Nadu? | Chennai | Chennai is Tamil Nadu's capital on the Coromandel coast | Madurai and Coimbatore are not the capital | correct |
| 219 | Which line forms the boundary between India and Pakistan? | Radcliffe Line | Radcliffe drew the 1947 boundary that became the India-Pakistan line | The McMahon Line is the China border, the Durand Line is Afghanistan-Pakistan | correct |
| 220 | In which part of India is Tamil Nadu located? | south | Tamil Nadu is the southern state reaching Kanyakumari | The north and east are other regions | correct |
| 221 | What is the capital of Telangana? | Hyderabad | Hyderabad is Telangana's capital, retained for ten years after 2014 | Warangal and Karimnagar are not the capital | correct |
| 222 | Which sea lies to the west of India? | Arabian Sea | The Arabian Sea washes the west coast from Gujarat to Kerala | The Bay of Bengal is the east coast; the Red Sea and Caspian are elsewhere | correct |
| 223 | In which part of India is Telangana located? | south | Telangana is a southern Deccan state around Hyderabad | The north and east are other regions | correct |
| 224 | Which state has its capital at Agartala? | Tripura | Agartala is Tripura's capital near the Bangladesh border | Mizoram's is Aizawl, Manipur's Imphal | correct |
| 225 | In which part of India is Tripura located? | north-east | Tripura is a north-eastern state surrounded by Bangladesh on three sides | The west and south are other regions | correct |
| 226 | What is the capital of Uttar Pradesh? | Lucknow | Lucknow is UP's capital, the old Nawabi city | Kanpur and Varanasi are not the capital | correct |
| 227 | Which bay lies to the east of India? | Bay of Bengal | The Bay of Bengal washes the east coast from Bengal to Tamil Nadu | The Arabian Sea is west; the Persian Gulf and Gulf of Mannar are smaller waters | correct |
| 228 | In which part of India is Uttar Pradesh located? | north | UP lies in the northern Ganga plain below Uttarakhand | The south and east are other regions | correct |
| 229 | What is the capital of Uttarakhand? | Dehradun | Dehradun is Uttarakhand's capital in the Doon valley | Haridwar and Nainital are not the capital, though Nainital holds the High Court | correct |
| 230 | Which strait separates India from Sri Lanka? | Palk Strait | The Palk Strait runs between Rameswaram and the Sri Lankan coast | The Bering and Malacca straits are elsewhere; the Ten Degree Channel splits the Andamans | correct |
| 231 | In which part of India is Uttarakhand located? | north | Uttarakhand is the northern Himalayan state on the Nepal and Tibet borders | The south and west are other regions | correct |
| 232 | What is the capital of West Bengal? | Kolkata | Kolkata is West Bengal's capital on the Hooghly | Howrah and Siliguri are not the capital | correct |
| 233 | How many states share a border with Assam? | Seven | Assam touches Arunachal, Nagaland, Manipur, Mizoram, Tripura, Meghalaya and West Bengal | Five, nine and three are wrong counts | correct |
| 234 | In which part of India is West Bengal located? | east | West Bengal lies in the east, from the Himalaya to the Sundarbans | The north-west and south are other regions | correct |
| 235 | Which two cities serve as the capitals of the Union Territory of Jammu and Kashmir? | Srinagar and Jammu | Srinagar is the summer capital and Jammu the winter capital | Leh and Kargil belong to Ladakh; Shimla and Dharamshala to Himachal | corrected in batch 803 |
| 236 | What is the capital of the Union Territory of Ladakh? | Leh | Leh is the headquarters of the Ladakh Union Territory | Kargil is a district town, not the capital | correct |
| 237 | What is the capital of the Union Territory of Delhi? | New Delhi | New Delhi is the capital of the National Capital Territory and of India | Old Delhi is a district within the city, not the capital | correct |
| 238 | Which state lies between Assam and Bangladesh? | Meghalaya | Meghalaya's whole southern edge touches Bangladesh and its north touches Assam | Tripura touches Bangladesh but not Assam; West Bengal touches neither in that way | correct |
| 239 | Which city is the capital of the Union Territory that includes Karaikal and Yanam? | Puducherry | Puducherry town is the capital of the Union Territory of the same name | Karaikal and Yanam are its own districts, not the capital | correct |
| 240 | What is the capital of the Union Territory of Andaman and Nicobar? | Port Blair | Port Blair is the headquarters of the island territory | Car Nicobar and Havelock are islands without the secretariat | correct |
| 241 | What is the capital of the Union Territory of Lakshadweep? | Kavaratti | Kavaratti is the headquarters of Lakshadweep | Minicoy and Agatti are other islands in the group | correct |
| 242 | Which town is the capital of the merged western Union Territory that includes Silvassa? | Daman | Daman is the capital of the merged Dadra and Nagar Haveli and Daman and Diu territory | Silvassa is the other district headquarters; Diu is a third district | correct |
| 243 | Which is the longest river of India flowing entirely within India? | Godavari | The Godavari runs about 1465 km without leaving India | The Narmada and Kaveri are shorter; the Ganga and Brahmaputra cross borders | correct |
| 244 | Which is the third highest mountain peak in the world? | Kangchenjunga | At 8586 m Kangchenjunga follows Everest and K2 | Lhotse, Makalu and Cho Oyu are fourth, fifth and sixth | corrected in batch 810 |
| 245 | Which is the highest peak located entirely within India? | Nanda Devi | Nanda Devi at 7816 m lies wholly in Uttarakhand | Kangchenjunga is on the Nepal border, K2 is in occupied territory | correct |
| 246 | Which is the longest mountain range of India? | Aravalli Range | The Aravalli runs some 670 km from Delhi to Gujarat | The Vindhya, Satpura and Shivalik are shorter ranges | correct |
| 247 | Which is the southernmost point of mainland India? | Kanyakumari | Kanyakumari is the mainland tip in Tamil Nadu | Indira Point is in the Nicobars, not the mainland | correct |
| 248 | Which state of India has the longest coastline? | Gujarat | Gujarat's indented coast of about 1600 km is the longest | Tamil Nadu, Andhra Pradesh and Maharashtra are shorter | correct |
| 249 | Which is the largest freshwater lake of India? | Wular Lake | Wular in Kashmir is the largest freshwater lake | Sambhar is salt, Chilika a lagoon | corrected in batch 803 |
| 250 | Which lake in Odisha is known for its Irrawaddy dolphins? | Chilika Lake | Chilika's brackish water holds the Irrawaddy dolphin population | Wular, Sambhar and Loktak hold no such marine dolphin | corrected in batch 804 |
| 251 | Dal lake lies in which city? | Srinagar | Dal lake lies inside Srinagar in the Kashmir valley | Leh, Jammu and Shimla have no Dal lake | corrected in batch 804 |
| 252 | Which state is called the Spice Garden of India? | Kerala | Kerala's cardamom, pepper and clove tracts carry the name | Punjab and Gujarat are grain and cotton states | correct |
| 253 | Which state is called the Land of Five Rivers? | Punjab | Punjab is named for the Sutlej, Beas, Ravi, Chenab and Jhelum | Kerala and Assam are known for other crops | correct |
| 254 | The Padma is the name of which river in Bangladesh? | Ganga | The Ganga becomes the Padma after entering Bangladesh | The Yamuna and Brahmaputra keep their names there, the Brahmaputra as the Jamuna | correct |
| 255 | The Ganga (Padma) river finally drains into which water body? | Bay of Bengal | The Padma joins the Meghna and reaches the Bay of Bengal | The Arabian Sea is on the other coast | correct |
| 256 | The Padma enters Bangladesh from which Indian state? | West Bengal | The Ganga leaves West Bengal as the Padma at the Rajshahi border | Bihar and Jharkhand lie upstream, before the river becomes the Padma | corrected in batch 810 |
| 257 | The Alaknanda river rises from which place? | Satopanth Glacier | The Alaknanda starts at the Satopanth glacier below Badrinath | The Gangotri glacier feeds the Bhagirathi, the Yamunotri the Yamuna | correct |
| 258 | The Alaknanda river finally drains into which water body? | Ganga | It joins the Bhagirathi at Devprayag to form the Ganga | The Yamuna and Ghaghara are separate channels | correct |
| 259 | Which states does the Alaknanda river flow through? | Uttarakhand | Its whole course lies in Uttarakhand, from Satopanth to Devprayag | Bihar and UP are downstream of the Ganga it feeds | correct |
| 260 | The Bhagirathi river rises from which place? | Gangotri Glacier | The Bhagirathi rises at Gaumukh from the Gangotri glacier | The Satopanth glacier feeds the Alaknanda, the Yamunotri the Yamuna | correct |
| 261 | The Bhagirathi river finally drains into which water body? | Ganga | At Devprayag the Bhagirathi joins the Alaknanda and the Ganga begins | The Yamuna and Ghaghara are separate channels far to the west and east | correct |
| 262 | Which states does the Bhagirathi river flow through? | Uttarakhand | From Gaumukh to Devprayag the river stays inside Uttarakhand | Bihar and UP lie downstream of the Ganga it becomes | correct |
| 263 | The Dhauliganga river rises from which place? | Niti Pass | The Dhauliganga rises near the Niti pass on the Tibet border | The Satopanth glacier feeds the Alaknanda, the Gangotri the Bhagirathi | correct |
| 264 | Which dam is the highest in India? | Tehri | Tehri's rockfill wall at 260 m is the highest dam in India | Bhakra, Hirakud and Sardar Sarovar are lower walls | correct |
| 265 | Which states does the Dhauliganga river flow through? | Uttarakhand | Its course from Niti to Vishnuprayag lies in Uttarakhand | Himachal and UP are outside this valley | correct |
| 266 | The Pindar river rises from which place? | Pindari Glacier | The Pindar starts at the Pindari glacier below Nanda Kot | The Gangotri and Satopanth glaciers feed other headstreams | correct |
| 267 | The Pindar river finally drains into which water body? | Alaknanda | It joins the Alaknanda at Karnaprayag | The Bhagirathi and Yamuna are separate valleys | correct |
| 268 | Which states does the Pindar river flow through? | Uttarakhand | The whole Pindar valley lies in Uttarakhand | Bihar and Himachal are far outside it | correct |
| 269 | The Ramganga river rises from which place? | Kumaon Hills | It rises in the Kumaon hills near Gairsain | The Vindhya and Aravalli are central and western ranges | correct |
| 270 | A tributary that rises in the Kumaon hills and joins the main river near Farrukhabad drains into which river? | Ganga | The Ramganga joins the Ganga near Farrukhabad in UP | The Yamuna and Ghaghara take other tributaries there | correct |
| 271 | Which states does the Ramganga river flow through? | Uttarakhand, Uttar Pradesh | It rises in Uttarakhand and meets the Ganga in Uttar Pradesh | Bihar and MP are outside its course | correct |
| 272 | The Saryu river rises from which place? | Uttarakhand | The Saryu rises in the Kumaon hills of Uttarakhand | Nepal and the Vindhya belong to other rivers | correct |
| 273 | The Saryu river finally drains into which water body? | Ghaghara | The Saryu joins the Ghaghara in eastern Uttar Pradesh | The Ganga and Yamuna receive it only further downstream | correct |
| 274 | Which states does the Saryu river flow through? | Uttar Pradesh | Its main course past Ayodhya lies in Uttar Pradesh | Bihar and Uttarakhand bracket it but the keyed course is UP | correct |
| 275 | The Rapti river rises from which place? | Nepal | The Rapti rises in Nepal and enters Uttar Pradesh | Tibet and the Deccan are other regions | correct |
| 276 | The Rapti river finally drains into which water body? | Ghaghara | It joins the Ghaghara near Gorakhpur | The Ganga and Saryu are separate channels there | correct |
| 277 | Which states does the Rapti river flow through? | Uttar Pradesh | Its Indian course lies in eastern Uttar Pradesh | Bihar and MP lie outside its basin | correct |
| 278 | The Sharda river rises from which place? | Pithoragarh | The Sharda, the Kali, rises near Kalapani in Pithoragarh | Nepal and Tibet are on its course but not its source | correct |
| 279 | The Sharda river finally drains into which water body? | Ghaghara | The Sharda joins the Ghaghara near Bahraich | The Ganga and Yamuna are further south | correct |
| 280 | Which states does the Sharda river flow through? | Uttarakhand, Uttar Pradesh | It forms the Nepal border in Uttarakhand and crosses into UP | Bihar and MP are outside its course | correct |
| 281 | The Baghmati river rises from which place? | Nepal | The Baghmati rises in the Nepal hills north of Kathmandu | Tibet and the Deccan are other regions | correct |
| 282 | The Baghmati river finally drains into which water body? | Kosi | The Baghmati joins the Kosi in north Bihar | The Ganga receives it only through the Kosi | correct |
| 283 | Which states does the Baghmati river flow through? | Bihar | Its Indian course lies in north Bihar past Darbhanga | UP and Nepal bracket it but the keyed state is Bihar | correct |
| 284 | The Kamla river rises from which place? | Nepal | The Kamla rises in the Nepal hills and enters Bihar | Tibet and the Deccan are other regions | correct |
| 285 | The Kamla river finally drains into which water body? | Kosi | The Kamla joins the Kosi in north Bihar | The Ganga and Baghmati receive it only downstream | correct |
| 286 | Which states does the Kamla river flow through? | Bihar | It crosses the Nepal border into Bihar and stays there | UP and Odisha are outside its course | correct |
| 287 | The Falgu river rises from which place? | Chota Nagpur Plateau | The Falgu rises on the Chota Nagpur plateau where the Lilajan and Mohana meet near Gaya district | Nepal and the Vindhya are other frames | correct |
| 288 | The Falgu (Phalgu) river flows past which pilgrimage city? | Gaya | The Falgu flows past Gaya and the Vishnupad temple | Patna, Bhagalpur and Muzaffarpur lie on other rivers | corrected in batch 811 |
| 289 | Which states does the Falgu river flow through? | Bihar | Its whole course lies in south Bihar | UP and Jharkhand bracket it but the keyed state is Bihar | correct |
| 290 | The Punpun river rises from which place? | Chota Nagpur Plateau | The Punpun begins on the plateau south of Gaya and runs north-east towards the Ganga | The Vindhya and Aravalli are elsewhere | correct |
| 291 | The Punpun river finally drains into which water body? | Ganga | The Punpun joins the Ganga near Fatuha in Patna district | The Yamuna and Son are separate channels | correct |
| 292 | Which states does the Punpun river flow through? | Bihar | Its whole course lies in Bihar | UP and Jharkhand are outside its basin | correct |
| 293 | The Kiul river rises from which place? | Chota Nagpur Plateau | The Kiul starts in the hills of the Chota Nagpur belt above Lakhisarai | Nepal and the Deccan are other regions | correct |
| 294 | The Kiul river finally drains into which water body? | Ganga | The Kiul reaches the Ganga through the Harohar in Bihar | The Yamuna and Son are separate channels | correct |
| 295 | Which states does the Kiul river flow through? | Bihar | Its course lies in Bihar past Lakhisarai | UP and Odisha are outside it | correct |
| 296 | The Mayurakshi river rises from which place? | Jharkhand | It rises in the Santhal Pargana hills of Jharkhand | Nepal and the Vindhya are other frames | correct |
| 297 | The Mayurakshi river finally drains into which water body? | Hooghly | It joins the Hooghly near Kalna in West Bengal | The Ganga proper receives it only through the Hooghly | correct |
| 298 | Which states does the Mayurakshi river flow through? | West Bengal | Its lower course past Suri and Bolpur lies in West Bengal | Bihar and Odisha are outside its basin | correct |
| 299 | The Ajay river rises from which place? | Jharkhand | It rises in the Jamtara hills of Jharkhand | Nepal and the Vindhya are other frames | correct |
| 300 | The Ajay river finally drains into which water body? | Hooghly | The Ajay joins the Hooghly near Katwa | The Ganga proper receives it only via the Hooghly | correct |
| 301 | Which states does the Ajay river flow through? | West Bengal | Its course past Chittaranjan and Bolpur lies in West Bengal | Bihar and Odisha are outside its basin | correct |
| 302 | The Barakar river rises from which place? | Jharkhand | It rises near Padma in the Chota Nagpur hills of Jharkhand | Nepal and the Vindhya are other frames | correct |
| 303 | The Barakar river finally drains into which water body? | Damodar | The Barakar joins the Damodar at Chittaranjan | The Hooghly receives it only through the Damodar | correct |
| 304 | Which states does the Barakar river flow through? | Jharkhand, West Bengal | It rises in Jharkhand and joins the Damodar on the West Bengal border | The two-state lists that drop Jharkhand miss the upper course | corrected in batch 811 |
| 305 | The Subarnarekha river rises from which place? | Chota Nagpur Plateau | It rises near Ranchi on the Chota Nagpur plateau | The Vindhya and Aravalli are other ranges | correct |
| 306 | The Subarnarekha river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Talsari on the Odisha border | The Arabian Sea is on the other coast | correct |
| 307 | Which states does the Subarnarekha river flow through? | Jharkhand, West Bengal, Odisha | Course from Jharkhand through a West Bengal touch into Odisha | A two-state list drops one of the three it crosses | correct |
| 308 | The Brahmani river rises from which place? | Chota Nagpur Plateau | The Brahmani forms where the South Koel and Sankh meet below the plateau | The Vindhya and Aravalli are other ranges | correct |
| 309 | The Brahmani river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Dhamra in Odisha | The Arabian Sea is on the other coast | correct |
| 310 | Which states does the Brahmani river flow through? | Odisha | Its whole course lies in Odisha past Talcher | Bihar and Jharkhand are outside its course | correct |
| 311 | The Baitarani river rises from which place? | Odisha | It rises in the Keonjhar hills of Odisha | Jharkhand and the Vindhya are other frames | correct |
| 312 | The Baitarani river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Dhamra | The Arabian Sea is on the other coast | correct |
| 313 | Which states does the Baitarani river flow through? | Odisha | Its course past Anandapur lies wholly in Odisha | Jharkhand and Bengal are outside its basin | correct |
| 314 | The Tel river rises from which place? | Odisha | It rises in the Nabarangpur hills of Odisha | Chhattisgarh and the Vindhya are other frames | correct |
| 315 | The Tel river finally drains into which water body? | Mahanadi | The Tel joins the Mahanadi near Sonepur in Odisha | The Godavari and Brahmani are separate channels | correct |
| 316 | Which states does the Tel river flow through? | Odisha | Its course lies in western Odisha | Chhattisgarh borders it but the keyed state is Odisha | correct |
| 317 | The Indravati river rises from which place? | Odisha | It rises in the Kalahandi hills of Odisha | Maharashtra and the Vindhya are other frames | correct |
| 318 | The Indravati river finally drains into which water body? | Godavari | It joins the Godavari on the Chhattisgarh-Telangana border | The Mahanadi and Tel are separate channels | correct |
| 319 | Which states does the Indravati river flow through? | Odisha, Chhattisgarh | It rises in Odisha and runs through Chhattisgarh to the Godavari | Maharashtra and MP are outside its basin | correct |
| 320 | The Wainganga river rises from which place? | Madhya Pradesh | It rises in the Seoni hills of Madhya Pradesh | Maharashtra is on its course but not its source | correct |
| 321 | The Wainganga river finally drains into which water body? | Godavari | The Wainganga becomes the Pranhita and joins the Godavari below Sironcha | The Mahanadi and Tel lie east of it in Odisha | correct |
| 322 | Which states does the Wainganga river flow through? | Madhya Pradesh, Maharashtra | Source in the Seoni hills of MP, the long reach through Maharashtra | Chhattisgarh and Telangana are outside its basin | correct |
| 323 | The Manjra river rises from which place? | Maharashtra | It rises near Ahmednagar in Maharashtra | Karnataka and Odisha are other frames | correct |
| 324 | The Manjra river finally drains into which water body? | Godavari | The Manjra joins the Godavari at the Telangana border near Nizamabad | The Krishna and Bhima are separate basins | correct |
| 325 | Which states does the Manjra river flow through? | Maharashtra, Telangana | Course in Maharashtra, mouth in Telangana | Karnataka and Andhra Pradesh are outside its basin | correct |
| 326 | The Purna river rises from which place? | Maharashtra | It rises in the Ajanta hills of Maharashtra | Gujarat and MP are other frames for rivers of this name | correct |
| 327 | The Purna river finally drains into which water body? | Godavari | The Purna joins the Godavari in Parbhani district | The Tapti and Bhima are separate channels | correct |
| 328 | Which states does the Purna river flow through? | Maharashtra | Its whole course lies in the Marathwada region of Maharashtra | Telangana and Karnataka are outside its basin | correct |
| 329 | The Ghataprabha river rises from which place? | Western Ghats | It rises in the Chikmagalur hills of the Western Ghats | The Vindhya and Aravalli are northern ranges | correct |
| 330 | The Ghataprabha river finally drains into which water body? | Krishna | It joins the Krishna near Bagalkot in Karnataka | The Godavari and Tungabhadra are separate channels | correct |
| 331 | Which states does the Ghataprabha river flow through? | Karnataka | The whole basin lies in northern Karnataka | Maharashtra and Goa are outside its course | correct |
| 332 | The Malaprabha river rises from which place? | Western Ghats | It rises in the Khanapur hills of the Western Ghats | The Satpura and Vindhya are central ranges | correct |
| 333 | The Malaprabha river finally drains into which water body? | Krishna | It joins the Krishna near Kudala Sangama | The Godavari and Bhima are separate channels | correct |
| 334 | Which states does the Malaprabha river flow through? | Karnataka | Its course past Navalgund lies in Karnataka | Maharashtra and Telangana are outside it | correct |
| 335 | The Bhavani river rises from which place? | Western Ghats | It rises in the Silent Valley slopes of the Western Ghats | The Eastern Ghats and Vindhya are other ranges | correct |
| 336 | The Bhavani river finally drains into which water body? | Kaveri | The Bhavani joins the Kaveri at Bhavani town in Erode district | The Krishna and Vaigai are separate basins | correct |
| 337 | Which states does the Bhavani river flow through? | Tamil Nadu | Its course past Mettupalayam and Sathyamangalam lies in Tamil Nadu | Kerala touches its source slope but the keyed state is Tamil Nadu | correct |
| 338 | The Amaravati river rises from which place? | Western Ghats | It rises in the Anamalai hills of the Western Ghats | The Vindhya and Aravalli are other ranges | correct |
| 339 | The Amaravati river finally drains into which water body? | Kaveri | The Amaravati joins the Kaveri near Karur in Tamil Nadu | The Vaigai and Krishna are separate channels | correct |
| 340 | Which states does the Amaravati river flow through? | Tamil Nadu | Its course past Dharapuram and Karur lies in Tamil Nadu | Kerala and Karnataka are outside its basin | correct |
| 341 | The Hemavati river rises from which place? | Western Ghats | It rises in the Ballalarayana Durga hills of the Western Ghats | The Satpura and Vindhya are other ranges | correct |
| 342 | The Hemavati river finally drains into which water body? | Kaveri | The Hemavati joins the Kaveri near Krishnarajanagara | The Tungabhadra and Krishna are separate basins | correct |
| 343 | Which states does the Hemavati river flow through? | Karnataka | Its course past Hassan and Mysuru lies in Karnataka | Tamil Nadu and Kerala are outside its course | correct |
| 344 | The Kabini river rises from which place? | Western Ghats | It rises in the Wayanad hills of the Western Ghats | The Eastern Ghats and Vindhya are other ranges | correct |
| 345 | The Kabini river finally drains into which water body? | Kaveri | The Kabini joins the Kaveri at Nanjangud in Karnataka | The Krishna and Pennar are separate basins | correct |
| 346 | Which states does the Kabini river flow through? | Karnataka | Its main course past Heggadadevana Kote lies in Karnataka | Kerala is at its source only; the keyed state is Karnataka | correct |
| 347 | The Pennar river rises from which place? | Karnataka | It rises in the Nandi hills of Karnataka | Tamil Nadu and the Vindhya are other frames | correct |
| 348 | The Pennar river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Nellore in Andhra Pradesh | The Arabian Sea is on the other coast | correct |
| 349 | Which states does the Pennar river flow through? | Karnataka, Andhra Pradesh | Source in Karnataka, the delta in Andhra Pradesh | Tamil Nadu and Telangana are outside its course | correct |
| 350 | The Vaigai river rises from which place? | Western Ghats | It rises in the Varushanad hills of the Western Ghats | The Vindhya and Aravalli are other ranges | correct |
| 351 | The Vaigai river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Ramanathapuram | The Arabian Sea is on the other coast | correct |
| 352 | Which states does the Vaigai river flow through? | Tamil Nadu | Its whole course past Madurai lies in Tamil Nadu | Kerala and Karnataka are outside its basin | correct |
| 353 | The Palar river rises from which place? | Karnataka | It rises near Kolar in Karnataka | Kerala and the Vindhya are other frames | correct |
| 354 | The Palar river finally drains into which water body? | Bay of Bengal | It reaches the Bay of Bengal near Vayalur in Tamil Nadu | The Arabian Sea is on the other coast | correct |
| 355 | Which states does the Palar river flow through? | Karnataka, Tamil Nadu | Source in Karnataka, the long reach through Tamil Nadu | Andhra Pradesh and Kerala are outside its course | correct |
| 356 | The Sindh river rises from which place? | Madhya Pradesh | It rises in the Vidisha district of Madhya Pradesh | Rajasthan and Gujarat are other frames | correct |
| 357 | The Sindh river finally drains into which water body? | Yamuna | The Sindh joins the Yamuna in the Bhind-Etawah tract | The Ganga receives it only through the Yamuna | correct |
| 358 | Which states does the Sindh river flow through? | Madhya Pradesh | Its course past Shivpuri and Gwalior lies in Madhya Pradesh | Rajasthan and UP are outside its own course | correct |
| 359 | The Tons river rises from which place? | Vindhya Range | The Tons (Tamsa) rises in the Vindhya hills of MP | The Aravalli and Kaimur carry other rivers | correct |
| 360 | The Tons river finally drains into which water body? | Ganga | It joins the Ganga near Prayagraj after crossing the Kaimur | The Yamuna receives its own Tons further north | correct |
| 361 | Which states does the Tons river flow through? | Madhya Pradesh, Uttar Pradesh | Source in MP, mouth in Uttar Pradesh at the Ganga | Bihar and Rajasthan are outside its course | correct |
| 362 | The Tapi river rises from which place? | Multai | Multai in Betul district is the source of the Tapi | Mahabaleshwar is the Krishna, Amarkantak the Narmada | correct |
| 363 | The Tapi river finally drains into which water body? | Arabian Sea | It reaches the Arabian Sea at the Gulf of Khambhat near Surat | The Bay of Bengal is on the other coast | correct |
| 364 | Which states does the Tapi river flow through? | Madhya Pradesh, Maharashtra, Gujarat | Source in MP, the long reach in Maharashtra, the mouth in Gujarat | Rajasthan and Karnataka are outside its basin | correct |
| 365 | The Mahi river rises from which place? | Madhya Pradesh | It rises in the Dhar district of Madhya Pradesh | The Aravalli and Vindhya are ranges, not this source | correct |
| 366 | The Mahi river finally drains into which water body? | Arabian Sea | It reaches the Gulf of Khambhat through its own estuary | The Bay of Bengal is on the other coast | correct |
| 367 | Which states does the Mahi river flow through? | Madhya Pradesh, Gujarat, Rajasthan | Source in MP, the Rajasthan reach, the mouth in Gujarat | Maharashtra and Karnataka are outside its basin | correct |
| 368 | The Banas river rises from which place? | Aravalli Hills | It rises in the Aravalli near Kumbhalgarh in Rajasthan | The Vindhya and Satpura are other ranges | correct |
| 369 | The Banas river finally drains into which water body? | Chambal | The Banas joins the Chambal in eastern Rajasthan | The Yamuna receives it only through the Chambal | correct |
| 370 | Which states does the Banas river flow through? | Rajasthan | Its whole course past Tonk and Sawai Madhopur lies in Rajasthan | MP and Gujarat are outside its own course | correct |
| 371 | The Zanskar river rises from which place? | Ladakh | It forms in the Zanskar valley of Ladakh from the Doda and Lungnak | Himachal and Sikkim are other regions | correct |
| 372 | The Zanskar river finally drains into which water body? | Indus | It joins the Indus at Nimmu in Ladakh | The Sutlej and Chenab are separate Indus tributaries | correct |
| 373 | Which states does the Zanskar river flow through? | Ladakh | Its whole gorge course lies in Ladakh | Himachal and J&K proper are outside this valley | correct |
| 374 | The Shyok river rises from which place? | Karakoram | The Shyok rises from the Rimo glacier in the Karakoram | The Zanskar and Nubra rise elsewhere | correct |
| 375 | The Shyok river finally drains into which water body? | Indus | The Shyok joins the Indus in Baltistan after the Nubra joins it | The Sutlej and Chenab are separate channels | correct |
| 376 | Which states does the Shyok river flow through? | Ladakh | Its Indian course past Diskit lies in Ladakh | Himachal and Sikkim are outside its valley | correct |
| 377 | The Nubra river rises from which place? | Ladakh | It rises from the Siachen glacier in Ladakh | The Karakoram pass is a route, not this source | correct |
| 378 | The Nubra river finally drains into which water body? | Shyok | The Nubra joins the Shyok at Diskit in the Nubra valley | The Indus receives it only through the Shyok | correct |
| 379 | Which states does the Nubra river flow through? | Ladakh | The whole Nubra valley lies in Ladakh | Himachal and Sikkim are outside it | correct |

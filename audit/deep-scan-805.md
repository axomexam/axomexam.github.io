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

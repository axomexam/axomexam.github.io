# R55 backlog: the 104 open claims

Date: 2026-12-29. Scope: every claim parked as `unverified` in `audit/verified-*.json` that carried no verdict.

## Why it was open

`audit/unverified_check.py` crashed on the 23 sheets that are bare lists of per-question rows
(`'list' object has no attribute 'get'`), so the gate never ran and 104 claims sat unnoticed. The crash is
fixed; the same fix covers the `--show` branch.

## Result

| Verdict | Claims |
|---|---:|
| dropped_from_key | 48 |
| attributed | 43 |
| confirmed | 9 |
| contested | 3 |
| corrected | 1 |
| already closed before this pass | 101 |
| **total parked** | **205** |
| **open now** | **0** |

`python3 audit/unverified_check.py` -> `RESULT: PASS - every parked claim carries a verdict.`

## The nine confirmations (quoted pages)

| Sheet | Claim | Source |
|---|---|---|
| assam-history-set-13 Q10 | Buranji means ancient writings | Buranji: "Buranjis (বুৰঞ্জী; Ahom language: ancient writings)" |
| assam-history-set-14 Q20 | Ram Singh left Bengal | Ram Singh I: "After the Battle of Saraighat, he retired to Rangamati and left Bengal and returned to the Mughal court in 1676." |
| assam-history-set-16 Q24 | Lachit born 24 November 1622 | Lachit Borphukan infobox: birth_date 1622-11-24 |
| mountbatten Q38 | Linlithgow viceroy at Lahore 1940 | "He served as Governor-General and Viceroy of India from 1936 to 1943." |
| national-parks Q1 | Assam third in national parks | List of national parks of India: MP 11, A&N 9, Assam 8 |
| panchayati Q9 | Eleventh Schedule, 29 subjects | Panchayati raj in India: "those 29 subjects listed in the Eleventh Schedule" |
| panchayati Q16 | Twelfth Schedule, 18 subjects | Municipal governance in India: "an illustrative list of eighteen functions" |
| panchayati Q14 | three urban bodies | "After the 74th Amendment was enacted there are only three categories of urban local bodies" |
| varman Q39 | Bhaskaravarman last Varman ruler | "was king of Kamarupa and the last ruler of the Varman dynasty" |

## The three contested rows

- mountbatten Q69: the file keeps about 562 (political department); the Princely state article says 565. Options are 562 / 120 / 1,200 / 12, so no second option is defensible.
- national-parks Q33: Nameri. The infobox gives 1978 for the sanctuary; the national park notification is 1998. The explanation names both dates, and no option offers 1978.
- nationalism Q42: Young India. The article credits the periodical to Gandhi from 1919 and the 1916 book to Lajpat Rai. The explanation now separates the founder (Lajpat Rai, 1919) from the publisher (Gandhi), so the key stands and the confusion is answered in the text.

## The 43 attributed rows

These keep the fact and now name where it comes from: school textbook for the vegetation and Vijayanagara
sets, state histories for the Assam campaign and David Scott rows, the state statute and notifications for the
Assam Panchayat Act and the APSC age band, Article 316 for the commission rows, the forest department
notification for Orang, the sect tradition for the Dashama and Bheladanga rows, the Puranic telling for
Shiva at Sonitpur, the national accounts for the GVA row, and the mission record for the Venus row. Every
clause was written in English and Assamese, and Assamese numerals were transliterated so
`LANG.as_non_ascii_digits` stays clear.

## Two stale details found while checking

- national-parks Q1 said "seven parks"; Assam now has eight (Dihing Patkai, 2021). Fixed in both languages. The rank claim still holds.
- nationalism Q42 left founder and publisher blurred. Fixed as described above.

## Gates after the pass

```
unverified_check        PASS  205 parked, 205 closed, 0 open
audit_file --check      15/15 touched files, 0 failing (735 rows)
no_removal              15/15 files unchanged in question and option counts
coverage.py --check     PASS  1187 files audited, 191 pending
```

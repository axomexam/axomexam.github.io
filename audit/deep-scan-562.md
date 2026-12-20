# Deep scan — batch 562, `data/content/reasoning/statement-course-of-action.json`

40 questions, all of type `course_of_action`, with **five** options: A only I, B only II,
C either I or II, D neither, E both. A course of action follows only if it is practical,
proportionate and actually addresses the stated problem. Extreme or punitive measures that do not
solve the problem are rejected.

**0 wrong keys; 1 format fix.** Keys are a clean 5-cycle: A8 B8 C8 D8 E8.

| Q | Key | Finding |
|---|---|---|
| 0 | E | Evacuation and relief supplies are both necessary; E. |
| 1 | A | Speed breakers/police are practical; a statewide bus/truck ban is extreme; A. |
| 2 | B | Gateman/barriers/awareness are practical; stopping trains at night is not; B. |
| 3 | C | Two alternative camp locations; either one suffices; C. |
| 4 | D | Passing everyone or abolishing exams destroys assessment; D. |
| 5 | E | Engineering + enforcement and police + ambulance both address the black spot; E. |
| 6 | A | Raids/testing/licence action; closing all shops is excessive; A. |
| 7 | B | Testing/penalties/awareness; banning all mustard oil is disproportionate; B. |
| 8 | C | Repair the pump or sink a tube-well; either gives water; C. |
| 9 | D | Banning buses and punishing passengers are irrational; D. |
| 10 | E | Inquiry/arrest and a fresh secure exam are both required; E. |
| 11 | A | Postpone and re-conduct securely; permanent cancellation is wrong; A. |
| 12 | B | Safe water and fencing; permanent relocation is impractical; B. |
| 13 | C | Repair/strengthen or rebuild; either makes the school usable; C. |
| 14 | D | Forcing free vegetables or banning trade is unjust; D. |
| 15 | E | Biometric attendance + discipline and substitutes + remedial classes; E. |
| 16 | A | Higher-capacity transformer/load shift; a fixed-hour cut is not a solution; A. |
| 17 | B | Market-day camps with ASHA publicity and free medicines; abolition is wrong; B. |
| 18 | C | Repair the bridge or build a new concrete one; either restores access; C. |
| 19 | D | Indoor-only play or a ban harms children and solves nothing; D. |
| 20 | E | Fogging/breeding-site removal and awareness/testing camps; E. |
| 21 | A | Tranquillise/drive back with patrols; shooting every elephant is illegal; A. |
| 22 | B | Keep and strengthen welfare schemes with boat transport; stopping them is counterproductive; B. |
| 23 | C | Embankment/pile protection or reroute the highway; either protects the road; C. |
| 24 | D | Stopping all salaries or shifting the office does not address lateness; D. |
| 25 | E | Early warning + compensation and solar fencing + elephant squad; E. |
| 26 | A | De-silt drains/remove encroachments; banning all private vehicles is excessive; A. |
| 27 | B | Train traders/sensitise banks/patrol; forcing cashless is impractical; B. |
| 28 | C | Road-over-bridge or divert and close the crossing; either removes the delay; C. |
| 29 | D | Arresting everyone or cutting utilities is unjust; D. |
| 30 | E | Awareness/helpline and a stronger cyber cell with bank coordination; E. |
| 31 | A | Rescue/prosecute/enrol in school; closing all tea gardens is wrong; A. |
| 32 | B | Awareness/helpline; disconnecting elderly phones is absurd; B. |
| 33 | C | Relocate the market or retrofit fire safety; either reduces the risk; C. |
| 34 | D | Lighting fires or doing nothing near leaking LPG is dangerous; D. |
| 35 | E | Enforce effluent norms and build sewage plants/clean the river; E. |
| 36 | A | Clear debris and penalise dumping; banning all construction is disproportionate; A. |
| 37 | B | Enforce licences/checks/seize machines; banning all sand mining is excessive; B. |
| 38 | C | Raised flood shelter or permanent resettlement; either protects the families; C. |
| 39 | D | Stopping the monsoon or telling people not to fall ill is impossible; D. |

## Borderline checks

- **C (either) items Q3, Q8, Q13, Q18, Q23, Q28, Q33, Q38** offer two alternative remedies, each of which alone solves the problem (camp location, water source, school repair, bridge, embankment vs reroute, ROB vs diversion, relocation vs retrofit, shelter vs resettlement).
- **E (both) items Q0, Q5, Q10, Q15, Q20, Q25, Q30, Q35** need two complementary measures: immediate relief plus supplies, engineering plus enforcement, inquiry plus a fresh exam, attendance control plus remedial teaching, vector control plus testing, warning plus fencing, awareness plus a cyber cell, factory norms plus sewage plants.
- **D (neither) items Q4, Q9, Q14, Q19, Q24, Q29, Q34, Q39** are irrational, punitive or impossible (pass everyone, ban buses, force free vegetables, ban play, stop salaries, arrest a whole locality, light fires near LPG, stop the monsoon).

## Format and gate

HEAD stored `tags` and some arrays on one line, so `FORMAT.serialization_differs` fired on an unchanged
file. It was re-dumped with `json.dumps(indent=2, ensure_ascii=False)` plus a trailing newline; a
field-by-field comparison against HEAD shows no content change.

`audit_file.py --allow-5` previously scoped five options to `assertion_reason`, `cause_effect`,
data-sufficiency codes and `case_decision`; `course_of_action` was added, so the five-option schema is
now recognised without removing any option.

## Gate

`audit_file.py --check --allow-5` **PASS 40/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 40->40,
200->200; `verified_coverage.py` PASS; `verify_quotes.py` 40/40 OK.

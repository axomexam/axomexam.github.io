# Deep scan — batch 561, `data/content/reasoning/statement-conclusions.json`

50 questions, all of type `conclusions`. Q0-Q40 use the four two-conclusion response codes; Q41-Q49
carry three conclusions with their own four codes. Each conclusion was tested for strict entailment:
a conclusion follows only if it must be true whenever the statement is true.

**0 wrong keys; 1 explanation rewrite (Q23); 1 format fix.**

| Q | Key | Finding |
|---|---|---|
| 0 | A | I restates the rule; II about private colleges is outside it. |
| 1 | B | II follows from the three-year fall; I (eradication) is extreme. |
| 2 | C | I all-time high; II highest in a decade is higher than five years ago. |
| 3 | D | I 'all' and II 'whole Assam' are extreme; only 'many' shifted. |
| 4 | A | Two additional pairs entail at least one additional train; no withdrawal. |
| 5 | B | 2019 is after 2015, so II; I assumes the converse for pre-2015 staff. |
| 6 | C | I restates the comparison; II is the same comparison in other words. |
| 7 | D | Winter highest does not mean summer zero or world's most visited. |
| 8 | A | 65-year-old registered artisan qualifies; unregistered do not. |
| 9 | B | Necessary condition: without the number the application is rejected; no selection claim. |
| 10 | C | Both are direct restatements. |
| 11 | D | Urging plantation does not mean completion or forest cutting. |
| 12 | A | The bill fell because of the panels; not all buildings are solar. |
| 13 | B | 65% >= 60% so eligible; 50% is below the cutoff. |
| 14 | C | Below danger level means no overflow; steady fall means decreasing. |
| 15 | D | Reducing travel time is not removing all congestion; airport location not stated. |
| 16 | A | 40% rise means more visitors; 'only park' not stated. |
| 17 | B | Identity proof is mandatory; 'without anything' contradicts it. |
| 18 | C | More than half = majority; the growth effect is stated. |
| 19 | D | One new hospital does not mean none before or all have 100 beds. |
| 20 | A | Majority workforce = major employment; industry replacement not stated. |
| 21 | B | Only trained may operate, so untrained cannot; training does not give a drone. |
| 22 | C | Both are direct restatements of the decision and the training start. |
| 23 | D | One award does not make him the only farmer or date the practice. |
| 24 | A | Neither could attend = DC absent; the meeting was held, not cancelled. |
| 25 | B | Both conditions together; a 16-year-old with Class X meets both; Class X alone is insufficient. |
| 26 | C | Most foreign tourists visit Kaziranga; domestic tourists mostly visit Kamakhya. |
| 27 | D | Ration card is the only stated condition; no BPL limit or monthly collection. |
| 28 | A | Not expected to be directly affected; 'never rainfall' is not stated. |
| 29 | B | Ban starts next month in district HQ; not today statewide. |
| 30 | C | Deadline to submit; no acceptance after it. |
| 31 | D | Committee formed to examine feasibility; no start and no report. |
| 32 | A | Instruction to open branches; no citizen account duty. |
| 33 | B | Both medal and residence required; other-state medallists fail residence. |
| 34 | C | More girls passed; overall pass percentage improved. |
| 35 | D | Port proposed, park planned; no completion or guaranteed attraction. |
| 36 | A | Class V and above in government schools; private schools excluded. |
| 37 | B | Closed Mondays, so no entry; not open all seven days. |
| 38 | C | One million = ten lakh; most stay in the premises. |
| 39 | D | Boiled-water advice implies risk; water is not already safe and diseases are not gone. |
| 40 | A | Signals at thirty junctions; waiting time fell, not all congestion removed. |
| 41 | A | Flood damaged some schools; they reopen after repairs; not all Assam closed. |
| 42 | C | Fare hike means pay more; fifty buses increase the fleet; no earlier cut. |
| 43 | B | New teachers serve three rural years; the rule covers all districts; not all teachers are new. |
| 44 | D | Training camps next week; production not yet shown up; other districts not stopped. |
| 45 | A | Ban in Silchar markets; cloth/jute advised; other towns not mentioned. |
| 46 | C | NH accidents fell; Guwahati accidents rose; no claim about other roads. |
| 47 | B | Both tests required; failing physical bars selection; passing both is necessary, not a guarantee. |
| 48 | D | Helpline accepts reports; 48-hour action; no complaint count. |
| 49 | A | Industrial peak-hour supply uninterrupted; domestic load shedding may continue; generation not mentioned. |

## Borderline checks

- **Q23** was already keyed D and the logic was right; the explanation said "both conclusions are unsupported" without naming the keyed response, so the gate read it as crediting the wrong option. It now says "Neither conclusion I nor II follows ... the answer is D."
- **Q41-Q49** have three conclusions. The option sets are not the standard two-conclusion codes, so each was read from its own option text: Q41/Q45/Q48/Q49 "I and II", Q42/Q46 "I and II", Q43/Q44/Q47 "only II".
- **Q5/Q9/Q21/Q25/Q33/Q47** are necessary-condition items: the conclusion that denies the necessary condition follows; the converse does not.
- **Q6/Q10/Q14/Q18/Q22/Q30/Q34/Q38** are direct restatements or arithmetic equivalences (one million = ten lakh).

## Format

HEAD stored `tags` and some arrays on one line, so `audit_file.py` reported `FORMAT.serialization_differs`
even with an unchanged file. The file was re-dumped with `json.dumps(indent=2, ensure_ascii=False)` plus a
trailing newline. A field-by-field comparison against HEAD shows the only content change is Q23's explanation.

## Gate

`audit_file.py --check` **PASS 50/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 50->50, 200->200;
`verified_coverage.py` PASS; `verify_quotes.py` 50/50 OK. Positions A14 B12 C12 D12, run 2.

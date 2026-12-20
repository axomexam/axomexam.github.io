# Deep scan 592 — President, Prime Minister, Governor and Chief Minister

File: `data/exams/adre-grade-4/social-studies/polity-constitution/president-pm-governor-cm/question-001.json`
Questions: 23. Schema: list of `q`, four `options`, `correct`, bilingual `explanation`.

| Q | Answer | Source and logic | Verdict |
|---|---|---|---|
| 0 | Lok Sabha | *Motion of no confidence in India*: initiated in the Lok Sabha or a state assembly; for the Union Council it is the Lok Sabha. | Correct |
| 1 | Governor | *Chief minister (India)*: "the chief minister is appointed by the governor". Article 164. | Correct |
| 2 | Rajendra Prasad | *Rajendra Prasad*: "elected as its first president by the Constituent Assembly". | Correct |
| 3 | Jawaharlal Nehru | *Jawaharlal Nehru*: "became the Republic of India's first prime minister". | Correct |
| 4 | State Legislature is not in session | *Governor (India)*: when the state legislature is not in session the governor may promulgate ordinances. Option C was second-correct and was replaced. | **Fixed** |
| 5 | President | *Governor (India)*: "A governor shall stay appointed during the pleasure of the President." | Correct |
| 6 | impeachment | *President of India*: removal "through impeachment for violating the Constitution". | Correct |
| 7 | Parliament is not in session | *President of India*: Article 123 ordinance power; laid before Parliament within six weeks. | Correct |
| 8 | Article 72 | *President of India*: Article 72 grants pardons, reprieves, respites and remissions. | Correct |
| 9 | Five years | *President of India*: Article 56(1) fixes the term at five years. | Correct |
| 10 | an Electoral College | *Electoral College (India)*: the presidential electoral college elects the President. | Correct |
| 11 | Consolidated Fund of India | *Consolidated Fund*: "Emoluments and allowances of the President" are charged expenditure. | Correct |
| 12 | Members of both Houses of Parliament | *Vice President of India*: Article 66 college is both Houses. Option B was second-correct and was replaced. | **Fixed** |
| 13 | Rajya Sabha | *Vice President of India*: "Chairman of the Rajya Sabha (ex-officio)". | Correct |
| 14 | 35 years | *President of India*: "of 35 years of age or above". Article 58. | Correct |
| 15 | 5 years | *Vice President of India*: "The vice president holds office for five years." | Correct |
| 16 | Article 74 | *Constitution of India*: "Under Article 74: the prime minister is the head of the Council of Ministers". | Correct |
| 17 | Fakhruddin Ali Ahmed | *List of people from Assam*: "first Assamese to be the president of India". | Correct |
| 18 | Vice President | *President of India*: Article 65; the vice-president discharges the duties when the office falls vacant. | Correct |
| 19 | Chief Justice of the High Court | *Governor (India)*: oath of office under Article 159; Article 159 names the Chief Justice of the High Court or the senior-most judge. Option D shortened. | **Fixed** |
| 20 | Election Commission of India | *Election Commission of India*: empowered to conduct elections to the office of the president. | Correct |
| 21 | Prime Minister | *Constitution of India*: Article 74; the prime minister heads the Council of Ministers. | Correct |
| 22 | Pratibha Patil | *Pratibha Patil*: "first woman to become the president of India". | Correct |

## Checks

- `audit_file.py --check`: **PASS 23/0**
- `crosscheck.py --file`: **A0 C0 E0 F0**
- `answer_positions.py`: **A6 B6 C6 D5**, longest run 3, PASS
- `no_removal.py --base HEAD --file`: **23->23 questions, 92->92 options**
- `verified_coverage.py --check`: **PASS, missing=[] extra=[]**
- `verify_quotes.py`: **23/23 OK**
- `deep_check.py`: **23/23 OK**
- `dup_answers.py` scoped: **0 duplicate conflicts**
- `superlatives.py` scoped: **0**
- `unverified_check.py`: no open claim in this file
- Blind re-audit `random.seed(592)`: **23/23**

## Notes

The first blind pass exposed two option-index slips: the Q19 edit touched Q18's distractor, and the Q12 edit touched Q11's distractor. Both were restored, the intended options were changed at the right indices, and the final gate plus blind pass is clean.

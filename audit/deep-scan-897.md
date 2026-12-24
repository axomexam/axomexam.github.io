# Deep scan — batch 897 (adre-grade-3 blood relations, 55 questions)

Every row is turned into facts — gender, parent, sibling, spouse — and the answer is computed as the shortest family path from the person in the question to the person asked about. The coded rows are read from their own symbol definitions and solved the same way. A row whose facts do not fix the relation must answer "Cannot be determined".

| # | stem | key | test on this item | rejected options | verdict |
|---|---|---|---|---|---|
| 0 | Pointing to a man, a woman said, 'He is the son of my mo | 2 | M-parent-W + M-parent-He: He to W is ['brother'], answer says brother | [0, 1, 3] | confirmed |
| 1 | A man said, 'This girl is the daughter of my grandfather | 2 | F-parent-me + F-parent-girl: girl to me is ['sister'], answer says sister | [0, 1, 3] | confirmed |
| 2 | Ravi's mother is the only daughter of Mohan's father. Ho | 3 | MF-parent-RM + MF-parent-Mohan + RM-parent-Ravi: Mohan to Ravi is ['uncle'], answer says uncle | [0, 1, 2] | confirmed |
| 3 | Introducing a boy, Sita said, 'He is the son of the daug | 0 | MY-parent-me + GF-parent-MY + GF-parent-uncle + GF-parent-aunt + aunt-parent-boy: boy to me is ['cousin'], answer says cousin | [1, 2, 3] | confirmed |
| 4 | A is B's sister. C is B's mother. D is C's father. How i | 0 | C-parent-B + A-sibling-B + D-parent-C: A to D is ['granddaughter'], answer says granddaughter | [1, 2, 3] | confirmed |
| 5 | P is the brother of Q. Q is the sister of R. R is the fa | 0 | P-sibling-Q + Q-sibling-R + R-parent-S: P to S is ['uncle'], answer says uncle | [1, 2, 3] | confirmed |
| 6 | M is the mother of N. N is the wife of O. P is the son o | 2 | M-parent-N + N-spouse-O + O-parent-P + N-parent-P: M to P is ['grandmother'], answer says grandmother | [0, 1, 3] | confirmed |
| 7 | X is the son of Y. Y is the daughter of Z. Z is the moth | 0 | Y-parent-X + Z-parent-Y + Z-parent-W: X to W is ['nephew'], answer says nephew | [1, 2, 3] | confirmed |
| 8 | A woman said, 'My father is the brother of your mother.' | 1 | F-parent-woman + Mo-parent-listener + F-sibling-Mo: woman to listener is ['cousin'], answer says cousin | [0, 2, 3] | confirmed |
| 9 | A is the father of B and C. C is the brother of D. D is  | 3 | A-parent-B + A-parent-C + C-sibling-D + D-parent-E: A to E is ['grandfather', 'grandmother'], answer says grandfather | [0, 1, 2] | confirmed |
| 10 | Introducing a man, a woman said, 'His wife is the only d | 2 | Fa-parent-woman + man-spouse-woman: man to woman is ['husband'], answer says husband | [0, 1, 3] | confirmed |
| 11 | K is the brother of L. M is the mother of L. N is the fa | 1 | M-parent-L + K-sibling-L + N-parent-K + K-sibling-L: M to N is ['wife'], answer says wife | [0, 2, 3] | confirmed |
| 12 | A is B's brother. B is C's father. C is D's sister. How  | 1 | B-parent-C + C-sibling-D + A-sibling-B: A to D is ['aunt', 'uncle', 'uncle or aunt'], answer says uncle | [0, 2, 3] | confirmed |
| 13 | The son of my mother's brother is my — | 3 | M-parent-me + GP-parent-M + GP-parent-uncle + uncle-parent-son: son to me is ['cousin'], answer says cousin | [0, 1, 2] | confirmed |
| 14 | My father's sister's husband is my — | 2 | F-parent-me + GP-parent-F + GP-parent-aunt + aunt-spouse-H: H to me is ['aunt', 'uncle'], answer says uncle | [0, 1, 3] | confirmed |
| 15 | My mother's father's son's daughter is my — | 2 | M-parent-me + GF-parent-M + GF-parent-son + son-parent-daughter: daughter to me is ['cousin'], answer says cousin | [0, 1, 3] | confirmed |
| 16 | P's father is Q's son. How is P related to Q? | 2 | Q-parent-PF + PF-parent-P: P to Q is ['grandchild', 'granddaughter', 'grandson'], answer says grandchild | [0, 1, 3] | confirmed |
| 17 | X and Y are brothers. P and Q are sisters. X's son is Q' | 3 | X-sibling-Y + P-sibling-Q + X-parent-S + S-sibling-Q + P-sibling-Q: Y to P is ['aunt', 'uncle', 'uncle or aunt'], answer says uncle | [0, 1, 2] | confirmed |
| 18 | If 'A + B' means A is the father of B and 'A − B' means  | 0 | chain P + Q − R: P to R is ['grandfather'], answer says grandfather | [1, 2, 3] | confirmed |
| 19 | If 'X × Y' means X is the son of Y, then in 'A × B × C', | 3 | chain A × B × C: A to C is ['grandson'], answer says grandson | [0, 1, 2] | confirmed |
| 20 | If 'A ÷ B' means A is the mother of B and 'A × B' means  | 1 | chain P ÷ Q × R: P to R is ['mother'], answer says mother | [0, 2, 3] | confirmed |
| 21 | If 'A − B' means A is the wife of B and 'A + B' means A  | 3 | chain P − Q + R: P to R is ['daughter-in-law'], answer says daughter-in-law | [0, 1, 2] | confirmed |
| 22 | If 'A @ B' means A is the husband of B, then in 'P @ Q @ | 0 | chain P @ Q @ R: graph fixes no relation, answer says cannot be determined | [1, 2, 3] | confirmed |
| 23 | If 'A + B' means A is the father of B and 'A * B' means  | 0 | chain M + N * O: M to O is ['father'], answer says father | [1, 2, 3] | confirmed |
| 24 | If 'A Δ B' means A is the mother of B, then in 'X Δ Y Δ  | 2 | chain X Δ Y Δ Z: X to Z is ['grandmother'], answer says grandmother | [0, 1, 3] | confirmed |
| 25 | If 'A # B' means A is the daughter of B, then in 'P # Q  | 3 | chain P # Q # R: P to R is ['granddaughter'], answer says granddaughter | [0, 1, 2] | confirmed |
| 26 | If 'A & B' means A is the brother of B and 'A % B' means | 3 | chain P % Q & R: P to R is ['father'], answer says father | [0, 1, 2] | confirmed |
| 27 | If 'A $ B' means A is the wife of B, then in 'P $ Q $ R' | 0 | chain P $ Q $ R: graph fixes no relation, answer says cannot be determined | [1, 2, 3] | confirmed |
| 28 | If 'A + B' means A is the father of B, 'A − B' means A i | 2 | chain P × Q + R: P to R is ['uncle'], answer says uncle | [0, 1, 3] | confirmed |
| 29 | If 'A * B' means A is the son of B and 'A / B' means A i | 3 | chain P / Q * R: P to R is ['granddaughter'], answer says granddaughter | [0, 1, 2] | confirmed |
| 30 | If 'A ! B' means A is the father of B, then in 'X ! Y !  | 2 | chain X ! Y ! Z: X to Z is ['grandfather'], answer says grandfather | [0, 1, 3] | confirmed |
| 31 | If 'A + B' means A is the son of B, then in 'P + Q + R', | 3 | chain P + Q + R: P to R is ['grandson'], answer says grandson | [0, 1, 2] | confirmed |
| 32 | If 'A × B' means A is the mother of B, then in 'P × Q ×  | 0 | chain P × Q × R: P to R is ['grandmother'], answer says grandmother | [1, 2, 3] | confirmed |
| 33 | If 'A - B' means A is the sister of B, then in 'P - Q -  | 3 | chain P - Q - R: P to R is ['sister'], answer says sister | [0, 1, 2] | confirmed |
| 34 | If 'A + B' means A is the father of B, 'A − B' means A i | 0 | chain P − Q + R: P to R is ['grandmother'], answer says grandmother | [1, 2, 3] | confirmed |
| 35 | If 'A * B' means A is the wife of B, then in 'P * Q * R' | 1 | chain P * Q * R: graph fixes no relation, answer says cannot be determined | [0, 2, 3] | confirmed |
| 36 | If 'A % B' means A is the sister of B and 'A + B' means  | 3 | chain P % Q + R: P to R is ['aunt'], answer says aunt | [0, 1, 2] | confirmed |
| 37 | In a family of six, A is the father of B and C. C is the | 2 | A-parent-B + A-parent-C + C-sibling-D + E-parent-D: E to A is ['husband', 'wife'], answer says wife | [0, 1, 3] | confirmed |
| 38 | A is the brother of B. C is the mother of A. D is the fa | 1 | C-parent-A + A-sibling-B + D-parent-C: B to D is ['grandchild', 'granddaughter', 'grandson'], answer says grandchild | [0, 2, 3] | confirmed |
| 39 | Pointing to a photograph, a man said, 'I have no brother | 0 | me-parent-thatman: thatman to me is ['child', 'daughter', 'son'], answer says son | [1, 2, 3] | confirmed |
| 40 | A woman has a son and a daughter. The son is the father  | 0 | woman-parent-son + son-parent-girl: girl to woman is ['granddaughter'], answer says granddaughter | [1, 2, 3] | confirmed |
| 41 | If A is the mother of B and B is the sister of C, then A | 1 | A-parent-B + B-sibling-C: A to C is ['father', 'mother'], answer says mother | [0, 2, 3] | confirmed |
| 42 | My father's only son's mother is my — | 0 | F-parent-me + F-spouse-M: M to me is ['father', 'mother'], answer says mother | [1, 2, 3] | confirmed |
| 43 | R is the son of S. T is the mother of S. U is the father | 1 | S-parent-R + T-parent-S + U-parent-T: R to U is ['great-grandson'], answer says great-grandson | [0, 2, 3] | confirmed |
| 44 | A is the father of B. B is the sister of C. C is the son | 1 | A-parent-B + B-sibling-C + D-parent-C: A to D is ['husband', 'wife'], answer says husband | [0, 2, 3] | confirmed |
| 45 | Pointing to a lady, a man said, 'She is the daughter of  | 3 | GM-parent-F + F-parent-me + F-parent-girl: girl to me is ['sister'], answer says sister | [0, 1, 2] | confirmed |
| 46 | A and B are a married couple. C is A's sister. D is B's  | 1 | A-spouse-B + C-sibling-A + D-sibling-B: C to D is ['brother-in-law', 'sister-in-law'], answer says sister-in-law | [0, 2, 3] | confirmed |
| 47 | A man's son is my father. How is the man related to me? | 1 | man-parent-father + father-parent-me: man to me is ['grandfather', 'grandmother'], answer says grandfather | [0, 2, 3] | confirmed |
| 48 | If P is the father of Q and Q is the daughter of R, then | 1 | P-parent-Q + R-parent-Q: R to P is ['husband', 'wife'], answer says wife | [0, 2, 3] | confirmed |
| 49 | A is the uncle of B. B is the son of C. C is the sister  | 2 | C-sibling-A + C-parent-B: B to A is ['nephew', 'nephew or niece', 'niece'], answer says nephew | [0, 1, 3] | confirmed |
| 50 | M is the brother of N. N is the mother of O and P. How i | 2 | M-sibling-N + N-parent-O + N-parent-P: M to P is ['aunt', 'uncle', 'uncle or aunt'], answer says uncle | [0, 1, 3] | confirmed |
| 51 | Sita is the daughter of Ram. Ram is the son of Mohan. Gi | 1 | Ram-parent-Sita + Mohan-parent-Ram + Mohan-parent-Gita: Gita to Sita is ['aunt'], answer says aunt | [0, 2, 3] | confirmed |
| 52 | A is B's father. C is B's mother. D is C's brother. How  | 1 | A-parent-B + C-parent-B + D-sibling-C: D to A is ['brother-in-law', 'sister-in-law'], answer says brother-in-law | [0, 2, 3] | confirmed |
| 53 | In a family, the father is a doctor and their son's wife | 2 | F-parent-son + wife-spouse-son: wife to F is ['daughter-in-law'], answer says daughter-in-law | [0, 1, 3] | confirmed |
| 54 | If A's mother is the sister of B's father, then A and B  | 0 | AM-parent-A + BF-parent-B + AM-sibling-BF: A to B is ['cousin'], answer says cousin | [1, 2, 3] | confirmed |

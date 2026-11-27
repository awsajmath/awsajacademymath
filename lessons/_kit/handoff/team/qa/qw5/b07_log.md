# QA wave 3 (qw5), batch b07 (G4), restart 27 Nov

## G4_Short_division
- [practice-level] warm4 box 3: "213 × 3" (3-digit × 1-digit, G4) -> "6 × 40" (240, G3 multiply by a multiple of 10)
- [teacher-notes] 13 notes had steps as one "1. ... 2. ..." string that the player split wrongly ("7 ÷ 2 = 3 r", "2. Small 1 before 4") -> steps as lists (fixed the garbled ones: ido 3, youdo 1, 2, 4, Noor)
- [wording-sped-ell] youdo[0] "Work out 648 ÷ 2"; exit[1] "Work out 552 ÷ 6. What do you write in the hundreds place?" (2 questions) -> "Find ...", "Find 552 ÷ 6. Write the digit in the hundreds place."
- [support] support cards on 20 problems + 4 warm4_guides (also set as warm4[i]["guide"], which render_site.py reads)
- [tools] every problem now has tools pre-loaded (column ÷ short layout with a/b, pvchart digits, equal groups, share bar model, multchart); before: none
- answers all recomputed (23, 371, 104, 321, 126, 74, 238, 324, 26, 121, 168, 103, 104 x3, 206, 29, 59, 92): correct. CCSS hidden-divisor item present (exit). No fractions, money QR.

## G4_Solve_problems_with_multiplication
- [practice-level] warm4 box 3: "1,470 + 299" (4-digit addition, G4) -> "470 + 299" (769, G3 3-digit addition)
- [tools] prereq A tool {"k": "pvchart", "n": 3500} ("n" is not a pvchart field) -> digits 35 on Th H T O; prereq C and both exit problems had no tools -> added; every problem's tools now pre-loaded (column, equal-group bar models, number line jump back / on for × 99 and × 101, compare bars, arrays)
- [teacher-notes] 10 You Do notes had steps as one "1. ... 2. ..." string -> lists
- [wording-sped-ell] 11 prompts "Work out ..." (youdo[0] two commands "Work out 41 × 100. Then use it to work out 41 × 99.") -> "Find ...", "Find 41 × 99. Use 41 × 100 first."
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- answers all recomputed (17,964; 3,663; 2,736; 2,277; 4,343; 1,452; QR 1,340; 4,059; 3,168; 670; 20,979; 1,880; 416; 4,455 false; 5,289 / 4,488 / 801; 5,049; 40,936): correct. No CCSS gaps listed. Money QR.

## G4_Square_numbers
- [repeat] wedo[2] "Tiny says 6² = 12" was the same item as exit[1] "Find 6². Tiny says 12" -> wedo[2] "Tiny says 4² = 8" (False, 16); youdo[4] row "4² = 16" -> "1² = 1" so 4² is not repeated; note, route and watch lines updated
- [wording-sped-ell] youdo[6] "50 tiles are down" (idiom) -> "50 tiles are already on the garden" (note too)
- [tools] exit problems had no tools -> arrays; every problem's tools pre-loaded (arrays with its own size, multiplication chart column, grid 9 by 9, part-whole bar 81 / 50)
- [support] support cards on 20 problems + 4 warm4_guides (also warm4[i]["guide"])
- [practice-level] warm-up checked: 6 × 8, quarts to pints, perimeter 5 by 3, round 4,637: no change
- answers all recomputed (36, 9, 16, 9, 25, 16 and 25, 16, 25, 4 / 49, 16 / 25, 64, T F T, 30 no, 81 / 31, 4 × 4, 5 × 5 = 5², 36): correct. No fractions, no money.

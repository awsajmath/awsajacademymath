# qw2 part 09 log (G1, content QA wave 3 + 26 Nov additions)

## G1_Missing_number_problems
- [practice-level] warm4 box 3: 62 − 10 (10 less, G1 place value) -> 70 − 20 (= 50, subtract tens; K level); warm_domains + Rotate line updated
- [wording-sped-ell] check A slide "What is the other part?" -> "Write the other part."; check C "Is 10 + 6 equal to 12 + 4?" (wrapped mid-expression) -> "Circle Yes or No. Are the two sides equal?" + the equation on its own line; youdo ★★★ "Is Tiny right? Circle Yes or No." -> "Circle Yes or No. Then find the missing number."; wedo Kim "Kim finds the missing number." -> "Find the missing number. Use Kim's way."
- [tools] wedo Kim had a generic balance (not a TOOLS_SPEC key) -> bar model 48 = 42 + ? and number line 40 to 50 with the jumps; exits had no tools; subtraction problems' tools now show both jumps (34 − 7 / 30 − 3, 56 − 9 / 50 − 3, 53 − 9 / 50 − 6); 17 − ? line with the jump
- [support] support cards on 16 problems + 4 warm4_guides (also on warm4 boxes); tools preloaded
- answers recomputed: all correct (16, 17, 18, 26, 27, 48, 14, 47, 49, 71, 29, 44 on both sides). No CCSS gaps listed. slashcheck 0.

## G1_Multiplication_sentences
- [practice-level] warm4 box 4: 85 − 10 (10 less, G1 place value) -> 15 − 5 (= 10, subtract within 20; K level); warm_domains order fixed to the boxes (Add, Place value, Money, Subtract), Rotate line updated
- [omission] exit ticket kept only 1 problem on the sheet (exit 2 "answer is 12" was pushed to Extra Practice: the 2-line "groups of" exit was taller than half a page) -> exit 1 is now "Write the multiplication." (5 plates of 4, 5 × 4 = 20; the "groups of" sentence is practiced in I Do / We Do / You Do), both exit problems back on page 5; exit notes updated
- [wording-sped-ell] wedo / youdo "1. Draw 4 groups of 5. 2. Find the total." printed as "...of 5. 2. Find" -> "Draw 4 groups of 5. Then find the total." (same for 2 groups of 4)
- [layout-fill] We Do 2 × 5 / 5 × 2 plates r 12 -> 16; Extra 9 × 1 plates r 14 -> 20 (now fill the cell)
- [tools] exits had no tools; ★★★ "answer is 10 / 15" loaded only counters -> counters + the equal groups that work (2 × 5, 5 × 2; 3 × 5, 5 × 3); exit 12 -> counters 12, 2 × 6, 3 × 4
- [support] support cards on 19 problems + 4 warm4_guides (also on warm4 boxes); tools preloaded (equal groups, number-line jumps in the group size, arrays)
- answers recomputed: all correct. No CCSS gaps listed. "Write <, > or =" shows plain < > (no &lt; on slides). slashcheck 0.
- [layout-fill] check B box 65% empty, ★★★ You Do 7 box 54% empty (WARN only) -> not fixed: renderer page plan

## Needs shared fix
- none new (render: lessons/_kit/handoff/team/qa/qa_lesson.sh uses `python3`; /usr/local/bin/python3 has no weasyprint, so the render crashes unless /usr/bin/python3 is first on PATH).

COUNTS reviewed=2 found=11 fixed=10 by type: math=0, picture-mismatch=0, count-mismatch=0, unanswerable=0, wording-sped-ell=2, teacher-notes=0, omission=1, fraction-slash=0, money=0, layout-overflow=0, layout-fill=2, layout-pages=0, work-area=0, ccss-test-type=0, spelling-style=0, repeat=0, other=0, support=2, practice-level=2, tools=2 (not fixed: 1 layout-fill WARN-only)

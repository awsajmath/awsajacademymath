# Merges into drafts-w09, 27 Nov (r7, qw4, qw5, qw6 after dc1)

Rule used: dc1 wins on decimal content (no decimals in G3; G4 tenths/hundredths only; no % K-G5); review fixes
(answers, wording, support cards, warm4_guides, tools) kept on every problem that still exists; r7 wins on renderer.
Rendered lesson folders: took ours on conflict, then re-rendered each lesson whose def was resolved.

## r7 (layout)
- 1 conflict: defs/g4_cube_numbers.py. Kept HEAD's support cards + warm4_guides and r7's You Do 6/8 -> Extra Practice.
- Re-rendered G4_Cube_numbers: audit 0 missing, check_layout 0 FAIL.

## qw4 (G3 review)
- 47 conflicting files: 9 G3 defs + 38 rendered files in their folders.
- Both sides had removed decimals from the same G3 warm-up boxes; took qw4's version (it carries the matching
  warm4_guides / tier2 text): money boxes as "QR _ and _ dh", 4-digit -> 3-digit review sums, coordinates box 2
  "62 − 28" (dc1 had "42 ÷ 6"). Kept HEAD on compare_numbers_to_10000 and informal_written_methods (coin grade label only).
- 9 lessons re-rendered: audit 0 missing, check_layout 0 FAIL.

## qw5 (G4 review)
- 64 conflicting files: 11 G4 defs + rendered files in 12 folders.
- 10 defs: warm-up boxes where dc1 replaced decimals with fraction sums and qw5 replaced them with other review
  (rounding, tenths, 3-digit sums) and wrote warm4_guides for them: took qw5 (decimal-free or tenths only).
- G4_Multiply_by_10_100_and_1000: dc1 made it whole numbers (decimal version is G5); qw5 had reviewed the old
  decimal version. Kept dc1's problems, applied qw5's wording fixes (Circle Yes or No / Circle True or False /
  Find its length / Find the height) and convert tool fix (factor + rows), and REWROTE qw5's support cards and the
  4 warm4_guides for the whole-number problems and dc1's warm-up (compare 4,056/4,506; QR notes 17).
  Teacher may want to skim these new cards.
- Also re-rendered G4_Decimals_up_to_2_decimal_places (both sides edited, merged cleanly).
- 12 lessons: audit 0 missing, check_decimals 0 FAIL, check_layout 0 FAIL.

## qw6 (G5 review)
- 32 conflicting files: 5 G5 defs + rendered files in 7 folders.
- nets_of_3d_shapes, reasoning_tasks, solve_problems_with_two_unknowns: took qw6's percent-free warm-ups.
- problem_solving_across_strands: qw6 warm-ups; kept dc1's fraction wording on the Tiny (1/2 vs 2/5) and the
  1/4-of-240 notes, with qw6's tools added (bar of 30 in 5 parts; share 240 into 4). Rewrote the qw6 support card
  that still said 40%.
- solve_2_step_equations: qw6 had kept "25% of 80" -> kept dc1's "1/4 of 80" and took qw6's 2,406 × 3; rewrote
  the box-2 warm4_guide for 1/4.
- reasoning_tasks: two qw6 support cards still said 50% / 25% (dc1 changed the cards to 5/10, 25/100) -> fixed.
- Merged cleanly but mismatched (qw6 wrote cards for the old percent problems): G5_Circles warm4_guides box 3
  (now 1/5 of 40) and G5_Draw_pie_charts prereq 3 card (5 out of 20 = 1/4), We Do 1 card (circle in 8 parts) and
  warm4_guides box 2 (now 3/4 of 60 = 45; the old guide said 15). Rewritten. Teacher may want to skim.
- 7 lessons re-rendered: audit 0 missing, check_decimals 0 FAIL, check_layout 0 FAIL.

## Checks on cleanly merged files edited by both sides
- qw4 (7 more G3 defs) and r7 (4 G3 defs): check_decimals 0 findings, audit 0 missing. Not re-rendered (no conflicts).

## Left failing
- None (all re-rendered lessons 0 FAIL; WARNs are "box N% empty" space warnings only).

# Round 2 (later pushes from qw4, qw5, qw6)

## qw4 round 2 (G3)
- 131 conflicting files: 22 G3 defs + rendered files in 26 folders.
- Every def conflict was the same warm-up/money box decimal-proofed by both sides; took qw4's version (it carries
  the matching warm guides and its other review changes). divide_by_10: kept dc1's "Writing 52 or 5,200" watch note
  (qw4's side still had "5.2").
- G3_Multiply_2digit_by_1digit warm-up 4 failed layout after the r7 renderer (answer line with &nbsp; overflowed):
  answer line now wraps ("QR _ and _ dh"); 0 FAIL.
- 26 lessons re-rendered (resolved defs + conflicted folders + clean both-side defs): audit 0 missing,
  check_decimals 0 FAIL, check_layout 0 FAIL.

## qw5 round 2 (G4)
- 47 conflicting files: defs/g4_multiply_by_10_100_and_1000.py + rendered files in 12 G4 folders.
- qw5 had merged drafts-w09 and written its own whole-number support cards / warm4_guides on top of the earlier
  whole-number resolution (same problems; refined wording, convert rows [1, 10, 13], compare bar for the tree,
  money tool for the notes box). Took qw5's version for all 7 hunks: whole numbers kept, no decimals.
- 12 lessons re-rendered: audit 0 missing, check_decimals 0 FAIL, check_layout 0 FAIL.

## qw6 round 2 (G5)
- 6 conflicting files, all rendered (g5-reasoning-tasks, g5-solve-problems-with-two-unknowns: index.html,
  sheet.pdf, extra.pdf); no def conflicts and no def changes vs drafts-w09 (qw6 logs only).
- Both lessons re-rendered: audit 0 missing, check_decimals 0 FAIL, check_layout 0 FAIL.

# Round 3

## qw4 round 3 (G3)
- 5 conflicting files: defs/g3_translate_on_a_grid.py + its rendered folder (4 files).
- Warm-up box 4 (money): both sides had removed "QR 4.35"; took qw4's "35 dh + 50 dh" (its warm4_guide matches).
- G3_Translate_on_a_grid re-rendered: audit 0 missing, check_decimals 0 FAIL, check_layout 0 FAIL.

## qw7 round 3 (finisher PK/K/G4/G5)
- 53 conflicting files, all rendered files in 14 folders (12 G4 from qw5's lessons, g5-reasoning-tasks,
  g5-solve-problems-with-two-unknowns). No def conflicts; 73 defs merged cleanly.
- Only def both sides touched: g4_multiply_by_10_100_and_1000 (qw7 changed one line back to PV(n)); kept
  drafts-w09's version (PV(n.replace(",", ""))) since qw7 made no content change there.
- check_decimals (calendar lessons, no args): 0 FAIL. Naming parked G4 lessons explicitly (thousandths,
  percentages) still lists FAILs, as on drafts-w09 before the merge (qw7 lowered them); they are off the calendar.
- audit 0 missing on all 72 qw7-changed lessons; the 14 conflicted lessons re-rendered, check_layout 0 FAIL.

## r7 round 3 (layout)
- 1 new commit (calc grid share, side-by-side picture rule, page-cap content); merged with no conflicts.
- Re-rendered the 4 lessons whose defs r7 changed: audit 0 missing, check_decimals 0 FAIL.
- check_layout FAIL (left for r7, not fixed here): K_Addition_add_more and K_Addition_add_together are 5 pages
  against the Kindergarten cap of 4 ("renderer could not keep the sheet within its page cap").
  G1_Find_a_half, G2_Compare_numbers_to_1000: 0 FAIL.

# Round 4

- The merge loop's last pass (r7, rendered files taken from r7) had committed its merge but was still re-rendering
  when it was stopped; let that render finish and committed it ("Re-render lessons after merging r7", 583 files).
## qw7 round 4
- Def conflicts: k_addition_add_more.py, k_addition_add_together.py (both sides appended at the end: r7 the page-cap
  line, qw7 support cards for every problem + warm4_guides). Kept both: qw7's cards/guides, then r7's
  `L["ido"][-1]["sheet"] = False`. Their rendered folders: took ours, re-rendered.
- Still 5 pages with only r7's line, so (r7's pattern in 4 other K lessons) the first I Do is also on the slides only:
  `L["ido"][0]["sheet"] = False`. Now 4/4 pages + 2 Extra Practice, check_layout 0 FAIL, audit 0 missing,
  check_decimals 0. Teacher note: in both K addition lessons the I Do models are now on the slides, not the sheet.
- 165 other defs merged cleanly from qw7: audit 0 missing; check_decimals (calendar) 0 FAIL.

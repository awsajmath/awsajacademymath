# Regenerate strands: status

Branch `regen-strands`. Plug-in contract: `handoff/regen-strands/README.md`.
Decided (Tim): story names and contexts are **Qatar names and Qatar settings**, with US spelling.

## Round 3 (4 Dec, continued): what changed
All of this is pushed to `regen-strands`, with origin/main merged in. Nothing is merged to main.
- **Tests:** `node lessons/regen/strands_test.js 60` runs all three strands (68 types): 65,265 problems, 1,137,641 checks, **0 failed**. `menus_test.js`: 110 passed, 0 failed.
- **Drawing audit (Tim: "make sure you audit the drawings"):** run with `node lessons/regen/drawing_audit.js PORT`.
  - It draws 20 problems per type on demo-size cards, at 1x and 2x, and checks for: parts cut off at the card or picture edge, overlapping labels or card parts, digits outside their answer boxes, pictures that don't fill their area, and labels under 11 px.
  - The first run found 32 problems: the `fractions_dec_shift` ×10 hop was cut off, and an `addsub_missing` label was clipped. All are fixed.
  - The strand agents also checked every contact sheet by eye and fixed what they saw. Bars and number lines were thin or small. Ten frames and hundred squares were small side by side. Counters touched on plates. 2-step machines were a thin strip. The bus-stop and area-model keys had empty cells.
  - Now: **0 problems in 68 types**. Report: `handoff/regen-strands/DRAWING_AUDIT.md`. Contact sheets: `handoff/regen-strands/audit/<type>.jpg`.
  - Whether a picture matches its numbers (shaded parts = numerator, equal parts, the array is rows × columns, number-line marks, column digits) is checked by the solvers, which count the drawn parts.
- **`regen.js` (coordinator decision):** `finish()` uses `meta.answerText` for `p.answer` and the key, so a mixed number reads "2 3/4". `canEasier()` (same code as `regen-engine-2`) and `canHarder()` now exist, as functions and as `p.canEasier`/`p.canHarder`. The runner checks all three.
- **G5 factor pairs (multdiv):** I chose **optional empty rows**, not "write 0".
  - "Find all the factor pairs of 36. Some rows may be empty." Each row is `[] × []`.
  - Every number in a tier gets the same number of rows (3, 4, 4 and 6 across the tiers), so the row count does not show how many pairs there are.
  - Why: writing "0 × 0" puts a false fact on the page and suggests 0 is a factor.
  - An empty row is an answer part made of a space; the runner accepts it only when the type sets `meta.emptyOk`. The demo draws the rows with `meta.format: 'pairs'`. G3 and G4 are unchanged (one box per factor).
- **Column key (multdiv):** `multdiv_column` gives `meta.keyPicture`: the finished column method, with both partial-product rows and the total in red. The demo draws it in the key view and in the last Example step. The solver reads its digits. Screenshot: `multdiv-column-key.png`.
- **`addsub_compare` G1:** has a new lowest tier (totals within 5, cube trains), so G1 now has an Easier step.
- **Demo:**
  - "Order the fractions" answers are stacked fractions in a list, and practice pages fit them in their cell.
  - Long decimal lines with no picture stay on the card: they shrink, and below 55% they wrap only between boxes.
  - The key view shows a red "Answer: ..." line from `p.key.answer`.
  - `[]/6` and `3/[]` in frames draw stacked.
  - Problem text can have several lines (`\n`), as in fact families.
- **New types:**
  - addsub: `addsub_moreless`, `addsub_factfamily`, `addsub_estimate`, `addsub_change`, `addsub_balance`.
  - multdiv: `multdiv_three`, `multdiv_primefactors`, a 3-layer order-of-operations tier; bare divisions with a remainder now match `multdiv_remainder`.
  - fractions: `fractions_dec_digit`, `fractions_dec_units`, `fractions_dec_missing`, `fractions_dec_sequence`, `fractions_decompose`, `fractions_make_whole`, `fractions_dec_partwhole`, `fractions_as_division`, `fractions_dec_div_dec`.
- **Coverage** (`coverage.json`):

| Strand | Before | Now |
|---|---|---|
| Addition and Subtraction | 522 of 1,493 (35%) | 586 (39%) |
| Multiplication and Division | 480 of 1,834 (26%) | 532 (29%) |
| Fractions | 985 of 2,274 (43%) | 1,160 (51%) |

- **Percentages:** there are no percentage problems in the strand's 2,274 lesson problems, so none were added.
- **Screenshots (1366 x 768), all in `handoff/regen-strands/`:**
  - New: `multdiv-factors.png`, `multdiv-factors-key.png`, `multdiv-column-key.png`, `multdiv-three.png`, `multdiv-primefactors.png`, `multdiv-orderops-layers.png`, `multdiv-area-key.png`, `multdiv-divide-key.png`, `addsub-moreless.png`, `addsub-factfamily.png`, `addsub-estimate.png`, `addsub-change.png`, `addsub-balance.png`, `addsub-compare-g1-easier.png`, `fractions-practice-order.png`, and `fractions-<type>.png` for the 9 new fraction types.
  - Re-shot: the other `addsub-*` and `fractions-*` shots, plus `multdiv-groups.png`, `multdiv-machine.png` and `multdiv-remainder.png`.
- **Known limits:**
  - G5 factor-pair boxes still show how many digits each factor has.
  - The `hopsChart` in `regen.js` uses fixed 64-unit columns, so 6- and 7-column charts (738 ÷ 1,000) draw small on a 4-card demo; they are fine on full slides. The fix belongs to the `regen-engine-2` owner.
  - G4 estimate lines and long balance lines wrap between boxes on the narrow demo.
  - The rest is mostly word problems, True or False, Tiny's mistakes and reasoning items.

### Questions for Tim (round 3), each with a recommendation
1. **G5 factor pairs:** blank rows with "Some rows may be empty." Is this the layout you want? Recommendation: yes.
2. **Factor-pair boxes:** should every box also be the same width, so the digit counts are hidden too? Recommendation: not yet, since the row count already hides how many pairs there are.
3. **PK "First 4 ducks. Now 1." problems:** should the counter version (`addsub_change`) stand in for them? Recommendation: yes (about 10 more PK problems).
4. **Two-part problems** ("Find 10 less and 10 more than 32", "Find the rule. Find the next term."): Recommendation: one question per regenerated problem (DESIGN_RULES 3).
5. **Long lines on the narrow demo:** should they wrap between boxes below 55%, or shrink further? Recommendation: wrap.

## Round 4 (4 Dec): Tim's answers to the round 3 questions (SPED_ELL_DECISIONS.md, "Practice engine")
1. **G5 factor pairs:** keep the fixed rows with "Some rows may be empty." No change was needed.
2. **PK change problems regenerate with counters:**
   - `addsub_rules.json`: "not yet" now starts with an exception for PK "First 4 ducks. Now 1. How many ...?" problems, and `addsub_change` also matches "First Ali had 10 shells. Now there are 5."
   - PK coverage: 31 of 52 (was 22). "First 6. Now 8. Color ..." and "Draw an X ..." still count as "not yet" (they ask for drawing).
   - Lesson error found: PK "The train: first 8 children at the station. Now 5. How many got on?" (the number goes down, so children got off).
3. **Two-part problems:** one card with one number line. New type `addsub_lessmore` (K to G2): 1, 10 or 100 less and more.
   - The start number is in the middle, with a red minus hop and a green plus hop, and the answer boxes sit where each hop lands (mockup `handoff/mockups/coord-grid/two-part-problems.png`, choice C).
   - The boxes are in the picture: `<foreignObject data-slot="i">` with `meta.slots`. The demo fills each slot with answer box i, sized to fit, and skips the answer row.
   - The solver checks: the start number in the middle; both hops start there, are the same length and go one each way, red minus and green plus; each box is where its hop lands.
   - The drawing audit now also checks that a box fits its place in the picture.
   - "Find 10 less and 10 more than 32" (5 G1 lesson problems) now matches this type.
   - Screenshots: `addsub-lessmore.png` (key) and `addsub-lessmore-practice.png` (practice page and key).
   - The same idea for other two-part problems is not built yet. The next one would be the sequence "Find the rule. Find the next term." in `fractions_dec_sequence`: a box on the hop for the rule and a box where it lands for the next term.
4. **Long lines (answer updated by Tim):**
   - An addition or subtraction with big numbers (4,527 + 1,386) is written as a column problem in grades that have the column method. Other long lines wrap between boxes.
   - Checked: no strand type writes such a sum as one line. `addsub_column` (G2 to G4) already uses the column look. Decimal sums are short (9.94 + 6.49). The big-number lines in compare, fact family, estimate and balance problems are reasoning, not a sum to work out.
   - Adding ones, tens or hundreds to a big number (2,999 + 5, 8,639 + 700) is mental math and stays on one line.
   - New runner check, G2 and up: a frame `a ± b = []` where one number is 1,000 or more and the other is a "real" number (100 or more, with more than one non-zero digit) fails. It passes with 0 failed.
5. **Coordinate grids** (big grid, blue x axis, red y axis, matching boxes): none of the three strands draws a coordinate grid. The rule belongs to whoever owns geometry and position, and to the lesson generators.
- **Tests:**
  - `strands_test.js 60`: 65,895 problems, 1,152,684 checks, 0 failed.
  - Drawing audit: 0 problems in 69 types. `DRAWING_AUDIT.md` and `audit/addsub_lessmore.jpg` are refreshed.

## Shared pieces (addsub helper)
- Done: `lessons/regen/strands_test.js` (runner; loads every `strands/*.js` and `*_test.js`; skips the Easier/Harder order check only where the lesson tier has no step, and lists those), `lessons/regen/coverage_strands.py` (all strands, rules from `strands/<name>_rules.json`; its own copy of the lesson reader, so the `work: True` crash in `G2_Multiples_of_10` is handled here; `coverage.py` is not edited, as agreed), `lessons/regen/demo_strands.html` (lists every strand type; fits long equations and many boxes on the card by shrinking the whole line, wrapping only between boxes below 70%; bold commas at 1.7 times the digit font; stacked fraction answers as Tim picked, mixed numbers, and fraction lists (`meta.format: 'fractions'`); text fractions drawn stacked; generated versions never repeat the lesson problem), README contract.
- Both shared fixes from the multdiv helper are done; `multdiv-tens/orderops/compare/factors.png` re-shot and checked by eye.
- Tests: `node lessons/regen/strands_test.js 60` with all three strands: 56,475 problems, 886,651 checks, 0 failed. `menus_test.js`: 110 passed, 0 failed.
- Coverage (`handoff/regen-strands/coverage.json`): Addition and Subtraction 522 of 1,493 (35%); Multiplication and Division 480 of 1,834 (26%; `G4_Multiples` has no lesson file); Fractions 985 of 2,274 (43%).
- Half-done: the fraction-list rendering (`meta.format: 'fractions'`) is in the demo but not yet screenshotted; no `fractions-*.png` screenshots yet (fractions helper's list).
- Next steps: screenshot `demo_strands.html?type=fractions_order` and the other fraction types; ask the coordinator to let `finish()` use `meta.answerText` and to add `canHarder()` next to `canEasier()` in `regen.js`.

## Addition and Subtraction (`addsub`)
- Done. Files: `lessons/regen/strands/addsub.js`, `addsub_test.js`, `addsub_rules.json`. 9 types (number, picture and model problems; no word problems):
  - `addsub_objects` add or take away, two-color counters in ten frames, crossed out for take away (PK to G1), `addsub_bond` part-whole model, missing part (K to G2: within 5, 10, bonds to 10, 20, 100 in tens, complements to 100 and 1,000), `addsub_numberline` hops of 1 on a number line (K to G2, across a 10, up to 4 digits), `addsub_tens` add or subtract 1s, 10s or 100s with base-ten blocks (G1, G2), `addsub_column` column method with place value headers, 0, 1 or 2+ exchanges, 2 to 6 digits (G2 to G4), `addsub_missing` missing number with a proportional bar model (G1 to G4), `addsub_compare` compare number sentences, cube trains at the easiest level (G1, G2, G4), `addsub_three` three or four numbers, bond to 10 first (G1, G2), `addsub_double` doubles with two equal ten frames (K to G2).
  - Each type: tiers per grade, Easier and Harder steps, 2 to 4 short steps with Say lines, a common mistake, Qatar names in story lines, the lesson's own problems as demo Originals.
- Tests: `node lessons/regen/strands_test.js 60 addsub`: 9,585 problems, 151,297 checks, 0 failed. The solvers read the frame and count the picture (counters, crosses, part-whole circles, bar widths, hops from the start dot, column digits, cube trains, blocks); a mutation run with broken pictures was caught.
- Coverage: 522 of 1,493 (35%). By grade: PK 4/52, K 101/409, G1 133/339, G2 197/433, G3 40/100, G4 47/160. A spot check of 40 matches found about 32 right, so read these as estimates. The rest: word problems (from checked banks later), true or false, Tiny's mistakes, fact families, drawing.
- Screenshots (1366 x 768): `handoff/regen-strands/addsub-objects.png`, `addsub-bond.png`, `addsub-numberline.png`, `addsub-numberline-g2.png`, `addsub-tens.png`, `addsub-column-key.png`, `addsub-missing.png`, `addsub-compare.png`, `addsub-three.png`, `addsub-double.png`, `addsub-example.png`, `addsub-practice-key.png`.
- Known limits: on the narrow 4-card demo the number line is small (full slides are wider); G2 Harder in `addsub_missing` can reach 4 digits; `addsub_compare` G1 at the lowest tier has no Easier step.

### Questions for Tim (addsub)
1. Column problems show the column picture with an empty answer row AND the joined answer box. Keep both? Recommendation: keep the joined box as the one answer place (DESIGN_RULES 1) and treat the dashed row as work room.
2. When a lesson problem is already at the hardest tier, should Harder be hidden (like Easier)? Recommendation: yes, add `canHarder()` beside `canEasier()`.

## Multiplication and Division (`multdiv`)
- Done. Files: `lessons/regen/strands/multdiv.js`, `multdiv_test.js`, `multdiv_rules.json`. Screenshots: `handoff/regen-strands/multdiv-*.png` (1366 x 768).
- 15 types (number, picture and model problems; no word problems):
  - `multdiv_groups` equal groups on plates (G1-G3), `multdiv_array` arrays, write the × fact (G2-G3), `multdiv_share` share or group counters (G1-G3), `multdiv_double` double and halve with red/yellow counters (K-G2).
  - `multdiv_fact` times-table facts 2-12, × and ÷ (G2-G4), `multdiv_missing` missing number in a × or ÷ fact (G2-G4), `multdiv_compare` <, > or = (G2-G3).
  - `multdiv_tens` × and ÷ with multiples of 10, 100, 1,000 (G3-G5; plain × 10/100/1,000 stays with the CPV `times10` hops type), `multdiv_column` column multiplication up to 4-digit × 2-digit, with partial-product rows (G3-G5), `multdiv_area` area model (G3-G4).
  - `multdiv_divide` short division, up to 5-digit ÷ 1-digit and 4-digit ÷ 2-digit (G3-G5), `multdiv_remainder` division with remainders, answer like `6 r 3` (G3-G5), `multdiv_factors` all the factors (G3-G5), `multdiv_orderops` order of operations (G5), `multdiv_machine` 1- and 2-step function machines, forward and back (G4-G5).
  - Every type has 3 to 7 tiers, an Easier and a Harder step, worked steps, a common mistake, and the lesson's own problems as demo Originals.
- Tests: `node lessons/regen/strands/multdiv_test.js 60`: 26,044 problems, 396,496 checks, 0 failed. `node lessons/regen/strands_test.js 60 multdiv`: 26,025 problems, 374,717 checks, 0 failed. The solvers read the numbers and the pictures (counters, array rows, plates, area-model headers, column digits, bus-stop digits, machine boxes), not the answer. A changed-answer run was caught.
- Coverage: 472 of 1,808 lesson problems (26%). By grade: PK 0/76, K 15/35, G1 8/19, G2 96/267, G3 142/466, G4 111/395, G5 100/550. Most of the rest are word problems, reasoning, strategy steps ("use 4 × 10 + 4 × 2") and true/false items.
- Known limits:
  - Bare "divide with remainders" items in G4/G5 long division lessons match `multdiv_divide`, which makes problems with no remainder.
  - A few 2-digit ÷ 1-digit prereqs with a quotient over 12 (80 ÷ 4) match `multdiv_fact`.
  - Half practice pages in G1 can hold at most 4 problems on Easier (few small even numbers).
- For the shared-pieces owner (both DONE by the addsub helper, see Shared pieces):
  - `coverage_strands.py` stops on this strand: `coverage.py` `rows()` does `prompt + " | " + work`, and lesson `G2_Multiples_of_10` has a work field that is `True`. Done in `coverage_strands.py`'s own reader.
  - `demo_strands.html`: problems with no picture draw the frame at 1.6 times size, so long equations run out of the card (`multdiv-tens.png`, `multdiv-orderops.png`, `multdiv-compare.png` Harder). Many answer boxes outside a frame also run past the card edge (`multdiv-factors.png`). Fix: scale `--fs` down with the frame length, and let `.ans` wrap.

### Answers from Tim (Tim, 4 Dec)
1. Factors: G3 and G4 keep one box per factor (done, no change). G5 asks for factor pairs: one pair of joined boxes per pair, and the number of boxes may not hint how many factors there are (a fixed set of pair rows with a "some rows may be empty" note, or another fair layout that can be tested). **To do.** Note: the shared runner needs every answer part to be digits with one box per digit, so empty rows cannot be blank answers. This needs either a runner change or a layout such as "write 0 in a row you do not need".
2. Remainders: only "6 r 3". Done (this is how `multdiv_remainder` already works).
3. Column multiplication key: show both partial-product rows and the total in red. **To do.** The engine and demo have no key picture yet; plan: `meta.keyPicture` from `multdiv.js`, and the demo shows it in the key view (shared-pieces owner).
- Also to do: checks for 1 and 3 in `multdiv_test.js`, a new `multdiv-factors.png` and a key shot of a 2-digit column problem.

### Questions for Tim (multdiv, answered above)
1. Factors: the number of boxes shows how many factors there are. Keep it, or ask for factor pairs instead? Recommendation: keep it for G3-G4 (it is a helpful check), and use factor pairs for G5.
2. Division with remainders in G5: write the answer as `6 r 3` only, or also as a fraction or decimal? Recommendation: `6 r 3` only for now; fractions and decimals belong to the Fractions strand.
3. Column multiplication by a 2-digit number: should the key show the partial products? Recommendation: yes; the steps already list them, so the key can show them too.

## Fractions (`fractions`)
Files: `lessons/regen/strands/fractions.js` (28 types), `fractions_test.js` (solvers), `fractions_rules.json` (coverage rules).
- **Fraction box: stacked (Tim, 4 Dec).** `meta.format: 'fraction'` = `ans [numerator, denominator]`; `'mixed'` = `ans [whole, numerator, denominator]` (whole box to the left, centered beside the stacked fraction). `'fractions'` (ordering a list) = `ans [n1, d1, n2, d2, ...]` with `meta.groups = [[0,1],[2,3],...]`: **the demo does not draw this one stacked yet** (it shows the boxes in a row); please add it in `demo_strands.html` (shared owner). Every type also sets `meta.answerText` (the answer as a teacher reads it: `2 3/4`, `1/9, 3/9, 5/9`), because `p.answer` for a mixed number reads `2/3/4` (one `join` string). Recommendation for the coordinator: when merging, let `finish()` use `meta.answerText` for `p.answer` and `key.answer`.
- Decimal answers use the engine's circles (`'0.47'`). Decimal points in given numbers are big and bold in pictures (a bold tspan); in prompt and frame text the renderer should do the same.
- Types and grades:
  - Pictures and models: `fractions_parts` (how many equal parts, G1 to G3), `fractions_shaded` (what fraction is shaded, bars and circles, G1 to G4), `fractions_numline` (fraction or mixed number at the arrow, G3 to G5), `fractions_dec_shaded` (tenths bars and hundred squares as a decimal or a fraction, G3 to G5), `fractions_dec_numline` (tenths, hundredths, thousandths, G3 to G5), `fractions_dec_pv` (place value chart with counters, G3 to G5).
  - Fractions: `fractions_of_amount` (G1 to G5, bar model at the easier levels), `fractions_whole` (find the whole, G1, G4, G5), `fractions_equiv` (missing number, bars at the easier levels, G3 to G5), `fractions_simplify` (G4, G5), `fractions_compare` (same denominator, same numerator, related, any, greater than 1; G3 to G5), `fractions_order` (G3 to G5), `fractions_improper_to_mixed` (G3 to G5, circles at the easier levels), `fractions_mixed_to_improper` (G4, G5), `fractions_addsub` (same, related and any denominators, totals over 1, mixed numbers with and without breaking a whole; `op` + or −; G4, G5), `fractions_times_whole` (G4, G5), `fractions_times_fraction` (area model at the easiest level, G5), `fractions_div_whole` (G5), `fractions_div_unit` (G5).
  - Decimals: `fractions_dec_convert` (fraction to decimal, words to decimal with `form: 'words'`, decimal to fraction with `dir: 'tofrac'`), `fractions_dec_compare`, `fractions_dec_order`, `fractions_dec_round` (whole number, 1 or 2 decimal places; G5 says "nearest tenth"), `fractions_dec_addsub` (exchange, different decimal places), `fractions_dec_complement` (make 1 or 10; G3, G4), `fractions_dec_muldiv` (decimal × whole number or decimal, decimal ÷ whole number; G5), `fractions_dec_shift` (× and ÷ by 10, 100, 1,000 with hops, `exp: true` writes 10² ...), `fractions_dec_partition`.
- Every picture is drawn from parts the checker counts: bar parts have exactly equal widths and touch, circle parts have exactly equal angles, grids have equal squares. Easier levels add the picture (bars, circles, bar model) and smaller numbers; Harder removes it or adds an exchange, a second whole or a new denominator.
- Not word problems. No percentages: the strand's lessons have no percentage problems.
- Tests: `node lessons/regen/strands/fractions_test.js 60`: 20,865 problems, 360,639 checks, **0 failed**. The shared runner (`node lessons/regen/strands_test.js 60`) with all three strands: 0 failed.
- Coverage (`coverage_strands.py`): **985 of 2,274 lesson problems (43%)**: G1 60 of 177, G2 2 of 39, G3 180 of 486, G4 452 of 922, G5 291 of 650. Not yet: True or False, Tiny's mistakes, circle/shade/draw, word problems with measures or money, fraction families and walls, decompose in two ways, sequences, missing-value × and ÷, value of a digit in a decimal.
- Done: screenshots at 1366 x 768, `handoff/regen-strands/fractions-<type>.png` (28 types, key on), plus `fractions-example-addsub.png` and `fractions-practice-improper-to-mixed.png`. Checked: equal parts, stacked boxes, decimal circles. Ordering frames now use commas between items.
- For the shared demo owner (both DONE: stacked lists and fitted lines, see Shared pieces): (1) format `fractions` answers show in one row and run off the card (needs a stacked list); (2) a frame with no picture uses `--fs:1.6`, so long decimal frames (`fractions-dec-addsub.png`, `fractions-dec-partition.png`) run off the card or shrink the boxes too much.
- Half-done: nothing. Next steps: the two demo fixes above (shared owner); more coverage (value of a digit, decompose two ways, missing-value × ÷).
- Questions for Tim (fractions): 1. Key text: use `meta.answerText` (`2 3/4`) for the key? Recommendation: yes. 2. Percentages: none in the strand's lessons; add later? Recommendation: wait until lessons have them.


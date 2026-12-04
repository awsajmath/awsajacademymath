# Regenerate strands: status

Branch `regen-strands`. Plug-in contract: `handoff/regen-strands/README.md`.
Decided (Tim): story names and contexts are **Qatar names and Qatar settings**, with US spelling.

## Shared pieces (addsub helper)
- Done: `lessons/regen/strands_test.js` (runner), `lessons/regen/coverage_strands.py`, `lessons/regen/demo_strands.html`, README contract.
- Left: final screenshots and coverage numbers once all strands are in.

## Addition and Subtraction (`addsub`)
- In progress.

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
- For the shared-pieces owner (not my files):
  - `coverage_strands.py` stops on this strand: `coverage.py` `rows()` does `prompt + " | " + work`, and lesson `G2_Multiples_of_10` has a work field that is `True`. Fix: use `w if isinstance(w, str) else ""`. I ran coverage with that patch outside the repo.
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
- For the shared demo owner: (1) format `fractions` answers show in one row and run off the card (needs a stacked list); (2) a frame with no picture uses `--fs:1.6`, so long decimal frames (`fractions-dec-addsub.png`, `fractions-dec-partition.png`) run off the card or shrink the boxes too much.
- Half-done: nothing. Next steps: the two demo fixes above (shared owner); more coverage (value of a digit, decompose two ways, missing-value × ÷).
- Questions for Tim (fractions): 1. Key text: use `meta.answerText` (`2 3/4`) for the key? Recommendation: yes. 2. Percentages: none in the strand's lessons; add later? Recommendation: wait until lessons have them.

## Questions for Tim (multdiv)
1. Factors: the number of boxes shows how many factors there are. Keep it, or ask for factor pairs instead? Recommendation: keep it for G3-G4 (it is a helpful check), and use factor pairs for G5.
2. Division with remainders in G5: write the answer as `6 r 3` only, or also as a fraction or decimal? Recommendation: `6 r 3` only for now; fractions and decimals belong to the Fractions strand.
3. Column multiplication by a 2-digit number: should the key show the partial products? Recommendation: yes; the steps already list them, so the key can show them too.

## Questions for Tim
- (none yet)

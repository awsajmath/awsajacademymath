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

### Questions for Tim (multdiv)
1. Factors: the number of boxes shows how many factors there are. Keep it, or ask for factor pairs instead? Recommendation: keep it for G3-G4 (it is a helpful check), and use factor pairs for G5.
2. Division with remainders in G5: write the answer as `6 r 3` only, or also as a fraction or decimal? Recommendation: `6 r 3` only for now; fractions and decimals belong to the Fractions strand.
3. Column multiplication by a 2-digit number: should the key show the partial products? Recommendation: yes; the steps already list them, so the key can show them too.

## Fractions (`fractions`)
- (teammate)

## Questions for Tim
- (none yet)

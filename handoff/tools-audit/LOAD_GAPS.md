# Load this problem: completeness (Work step 2 as analysis, report only)

Date: 4 Dec 2026. Rule checked (TOOLS_PLAN decision 4 and the bug note): **the loaded tool must show every number and model
the problem gives, with the answer hidden.**

## Short answer

- **About 1 problem in 4 loads a tool that misses part of the problem.** Hand check of a random sample of 210 problems
  (30 per grade, PK to G5): **50 gaps (23.8%, 95% range about 18% to 30%)**. Weighted by grade over the 21,575 problems
  that have a tool config, that is **about 5,500 problems** (range about 4,000 to 6,500). An automatic check of all
  problems agrees once calibrated (about 5,800, see below).
- Gaps rise with grade: PK 2/30, K 3/30, G1 8/30, G2 7/30, **G3 13/30**, G4 9/30, G5 8/30.
- Kinds of gap in the sample: **second number of the calculation missing** 17 (34%), **two models needed, one loaded**
  14 (28%), **lengths / measures of a shape missing** 7 (14%), other 12 (wrong numbers, missing picture or distractors).
- **Answer shown on load** (not hidden): 15 of 210 (7%), about **1,500 problems**. In 269 problems the ★1 fraction bar is
  shaded to the answer value.
- Also: **108 problems have no tool config at all**, and in **764 problems the ★1 tool is a planned tool that is not built**
  (gray "coming soon" chip), so ★1 loads nothing.
- And by default **nothing loads at all**: Settings > Tools > "Open tools with this problem's numbers" is off unless a
  teacher turns it on (`lessons/player/tk/tk.js` `loadProblem()`: unset = `navigator.webdriver`, so only test browsers load).

## The ½ vs 5/10 fraction bar problem

The data has one **fraction bar** config per problem and the tool has one denominator for all its bars
(`fractionbar.js` `init`: `d` is shared by every bar), so a ½ bar and a tenths bar can never load together.

Best match for the reported bug: **G3 "Halves and quarters as decimals", Check C** (`lessons/g3-halves-and-quarters-as-decimals/`, `pre-2`):
"1 half = ___ tenths". ★1 is `{"k": "fractionbar", "den": 10, "shaded": 5}`: it draws only the **5/10 bar** (which is also
the answer, shown), and **no ½ bar**. ★2 (number line 0 to 1 in tenths, mark 5/10) and ★3 (fraction wall rows 1 and 10,
5 tenths shaded) do not show ½ either; the support card's concrete tool is the same 5/10 bar.

The same pattern (½ given, only a tenths bar loaded):

| Lesson | Problem | Problem text | What loads |
|---|---|---|---|
| g4-equivalent-fractions-and-decimals | youdo-5, Extra Practice 4 ★★ | Write 0.5 as a fraction in 2 ways: 0.5 = ?/10 = ?/2 | ★1 fraction bar 5/10 only (the old tools row had two bars, 5/10 and 1/2; the ★ row kept one) |
| g5-equivalent-fractions-and-simplifying | ido-2, I Do 3 | Use the bars. Simplify 5/10 (slide shows a 5/10 bar and a ½ bar) | ★1 fraction wall rows 1, 2, 10 with a line at 5/10 (½ row not shaded); ★2 fraction bar 5/10 only |
| g5-decimal-and-fraction-equivalents | pre-2, Check C | Write 1/2 as a decimal | ★3 fraction bar 5/10 (answer form, no ½) |
| g4-add-fractions-within-1 | youdo-7, Extra Practice 4 ★★★ | Mo says 2/5 + 1/10 = 1/2. Is Mo right? | ★1 fraction bar 5/10 (the answer), no 2/5, 1/10 or 1/2 |
| g4-add-fractions-with-total-greater-than-1 | youdo-6, You Do 4 ★★★ | Find 3/5 + 1/2 + 6/10 | ★1 fraction bar 17/10 (the answer) |
| g5-mixed-questions-with-fractions | pre-2, Check C | 1/2 × 3/5 = | ★1 fraction bar 3/10 (the answer) |

Wider: **331 problems** have a single-model fraction tool as ★1 (fraction bar 170, mixed numbers 132, decimal grid 29),
give 2 or more fractions, and load only one of them. Of the 905 problems with fraction bar as ★1, 100 give fractions with
2 or more different denominators. Typical: "Find 1/2 + 3/4" loads one bar of quarters shaded 5 (the answer), and neither
addend.

## How a problem's tool config is built

1. **Authoring** (Python, `lessons/_kit/lessons.py`): each problem note is `_gd(tools=[...], best=[...], support=...)`, or
   `set_best(L, {...})` at the end of a lesson def (`lessons/_kit/defs/*.py`, 722 defs call it). `best` is "the problem's
   2-3 best tools, ranked best first", each a tool config dict (`{"k": key, ...setup}`). Keys are checked by
   `tools_catalog.py` (`validate_best`), **which is not in the repo** (imported but missing).
2. **Built data** (`lessons/<lesson>/index.html`, `window.LESSON.guideProblems[key].html` and `guideSlides[i]`): the note
   HTML carries `<div class="gbest" data-src="best" data-best='[cfg, ...]' data-meta='{key: {name, why}}'>` (★ row),
   `<div class="gtools" data-tools='[...]'>` (older tools row) and `<div class="gstool" data-role="concrete|visual" data-best='[...]'>`
   (support card tools).
3. **Player** (`lessons/player/player.js`): `currentProblem()` (sheet: `sheetQ`; slides: `slideProblem(pop or pick)`) names
   the problem on screen; `bestTop()` copies that problem's `.gbest` row (or, with no ★ row, the first 3 of `.gtools`, labeled
   "Tools") to the top of the guide; `bestFill()` draws **at most 3** buttons (`list.slice(0, sup ? 2 : 3)`). A tap calls
   `TOOLS[k][1](cfg)` -> `AwsajTK.open(key, cfg)` (`tk.js` `openWin`) -> `mount()` -> the tool's `def.init(cfg)`.
   A tool opened from the Tools menu with no config gets `setupFor(key)`: the first config for that key in the ★ row,
   support card or tools row. A tool left open when the problem changes is rebuilt by `problemChanged()` the same way.
4. **Default blank**: `openWin` drops the config (`cfg = { k }`) unless "Open tools with this problem's numbers" is on.

Current shape of the data: ★ rows exist for 16,534 problems (2,457 with 2 tools, 14,077 with 3); 5,041 problems have only
the old tools row, 108 have nothing. Each config is the setup of one tool, not a description of the problem, so nothing
says which numbers of the problem it must contain.

Side finding: `currentProblem().text` (used by feedback and the tool window's problem label) loses fraction slashes, because
`nav.js` `cleanText()` reads `.sfrac` as plain text: "Use the bars. Simplify 5/10" becomes "Simplify 510".

## Method

1. **Extraction (all 935 lessons, 21,683 problems).** Playwright opened every lesson at 1920 x 1080 and, for every item in
   `AwsajNav.toc`, read the problem's text from the slide cell (with SVG labels and stacked fractions written as `a/b`),
   the shown answer, and the ★ row, tools row and support configs from its note.
2. **Automatic check (all problems).** Numbers in the problem text before "Answer:" (whole numbers, decimals, percents,
   fractions, mixed numbers, times) were matched against the ★1 config: a number counts when it is a config value, a fraction
   is a numerator / denominator pair (or a shaded / den pair), or it lies on a number line, track, ruler or chart range
   that the config sets. Result: **8,913 problems (41%) flagged** for ★1; 5,603 (26%) where no tool in the ★ row has every
   number. The list is `load_gaps_flagged.csv` (grade, lesson, problem key, ★1 tool, missing numbers, config, text).
3. **Hand check (210 problems).** A seeded random sample, 30 per grade, judged by hand against the rule (are all given
   numbers and models in the ★1 load; is the answer hidden). Judgments: `sample_210.csv`.
4. **Calibration.** Against the hand check, the automatic flag has precision 0.55 and recall 0.84 (42 true, 35 false
   flags, 8 missed). 8,913 x 0.55 / 0.84 = about **5,800**, close to the sample estimate of 5,500. False flags are mostly
   numbers that are only labels (axis numbers drawn on the slide, "in 2 ways", answer choices); missed gaps are problems
   whose numbers are only in a picture (5,218 problems have no number in their text at all, so a text check cannot test them).

## The 50 gaps found in the hand check

| Grade | Lesson | Problem | Problem (short) | ★1 loads | What is missing |
|---|---|---|---|---|---|
| PK | pk-copy-and-continue-simple-patterns | pre-0 Check A | Circle the banana | objects: 1 apple | the banana (label says "hold a real banana") |
| PK | pk-manipulate-shapes | ido-1 I Do 2 | Make the boat. Flip the shape | tangram, empty | the boat outline |
| K | k-subtraction-take-away-how-many-left | exit-0 Exit 1 | 8 counters. Cross out 2 | ten frame 8 | the 2 taken away |
| K | k-subtraction-take-away-cross-out-how-many-left | exit-1 XP 7 | First 5. Then 3 taken away | counters 5 | the 3 taken away |
| K | k-subtraction-take-away-how-many-left | youdo-0 You Do 1 | 9 counters. 4 taken away | ten frame 9 | the 4 taken away |
| G1 | g1-count-money-pounds-notes-and-coins-us-dollars-cents | warm-3 | 40 + 10 = | bundles 4 tens | the 10 |
| G1 | g1-bonds-to-100-tens | pre-2 Check C | 60, 70, 80, ___ | base 10: 100 | 60, 70, 80 (loads a different number) |
| G1 | g1-add-and-subtract-10s | youdo-1 XP 1 | 4 boxes of 10, buys 3 more: 40 + 30 | base 10: 40 | the 30 |
| G1 | g1-count-money-pence-us-dollars-cents | youdo-6 You Do 6 | Who has more money? (2 people) | coins: one person's set | the second set (two models) |
| G1 | g1-recognise-the-equivalence-of-a-half-and-two-quarters | wedo-1 We Do 2 | 2/4 shaded; same as 1/4 or 1/2? | fraction bar 2/4 | the 1/2 to compare (two models) |
| G1 | g1-subtract-from-a-10 | wedo-1 We Do 2 | 20 − 7 = 23 and 30 − 7 = 33? | double ten frame 10 + 10 | 7, 30, both calculations |
| G1 | g1-odd-and-even-numbers | warm-3 | 15 − 7 = | ten frames 15 | the 7 |
| G1 | g1-missing-number-problems | We Do 3 | 7 = 4 + ?; 34 − 7 = 30 − ? | part-whole 7, 4 | 34, 30 |
| G2 | g2-reasoning-with-fractions-of-an-amount | ido-0 I Do 1 | 15 balloons, 3/5 red | bar model 15 in 5 | the 3/5 (red part) |
| G2 | g2-reasoning-about-multiplication | ido-1 I Do 2 | 2 × 6 ○ 7 × 2 | array 2 × 6 | 7 × 2 (two models) |
| G2 | g2-add-up-to-four-two-digit-numbers | ido-0 I Do 1 | 23 + 14 + 31 | bundles 23 | 14 and 31 |
| G2 | g2-find-change-us-dollars-cents | warm-0 | 100 − 40 = | bundles 10 tens | the 40 |
| G2 | g2-spot-the-pattern | youdo-7 XP 6 | 476 in, + 200 + 20 + 2 | place value chart 476 | the 3 steps |
| G2 | g2-solve-shorter-by-problems-using-bar-models | ido-1 I Do 2 | rope 40, string 12 shorter | bar model compare, diff "?" | the 12 |
| G2 | g2-multiply-by-4 | We Do 3 | 9 cards at 4 dirhams | coins 4 x 1 dh | the 9 |
| G3 | g3-divide-by-100 | wedo-0 We Do 1 | 900 ÷ 100 | counters 9 (the answer) | 900 and 100 |
| G3 | g3-divide-a-1-digit-number-by-10 | wedo-3 We Do 4 | 2 ÷ 10 ○ 10 ÷ 2 | number line marks 0.2 and 5 (answers) | the two divisions |
| G3 | g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l | ido-2 I Do 3 | cup 250 mL or L; bucket 10 mL or L | jug 250 mL | the bucket (two models) |
| G3 | g3-order-numbers-to-10000 | youdo-2 XP 2 | smallest of 6,180 6,175 6,190 6,241 | place value chart 6,175 (answer) | the other 3 numbers |
| G3 | g3-perimeter-of-polygons | ido-1 I Do 2 | perimeter: 3, 6, 10, 10 cm | trapezoid, no lengths | all 4 side lengths |
| G3 | g3-compare-areas | youdo-1 You Do 2 | smaller area of 2 shapes | one 8 x 2 grid | the second shape |
| G3 | g3-convert-mixed-numbers-to-improper-fractions | We Do 3 | 2 1/3: Teddy 3/3, Alex 6/3 | mixed number 2 1/3 | the two claims |
| G3 | g3-partition-numbers-to-1000 | youdo-7 XP 4 | ? = 900 + 40; 700 + 5; 60 + 3 + 200 | place value chart 940 (answer) | all parts, 2 of 3 items |
| G3 | g3-estimate-answers | ido-0 I Do 1 | QR 900, bike 437, helmet 266 | number line 400-500, 437 | 266 and 900 (in ★2 / not at all) |
| G3 | g3-equivalent-fractions-on-a-number-line | pre-2 Check C | line from 1 to 2 in quarters | fraction wall 1, 4 (0 to 1) | the 1 to 2 range |
| G3 | g3-make-a-whole-with-tenths | youdo-5 XP 4 | 4 pairs: which make 1? | decimal grid 0.3 + 0.7 | the other 3 pairs |
| G3 | g3-subtract-from-mixed-numbers | wedo-2 We Do 3 | 2 4/8 − 7/8 | mixed number 2 4/8 | the 7/8 |
| G3 | g3-round-to-the-nearest-1000 | youdo-4 XP 3 | 6 numbers round to 9,000? | line 8,000-10,000, 5 marks | 938 |
| G4 | g4-lengths-and-angles-in-shapes | youdo-1 You Do 2 | missing lengths a and b | rectangle, no lengths | the given lengths |
| G4 | g4-efficient-division | wedo-2 We Do 3 | 15 ÷ 5 = 3; 150, 1,500, 1,515 ÷ 5 | place value chart 1,515 | the fact and 2 of 3 divisions |
| G4 | g4-multiply-a-mixed-number-by-an-integer | youdo-3 You Do 2 | 2 2/5 m, 4 ribbons | part-whole 2 2/5 | the 4 |
| G4 | g4-area-of-compound-shapes | ido-0 I Do 1 | lengths 2, 3, 6, 5, 8, 8 cm | 8 x 8 grid | the shape and its lengths |
| G4 | g4-perimeter-of-polygons | youdo-1 You Do 2 | regular hexagon, sides 4 cm | hexagon, no length | 4 cm |
| G4 | g4-subtract-two-mixed-numbers | youdo-4 XP 3 | 2 1/4 − 1 5/8 | mixed number 2 2/8 | 2 1/4 as given, 1 5/8 |
| G4 | g4-draw-lines-and-angles-accurately | youdo-6 You Do 6 | 6 cm line, 50°, 4 cm | blank 15 cm ruler | 6, 50, 4 |
| G4 | g4-convert-units-of-length | wedo-3 We Do 4 | 45 mm = 450 cm? | cm-mm table rows 1 to 4 | 45 and 450 |
| G4 | g4-use-known-facts-to-add-and-subtract-decimals-within-1 | warm-2 | rectangle 8 cm by 5 cm | 10 x 7 grid | 8 and 5 (wrong numbers) |
| G5 | g5-multiplication-as-scaling | pre-1 Check B | 3/4 × 1/2 | fraction bar 3/8 (answer) | 3/4 and 1/2 |
| G5 | g5-place-value-within-1 | youdo-5 XP 3 | 3 true/false statements | place value chart 0.4 | 0.07, 7 tenths, 10 thousandths |
| G5 | g5-divide-decimals-by-integers | ido-0 I Do 1 | 24 ÷ 2; 2.4 ÷ 2; 0.24 ÷ 2 | place value chart 2.4 | 0.24 (two models) |
| G5 | g5-reasoning-tasks | ido-2 I Do 3 | odd one out: 1/2, 0.5, 5/10, 0.05 | decimal grid 0.50 | 1/2, 5/10, 0.05 (four models) |
| G5 | g5-multiply-fractions-by-fractions | pre-2 Check C | 6/40 in simplest form | factor pairs of 40 | 6 and the fraction (★2 has 6) |
| G5 | g5-draw-shapes-accurately | youdo-2 XP 3 | 7 cm line, 70° angle | protractor 70° | the 7 cm line (in ★2) |
| G5 | g5-substitution | wedo-3 We Do 4 | m = 6: 20 − 2m | rule table × 2, input 6 | the 20 |
| G5 | g5-number-line-to-10000000 | youdo-6 You Do 4 | A 2,000,000, B 5,500,000 | line 0 to 10,000,000 | A and B |

## What this means for Work step 2

- A per-problem check is possible for the 16,000 problems with numbers in their text (method above), but it needs a
  clear list of "given numbers" per problem rather than text scraping: see `BEST_TOOLS_FORMAT.md` (`gives` field).
- The fix is in two places: the **data** (configs that hold all the problem's numbers and models) and the **tools**
  (fraction bar, mixed numbers, place value chart, array, coins, part-whole and number line need a second model or row).
- Configs that preload the answer (fraction bar shaded to the sum, place value chart of the answer, counters equal to the
  quotient) need the answer moved into an `answer` field the tool hides until Show answer.

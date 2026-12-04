# Regenerate engine, Counting and Place Value: report

Branch `regen-engine`. New files only:
- `lessons/regen/regen.js`: the engine;
- `lessons/regen/regen_test.js`: the checker;
- `lessons/regen/demo.html`: the demo page;
- `lessons/regen/coverage.py`: the coverage count;
- `handoff/regen-engine/`: this report, `coverage.json` and the screenshots.

Nothing is wired into the player, and no existing file was changed.

## The engine (`lessons/regen/regen.js`)
- **No DOM in the core.** It returns plain objects and SVG strings, so it runs the same in node and in the browser (`window.Regen`).
- **Seeded.** A version code such as `v7` is hashed together with the type, the parameters and the level, using FNV-1a and mulberry32. The same lesson problem, level and code always rebuild the same problem and key on any computer. Nothing is stored.
- **API:**
  - `generate(type, params, level, seed)` returns `{prompt, story, frame, picture, focus, answer, answerParts, answerDigits, boxes, boxSize, steps[], key, readAloud, meta}`, with `level` = `same | easier | harder`.
  - `build(type, params, values)` returns the lesson's own problem (Original), drawn by the same engine.
  - `example(type, params, seed)` returns a worked twin with its steps.
  - `practicePage(items, {count: 4..12, level: same|easier|harder|mixed, layout: mixed|sections}, seed)` returns `{problems, key, code}`.
- **Answer format.** `boxes[i] = {n, commas, point, pointAt, symbol}` gives one joined digit box per number. Commas sit between digit spaces. A decimal answer gets the small circles, and the key fills the right one in red. The box size follows the grade: 2.0 cm for PK4 and KG, 1.5 cm for G1 and G2, 1.2 cm for G3 to G5.
- **Levels.** Each type has a ladder of difficulty tiers for each grade, and `params.tier` sets the lesson problem's own tier (Same):
  - **Easier** steps down to the nearest "simple" tier: smaller numbers, no regrouping, a picture.
  - **Harder** steps up. From a regrouping tier it goes to the next regrouping tier.
- **Steps** follow DESIGN_RULES 4b. Each step has short `text`, a `change` that sits beside it (for example 2 tens → 3 tens) and a teacher `say` line. The last step fills the answer.
- **Context.** Each generated version adds one short story line, using names from a checked list (Omar, Noor, Mariam and others), for example "Omar makes 427 with blocks." It is never added when it would give away the answer.
- **Safety.** A version is thrown away and made again if its answer appears anywhere in the student text or the picture.

## Problem types and coverage
`coverage.py` reads the 147 CPV lessons (from `lessons/intervention/pathways.json` and `lessons/_kit/defs`) and sorts their **2,476 lesson problems** (Check, I Do, We Do, You Do and Exit ticket; warm-up review left out). It uses wording rules and the type's grade range. **1,125 (45%) match a generator.** The other 1,351 are "not yet": word problems, true or false, Tiny's mistakes, drawing, matching, sorting and estimating. In a spot check of 40 matched problems, about 34 were right, so read these counts as estimates.

| Type | Grades | CPV problems | Lessons |
|---|---|---|---|
| Count objects (ten frame, rows, scattered) | PK4 to G1 | 252 | 80 |
| Count in steps: complete the number track (1s, 2s, 3s, 5s, 10s, 50s, 100s; on and back) | PK4 to G5 | 209 | 51 |
| Round to the nearest 10 to 100,000 | G2 to G5 | 101 | 7 |
| 1, 10, 100 ... 100,000 more or less (with exchange) | KG to G5 | 97 | 19 |
| Compare with < > = | PK4 to G5 | 96 | 16 |
| Number line: the number at the arrow | PK4 to G5 | 92 | 23 |
| Tens and ones: write the number shown (blocks; counters from 1,000) | KG to G5 | 88 | 21 |
| Partition (expanded form) | KG to G5 | 69 | 16 |
| Order numbers | KG to G5 | 53 | 8 |
| × and ÷ by 10, 100, 1,000 with hops (decimals for G5) | G3 to G5 | 32 | 6 |
| Value of a digit | G1 to G5 | 28 | 12 |
| Numerals from words | KG to G5 | 8 | 3 |

**By grade, the share that matches a generator:**
- PK4: 141 of 589
- KG: 367 of 716
- G1: 189 of 329
- G2: 140 of 294
- G3: 81 of 120
- G4: 136 of 292
- G5: 71 of 136

PK4 is low because most PK4 problems are hands-on (show me, build, match). Three PK4 sorting lessons did not import on their own and were skipped. They have no generator type anyway.

## Checker (`node lessons/regen/regen_test.js [runs]`)
The checker works out every answer on its own, never from the engine's values:
- It parses the prompt or the frame.
- It **counts the drawn blocks, counters and objects** in the picture.
- It reads number line labels and the arrow position.
- It shifts decimals as strings.
- It parses number words back to numbers.

It also checks:
- the same code gives the same problem, and different codes give new problems;
- Easier < Same < Harder on a difficulty measure the checker works out for itself, for every code;
- one digit space per digit, commas, decimal circles only for decimals, the box size for the grade;
- no answer on the student page;
- 2 to 6 short steps, each with teacher words, and the last step gives the answer;
- one hop per power of 10, and hop labels that never give the answer;
- the number line arrow lands on a tick;
- US spelling, no em dashes, no "test" or "TA";
- practice pages: 4 to 12 problems, no duplicates, the key matches the page, the same code gives the same page;
- speed.

**Result:** `node regen_test.js 200` makes 119,150 problems and runs 1,821,108 checks with **0 failed**, in 8 s. That is about 0.07 ms per problem.

## Screenshots (demo.html at 1366 x 768, retina)
- `types-moreless.png`: G2 "Find 10 more than 461" (We Do 1), Original, Same, Easier and Harder (Harder exchanges, with no picture).
- `types-count.png`, `types-partition.png`, `types-round.png`.
- `types-times10-decimal-key.png`: G5 ÷ 100 with hops and the decimal circles, key view.
- `example-step2.png` (Step 2 of 3, the current step lit in orange) and `example-done.png` (the last step fills the joined boxes in red).
- `practice-page-and-key.png`, `practice-sequence.png`: an A4 Practice page (Mixed, 8 problems, stars, "version v7" in the footer) next to its key (red digits and the common mistake).

To open the demo, serve the repository root and go to `/lessons/regen/demo.html`. URL parameters `type`, `opt`, `code`, `view=types|example|practice`, `key=1` and `step` give the same views.

## Integration plan for the coordinator (not built)
1. **Tag each lesson problem.** Each regenerable item in the paper and lesson JSON (awsaj-paper/1) gets `regen: {type, params: {grade, tier, delta, dir, ...}, values}`. A build step can fill this from `coverage.py`'s rules plus the item's own numbers. A person then checks the guesses, about 1,125 CPV items. Items with no `regen` get **no corner button**, and are grayed out ("not ready yet") in the lesson Practice dialog.
2. **The corner button (placement A).** The player loads `lessons/regen/regen.js` once. Pressing the button opens Same, Easier, Harder, Example, Practice page, Back, Forward and Original:
   - Same, Easier and Harder call `Regen.generate(type, params, level, nextCode)` and replace the slide's prompt, picture, joined boxes (`boxes`), Show steps (`steps`), Guide Say line (`steps[i].say`) and No-writing card text.
   - The history is a list of `{level, code}` per problem. Back and Forward move through it, and Original calls `Regen.build(type, params, values)`. The code shows in the problem's title bar.
   - Example calls `Regen.example(...)` and plays its steps in the player's step engine. The steps need picture actions from the tools-frame step engine; the engine provides the `change` text for each step.
   - On a PDF in the viewer, the same button sits over the problem's box from the paper JSON, and it is hidden when printed.
3. **The Practice part.** The Practice page dialog (count, level, and problem types for the whole lesson) calls `Regen.practicePage(items, opts, code)`. "PDF + show on board" turns the result into a paper JSON (one problem per slide) for the temporary 5th part, Practice. It also opens the printable page in a new tab. "Print PDF + key" prints the page and the key. Recent pages are saved in localStorage as `{lesson, date, code, opts}`, the last 10 for each lesson. "Open by code" rebuilds a page from its code.
4. **Assessment retake.** "Make retake version" is `practicePage` over the assessment's items at level `same`, labeled "Retake version · vN", with its own key.
5. **Before release.** Run `regen_test.js 1000` in CI. Tim looks at the demo and gives his OK.

## Known limits
- The demo's 4-card row is narrow, so long answers (for example a 3-part partition) shrink the boxes below the grade size to stay on one line. Full slides and the A4 page have room for the full size.
- Easier on the lowest tier: fixed in round 2. `Regen.canEasier` hides the button (no gray-out).
- Show steps gives the words and the number change for each step. Lighting up the blocks on the picture is left to the player's step engine.
- The "count" pictures: fixed in round 2. 26 of the lessons' own objects, drawn with the lessons' own code (`lessons/regen/pictures/`).

## Round 2 (branch `regen-engine-2`): coverage after the match audit (Job 1)
The first numbers above came from looser rules and an older lesson set (2,476 problems). The lessons now have **2,833 CPV problems**. After the match audit (`MATCH_AUDIT.md`) the rules are tighter: 318 wrong or doubtful matches moved to "not yet", and every matched problem carries its own tier.

**After the match audit: 992 of 2,833 (35%) matched a generator, with 0 of the wrong type.** The table below shows that step; the Job 2 table after it is the current count.

| Grade | Before (first report, loose rules) | After the audit (Job 1) |
|---|---|---|
| PK4 | 141 of 589 (24%) | 132 of 724 (18%) |
| KG | 367 of 716 (51%) | 307 of 807 (38%) |
| G1 | 189 of 329 (57%) | 164 of 372 (44%) |
| G2 | 140 of 294 (48%) | 101 of 320 (32%) |
| G3 | 81 of 120 (68%) | 82 of 131 (63%) |
| G4 | 136 of 292 (47%) | 134 of 328 (41%) |
| G5 | 71 of 136 (52%) | 72 of 151 (48%) |

The share fell because the old count included 311 wrong matches, and the lessons gained 357 problems. Job 2 (below) adds the new problem types.

## Round 2: Job 2, new problem types (4 Dec)
**1,141 of 2,833 CPV lesson problems (40%) match a generator.** The match audit shows **0 of the wrong type and 0 out of range** (`audit.py`; `MATCH_AUDIT.md`). `coverage.json` holds the per-type and per-grade counts.

| Grade | After the audit (Job 1) | Now (Job 2) | From the new types |
|---|---|---|---|
| PK4 | 132 of 724 (18%) | 133 of 724 (18%) | 1 |
| KG | 307 of 807 (38%) | 356 of 807 (44%) | 61 |
| G1 | 164 of 372 (44%) | 197 of 372 (53%) | 35 |
| G2 | 101 of 320 (32%) | 124 of 320 (39%) | 23 |
| G3 | 82 of 131 (63%) | 85 of 131 (65%) | 3 |
| G4 | 134 of 328 (41%) | 162 of 328 (49%) | 28 |
| G5 | 72 of 151 (48%) | 84 of 151 (56%) | 12 |

**New problem types** (each family is its own file in `lessons/regen/types/`, with an independent solver in `<family>_solve.js` and coverage rules in `<family>_rules.json`):

| Family | Types | Answer | Lesson problems |
|---|---|---|---|
| Estimating | est_arrow, est_which, est_closer, est_half | lettered A, B, C; halfway is write-in | 45 |
| Tiny's mistakes | tiny_moreless, tiny_tensones, tiny_partition, tiny_round, tiny_numberline, tiny_compare, tiny_count | Tiny's wrong answer is shown; the right one goes in the digit boxes | 36 |
| Matching | match_words, match_numeral, match_parts, match_expanded, match_ways, match_blocks | lettered A, B, C (D) | 30 |
| True or false | tf_compare, tf_moreless, tf_place, tf_partition, tf_round | A True, B False; the statement is the big centered focus | 21 |
| Sorting | sort_compare, sort_round, sort_place | write the numbers in one group, smallest first | 20 |
| Word problems | story_moreless, story_compare, story_tensones, story_round | the base type's boxes; the text comes from a checked bank | 11 |

- **Word problem banks:** `lessons/regen/banks/story_*.json`, 15 hand-written items each, with Qatar names and settings and US spelling. The checker proves every item: the answer equals the base build and an independent solver, the text holds every number and not the answer, the numbers fit the grade, and the wording passes. `build_banks.js` writes `banks.js` for the browser, and the checker confirms it is in sync.
- **Wrong choices are real mistakes**, and the key names each one.

**Tim's answers, built (4 Dec):**
- **Rounding draws a number line**, like the lessons: the two multiples at the ends, a red halfway mark, and the number in a box with an arrow. The answer may appear only as one of the two end labels; the checker reads the drawing on its own.
- **Circle the answer:** count, compare and value-of-a-digit problems that say "Circle" get `form: 'circle'`. The choices are big, centered and on one line, with no letters (DESIGN_RULES 2). A tap draws a pencil circle on screen; on paper there is room to circle. The "asks to choose" difference fell from 200 to 131.
- **New counting objects:** see `DRAWING_AUDIT.md` and `pictures-new-sheet.png`. They are not used in problems until the coordinator and Tim check the sheet.

**Checker:** `node lessons/regen/regen_test.js 60` makes 96,225 problems and runs 1,747,608 checks with **0 failed**. Choice problems are also checked for 2 to 4 different choices and exactly one right answer, found by the solver.

**Screenshots:** `types-<type>-key.png` for every new type, plus `types-round-key.png` (number line), `types-count-2-key.png`, `types-compare-2.png` and `types-digitvalue-2-key.png` (circle form).

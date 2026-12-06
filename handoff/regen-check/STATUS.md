# regen-check: STATUS

Branch `regen-check`, merged with origin/main. This includes slide-fit-3, whose button placement is kept as it is.

The audit, its counts and the fixes by cause are in `AUDIT.md`. The hits left after the fixes are in `hits.csv` (none, just the header row). The hits before the fixes are in `hits-before-by-type.csv`.

## Done

1. **Made and checked, every covered problem.** The audit is `lessons/regen/audit_ladder.js`.
   - Before: 3,531 problems, 3,499 with hits.
   - After: 5,548 problems (2,017 of them warm-up boxes), 0 with hits. The `--deep` run also has 0.
   - Tim's G3 example: Harder from "like I Do 1" (648 in base ten blocks) is now Level 7 of 10, 920 in blocks. The flats are in rows, and the number is in Grade 3's range.
     - The Grade 4 numbers (place value counters) are 2 levels further up, labelled "Enrichment: Numbers to 1,000,000 (Grade 4)".
     - The common mistake now really swaps 2 digits.
   - Practice from a shown problem is centred on that problem's level ("Level 7 of 10" on the page).

2. **Full ladders.**
   - Each problem's levels are:
     - Prerequisite levels, from the pathway's "Builds on" chain and the lesson's own Check, easiest first.
     - The type's own levels, with the same model, in size order. Those past the grade are labelled "Enrichment: Grade N numbers".
     - Enrichment levels: reasoning with the same model, the next lessons in the chain, and Grade 6 CCSS.
   - All 5,548 problems have 2 or more levels below and above, a Prerequisite level and an Enrichment level.
   - Every Grade 5 problem reaches Grade 6 CCSS (6.NS, 6.RP, 6.EE, 6.G, 6.SP).
   - The big view's bar says "Level n of N" and the level's name ("Prerequisite: ...", "Enrichment: Grade 6, 6.NS.B.4 ...").
   - The ladders are chosen when `regen_matches.json` is built (`build_regen_matches.py`, format v2: a 6th item per problem plus `specs`). The player and the audits share `lessons/regen/ladder.js`.

3. **Buttons on warm-up and Check problems.**
   - Each warm-up box has Steps and Easier, Same, Harder, Practice and Feedback, matched like the lesson problems.
   - The buttons use the same "cell" placement as the Check boxes. The only placement change is one fix: a column taller than its box now folds to one button instead of running into the next box.
   - Check boxes have them wherever the Check problem is matched.

4. **The warm-up's whole set** (Tim, 5 Dec night).
   - The warm-up slide's title bar has a "Whole set" bar with these buttons:
     - Easier and Harder move every warm-up problem one level along its own ladder.
     - Same makes new numbers at the set's level.
     - Print opens the set and its key as a page to print.
     - Lesson puts the lesson's own warm-up back.
   - The set redraws:
     - the warm-up boxes;
     - the warm-up answers slide (the new key);
     - the warm-up on the student sheet (the PDF view), over each box, with the set's name over it ("Warm-up: Harder set: each problem 1 level up · set 1"). The player's Print prints exactly this.
   - A box made again on its own (its own Easier, Same or Harder) also shows in the set and prints.
   - Boxes the engine does not cover stay as the lesson's own, and the Print page shows them as they are.

## Screenshots (deviceScaleFactor 2, `screenshots/`)

| File | Shows |
|---|---|
| `1-g3-ido1-lesson.png`, `1-g3-harder-fixed.png` | Tim's G3 example: Harder is the next level, still base ten blocks, in range. |
| `3-practice-matches-g3-harder.png` | Practice from that Harder problem: Level 7 of 10, the same type and model, and its key. |
| `2-g2-easier1..3.png`, `2-g2-harder1..3.png` | G2 "Add and subtract 10s", I Do 1. Easier reaches "Prerequisite: Add and subtract 10s (Grade 1)". Harder reaches reasoning, then "Enrichment: Add and subtract 100s". |
| `2-g5-easier1..3.png`, `2-g5-harder1..3.png` | G5 "Factors", I Do 3. Easier reaches "Prerequisite: Divide a number by 1 and itself (Grade 3)". Harder reaches "Enrichment: Grade 6, 6.NS.B.4 Greatest common factor". |
| `4-warmup-buttons-g3.png` | A warm-up with buttons on its boxes and the whole-set bar. |
| `4-warmup-set-harder-g3.png` | The Harder set on the slide. |
| `4-warmup-set-on-the-sheet-g3.png` | The Harder set on the student sheet (PDF view). |
| `4-warmup-set-print-g3.png` | The Print page with the set and its key. |

## Tests

All tests were run on the merge of this branch with the latest origin/main, served with `python3 -m http.server`. Each one had 0 failures.

| Test | Result |
|---|---|
| menus | 110 passed |
| lessonlist | 3,057 passed |
| paper_player | 134 passed |
| papers_land | 8,156 passed |
| home | 167 passed |
| guide_tabs | 660 passed |
| probsteps | 228 passed |
| fullscreen_link | 77 passed |
| station_timer | 87 passed |
| regen_buttons (extended) | passed, 0 failed |
| intervention_look | 88 passed |
| check_guide3.py | 935 lessons, 0 failures |
| escape_scan_test.py | 4,229 pages, 0 failed |
| publish.py --check | OK (0.88 of 1 GB) |
| regen_test.js | 110,985 problems, 0 failed |
| strands_test.js | 72,795 problems, 0 failed |
| audit_ladder.js (and --deep) | 5,548 problems, 0 hits |
| audit.py, audit_strands.py | no change, or better than main |

`regen_buttons_test.js` now also checks:
- warm-up boxes and Check boxes have their buttons, 44 px or more, covering nothing;
- every problem has its ladder;
- Easier x3 and Harder x3 step one level each, shown as "Level n of N";
- Practice from a shown problem is centred on its level;
- the whole-set bar:
  - Harder moves every warm-up problem one level up, on the slide and on the answers slide (the new key);
  - a box made again on its own shows in the set;
  - the set shows on the sheet, labelled, and prints (the bar does not print);
  - Print set has 4 problems and a key;
  - Lesson puts the lesson's own warm-up back.

## Open questions for Tim

1. Enrichment from the "next lessons" chain uses the next lesson's own problems. Sometimes the next lesson's problem is not harder in kind. For example, "Add and subtract 100s" offered "219 − 8". The build keeps only the next lessons whose numbers are at least as big, or from a later grade. Should we instead always prefer reasoning and Grade 6 levels over chain lessons?
2. The PICTURE rule: a picture counts as full size when a practice page prints it at 45% or more of its drawn size. Number lines (600 px wide) print at about half size and stay clear. Do you want a stricter rule, which would mean redrawing number lines for the page?
3. Warm-up boxes the engine does not cover yet (about 1 in 2) stay as the lesson's own when the whole set changes. Should the set bar say which boxes stayed?
4. The warm-up papers in the paper player (`lessons/paper/`) are placed by the `papers-fix` branch. The whole-set bar is only in the lesson player for now. Should it go on the warm-up paper too, once `papers-fix` lands?

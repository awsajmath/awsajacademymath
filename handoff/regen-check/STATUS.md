# regen-check: STATUS

Branch `regen-check`, merged with origin/main (3f2516bec, which now includes batch-6dec: papers-fix, draw-tools, sequence-timeline and wr-preview). The per-problem buttons now use papers-fix's corner button (`lessons/player/probmenu.js`, one "Options" button per problem); its placement is kept as it is.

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

3. **Buttons on warm-up and Check problems, in the corner button.**
   - Each warm-up box and each matched Check box has Easier, Same, Harder and Practice as squares in its corner button (probmenu.js), with Steps, Answer and Feedback from the other modules. The placement is papers-fix's.
   - Easier and Harder step one ladder level, and the big view says "Level n of N". On a warm-up box the whole set has changed, they step from the level the box shows.
   - Practice opens a new tab: a printable page of that problem's type, centred on the level shown, with its key after the problems. The teacher can print it or save it as PDF. A problem's menu has no Print button (Tim, 6 Dec); Print is only in the whole-set menu.

4. **The warm-up's whole set** (Tim, 5 Dec night; final design 6 Dec).
   - One gear button ("Set") on the right of the warm-up slide's title bar opens the whole-set menu:
     - the set's name and "Level n of N" (from the easiest set, every problem at the foot of its ladder, to the hardest);
     - Easier and Harder move every warm-up problem one level along its own ladder;
     - Same makes new numbers at the set's level;
     - Print opens a new tab with the set and its key, with 2 choices (Tim, 6 Dec): "Only these problems" (the set at the level shown) and "Fill the page" (the set first, then problems of the same types and levels until the page has 10). Each choice has its matching key;
     - Lesson puts the lesson's own warm-up back.
   - The lesson slide's warm-up title bar has no timer, so the gear sits at the right end of the bar. When the fact-routine header with the 1 min / 2 min timer is built, the gear should move right after the timer (the follow-up job).
   - The set redraws:
     - the warm-up boxes;
     - the warm-up answers slide (the new key);
     - the warm-up on the student sheet (the PDF view), over each box, with the set's name over it ("Warm-up: Harder set: each problem 1 level up · set 1"). The player's Print prints exactly this.
   - A box the new set did not change (the end of its ladder, or a box the engine does not cover) gets a small "same" tag, on the slide, on the student sheet (it prints) and on the Print set page (Tim, 6 Dec). A box at the end of its ladder keeps the problem it had.
   - A box made again on its own (its own Easier, Same or Harder) also shows in the set and prints.
   - Not on the warm-up paper (`lessons/paper/`) yet, as Tim asked.

5. **Harder levels in Tim's order** (6 Dec).
   - Above the lesson's level: the same model with bigger numbers or more steps, then reasoning (true or false, find the mistake, missing number), then the next lessons only where truly harder, then Grade 6 CCSS.
   - A next lesson's problem is kept only if it is a different type, the same grade or later, at least as big as the top core level, and has no fewer steps. "219 − 8" after "857 − 9" is gone (223 ladders had it above the lesson's level; 27 still do, each where it really is bigger, for example after "1 more than 37").

6. **Number lines print full size on practice pages** (6 Dec).
   - A practice page with a picture over 330 px wide (a number line, a long track) has one column, 3 problems to a page. 8 problems take 3 pages, then 3 key pages.
   - On "Number line to 100" every number line now prints at 110% of its drawn size (it was 53%). The PICTURE audit rule is now 90% or more.

## Screenshots (deviceScaleFactor 2, `screenshots/`)

| File | Shows |
|---|---|
| `1-g3-ido1-lesson.png`, `1-g3-harder-fixed.png` | Tim's G3 example: Harder is the next level, still base ten blocks, in range. |
| `3-practice-matches-g3-harder.png` | Practice from that Harder problem: Level 7 of 10, the same type and model, and its key. |
| `2-g2-easier1..3.png`, `2-g2-harder1..2.png` | G2 "Add and subtract 10s", I Do 1, from its corner button. Easier x3 reaches "Prerequisite: Add and subtract 10s (Grade 1)". Harder reaches reasoning, then "Enrichment: Add and subtract 100s (Grade 2)", the top (Level 7 of 7). |
| `2-g5-easier1..3.png`, `2-g5-harder1..3.png` | G5 "Factors", I Do 3. Harder reaches "Enrichment: Grade 6, 6.NS.B.4 Greatest common factor". |
| `4-warmup-buttons-g3.png` | A warm-up: the corner button on each box, the gear on the title bar. |
| `4-warmup-corner-menu-open-g3.png` | A warm-up box's corner button open: Steps, Answer, Easier, Same, Harder, Practice, Feedback. |
| `4-warmup-gear-open-g3.png` | The whole-set menu: the set's name, "Level n of N", Easier, Same, Harder, Print, Lesson. |
| `4-warmup-set-harder-g3.png` | The Harder set on the slide, with "same" tags on the boxes that did not change. |
| `4-warmup-set-on-the-sheet-g3.png` | The Harder set on the student sheet (PDF view). |
| `4-warmup-set-print-g3.png` | The Print page with the set and its key. |
| `5-practice-number-line-full-size-g2.png` | A number-line practice page: one column, 3 to a page, full size. |

## Tests

All tests were run on the merge of this branch with origin/main (3f2516bec), served with `python3 -m http.server`. Each one had 0 failures.

| Test | Result |
|---|---|
| menus | 110 passed |
| lessonlist | 3,057 passed |
| paper_player | 161 passed |
| papers_land | 8,156 passed |
| home | 167 passed |
| guide_tabs | 693 passed |
| probsteps | 270 passed |
| fullscreen_link | 77 passed |
| station_timer | 87 passed |
| regen_buttons (extended) | 222 passed |
| intervention_look | 97 passed |
| draw_tools | 80 passed |
| sequence_timeline | 48 passed |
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

## Tim's answers (6 Dec) and what was done

1. Harder levels above the grade: bigger numbers or more steps in the same model, then reasoning, then Grade 6 CCSS; next-lesson problems only when truly harder. Done (item 5).
2. Whole set: a small "same" tag on boxes that did not change. Done (item 4).
3. Practice pages: number lines print full size, fewer per page if needed. Done (item 6).
4. No whole-set controls on the warm-up paper yet. Not added.
5. Final design: the whole-set controls are one gear button, not a bar. A first version is done on the lesson slide (item 4) and tested. Follow-up job: place it right after the 1 min / 2 min timer in the warm-up header once that header exists, and the 3 tiny icons per problem (gear, Steps, Feedback), not done here.
6. A problem's menu has Practice (a new tab, printable, with a key), not Print. Checked (item 3).
7. The whole set's Print: "Only these problems" or "Fill the page", each with its key. A first version is done (item 4) and tested; the follow-up job can restyle it with the gear.

## Open questions

1. The lesson slide's warm-up title bar has no 1 min / 2 min timer, so the gear sits at the bar's right end. Is that right until the fact-routine header exists?
2. In a short, wide warm-up box (for example "Circle the greater number" in G3 "Round to the nearest 10"), a made problem is drawn small, because the problem stacks its words, picture and answer one under another. Should a made problem in such a box put its picture beside its words?
3. Grade 1 to 4 problems whose next-lesson levels were not harder now get Grade 6 levels to make up 2 Enrichment levels (3,093 problems have a Grade 6 level, up from 2,274). Is Grade 6 the right fill for a Grade 1 problem, or should those ladders have fewer levels above?

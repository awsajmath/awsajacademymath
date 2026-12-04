# Regenerate engine 2: status (branch `regen-engine-2`)

Brief: `handoff/subsessions/alt-account-2.md`, Jobs 1 and 2. Tim's answers: `handoff/TIM_ANSWERS_REGEN_DRIVE.md`.

## Done
- **Job 1.1 Hide Easier on the easiest kind.** `Regen.canEasier(problem)` and `Regen.canEasier(type, params)`; every problem also carries `canEasier`. False when the problem (or the lesson problem's Same tier) is on the lowest tier. The demo hides the Easier card then (no gray-out). To step down from a problem on screen, the player passes its tier: `generate(type, {...params, tier: p.tier}, 'easier')`; presses end on tier 0, where Easier is hidden.
  - Found and fixed on the way: `sequence` listed tiers that cannot be made for some steps and grades (an offset with a step under 10; crossing with no room under the grade's top number). Its tier list now keeps only the tiers that can be made.
- **Job 1.2 Counting pictures from the lessons' own objects.** `lessons/regen/pictures/`: `dump_kinds.py` draws each object with the lessons' own code (`lessons/_kit/defs/_pk_a.pkpic`, which uses `_k_w10`, `_k_w13`, `_k_addition` and the checked SVGs in `lessons/_kit/assets/pictures`); `build_pictures.js` measures them and writes `objects.js` and the sheet. 26 objects: apples, oranges, bananas, strawberries, dates, cookies, candies, fish, frogs, ducks, chicks, birds, camels, sheep, cows, shells, cars, balls, balloons, stars, flowers, pencils, crayons, bean bags, cubes, counters. No K5 Learning art; no hands needed.
  - Left out after looking: coin (has a digit on it), pen (reads as a crayon), marble and button (read as counters), cat, dog, bear, teddy, bun, pear (unclear when small; hardly used in CPV counting).
  - The browser loads `lessons/regen/pictures/objects.js` before `regen.js`.

- **Job 1.3 Match audit, report first.** `handoff/regen-engine/MATCH_AUDIT.md`. The Before section was pushed before any rule changed (commit f61df4cf8). Then the rules were fixed (commit 6f36b959b):
  - **Before:** 1,310 matched, 311 of them the wrong type, range off 509.
  - **After:** 992 matched, wrong type 0, range off 51.
  - **What changed:**
    - `coverage.py` has tighter rules and an `EXCLUDE` list per type. `params_for` and `tiers_for` give each lesson problem its own tier.
    - `regen.js` adds `Regen.tierFor` and `Regen.sizeOf`, plus new tiers: teens for 1 more and 1 less, K count to 10 and to 100, PK past 20. Nothing was renamed or removed.
  - **New tools:**
    - `lessons/regen/audit.py`
    - `audit_gen.js`
    - `tier_for.js`
  - The "What changed" notes at the end of MATCH_AUDIT.md explain the remaining differences.
  - Coverage with the fixed rules: 992 of 2,833 CPV problems (35%). The old rules gave 1,310 (46%), but 311 of those were wrong.

## Tests
- `node lessons/regen/regen_test.js 60`: 0 failed. New checks: canEasier for every type, grade and tier; Easier presses end on the lowest tier; the drawn objects are counted from the picture (`data-obj`), each is the checked drawing, one kind per picture, the question names it, no object cut off or overlapping, each at least 24 px, no numbers in the picture.

## Screenshots
- `handoff/regen-engine/pictures-sheet.png`: every object big and labeled, plus the thinnest and smallest at slide size.

- **Job 1 follow-up (4 Dec, second session):** `coverage.json` and `REPORT.md` re-run (per-grade before and after tables in REPORT.md).
- **The 51 out-of-range matches are fixed:** new tiers for compare (PK and K to 5, K teens), sequence (PK to 5, PK and G1 teens), round (a number under the place rounds to 0) and times10 (big round numbers for G4 and G5), and two-part × and ÷ problems read from their first ask. See "The 51 out of range, fixed" in MATCH_AUDIT.md.

- **Job 2, new problem types (done):** six families in `lessons/regen/types/`, each with its own solver, coverage rules and demo entries. See REPORT.md, "Round 2: Job 2".
  - True or false, Tiny's mistakes, matching, sorting, estimating, and word problems from checked banks (`lessons/regen/banks/`, 15 hand-written items each, Qatar names and settings).
  - Engine hooks: lettered choices (`core.choices`, DESIGN_RULES 2 option 5), `Regen.register` families loaded by the checker, the demo, `tier_for.js` and `audit_gen.js`; choice problems sign with their items, so practice pages never repeat.
- **Tim's answers (4 Dec), built:**
  - **Rounding draws a number line** like the lessons (`roundLine` in regen.js). The answer may appear only as one of the two end labels (`leak: 'ends'`).
  - **Circle the answer** (`form: 'circle'`) for count, compare and value of a digit: big, centered, one line, no letters; tap to circle on screen, pencil on paper.
  - **New counting objects:** see the next section.
- **Coverage now: 1,141 of 2,833 CPV lesson problems (40%).** Match audit: wrong type 0, range off 0, picture differs 244, asks to choose 131, two asks 172, object not drawn 48.

## Tests
- `node lessons/regen/regen_test.js 60`: 96,225 problems, 1,747,608 checks, **0 failed**.
- `PYTHONDONTWRITEBYTECODE=1 python3 lessons/regen/coverage.py` and `audit.py`: run clean.
- **Not run: `menus_test.js`.** It needs a local web server, and starting one was refused by this session's permission check. The coordinator will run it when reviewing the branch. The demo screenshots were taken from `file://` pages.

## Screenshots (1366 x 768, retina)
- `handoff/regen-engine/types-<type>-key.png` for every new type (est_*, match_*, sort_*, story_*, tiny_*, tf_*).
- `types-round-key.png` (the rounding number line), `types-count-2-key.png`, `types-compare-2.png`, `types-digitvalue-2-key.png` (circle the answer).
- Earlier: `pictures-sheet.png` and the first round's screenshots.

## Left
- **New counting objects and the drawing audit (pushed, not yet in main):** 11 new objects in `lessons/regen/pictures/objects_new.js` (pom-poms, beads, dots, straws, cups, bowls, spoons, candles, starfish, crabs, bears), sheet `pictures-new-sheet.png`, checker `lessons/regen/pictures/drawing_audit.js`, report `DRAWING_AUDIT.md` (problems listed first) and `drawing-contact-sheet.png`. Sent to the coordinator; not wired into problems until it and Tim check the sheet. Beads (bead strings) and straws (bundles of 10) need their own layouts first.
- **Drawing audit fixes: done.** `node lessons/regen/pictures/drawing_audit.js` (20 seeds, 1x and 2x): 0 problems, 0 generate errors (was 7,633 and 1). Number line ends leave room for their labels, track cells fit their numbers, the hops chart labels ten millions, scattered pictures are trimmed to their objects, ones-only blocks are bigger, and G4 ÷ 1,000 drops the one tier that could only give away its answer. See DRAWING_AUDIT.md, "After the fix"; 14 screenshots re-taken.
- **Ideas, not done:**
  - "Which arrow shows N?" and sorting ("Circle all the numbers greater than 50") could use the circle form. Sorting has several right answers, so it needs a "circle all" form.
  - Word problem banks hold 7 or 8 stories per grade, so a long practice page can repeat a level.
  - "Estimate the number at the arrow" is write-in in the lessons and regenerates as a lettered choice (the same skill; an estimate cannot be marked exactly).
  - `tierFor` sizes a lesson problem by its numbers only, so a lesson problem with a 0 inside or a near-miss trap can land one tier plainer.

## Decided
- **Names and settings in word problems and story lines: Qatar names and Qatar settings, with US spelling** (Tim, 4 Dec).
- **Rounding number line, circle the answer, and drawing the missing objects: yes to all three** (Tim, via the coordinator, 4 Dec).

## Questions for Tim
- None new. The picture sheet for the new objects will come through the coordinator for checking.

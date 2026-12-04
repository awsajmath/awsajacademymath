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

- **Job 1 follow-up (4 Dec, second session):** `coverage.json` and `REPORT.md` re-run (per-grade before and after table in REPORT.md).
- **The 51 out-of-range matches are fixed:** range off 0, wrong type 0, 983 matched. See "The 51 out of range, fixed" in MATCH_AUDIT.md.
- **Job 2 plug-in hooks:** lettered choices in `finish()` (`core.choices`), family files in `lessons/regen/types/` (registered types, `_solve.js` checkers, `_rules.json` coverage rules, `demo` entries). Families in progress: true or false, Tiny's mistakes, matching, sorting, estimating, story banks.
- **menus_test:** not run in this session; starting a local web server was refused by the session's permission check.

## Left (stopped for usage, 4 Dec)
- **Not yet done: `coverage.json` and `REPORT.md`.** They still show the first report's numbers. Regenerate them with `PYTHONDONTWRITEBYTECODE=1 python3 lessons/regen/coverage.py --json handoff/regen-engine/coverage.json` and add per-grade before and after numbers to REPORT.md.
- **Job 2 (not started in code).** The plan below follows rules DESIGN_RULES already decides, so no mockups are needed:
  - **Problem choices.** Add `choices` to a problem: `{style: 'list' | 'circle', items, answer}`.
    - Lettered A, B, C list at the bottom (DESIGN_RULES 2, option 5) for true or false and for estimating ("What number could the arrow show?").
    - Circle in place for sorting ("Circle all the numbers greater than 50") and for matching done as "circle the one that matches".
    - In `finish()`, skip digit boxes and the leak check for choice problems. Check instead that exactly one item is right.
  - **Tiny's mistakes:** "Tiny says ... Fix it." The answer goes in the normal digit boxes.
  - **regen_test.js:** add a solver and a difficulty score for each new type.
  - **Story banks:** `lessons/regen/banks/story_moreless.json`, `story_compare.json`, `story_tensones.json` and `story_round.json`.
    - 12 to 15 hand-written items each, with Qatar names and settings and US spelling.
    - Each item: `{grade, text, values, answer}`. It is built with the base type's `build(values)` (same steps and picture), with the bank's text in place of the story.
    - regen_test.js checks each item's answer against the build and against its solver.
  - **coverage.py:** add rules for the new types (true or false, Tiny, match, sort, "could it be", "Which arrow"). Re-check with `lessons/regen/audit.py --section after`.
  - **demo.html:** render the choices. Take 1366 x 768 screenshots into `handoff/regen-engine/`.
  - **Before finishing:** run menus_test, merge origin/main, write the final report.

## Decided
- **Names and settings in word problems and story lines: Qatar names and Qatar settings, with US spelling** (Tim, 4 Dec). This settles the brief's "US names and contexts" against DESIGN_RULES 5.

## Questions for Tim
- **Should the round generator draw a number line?** The rounding lessons always use one, and the generator has none (244 picture differences, mostly rounding). Recommendation: yes.
- **Should there be a "choose" form, where students circle the answer?** 120 lesson problems ask students to circle or point, and the generator always asks them to write. Recommendation: yes, as circle in place, which DESIGN_RULES 2 already decides. Start with the PK and K count checks.
- **Which objects to add to the picture set?** Pom-poms, beads, straws, cups, bowls and spoons are used in 51 counting problems but are not drawn yet. Recommendation: add pom-poms and beads first.

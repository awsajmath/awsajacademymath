# Regenerate engine 2: status (branch `regen-engine-2`)

Brief: `handoff/subsessions/alt-account-2.md`, Jobs 1 and 2. Tim's answers: `handoff/TIM_ANSWERS_REGEN_DRIVE.md`.

## Done
- **Job 1.1 Hide Easier on the easiest kind.** `Regen.canEasier(problem)` and `Regen.canEasier(type, params)`; every problem also carries `canEasier`. False when the problem (or the lesson problem's Same tier) is on the lowest tier. The demo hides the Easier card then (no gray-out). To step down from a problem on screen, the player passes its tier: `generate(type, {...params, tier: p.tier}, 'easier')`; presses end on tier 0, where Easier is hidden.
  - Found and fixed on the way: `sequence` listed tiers that cannot be made for some steps and grades (an offset with a step under 10; crossing with no room under the grade's top number). Its tier list now keeps only the tiers that can be made.
- **Job 1.2 Counting pictures from the lessons' own objects.** `lessons/regen/pictures/`: `dump_kinds.py` draws each object with the lessons' own code (`lessons/_kit/defs/_pk_a.pkpic`, which uses `_k_w10`, `_k_w13`, `_k_addition` and the checked SVGs in `lessons/_kit/assets/pictures`); `build_pictures.js` measures them and writes `objects.js` and the sheet. 26 objects: apples, oranges, bananas, strawberries, dates, cookies, candies, fish, frogs, ducks, chicks, birds, camels, sheep, cows, shells, cars, balls, balloons, stars, flowers, pencils, crayons, bean bags, cubes, counters. No K5 Learning art; no hands needed.
  - Left out after looking: coin (has a digit on it), pen (reads as a crayon), marble and button (read as counters), cat, dog, bear, teddy, bun, pear (unclear when small; hardly used in CPV counting).
  - The browser loads `lessons/regen/pictures/objects.js` before `regen.js`.

## Tests
- `node lessons/regen/regen_test.js 60`: 0 failed. New checks: canEasier for every type, grade and tier; Easier presses end on the lowest tier; the drawn objects are counted from the picture (`data-obj`), each is the checked drawing, one kind per picture, the question names it, no object cut off or overlapping, each at least 24 px, no numbers in the picture.

## Screenshots
- `handoff/regen-engine/pictures-sheet.png`: every object big and labeled, plus the thinnest and smallest at slide size.

## Left
- Job 1.3 match audit, Job 2 new types and banks (in progress).

## Decided
- **Names and settings in word problems and story lines: Qatar names and Qatar settings, with US spelling** (Tim, 4 Dec). This settles the brief's "US names and contexts" against DESIGN_RULES 5.

## Questions for Tim
- None yet.

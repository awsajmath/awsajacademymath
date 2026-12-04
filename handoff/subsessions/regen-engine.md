# Job: Regenerate engine, Counting and Place Value (branch: regen-engine)
Separate account. Other sessions are editing lessons, assessments, the player and the tools at the same time, so this job writes NEW files only, in its own folder, and does not wire anything into the player.

Create branch `regen-engine` from origin/main. Read:
- handoff/REGENERATE_SPEC.md (Tim's 20 answers: Same, Easier, Harder, Example, Practice page, Back, Forward, Original, version codes);
- the "Regenerate and Practice pages" and "Opening a Practice page in the player" sections of handoff/SPED_ELL_DECISIONS.md;
- handoff/DESIGN_RULES.md (joined digit boxes; decimal circles; hops for place-value shifts);
- the mockups on branch regenerate-mockups (handoff/regenerate-mockups/*.png, src/).

## Build (new files only, in lessons/regen/)
1. `lessons/regen/regen.js`, a standalone engine with no DOM dependency in its core.
   - A seeded random generator, so a version code (e.g. "v7") remakes exactly the same problem and key on any computer.
   - `generate(type, params, level, seed)` returns `{prompt, picture?, answer, answerDigits, steps[], key}`, with level = same | easier | harder.
   - `example(type, ...)` gives a worked twin with its steps.
   - `practicePage(types[], {mixed|sections}, seed)` gives a list of 8 to 12 problems with a key.
2. Generators for the easy-to-generate Counting and Place Value problem types first (numbers, pictures, models; NOT word problems). Find the types in the CPV lessons' problems (lessons/*/index.html for the CPV units, and lessons/_kit/defs). For example:
   - count objects;
   - one more or one less, ten more or ten less;
   - tens and ones;
   - partition;
   - compare with < > =;
   - order numbers;
   - number line position;
   - round;
   - place value of a digit;
   - ×/÷ 10, 100, 1,000 with hops.
   Each type must give realistic numbers for its grade (PK4 to G5) and one easier and one harder step, and keep the answer format (the digit count for the joined box).
3. `lessons/regen/demo.html`, a standalone page, not linked from the site, that shows for each type: the original, Same, Easier, Harder, the Example with steps, a printable Practice page with its key, and a version code box. Draw the boxes as joined digit boxes. Use the site's fonts and colors (lessons/player/player.css can be linked read-only; don't edit it).
4. `lessons/regen/regen_test.js` (node): the same seed gives the same output; answers are correct (compute them independently); easier/harder really move the difficulty; no duplicate problems on a practice page; no answer appears in the student page text.
5. `handoff/regen-engine/REPORT.md`: the type list with its coverage (how many CPV problems each generator can regenerate) and screenshots of demo.html at 1366 x 768 (types, an Example, a Practice page and its key). Also give an integration plan for the coordinator: how the corner button (placement A) and the Practice part would call the engine. Don't build that wiring.

## Rules
- GitHub only. Push to `regen-engine` only; never to main, and no PRs.
- Don't edit any existing file. The other sessions own lessons/player/, lessons/paper/, lessons/tests/, lesson folders, index.html and lessons/_kit/render_*.py.
- No student data. US spelling, no em dashes; say "assessment", never "test", in visible text.
- Stage files by explicit path, never `git add -A`.
- Commit and push after each step.
- When done, reply in 5 lines: what's done, the types and coverage, tests, screenshots, and questions for Tim with a recommendation for each.

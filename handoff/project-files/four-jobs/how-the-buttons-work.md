# How Easier, Same and Harder get onto a problem

For the threads that add the buttons (number lessons, measurement, geometry, data). Written 30 Dec from the code on main.

## The chain
1. A **maker** (type) in `lessons/regen/strands/*.js` or `types/*.js`: `Regen.register(name, {tiers, pick, build, ...})`. `grade6.js` is the shortest file to copy from. Contract: `handoff/regen-strands/README.md`.
2. **Rules** pick the maker from a problem's words: `lessons/regen/strands/<name>_rules.json`, plus extra files `<name>_rules.part.json` with the same `"strand"`, read first. First match wins. `not_yet` in the main file blocks many wordings (Tiny, Explain, True or False ...).
3. **Params** (grade, wording, size): `params_for` in `lessons/regen/coverage_strands.py` calls each `<name>_params.py`.
4. **By hand:** `lessons/regen/banks/hand_tags.json` gives one problem (`lesson|part|n`) its maker and params, with the problem's words in `q`. It beats every rule.
5. `python3 lessons/player/build_regen_matches.py` writes `lessons/player/regen_matches.json`. **Only this file decides what the site shows.** It also tries every match and leaves out the ones the maker can't make.
6. A new `.js` file must be added to the `STRANDS` list in `lessons/player/regenbtns.js`; search for the other lists that name `strands/grade6.js`.

## Counting the share
Problems counted: `is_checkable` in `lessons/regen/checkable.py`, over `coverage_strands.strand_rows(<strand id>)`. Covered: `lesson|part|n` is in `regen_matches.json`. `checkable.py`'s own percentages use other rules and come out different.

## Files that all four threads touch
- Make your **own new files** (`strands/<topic>2.js`, `<topic>2_rules.part.json`, `<topic>2_params.py`, `<topic>2_test.js`). Keep edits in shared files to one line: `coverage_strands.py`, `regenbtns.js`, `hand_tags.json`.
- `regen_matches.json` and `lessons/bundles/` are **built files**. On a merge conflict take either side, then rebuild: `build_regen_matches.py`, then `publish.py --write`. Never mend them by hand.
- One pull request per topic. Whoever merges second merges main first and rebuilds.

## Leave without buttons
Problems with many right answers ("Find 3 ways"), and talk and play activities. New numbers can make a reasoning question wrong or too easy, so give those only to a maker written for that question.

## Checks
- An independent solver for each new maker, run by `node lessons/regen/strands_test.js 60 <name>`: it works the answer out from the student text, never from the maker's values.
- `node lessons/regen/drawing_audit.js PORT` for cut-off or overlapping pictures.
- Look at real problems on the slide: Easier, Same, Harder, and Show answer.
- `lessons/_kit/before_publish.py` before a merge.
- `multdiv_test.js` shows 494 failures on main already, all `multdiv_pkshare: picture fits its frame`.

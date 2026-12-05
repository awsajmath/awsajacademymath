# Regenerate and Practice, round 3: status (branch `regen-practice-3`)

Head: see `git log -1 origin/regen-practice-3` (the last commit is this file). origin/main is merged in.

## 1. Open to-dos and Tim's "Practice engine" decisions (4 Dec)
Most of these were already in main (from `regen-strands` and `regen-engine-2`); each was checked in code and by generating problems.
- **G5 factor pairs, fixed pair rows, "Some rows may be empty."**: done (in main). Every G5 number in a tier gets the same number of `[] × []` rows; an empty row is a valid answer (the runner accepts a part of spaces only where `meta.emptyOk`). No "write 0". Screenshot `factor-pairs.png`.
- **Column multiplication key**: done (in main). `meta.keyPicture` shows both partial-product rows and the total in red. Screenshot `column-multiplication-key.png` (35 × 23, 24 × 43, 627 × 42).
- **finish() uses meta.answerText** for `p.answer` and `key.answer`: done (in main).
- **canHarder() next to canEasier()** in regen.js: done (in main); the player hides Harder on the hardest kind.
- **Stacked fraction drawing for 'fractions' lists** in demo_strands.html: done (in main), also in the player (regenview.js).
- **PK "First 4 ducks. Now 1." with counters (addsub_change)**: done (in main). Screenshot `pk-counters-change.png`.
- **Two-part problems on one card with one number line**: "Find 10 less and 10 more" was in main (`addsub_lessmore`, screenshot `two-part-number-line.png`). **New here: "Find the rule. Find the next term."** as `fractions_dec_rule` (G3 to G5): the terms in boxes with a hop between each, the last hop carries the rule box (`+ []` green or `− []` red) and the next term's box is where that hop lands (boxes in the picture, `meta.slots`). The solver checks the terms follow one rule, the sign, that the rule box sits on the last hop and the term box where it lands, equal hops, colors. Drawing audit: 0 problems. Screenshot `two-part-sequence-rule.png`. The 3 G4 lesson problems now match it.
- **Long number sentences**: done (in main). Big + and − are column problems in G2 and up (runner check); other long lines wrap only between boxes.

## 2. Buttons and Practice end to end in the player
An end-to-end run in Chromium opened one lesson problem for every (grade, type) pair that has buttons (283 samples), clicked Easier, Same and Harder on its corner buttons and Practice, and checked: the generated problem shows in the big view at the right level, everything sits inside the view, nothing overflows, it is drawn big; the Practice tab has 8 problems and an 8-problem key, every part inside its cell. Keys: every problem the player shows comes from the engine, whose solvers check every answer (regen_test, strands_test). Result: 281 clean; 2 flagged (G1 and G4 fact family practice pages: the part-whole SVG box reaches about 6 px past the cell bottom; the drawing itself is inside, see notes). Engine failures when building the matches: 1 (a G2 story bank too small for 8 different problems).

Fixed on the way:
- **Practice page could not be made for 112 lesson problems** (a small level such as 1 more within 5 or halfway on a 0 to 10 line has fewer than 8 different problems, and the page never repeats): those problems had no buttons. `practicePage` now takes the next problem from the nearest level that still has one. Engine failures in `build_regen_matches.py`: 112 -> 1 (a G2 story bank with too few stories for 8).
- **Strand lines did not fit their width** in the big view and on practice pages (their parent `.rgs-in` is `display: contents`, so the width read 0): G4 "5,738 + 9,865 = 5,734 + []" ran off the cell, G3 factor lists were cut at both sides. Fixed in `regenview.js fitLines`.
- **Fact families were cut off** (4 lines of boxes plus a part-whole model): the lines now sit left of the picture, both big; a card or practice cell that is still too tall shrinks as a whole, the same in the student page and the key, and fitting again never shrinks twice.

## 3. Coverage (lesson problems with Regenerate buttons)
Before = origin/main at the start; after = this branch with origin/main merged.

| Strand | Before | After |
|---|---|---|
| CPV | 1,148/2,836 (40%): PK 140/727, K 356/807, G1 197/372, G2 124/320, G3 85/131, G4 162/328, G5 84/151 | **1,178 (42%)**: PK 140, K 356, G1 198, G2 137, G3 85, G4 178, G5 84 |
| Addition and subtraction | 597/1,493 (40%): PK 31/52, K 108/409, G1 147/339, G2 204/433, G3 40/100, G4 67/160 | **637 (43%)**: PK 31, K 118, G1 150, G2 224, G3 45, G4 69 |
| Fractions, decimals, percentages | 1,156/2,274 (51%): G1 56/177, G2 6/39, G3 232/486, G4 514/922, G5 348/650 | **1,175 (52%)**: G1 56, G2 6, G3 237, G4 524, G5 352 |
| Multiplication and division | 469/1,357 (35%): PK 0/76, K 15/35, G1 8/19, G2 101/230, G3 144/389, G4 119/315, G5 82/293 | **478 (35%)**: PK 0, K 15, G1 8, G2 102, G3 144, G4 127, G5 82 |
| All four | 3,370/7,960 (42%) | **3,468/7,960 (44%)**, +98 |

New and extended types:
- **`check` family** (`lessons/regen/types/check.js`, solver `check_solve.js`): True or False for one number sentence, said by a Qatar name, A True / B False, true and false mixed evenly. `check_addsub` (K to G4: within 5 ... 5-digit with an exchange), `check_multdiv` (G2 to G5: ×2 and ×5 facts ... division with a 0 in the answer), `check_decimal` (G3 to G5: tenths, mixed places, × and ÷ by 10, 100, 1,000, decimal × decimal), `check_fraction` (G4, G5: same denominator, × a whole number, related denominators). A false sentence is always a real mistake (no exchange carried, changed the wrong place, one zero too few, lined up the last digits, added the denominators ...); the key names it with the right answer. 71 lesson problems ("Tiny says 548 + 30 = 848. Is Tiny right?"). Several sentences in one problem, expressions on both sides, × 0 and × 1 facts, remainders and "check with the inverse" stay not yet.
- **`fractions_dec_rule`** (above): 3 problems.
- **"What number is shown?"** now matches `tensones` (30 CPV problems).
- Match audit (`audit.py`): 1,178 matched, **wrong type 0, range off 0**, picture differs 244, asks to choose 132, two asks 173, object not drawn 48.
- Not reached in the time: "Complete the part-whole model." (19), "Write N in words" (19, the answer is words), "Circle True or False for each one" (several sentences), word problems.

## Tests (origin/main merged, `python3 -m http.server 8807`)
All on this branch after merging origin/main:
- Player tests (`NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/<name>_test.js 8807`), all 0 failed: menus 110, lessonlist 3,057, paper_player 134, papers_land 4,455, home 167, guide_tabs 660, probsteps 172, fullscreen_link 77, station_timer 87, regen_buttons 110.
- `regen_test.js 20`: 32,915 problems, 618,971 checks, 0 failed (98,745 problems with 60 seeds before the merge, 0 failed).
- `strands_test.js 20`: 22,145 problems, 396,733 checks, 0 failed.
- `lessons/regen/pictures/drawing_audit.js`: 16,487 pictures (20 seeds), 0 with problems, 0 generate errors.
- `check_guide3.py`: 935 lessons, 20,867 slides, 0 failures.
- `escape_scan_test.py`: 4,228 pages, 0 failed.
- `publish.py --check`: OK (0.833 of 1.000 GB).
- Player end to end (Chromium): 283 samples, 281 clean, 2 flagged (see section 2).

## Screenshots (Chromium, 1366 x 768, deviceScaleFactor 2), all here
- `factor-pairs.png`: G5 factor pairs, fixed rows, "Some rows may be empty.", key.
- `column-multiplication-key.png`: column multiplication keys with both partial-product rows and the total in red.
- `two-part-number-line.png`: "Find 10 less and 10 more than 32", one number line, boxes where the hops land.
- `two-part-sequence-rule.png`: new, "Find the rule. Find the next term." on one picture.
- `pk-counters-change.png`: PK "First 3. Now 5." with counters.
- `player-easier-same-harder.png`: one Check slide in the player with its corner buttons (top left), then Easier, Same and Harder in the big view.

## Not done / notes
- The 11 new counting objects are not wired in (Tim has not checked their sheet).
- No edits to probsteps.js, g3 defs, pd, grid_slides.py or warm-up/homework generators.
- **Known limit:** a strand type gets only `{grade}` as its params (no tier or wording rule yet), so a strand problem's Easier / Same / Harder are on the grade's default level, not the lesson problem's own size or direction. Example in `player-easier-same-harder.png`: the lesson asks "1 less than 17"; Same is "10 more than 82". CPV types do have tiers from the lesson's numbers.
- In practice cells the part-whole picture's SVG box can reach a few pixels past the cell edge (the drawing itself is inside).

## Questions for Tim
1. Strand problems regenerate at the grade's usual level, not the lesson problem's own size (see the known limit). Should the next round add tier rules for the strands (like CPV), so "1 less than 17" stays "1 less than a teen number"? Recommendation: yes, starting with the biggest strand types.
2. True or False sentences: the lesson asks "Is Tiny right? Yes / No"; the regenerated problem says "Noor says: ... True or False?" with A True, B False. Keep one form, or follow the lesson's Yes / No? Recommendation: follow the lesson's own words (a small params rule).
3. "Circle True or False for each one" (3 sentences in one problem): make it again as 3 sentences on one card? Recommendation: yes, the next coverage step for this family (about 40 problems).

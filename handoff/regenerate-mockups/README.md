# Regenerate, Example and Practice page: static mockups

Static pictures only, for Tim to choose from (`handoff/REGENERATE_SPEC.md`, step 1 of the order). There is no feature code here. All screens are 1366 x 768 in the real lesson player (A+ layout). The problem is G2 "Find 10 more than 352" with base-ten blocks, from *Find 1, 10 or 100 more or less*. The yellow note at the top left of each screen only labels the mockup.

- `placement-A-corner.png`: Placement A (Tim's favored option). A tiny circular-arrows button sits in the top right corner of the problem card, shown closed.
- `placement-A-corner-open.png`: Placement A with its menu open: Same, Easier, Harder, Example, Practice page, Back, Forward, Original. Back, Forward and Original are gray because no other version exists yet.
- `placement-B-toolrow.png`: Placement B. The same actions are labeled buttons in a "This problem" tool row under the slide.
- `placement-C-gear.png`: Placement C. The same actions are inside the Settings (gear) menu, under "This problem: new version".
- `regenerated.png`: After Same, the problem is "Omar makes 427 with blocks. Find 10 more than 427." The blocks are redrawn (4 hundreds, 2 tens, 7 ones), the joined box has 3 spaces (437), and the Guide wording is updated. Back, v7, Forward and Original sit in the problem's title bar.
- `example-steps.png`: Example mode on a twin problem (Find 10 more than 243), stopped at Step 2 of 4 (DESIGN_RULES 4b). Step 1 is dimmed, step 2 is lit in orange, and the added ten glows in the same orange (4 tens, then 5 tens). Rows 3 and 4 are reserved and empty, and the answer box stays empty until the last step. The buttons are Next step, Back a step and Start over, with "Back to the problem" in the title bar.
- `practice-dialog.png`: The Practice page dialog for one problem: count (4, 6, 8, 10), level (Easier, Same, Harder, Mixed) and output (Show on board, Print PDF + key), with version code v7.
- `practice-lesson-dialog.png`: The lesson-level Practice page dialog, opened from Lesson ▾, with checkboxes for the lesson's problem types. A type that cannot be made safely yet is grayed out ("not ready yet").
- `practice-page.png`: The printed Practice page (A4): Core, Mixed, 6 problems from easy to hard (stars), blocks on the first three, joined dashed boxes, and "version v7" in the footer.
- `practice-key.png`: The key for that page. It has the same boxes with red digits and one red working line each, and says "Key" plus "version v7" in the footer.
- `pdf-corner.png`: The same corner button on a problem of the real sheet PDF in the viewer, with a note that it is drawn on the screen only and is hidden when printed.
- `quickfacts-regen.png`: The warm-up Quick facts row (6 facts), with a Regenerate button and a small arrow that opens the fluency step picker. The class level is ticked and spaced review is on. The score box is reset, and the row's code is v12.
- `retake.png`: An assessment question whose corner menu shows "Make retake version", with the headers of the "Retake version · v3" student paper and its own key ("Key for Retake version v3").

## Checks done
- **Blocks:** counted by type in each picture. 352 is 3 hundreds, 5 tens and 2 ones; 427 is 4, 2 and 7; 243 plus the new ten is 2, 5 and 3. On the Practice page, 43 is 4 tens and 3 ones, 126 is 1, 2 and 6, and 261 is 2, 6 and 1.
- **Answers:** 352 + 10 = 362, 427 + 10 = 437, 243 + 10 = 253, 618 + 10 = 628. On the Practice page: 53, 136, 271, 517, 104 and 703. Each box has one space per digit (94 + 10 = 104 gets 3).
- **Level:** "Same" keeps the original's difficulty, so it does not cross a hundred: 427 and 243, like 352, have a tens digit under 9. Only the Harder problems on the Mixed page cross 100.
- **Quick facts:** 50 + 4, 30 + 9, 70 + 2, 7 + 6, 8 + 8 and 15 − 7 have no repeats. They have 2, 2, 2, 2, 2 and 1 digit spaces.
- **Layout:** nothing is clipped. The open menus stay inside the window.

## How they were made (`src/`)
- `gen.py` writes the mockup papers (JSON) for the paper player on branch `assessment-player` (`lessons/paper/`). It draws every set of blocks from the number, so the picture, the answer and the box count come from one place.
- `overlay.js` draws the corner button, menus, dialogs, Show steps panel, Quick facts row and retake preview on top of the running player. `shot_player.js` takes the screenshots, for example `node shot_player.js "http://localhost:PORT/lessons/paper/?src=lessons/paper/samples/regen-orig.json&layout=aplus" out.png 1 overlay.js Aopen`.
- `pdf.js` and `shot_sheet.js` make `pdf-corner.png` from the lesson's real Sheet view (page 4, zoomed in).
- `practice.py` builds the Practice page and its key from one list (`practice-page.html`, `practice-key.html`, `paper.css`), so the key cannot drift from the page. `shot_page.js` takes the pictures.

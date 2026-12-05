# player-requests: STATUS (Tim's player requests, 5 Dec)

Branch `player-requests`, from origin/main after simplify-player landed.

## Done
1. **Tap a problem -> it shows big** (`player.js` openPop): on any slide with several problems (warm-up, check, exit,
   answers, You Do) a tap on a problem opens it in the big view, with Back / Next / Close (Esc), its own ink, the Guide
   following it. Before, only the You Do list did this. Screenshots `1-tap-big-*.png`.
2. **PDF inside the player**: the bar's PDF switch shows the student sheet's pages in the stage, with the same toolbar
   and pens (the player's sheet view: sheet.html, or sheet.pdf drawn page by page when a lesson has no sheet.html).
   "Open the PDF" in a new tab is gone from More. Screenshots `2-pdf-in-player-*.png`.
3. **Always on the bar**: a Slides | PDF two-way switch and Full screen, next to the 7 buttons (Full screen, Slides |
   PDF, Back, Next, Pen, Eraser, Show answer, Tools, More). Fits 1366 px in both layouts. Screenshots `3-bar-*.png`.
4. **Full screen opens the lesson in a NEW tab**, at the same slide (?fs=1). Browsers only allow full screen after a tap,
   so the new tab shows "Tap to go full screen" over the lesson; one tap and it is full screen. The F key still makes the
   current tab full screen. Screenshots `4-fullscreen-new-tab-*.png`.

5. **Tap a picture -> the picture big** (`player.js` openPicture): a picture on a slide (e.g. the coins in G1 The 5
   times table warm-up) opens big (up to 6x) in the same big view; the pen draws on it with its own ink; Close, Esc or
   a tap outside closes it. A tap elsewhere in the problem box shows the whole problem big. Off while Magic color or
   Magic answer is on. Screenshots `5-tap-picture-big-*.png`.
6. **The pen menu does not move the slide** (`aplus.js`): with the simple toolbar the A+ pen menu floats over the stage
   edge above the Pen button (kept on screen) and no longer shrinks the slide. Screenshot `6-pen-menu-no-shift-g2-aplus.png`.
   Test `player_requests_test.js`: the stage rect is identical before / after the pen menu and More, both layouts.

7. **Magic color on the bar by default** (Tim picked A): a fixed toolbar button after Eraser (no longer in More). Off
   when a lesson opens, so taps open pictures and problems big; when on, a tap colors instead. Fixed on the way: Magic
   color's tap handler did not know the new toolbar, so a second tap on the button could not turn it off (magic.js).

8. **Regenerate buttons on the problem, slides and PDF** (`regenbtns.js`, `regenview.js`, `regen_matches.json` from
   `build_regen_matches.py`): each lesson problem the Regenerate engine can make again has icon buttons in its corner:
   Easier, Same (a new version: v1, v2 ...), Harder, Practice page (8 problems and a key, new tab, Print), Feedback.
   Easier / Harder are left out where the engine says there is no easier / harder kind. A one-problem slide: a column
   under the title bar in the side margin; a Check / Exit box or a You Do row: in its corner, the box's content keeps
   clear; where even then they would touch the problem, one button opens the five. PDF view: on the sheet problem, or
   one button named for the problem beside the page. 46 px buttons at any zoom; not printed; More > Problem buttons.
   Test `regen_buttons_test.js`. Screenshots `7-regen-*.png`.

9. **Steps on the problem, part 1** (`probsteps.js`, `probsteps.css`, `PROBSTEPS.md`; spec `PROBSTEPS_SPEC.md`): a Steps
   button on each slide problem with steps data (engine, paper or the guide's "How to do it"); each Next shows one step
   with a visual on the problem (number-line hops, column method, place-value chart, groups, bar, clock, coins ...) and its
   note; in place on a big problem, else a full-screen pop-up; scrolls when tall; multi-part tabs and a line per part.
   Problems still without steps: `probsteps_missing.md`. Test `probsteps_test.js`. Screenshots `8-steps-*.png`.
   Not yet: the PDF view, pen ink per step, the Guide panel following the steps (hooks: `probsteps:step`, `AwsajSteps`).

10. **Steps on the problem, part 2: the PDF view and the pen** (`probsteps.js`, `probsteps.css`, small hooks in
   `player.js`, `magic.js`, `regenbtns.js`; `PROBSTEPS.md`). PDF view: a Steps button on each sheet problem with steps,
   inside its Regenerate cluster (first) or a corner of its own with the same look and place (beside the page, named for
   the problem, where it would touch the problem). It never draws on the sheet: it opens the matching slide problem in
   the pop-up and plays its steps there (same engine, pictures, colors); a sheet problem with no slide problem is built
   from its own data (paper item, guide steps or Regenerate match). Close returns to the sheet at the same page and
   scroll, its pen marks kept. Counts (all 935 lessons with a sheet): 14,520 sheet problems with Steps (3 of them from
   their own data: no slide problem), 1,496 without (by grade with / without: PK 1,022 / 3, K 1,775 / 93, G1 2,077 / 118,
   G2 2,403 / 264, G3 2,463 / 260, G4 2,502 / 412, G5 2,278 / 346).
   Pen on the steps (in place and pop-up): pen, highlighter, colors, eraser, Undo, Clear, Magic color. The ink is on a
   layer above the picture and notes and scrolls with them; each step keeps its own ink (Back shows it again); Clear
   wipes the step shown now only; the marks stay for the problem this session (sessionStorage). Magic color is kept per
   step too. The steps' Back / Next / Start over / Close moved into the steps' title bar so the pen menus never cover
   them; the pop-up leaves the toolbar free; the toolbar's Back / Next step the steps while they are open. The pen menu
   moves neither the stage nor the steps view. Test `probsteps2_test.js`. Screenshots `9-steps-from-sheet-*.png`,
   `9-steps-pen-step2.png`. The Guide panel following the steps: item 11.

11. **Steps on the problem, part 3: the Guide panel follows the steps** (`probsteps.js`, `guide3.js`, `guide3.css`;
   `PROBSTEPS.md`). Each step has its own SAY / ASK / LOOK FOR: the step's own `say` / `ask` / `look` (the step format
   gains `ask` and `look`; engine and paper steps keep their say), else SAY on every step (the step's note as a teacher
   sentence), ASK at the start of each part (asked before the step is shown: "What is 257 + 20? What do we do first?",
   then "We have 277. What do we do next?"), LOOK FOR once per part (the part's result; a later part: stopping at the
   last part's result is the mistake; the slide's own mistake goes on the last LOOK FOR). When step N shows, the Guide
   card shows its lines with "Step N of M · Part P" (the Part only on multi-part problems); Back / Next update it;
   closing the steps brings the slide's own lines back. The card has its own ◀ ▶, one dot per step grouped by part (a
   gap and a line between parts, the part colors of the steps' tabs), the current dot filled and larger, done dots
   filled and smaller, a tap on a dot goes to that step; "Step N of M" text only when it fits (else the dots get their own
   row). 44 px targets. A chain button (Lucide link / unlink) links the card and the steps on screen both ways (the
   default, remembered on this device: localStorage `awsajPlayer:stepsLink`); unlinked, each moves on its own and "Back
   to the step on screen" brings the card back. With the steps closed, the card's dots step through the problem's lines
   only. More help, pins, supports and best tools are as they were (the options button ends the steps' row when it is
   there). Both layouts. Test `probsteps3_test.js`. Screenshots `10-guide-follows-step1/2/3.png`, `10-guide-unlinked.png`.

## Tests
See the coordinator message (head commit) for the numbers.

## Question for Tim
- PDF view: it shows the sheet's pages from sheet.html (the same pages as sheet.pdf, with the problem map, so the Guide
  and the tools follow the problem). Recommend keeping that; the PDF file itself is only drawn when there is no
  sheet.html.

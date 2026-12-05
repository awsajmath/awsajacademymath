# tools-frame: status (4 Dec)

Branch `tools-frame`, sub-session of the coordinator (third account). Brief: `handoff/subsessions/tools-frame.md`.
Origin/main merged in at the start and again at the end.

## Done
- **Reviewed and fixed the WIP** left by the second account (frame in `tk/tk.js` + `tk/tk.css`, fraction bar). It was sound; fixes:
  - the bottom bar keeps to one row: long words, then short words, then no icons on the left, then Feedback as its icon,
    and only in a narrow tab does it wrap to two rows (it used to wrap and push pictures into scrolling);
  - every target in a tool is at least 60 px (52 px on a laptop; never under 44);
  - context bubbles, keypads and "loaded" notes never cover the tool's bottom bar (Start again, Show answer);
  - the gear's panel covers the whole tool and shows Undo, pen, A− / A+, Help first, then the tool's options;
  - the fraction bar's label box had no style (it drew black): now a soft box, the picked bar outlined.
- **Fraction bar** (first in usage order): two models stacked (½ bar above a tenths bar), one row of controls (Parts,
  Shaded); which bar, Add a bar, Cut in 2, labels and Take this bar away behind the gear.
- **Top 5 tools on the touch frame** (number line, place value chart, bar model, ten frame, base-ten blocks):
  - no pop-up menus, bubbles, keypads, digit pickers or choice lists: taps act at once, numbers change with big − / +
    steppers (hold to go faster), choices are big button rows;
  - always visible: the picture, the tool's main controls under it, and the bar (Load this problem, Show answer, Show
    steps, Start again, Feedback); tool options, Undo, pen, A− / A+ behind the gear;
  - each tool says what its model shows (`def.shows`), so a test checks that Load puts every given number on it;
  - each has its own Show steps (number line: its jumps; place value chart: each column; bar model: how each "?" is
    worked out; ten frame: count in fives, then how many more; base-ten blocks: the written column steps, ones first).
  - Number line: plain marks now write their number (437 on a line from 400 to 500); the first jump's start is always
    written; an answer that is a number on the line is a "?" until Show answer.
- **Start again in the place value tools**: tools_aplus_test now presses the bar's Start again and the gear's Undo
  (it still pressed the old header buttons and crashed).
- The setting "Open tools with this problem's numbers" stays OFF; the test checks it.

## Tests (all 0 failed, last run 4 Dec after the final merge)
| Suite | Result |
|---|---|
| `tools_touch_test.js` (new) | 430 passed, 0 failed |
| `menus_test.js` | 110 passed, 0 failed |
| `toolfb_test.js` | 247 passed, 0 failed |
| `tools_aplus_test.js` | 256 passed, 0 failed |

`tools_touch_test.js` checks, for the 6 tools at 1920 × 1080 and 1366 × 768: no select elements and no pop-ups (every
button and a tap on the picture's parts), targets ≥ 60 px (≥ 44 px), controls under the picture and the bar at the
bottom, Feedback visible, Undo / pen / A± behind the gear; Load on the 63 sample problems of
`tools-audit/sample_210.csv` that use these tools (plus the ½ = 5/10 two-model problem): every given number is on the
tool, the answer is hidden until Show answer; Start again after moves goes back to the problem as loaded; Show steps
(words under the picture, the last step is the answer, the loop with Pause / Play, no loop with reduced motion, Start
again stops it).

## Screenshots (1366 × 768, the A+ player, a sample problem loaded)
`handoff/tools-frame/screens/`: for each tool `<tool>_normal.png`, `<tool>_aplus.png` (A+ pressed twice) and
`<tool>_gear.png` (the gear's panel open). Tools: fractionbar, numberline, pvchart, barmodel, tenframe, base10.

## Layout by model type (Tim, 4 Dec): `ctrlAt` in each tool's def, read by `side()` in tk.js
| Rule | Models | Where the controls go (in the Guide-panel tab) | Tools so far |
|---|---|---|---|
| `ctrlAt: 'side'` (tall) | upright rods, upright lines, containers | always in a column beside the picture (falls back under it only if they do not fit the column; tried again when the controls change) | base10 |
| `ctrlAt: 'under'` (wide) | number lines, bar models, fraction bars and strips, sticks | always under the picture | numberline, barmodel, fractionbar, fractionstrips, countingstick, barbuilder |
| none (square fit) | grids, arrays, charts, frames, sets, shapes | beside when that draws the picture bigger, else under (the earlier rule) | all other converted tools |
By problem type: base-ten with two rows (+ / −) and one row both use the column; the number track keeps its own row
choice (one long row = wide, several rows = square). New conversions set `ctrlAt` from this table (CONVERT.md).

## Fingers: our hands (Tim, 4 Dec)
The fingers tool draws only `HANDS.hand(n, {tone, side})` (the copy in `tk/hands.js`): the left hand on the left, the right
on the right, thumbs out, palms to the viewer; one tone for both (brown by default; Skin: Light, Brown, Dark brown in the
gear). A tap gives that hand 1 more finger (after 5, a fist). Show steps numbers each raised finger, counting on.
Fill 74% -> 95%. Before / after: `fingers-before-after.png`.

## Base-ten style: Tim chose A (built 4 Dec)
Rods stay upright and are now wider and chunkier (Tim): each rod and cube has a 3D top and side face as deep as the
spare width allows (up to 14 units), and the controls sit beside the mat, so a rod is 30 x 175 px (was 20 x 118 with the
controls under it, 16 x 112 before) on 27 + 15 at 1366 x 768. Built in the player (looks the same as now: wood color).
The style is the open question: `base10-style-a.png` the slide's own look (bright yellow tens, red ones, dark unit
lines), `base10-style-b.png` soft 3D (shaded faces, a soft shadow), `base10-style-c.png` place-value colors (ones green,
tens blue, pale fill and bold outline: clear on paper and in gray). Made by `mockups/base10-style.js` (extra CSS only).

## Batches (latest first)
**35 of 67 tools converted** (inventory order). Last full run, after batch 5: tools_touch_test 1664 / 0,
tools_aplus_test 256 / 0, toolfb_test 247 / 0, menus_test 110 / 0. Batch 6 (16 tools, 4 helpers) in progress.
- Batch 5: double number line, objects, mixed fractions, compare, fraction lines, grid map. Base-ten style A built. Helper agents convert two tools each from `handoff/tools-frame/CONVERT.md`; I review, test and push.
- Batch 4: geoboard, clock, paper fold, coins, bar builder, convert.
- Batch 3: fraction wall (fractionstrips), dot cards, hundred square, decimal grid, counting stick, arrow cards.
- Batch 2: number track, grid paper / area tiles, cubes, 2D shapes, bundles, counters.
- Batch 1: array, column method, part-whole, equal groups, times chart. Before: fraction bar + top 5.
- Each tool's report (taps, controls, gear, dropped features) is in the commit messages' batch notes and in the tool
  file's top comment. Common drops: coloring one part from a bubble (the pen's Color parts still does it) and typing
  numbers on a keypad (− / + steppers instead).
- **Older per-tool suites now out of date** for converted tools: they still click the removed bubbles / keypads
  (`tools_planned_a_test.js` part B for the bar builder, and the `tools_w1a/w1b/w2/w3/w4` and `tools_planned*` suites
  for the converted tools). Not in the brief's required list; `tools_touch_test.js` covers the new behavior. Recommend
  retiring their bubble checks.
- **Layout C (Tim, 4 Dec)** is built: a tool that needs room opens the Guide panel to half the screen; in a tab the frame
  moves the controls and the bar into a column beside the picture when that draws it bigger. Array dots are x2.65 (20 ->
  53 px, `array-big-before/after.png`). Base-ten fills its area with no margins but rods stand upright, so x2.5 cannot fit
  (`base10-big-before/after.png`); lying-flat rods need Tim's yes (asked).

## Base-ten layout: 3 mockups for Tim (asked 4 Dec, not decided)
Real lesson (slide 4, Check A picked, slide fill on), base-ten blocks with 27 + 15, 1366 × 768; made by
`handoff/tools-frame/mockups/base10-layout.js` (mockup only: the player is not changed).
- `handoff/tools-frame/base10-layout-a.png`: the two rows side by side (27 | + | 15), the written column under them.
  The blocks come out about the same size as now (the tab is wide but the row is wider): little gain.
- `handoff/tools-frame/base10-layout-b.png`: ⤢ on the tab (exists today): the tool takes the stage beside a narrower
  slide. Blocks about 1.5 times bigger; the Guide panel folds to its icons.
- `handoff/tools-frame/base10-layout-c.png`: the Guide panel opens to half the screen for base-ten and the tool's buttons
  stand in a column beside the mat (the frame's A+ side column, used at normal size too). Blocks about 1.6 times bigger,
  the mat uses the full height, the tool stays a Guide-panel tab, problem A stays fully in view.
**Recommendation: C** (biggest blocks, keeps Tim's tab layout; the same rule would help every tall picture: the times
chart, the hundred square, cubes).

## Tab dock and batches (Tim approved the tab layout, 4 Dec)
- **Tab dock, built** (`lessons/player/aplus.js`, the A+ layout): every tool docks into the Guide panel as a tab (only the
  protractor and ruler stay on the problem). The panel widens to 41% of the screen (560 px at 1366) only while a tool
  that needs room (the catalogue's old band / split tools) is the tab on show; the slide shrinks to match, and fills the
  space left of the panel once slide fill (branch slide-size-audit) is on. A teacher can still drag a tool out.
- **One Hide** (Tim's fix 2): the panel keeps its Hide (it gives the slide its room back); the top tool strip drops its
  own (mockups `tool-window-tabs-1/2.png` redrawn). The Option 1 strip itself is not built on this branch.
- **Base-ten blocks bigger** (Tim's fix 1): no readings row for + and − (the written column fills in the answer), the step
  note only once a step is written, short Exchange / Break buttons: the blocks are about 1.6 times bigger in the tab. A
  two-row mat is limited by the tab's height; ⤢ on its tab gives it the whole stage.
- **A+ band cap (75%)**: it lives in `aplus.js` (stageBox, `0.62`), not in tools-frame files, so it is left for the
  coordinator; with the tab dock a band only appears when a teacher drags a tool to the edge.
- Frame changes for the tabs: steppers put their label over them when that saves a row; the "controls beside the
  picture" A+ column is 220 px × A+ (was 250), so the times chart takes it at A+ in a tab.
- **Batch 1** (the next 5 by use): array, column method, part-whole, equal groups, times chart: no pop-ups or keypads,
  taps act at once, the main steppers under the picture, options behind the gear, each with Show steps and `shows`.
  Tests after batch 1: tools_touch_test 717 / 0, tools_aplus_test 256 / 0, toolfb_test 247 / 0, menus_test 110 / 0.
  Screenshots: `screens/array_normal.png`, `screens/multchart_normal.png`, `screens/base10_normal.png` (and the rest of
  `screens/`).
- Next batches (by use, `tools-audit/inventory.csv`): 5 or 6 tools each, tests and push after each.

## Tool window: Tim's choice (4 Dec), mockup for his approval
Layout A, but the tool docks INTO the teacher wording (Guide) panel as a tab: a tab row (Guide, then one tab per open
tool); a tab swaps the panel's content; the panel widens only for a tool that needs more room (364 px for the Guide,
560 px for base-ten blocks) and the slide shrinks to match; the current problem is never covered.
- `handoff/tools-frame/tool-window-tabs-1.png`: the Base-ten tab on (the panel at 560 px, the slide smaller).
- `handoff/tools-frame/tool-window-tabs-2.png`: the Guide tab on, the Base-ten tab still there (364 px, the slide back
  to full size); in the narrow panel Hide is its arrow only, and the CHECK A tag shows on the wide panel only.
Source: `handoff/tools-frame/mockups/tool-window.html?v=t1|t2`. Not built yet: waits for Tim's OK on this mockup.

## Tool window placement: the 3 first mockups (4 Dec; Tim chose A, with the tool as a Guide tab)
1366 × 768, the Option 1 tool bar (chosen), the real base-ten blocks with problem A of Check A loaded (100 − 70); the
red dashed box is problem A, which nothing covers (checked by measuring each mockup).
- `handoff/tools-frame/tool-window-a.png`: the slide shrinks and moves left, the tool docks on the right, the teacher
  wording is hidden (its tab stays on the right edge).
- `handoff/tools-frame/tool-window-b.png`: the problem card moves up and gets smaller; the tool docks under it, the
  teacher wording stays.
- `handoff/tools-frame/tool-window-c.png`: the slide stays; a window opens in the space beside problem A (over B and C),
  the teacher wording stays.
Source: `handoff/tools-frame/mockups/tool-window.html?v=a|b|c` (mockup only, nothing wired into the player).
Recommendation: **B** for the board (the problem stays big and on top, the tool gets the widest room, the wording stays);
A when the whole slide must stay in view; C covers the other problems on the slide.
In all three the base-ten picture is small for the room; that is the tool's own drawing (next after approval).

## Left (stopped here for Tim's approval, as the brief says)
- Converting the other tools (79) waits for Tim's OK on these screenshots.
- `LESSON.best` (the per-problem best tools data) is not in any lesson yet; the test puts the sample configs there.

## Files outside `lessons/player/tk/`
- `lessons/player/aplus.js`: the tab dock (catPlace, wideOf, needW, openW). Needed for Tim's tab layout.
- `lessons/player/tools.js`: one entry in the tk loader list, `'tk/hands.js'` before `'tk/fingers.js'` (Tim, 4 Dec: the
  fingers tool draws our hands). `tk/hands.js` is an unchanged copy of `handoff/mockups/hands/hands.js` (the source).
- `lessons/player/vendor/lucide.js`: 3 icons added by the earlier WIP (download, list-ordered, pause). Nothing else in the
  player was touched (the assessment-player branch also edits lessons/player/).

## Questions for Tim (each with my recommendation)
1. **The fraction bar in the A+ band at 1366 × 768.** The A+ layout gives a band at most 62% of the stage, so with two
   bars plus the controls and the bar only the ½ bar fits at normal size (the tenths bar shows at A+, see
   `fractionbar_normal.png` vs `fractionbar_aplus.png`). Recommendation: let a band holding a loaded tool take up to
   75% of the stage (a change in `aplus.js`, outside this branch); else open the fraction bar as a split beside the slide.
2. **Number line jumps are its steps.** Load shows the line, the start and the marks; the jumps come one at a time with
   Show steps or Next jump. Recommendation: keep it (the jumps are how the answer is found); the other way is to load
   every jump at once.
3. **Narrow tabs:** in a tab about 450 px wide the bottom bar takes two rows (`tenframe_normal.png`) rather than shrinking
   to icons. Recommendation: keep the words (a first grader reads "Again"; icons alone are guesses).
4. **Dropped with the bubbles:** coloring one counter or one jump from a bubble (the pen's Color parts still colors any
   part), hiding a single number on the number line, the base-ten "break it?" question (a dropped rod now breaks at once;
   Undo brings it back). Recommendation: fine as is; say if any is missed.

# Steps on the problem (probsteps.js, parts 1 to 3)

A **Steps** button (Lucide `list-ordered`, 46 x 46 px on screen) on each lesson problem that has steps data: in the
Regenerate corner cluster where the problem has one (first button, always shown even when the five fold), else in a
corner of its own with the same look and place. More > Problem buttons hides it with the others. Spec:
`handoff/player-requests/PROBSTEPS_SPEC.md`; mockups `handoff/mockups/step-by-step/C.png` and
`handoff/mockups/multistep/B-with-A-tabs.png` (on main).

## Where the steps come from (best first)
1. **Engine, this problem**: the Regenerate engine (`regen_matches.json` gives the type) rebuilds the slide's own problem:
   the slide's numbers go into the engine's values and the build is kept only when it shows the same numbers and signs.
   Runs in a worker with a time limit (some values make the engine loop).
2. **Paper**: a warm-up / homework item in `lessons/papers/<slug>/` (`steps_detail` `{text, change}`, or `steps`) whose
   words and numbers are the problem's words.
3. **Guide**: the lesson guide's "How to do it" list for the problem (its own numbers).
4. **Engine, worked example**: `Regen.example(type, params)`, a twin with other numbers. Always in the pop-up, titled
   "Worked example like this one".

The last step always states the answer: when its words do not, the answer is put beside them.
Problems with none of these: `handoff/player-requests/probsteps_missing.md` (`python3 lessons/player/probsteps_report.py`).

## The picture (every step has one)
Chosen from the problem's words, its answer and its steps' equations:
- **hops** on a number line: add / subtract (the jump split by place value, 45 + 28: +20, +8; through a ten when the
  steps do), more / less than, counting sequences, small times and divide facts as equal jumps;
- **column** method: 3-digit and bigger add / subtract, or any problem whose steps go column by column; the column of
  the step lit, the digits written as the steps go, carries and exchanges in red;
- **decimal column** (M16): every money (QR 2.50) or decimal add / subtract of two amounts: the points lined up in a
  column of their own (riyals / dirhams over the places for money; ones . tenths hundredths otherwise; a 0 written to hold
  an empty place), each place from the right with the exchange shown (old digit crossed out, new amount above), "Bring
  the point straight down", then the last place and "So ..."; Why: the points line up (subtraction: the check by adding
  back). Not where the lesson teaches a mental strategy (count on, make 1, jumps, round and adjust, known facts), nor
  for QR 3 and 45 dh (riyals and dirhams apart). Counts: `node lessons/_kit/money_column_scan.js --write` gives
  `handoff/money-column/LIST.md`;
- **place-value chart** (compare, order, digit value, tens and ones): the place the step names lit; base-ten blocks
  (flats, rods, cubes) under one number below 1,000;
- **equal groups** circled one by one with the count under each (times and divide facts up to 60);
- **x 10 / 100 / 1,000**: the digits move left, the new 0 in red;
- **fraction bars** (`fracModel`, `drawFrac`): a problem shown with a fraction whose picture would be number boxes, counters or groups of its
  loose numbers (1/5 × 6 read as "1 5 × 6" drew 5 groups of 6). It is read again as shown, with its fraction lines: a fraction × a whole
  number puts its pieces on bars one at a time until they pass 1 whole; + and − on bars of one size; ÷ as shares or pieces counted; a
  fraction × a fraction on a square; two bars to compare; a fraction of an amount; else the numbers in boxes, each fraction whole.
  Test: `lessons/_kit/handoff/team/tests/frac_bars_test.js`;
- **bar model** (fractions, a fraction of an amount); **rounding** (M14, mockup D, full screen: the number big with its place circled and the decider underlined, the rule card "5 or more: Up. 4 or less: Rest." (no rhyme, Tim 18 Dec), the Rounding mountain, You decide: Rest or Up, the place value chart where it rolls up or rests and every digit after it turns to 0, and the number line as the second check; 5 steps a number, 3 for each next number);
- **counters** in rows of 10; **clock** (hour hand, then minute hand); **coins** lit one by one with the running total
  hopping along a number line (mockup C);
- otherwise the problem's **numbers as boxes**, the ones the step uses lit, the answer box filled at the end.

Each picture has an ordered list of changes; a step that names a change (its number or its place word) shows it, the
others are spread between them; a step with no change of its own keeps the last change lit. Earlier changes stay, muted.

**Multi-part** (a op b op c, or steps where the second equation starts from the first one's result): one picture per
part (double number line), the result carried down ("carry 277 down"), part tabs across the top (done ✓ light, the
current part filled in its color, "Check" when the parts are compared), "Part 2 of 2 · Step 3 of 3".

## The problem at the top (28 Dec 2026)
The top of the window shows the whole problem at every step: its words, and beside them its own number sentence, story, table or
picture, copied from the slide (`headPics`, `headCopy` and `headSync` in probsteps.js). `textOf` reads words only, and many slides draw
the number sentence as a picture, so the words alone are often not the whole problem.
- A drawn **number sentence or story** always shows, unless the words say it already.
- A **picture or a table** shows as soon as a step does not have the same one large, and then it stays.
- Never at the top: the finished picture (`.ms-kp`), the marks of Show answer (`[data-mg]`), the first step that "finish it" problems
  give (`.ms-aid`).
- The check: `node lessons/_kit/steps_head_check.js <lesson> ...` (`--open` presses through every step and looks at the fit too). Run it
  after a new lesson, a new kind of slide picture, or a change to the problem line.

## Color key (one color per role, everywhere: problem line, picture, notes)
| Role | Color | Never color alone: also |
|---|---|---|
| Given numbers (in the problem) | blue `#1565C0` (grid x) | underlined |
| The step shown now | gold fill `#FFE08A`, line `#C98A00`, text `#6E4300` | thick line, boxed label, lit column |
| Running result / answer | green `#2E7D32` | bold, boxed outline; the last note has a green bar |
| Carried / exchanged amounts | red `#D32F2F` (grid y) | small circled digit; dotted underline in the notes |
| Earlier steps | gray `#5F6B7A` (text stays AA) | thinner lines, dashed group rings, muted note |
| Part 1 / 2 / 3 | purple `#6A1B9A` / teal `#00737D` / brown `#8E3B00` | the part's tab and side bar, "Part n" label |

All text colors pass WCAG AA on white (and the gold text on the gold fill); white text on the part colors passes AA.

## Where it plays
- **In place**: over the problem when it is at least 400 x 300 px on screen (a one-problem slide below its title bar; a
  Check or Exit box on most screens). The problem's words (given numbers marked) and its picture, small, at the top.
- **Pop-up**: smaller problems (warm-up boxes / fast facts, You Do list rows, small screens) and worked examples: full
  screen, Close returns to the same slide with the focus on the Steps button.
- **Taller than the room** (either): the steps scroll; each Next / Back smoothly scrolls the current part's picture and
  note into view.
- Back / Step N of M / Next / Start over / Close in the steps' title bar (part 2: so the pen menus that float above the
  toolbar never cover them); the toolbar's own Back / Next step the steps while they are open; arrow keys and Page Up /
  Down step; Esc closes. A new slide closes it.
- The pop-up leaves the toolbar at the bottom (and the classic top bar) free, so the pens work over it.

## The PDF (sheet) view (part 2)
- A **Steps** button on each sheet problem with steps: inside the Regenerate cluster there (first, always shown), else
  a corner of its own at the problem's top right (46 px on screen), or, where that would touch the problem, beside the
  page at the problem's top, named for it ("Check 6"), like the Regenerate buttons. More > Problem buttons hides them.
- It never draws on the sheet: it opens the **matching slide problem** (the sheet's `data-q` is the slide problem's
  key, the map `regenbtns.js` uses) in the pop-up, with the same engine, pictures and colors. A sheet problem with no
  slide problem is built from its own data: the lesson's paper item (PAPER_ITEM_FORMAT `steps` / `steps_detail`, matched
  by its words), the guide's "How to do it" for that key, or its Regenerate match. None of these: no button.
- Close (or Esc) returns to the sheet at the same page and scroll, the focus on the button; the sheet's pen marks are
  never touched. Going back to Slides closes it.
- `AwsajSteps.sheet()` lists the sheet problems `{with, without, slide, own}`.

## Pen on the steps (part 2)
- The whole pen toolbar works over the steps, in place and in the pop-up: pen, highlighter, colors, eraser, Undo,
  Clear, Magic color.
- The ink is a canvas above the picture and the notes, inside the part that scrolls (the marks scroll with the steps).
  Each step keeps its own ink: Next / Back show that step's marks. Clear (and Undo) act on the step shown now only
  (`player.js` `inkApi.override`). The marks stay for the problem for this session (sessionStorage
  `awsajSteps:ink:<lesson id>`), whether it is opened from the slide or the sheet.
- Magic color colors the step's picture; the colors are kept per step too (this visit); Clear wipes the step's colors.
- In place, the slide's own ink waits under the steps and is back when they close. The pen menu moves neither the
  stage nor the steps view.

## Hooks for the later parts
- `window` event `probsteps:step`, detail `{problem, part, step, total, guide}` (1-based; `guide` is the step's Guide
  lines, below) on every step shown; `probsteps:close`; `probsteps:ready` once the buttons are placed.
- `window.AwsajSteps = {open(q, {mode, step}), next(), back(), go(n), startOver(), close(), state(), has(q), list(),
  guide(q), current()}`; `state()` gives `{open, problem, part, parts, step, total, mode, source, visual, steps}`;
  `guide(q)` (a Promise) gives `{problem, label, total, parts, source, names, colors, steps: [{step, part, first, say,
  ask, look: {right, mistake} | null, own}]}`; `current()` is the problem on screen with steps (the open one, the
  slide's one problem or the picked one, the sheet's problem).

## The Guide panel follows the steps (part 3)
- **The lines of each step.** The step format (PAPER_ITEM_FORMAT `steps`: `do` / `change` / `say` / `light`) gains
  `ask` and `look` (a string: what is right; or `{right, mistake}`); the engine's steps may carry them too. A step's own
  lines come first (engine and paper steps keep their `say`). Else:
  SAY on every step: the step's note as a teacher sentence ("Mona gets 20. 257 + 20 = 277.");
  ASK at the start of each part, asked before the step is shown: "What is 257 + 20? What do we do first?", a later part
  "We have 277. What do we do next? Will we have more or less?", the other side of a compare "Now the other side. What
  is ...?", the Check "Which is greater, a or b? Which sign goes between them?";
  LOOK FOR once per part, on its first step: ✓ the part's result ("257 + 20 = 277"; the Check: "352 > 325"); ✗ a later
  part: "Stopping at 277, the Part 1 answer."; the slide's own mistake (guide3) goes on the last LOOK FOR without one.
- **The card** (`guide3.js`): when step N shows, the Guide card shows step N's lines with a small "Step N of M · Part P"
  label (the Part only on multi-part problems; "Check" for the Check part); a step with none keeps the slide's lines.
  Back / Next (the steps' own, the toolbar's, the keys) update it; closing the steps brings the slide's own lines back.
- **Its own control** at the top of the card: ◀, one dot per step grouped by part (a gap and a thin line between parts;
  each part's dots in its tab color: purple / teal / brown, gray for Check, blue for a one-part problem), ▶, "Step N of
  M" (only when it fits; else hidden, and if the row is still too wide the dots get a row of their own), the link
  toggle, then the Guide options button. The current dot filled and larger (with a ring), done dots filled and smaller,
  later dots a ring. A tap on a dot goes to that step. Dots, arrows and the toggle are 44 x 44 px targets (dots are
  drawn 28 px apart; their edges overlap a little).
- **Linked / unlinked** (chain icon, Lucide `link` / `unlink`; their markup is in guide3.js since vendor/lucide.js lacks
  them): linked (the default) moves the card and the steps on screen together both ways; unlinked, each moves on its
  own and a "Back to the step on screen (Step n)" tap brings the card back; linking again joins the step on screen.
  Remembered on this device: localStorage `awsajPlayer:stepsLink` = `off` when unlinked.
- **Steps closed**: the card still has the dots of the problem on screen; ◀ ▶ and the dots step through its lines only
  (no stage animation); ◀ from step 1 brings back the slide's lines.
- More help, pins, supports and best tools are unchanged. API: `AwsajGuide3.steps()` `{q, k, stage, linked, total}`,
  `stepGo(n)`, `setLinked(on)`.

Browser checks: `lessons/_kit/handoff/team/tests/probsteps_test.js` (part 1), `probsteps2_test.js` (part 2),
`probsteps3_test.js` (part 3).

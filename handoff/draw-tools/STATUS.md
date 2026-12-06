# Draw tools: Pen and Magic color upgrades (Tim, 5 Dec, night)

Branch `draw-tools`. Test: `node lessons/_kit/handoff/team/tests/draw_tools_test.js PORT`.

Note: the section "Pen and Magic color (Tim, 5 Dec, night)" was not in `handoff/SPED_ELL_DECISIONS.md` on main when this
started; the work follows Tim's words as passed on by the coordinator.

## What changed

### Pen bar (A+ pen menu over the bottom bar)
- Colours: black, blue, red, green, then the Magic color colours that were not there yet: orange, yellow, pink (7 in all,
  no two reds, greens or blues). The same 7 are on the classic bar, the classic touch palette and More > Color and size.
- Swatches are 40 px (were 56) so the 7 colours, Clear and the sliders fit one row at 1366 wide.
- The text "Two fingers move the page · size: medium (Settings)" is gone. In its place: two small labelled sliders,
  **Size** (2 to 40) and **Transparency** (0 to 90 %). Pen strokes are drawn with that width and see-through amount;
  the highlighter and eraser grow and shrink with Size. The Eraser shows Size only.
- Size starts at the Settings size (thin 4, medium 8, thick 14) and goes back to it when Settings, `[` or `]` change the
  size. Both slider values are remembered on the device (`awsajPlayer:penW`, `awsajPlayer:penT`).
- Two fingers still move the page (the slider row has that as its tooltip). Strokes without transparency are stored as
  before (no new field), so old ink is unchanged.

### Magic color
- Targets: part of a picture (as before), a **number** (its digits take the colour), a **word** (the whole word gets a
  soft highlight), any **box**: answer boxes, write-in boxes, joined digit boxes, fraction boxes, sheet boxes, choice
  cards (Yes / No, True / False, A B C, < = >, multiple-choice options), answer bubbles (A B C circles, circle-the-answer
  words, any small framed or round box). Tap inside a box fills it; tap on its word colours the word.
- A **Transparency** slider (0 to 80 %, remembered: `awsajPlayer:magicT`) sits under the direction line, which now reads
  "Tap part of a picture, a number, a box or a word to color it in".
- The same colour again clears a mark (as before). Undo takes it back. **Clear** and the **Eraser** also remove Magic
  color marks (the eraser rubs out any mark it passes over).
- Works on the slides, the You Do / picture pop-up, the PDF view (sheet pages), papers (homework, warm-ups, exit tickets,
  assessments), the Steps view (picture, words and boxes; Clear wipes the step) and the Regenerate pop-up over the PDF
  view. Touch, pen and mouse all use the same tap. A sheet that is a PDF only (pictures) still has the magic pens off.

### Magic answer
- On the bottom bar by default (next to Magic color).
- Works in the Steps view (tap a box: the answer goes in it; tap the words: "Answer: ..." under them; tap again hides it),
  in Regenerate cards (the card's own key: digits in its boxes, a ring on the right choice) and on a paper's key view
  choices and circle-the-answer words.

### Bottom bar
- **Tools** is off the bottom bar everywhere; it is in More (Lesson group), the guide's best tools and the lesson menu.
  The Tools button used to do nothing: the click that opened the menu also reached the page's "click outside closes it"
  handler. Fixed in A+ (`aplus.js`) and classic (`player.js`), so Tools from More opens the menu.
- Magic color and Magic answer are on the bar on lessons, papers, homework, warm-ups and the PDF view.
- The Steps pop-up ends above the open pen / Magic color / Magic answer menu, so the menu never covers the step.

### Show answer
- Why it was greyed out: it only worked on a slide that had its own answer line (`.answer`). Slides whose answers live
  in their problem boxes, the answer slides that follow, or the warm-up data, and every sheet (PDF view) page, had it off.
  Papers opened from a lesson (homework, warm-up, exit) open in the student view, which holds no answers by design.
- Now: Show answer is on for every slide, You Do pop-up and sheet page whose problems have an answer. It shows the
  answer line when there is one, otherwise the answers in the problems' boxes (as Magic answer does), a ring on the right
  choice, or "Answer: ..." under a problem with no box. Off only where no problem on screen has an answer.
- Papers: in a homework, warm-up, exit ticket or review paper's student view, Show answer opens the key view at the same
  question with the answer shown (the student view itself still holds no answers). An assessment or quiz student view
  keeps no Show answer (its key is opened on purpose).
- Audit (screens with an answer where Show answer was off), 2 lessons + their PDF view: before 14 of 54, after 0 of 54.
  Homework paper student view: before off on all 14 questions, after on for all (opens the key view).

## Files
`lessons/player/player.js` (colours, sliders' width and transparency, Show answer), `aplus.js` + `aplus.css` (pen bar,
Magic color bar, Show answer, Tools fix, Steps room), `magic.js` (targets, transparency, eraser, Steps / pop-ups,
Show answer helpers), `simplebar.js` (bar buttons), `regenbtns.js` (one line: the card keeps its problem for Magic
answer), `lessons/paper/paper.js` (the student view's key link). Tests: `draw_tools_test.js` (new),
`simplify_bar_test.js` (bar buttons updated).

## Screenshots (1366 x 768, deviceScaleFactor 2)
- `before_pen_bar.png`, `after_pen_bar.png`
- `before_magic_bar.png`, `after_magic_bar.png`
- `after_answer_box_filled.png`, `after_word_highlighted.png`, `after_number_colored.png`,
  `after_picture_part_half.png` (a counter at 50 % transparency), `after_magic_marks.png` (all four on the slide)
- `after_steps_magic.png`: the Steps view with a word highlighted, a picture box filled and Magic answer's answer

## Not done / notes
- Magic color marks on the Steps words and boxes outside its picture last until the step changes (the Steps code redraws
  them; the picture's colours are kept per step as before). Steps drawing code belongs to `steps-audit`; this branch
  only changed the tool layer.
- Answer checking, Steps and Regenerate logic are unchanged.

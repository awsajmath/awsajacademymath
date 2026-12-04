# Design rules: how papers, pictures and tools look (Tim's decisions, 4 Dec)

This is the one place for look decisions. Any change to a sheet, slide, assessment, key, card or tool must follow it. Mockups are in `handoff/mockups/`.

## Colors and words
- Strand violet `#6B4FBB`, unit teal `#0F7C7A`, CCSS red `#B3261E`.
- Each unit on the lesson list gets **its own color**, so the page isn't all blue and teal. This is being built on branch `lesson-colors`.
- In visible text: say "assessment" (never "test"), "instructional assistant" (never "TA"), US spelling, no em dashes. Pacing names are Standard, Priority, Essential.

## Problem layout and spacing (choice problems)
Mockup: `mockups/stacking/option-5.png`. Builder: `mockups/stacking/build_mockups.py`.
- **Check problems (option 5):**
  - The choices are lettered A, B, C in **blue letter circles**: 8.5 mm, 1.6 px border `#1f4e8c`, blue letter.
  - The answer value is a **bare number**, with no box around it (20 pt).
  - Choices are stacked as rows **at the bottom of the card**.
  - **The middle of every card stays empty for working out.** Always leave work room.
- **Check problems are numbered, not lettered.** Their numbers continue from the Warm-up (for example 5, 6, 7), so the letters A, B, C are free for the choices.
- **Warm-up picture problems (PK) use option 4:**
  - a lettered bubble to fill in, with a 9 mm circle and a dark border;
  - then the picture or number;
  - no box.
- Never use the old stacked boxes that wrap.
- Where the code lives:
  - choice markup: `choices()` in `lessons/_kit/lessons.py`;
  - wrap CSS: `render_sheet2.py`, around line 381;
  - PK picture choices are one SVG each and need their own change.

## Answer boxes
Mockups: `mockups/answer-boxes/boxes-<grade>.png`. Builder: `mockups/answer-boxes/build.py`.
- **One box per digit, on every paper**, in the same count and order as the slide, drawn in paper style.
- Commas and decimal points are **printed between the boxes**; they are not boxes.
- **Size by grade (square boxes):**

  | Grade | Box size |
  |---|---|
  | PK4 and K | 20 mm (2.0 cm) |
  | G1 and G2 | 15 mm (1.5 cm) |
  | G3, G4 and G5 | 12 mm (1.2 cm) |

- **Long numbers:** shrink only as much as needed to stay on **one line**. Never wrap the boxes.
- Text beside the boxes stays at its current size.
- **Answer keys:** the same boxes as the student paper, with the answer digits **in red**.
- Box size must leave room to write: smaller only for really large numbers.
- Note: slides draw one answer box (SBOX), not one per digit. The per-digit strip today comes from the sheets' `digit_strip`, which is used only for 5+ characters. The new rule makes per-digit boxes the default everywhere.
- Being built (pilot, one lesson per grade) on branch `paper-pilot`, with output in `lessons/_pp/`. Tim reviews the pilot before rollout.

## Hands (counting fingers)
Mockups: `mockups/hands/hands.png`, `mockups/hands/pk4-q1.png`. Code: `mockups/hands/hands.js`, which exports `hand(n, {tone, side})` and returns an SVG (viewBox 120 × 160).
- **APPROVED by Tim, 4 Dec ("those hands look excellent").**
- Original drawings that follow Tim's reference sheet: palm out, folded fingers tucked under the thumb, warm outline, soft shading.
  - Do **not** copy or commit the K5 Learning reference art.
  - `mockups/hands/compare.png` stays local only. It is in `.git/info/exclude`.
- Tones: light, brown, dark brown, **mixed on every page**. Left and right hands.
- Finger order:
  - 1: index;
  - 2: index and middle;
  - 3: adds ring;
  - 4: adds little;
  - 5: open hand.
- Next step: replace every hand drawer with one shared module, then re-render.
  - Python defs: `_pk_a.py hand()`, `_pk_b5.py`, `_yb01.py`, `_yb63.py`, `_yb26.py`, `g1_recognise_equal_groups.py` and their wrappers.
  - Tool: `lessons/player/tk/fingers.js`.

## × and ÷ by 10, 100, 1,000 charts: hops, not long arrows
Mockup: `mockups/hops/variant-1b.png`. Builder: `mockups/hops/make_hops.py` (`GAP = 7`).
- Draw semicircle **number-line hops**, one hop per place, on the first digit only. Label them "+3", "−3", "× 100" or "÷ 100", with "Every digit moves n places" underneath.
- **Hops must never touch:** each hop is pulled in 7 px from the column center at both ends, so no arrowhead touches the next arc.
- Arrowheads sit exactly on the end of the curve.
- Hop labels must not give away the answer in the `op="× ?"` items.
- Code to change: `pv_shift()` in `lessons/_kit/defs/_w07_g5.py`. It is used by 4 defs, 26 assessment items, and FDP-G5-A3.

## Pictures: what counts as a fault
- Wrong or unclear count.
- The picture looks unfinished.
- Details that don't match, such as arrowheads off the line ends.
- Cut off or overlapping.

Every problem picture is checked by eye. Tim approves a sample per grade before the rest is fixed. See `PICTURE_AUDIT_PLAN.md`.

## Grade page lesson list
Mockup: `mockups/lesson-list/option-2b.png`.
- **Option 2, week by week.**
- **Units never overlap.** When a unit ends midweek, it stops and the next one begins. Nothing is shown side by side or interleaved. `mockups/lesson-list/OVERLAPS.md` lists every place the data interleaves.
- Each unit has its own color (see above).

## Tools (touch-first, Promethean board)
Full plan: `TOOLS_PLAN.md`.
- No pop-up menus, dropdowns or keypads. Use big buttons and − / + steppers.
- Every target is at least 60 px on the board.
- Buttons sit along the **bottom**, and the picture fills the top.
- Tap to add, drag to move, drag off the tool to remove.
- **Always visible:**
  - Load this problem;
  - Show answer;
  - Show steps;
  - Start again;
  - **Feedback**. Tim, 4 Dec: Feedback must be visible on every tool, never behind the gear.
- **Behind one big settings gear:**
  - tool options (for example 10 | 12, five frame | ten frame);
  - Undo, pen, A− / A+.

  The gear opens a large panel of big buttons on the tool, not a small dropdown.
- The setting "Open tools with this problem's numbers" stays **OFF**. **Load this problem** loads the whole problem (every given number and model, both models when there are two) with the answer hidden.
- **Show steps** walks through how the answer is reached on the picture, with big plain words. After the answer shows, the steps loop (about 1.5 s a step) with a big Pause / Play button. With reduced motion on, nothing loops.
- The tool bar layout in the player is still Tim's choice (`mockups/toolbar/`; option 1 is recommended).

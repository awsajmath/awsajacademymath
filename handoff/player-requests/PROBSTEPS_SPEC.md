# probsteps: step-by-step on the problem (Tim, 4-5 Dec, via the coordinator)

Module `lessons/player/probsteps.js` (+ css), hooked from `simplebar.js`, with its own test. Keep green: menus,
lessonlist, paper_player, papers_land, home, guide_tabs, check_guide3 (+ simplify_*, player_requests).
Mockup Tim picked: `handoff/mockups/step-by-step/C.png` (hops on a number line). No sound: notes only.
Decisions: `handoff/SPED_ELL_DECISIONS.md` "Step by step".
Multi-part look (Tim picked, 5 Dec; `handoff/mockups/multistep/` on main): B's double number line (one line per part,
the result carried down to the next line) plus A's part tabs across the top showing where you are ("✓ Part 1: get
more", the current part filled in its part color, then "Check"). Build to match `handoff/mockups/multistep/B-with-A-tabs.png`.

## Scope
- A Steps button on every problem card, on slides and on the PDF (sheet) view. "Every problem": lessons, warm-ups,
  homework, assessments in the player; fast facts too.
- Each press shows the next step: highlight one part, a visual change, the step note under it. The last step states
  the answer. One small idea per step (atomisation).
- Data: Regen.generate(...).steps (lessons/regen/regen.js; matches from lessons/regen/coverage.py); the warm-up papers'
  `steps` / `steps_detail` ({text, change}) in lessons/papers/*/; the step format in PAPER_ITEM_FORMAT.md
  (do / change / say / light). Where a problem has none: build from those; list the problems still without steps,
  counts by grade, to the coordinator. Ship in parts; push the parts that pass.

## Visuals (every step has one; a text-only step fails the test)
- Number-line hops where they fit; else: highlight the digit or box; column step; fill the bar model; circle the group;
  move the clock hand; add up the coins.
- Color with meaning, the same everywhere, one color per role: the part worked on now; the running result / answer;
  carried / regrouped amounts; the given numbers. The same color for a number in the problem, the visual and the note.
- Show the key idea (tens as rods, groups circled, equal parts shaded, hop size labeled).
- Earlier steps stay visible but muted (the process builds up).
- Site palette + grid colors (blue x #1565C0, red y #D32F2F); WCAG AA contrast; never color alone (pair with a label,
  outline or shape). Write the color key in PAPER_ITEM_FORMAT.md or a probsteps README.

## Where it plays
1. In place, if the steps fit on the problem.
2. Full-screen pop-up if they don't (e.g. under about 300 x 200 px, fast facts, cramped): Back / Step N of M / Next and
   a close X that returns to the same spot.
3. Taller than the screen (in place or pop-up): allow scrolling; each Next / Back auto-scrolls smoothly so the current
   step's visual and note are in view. Never leave a step off-screen.
- Sheet (PDF) problems: do NOT draw on the PDF. Steps opens the problem's matching slide (the sheet-to-slide problem map
  the corner buttons use) in a pop-up and plays there; closing returns to the sheet at the same page and scroll, pen
  marks kept. No matching slide: build a slide on the fly from the item data (PAPER_ITEM_FORMAT).
- Printed "steps key": on hold until Tim decides.

## Pen on the steps
- The full pen toolbar works over the steps view (in place and pop-up): pen, highlighter, colors, Magic color, eraser,
  Clear. Ink on a layer above the animation; Next / Back don't erase it; each step keeps its own ink (Back shows that
  step's marks); Clear wipes the current step only; closing the pop-up keeps the marks for that problem this session.
  The pen menu causes no layout shift.

## The Guide panel follows the steps
- Each step can carry its own say, ask, look (extend the step format). Default: SAY every step; ASK at the start of each
  part (asked before the step is revealed); LOOK once per part.
- When step N shows, the panel shows step N's lines with a small "Step N of M · Part P" label; a step with none keeps
  the slide's guide3 lines. Back and Next update it; closing the steps restores the slide's own lines.
- Fire `probsteps:step` ({problem, part, step}) for guide3.js.
- The panel gets its own ◀ ▶ and a row of bubbles, one per step, grouped by part (gap between parts, part colors as in
  the mockups); current dot filled and larger, done dots filled smaller; tap a dot to jump; "Step N of M" only if it fits.
- The panel's arrows/bubbles are their own control with a link toggle (chain icon): linked = panel and stage move
  together both ways (default, remembered per teacher); unlinked = each on its own, with a "back to the step on screen"
  tap. The panel works even when the steps aren't open (bubbles follow the problem's step lines only).

## Tests
- All three play modes (fits; too small -> pop-up; too tall -> scrolls, the current step visible after each Next).
- Fast-facts pop-up and a large problem in place.
- Every step has a visual.
- Sheet: open from the sheet, step through, close, the sheet is back in the same spot.
- Pen: draw on step 2, Next then Back, the marks are still there; Clear wipes only the current step.
- Panel: Next changes the panel text, Back restores it; dots; linked and unlinked.

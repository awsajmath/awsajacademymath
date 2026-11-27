# Player and tools QA in the browser (27 Nov, branch drafts-w09)

Playwright (chromium) against `python3 -m http.server` serving lessons/, at **1920x1080** and **1366x768**.

## Lessons sampled (35)
- PK: pk-find-6-7-and-8, pk-verbal-counting-beyond-20, pk-compare-length, pk-identify-and-name-circles-and-triangles, pk-composition-of-4-and-5
- K: k-count-in-10s, k-number-bonds-to-10, k-the-number-line-to-50, k-build-and-draw-shapes, k-doubles
- G1: g1-add-across-a-10, g1-measure-in-centimetres, g1-count-sides-on-2d-shapes, g1-unit-fractions, g1-recognise-tens-and-ones
- G2: g2-doubling-and-halving, g2-hundreds-tens-and-ones, g2-measure-in-centimetres-and-millimetres, g2-compare-angles, g2-the-4-times-table
- G3: g3-equivalent-fractions-on-a-number-line, g3-add-two-or-more-fractions, g3-tenths-as-fractions, g3-partition-numbers-to-1000, g3-measure-and-estimate-mass-and-liquid-volume-g-kg-ml-l
- G4: g4-add-fractions-within-1, g4-equivalent-fractions-and-decimals-tenths, g4-decimals-up-to-2-decimal-places, g4-calculate-a-fraction-of-a-quantity, g4-divide-a-4-digit-number-by-a-1-digit-number
- G5: g5-add-and-subtract-decimals, g5-divide-decimals-by-integers, g5-add-and-subtract-simple-fractions, g5-angles-in-a-triangle, g5-volume-of-composite-solids

## Checks (each lesson, both screen sizes)
1. Every slide, with the guide at the side, top and bottom: every element inside the slide and inside each problem box, slide inside the viewport and not under the guide, no broken images, no console or page errors.
2. Exactly one guide visible (`#guide`, `#dockStrip`, `#notes`). "Expand all" opens every chip and stays open on the next slide. `details.gsupport` is on every problem note and opens on a click.
3. Warm-up slides have one note per box (4 boxes, 4 notes), each with tools.
4. Tools: every distinct tool key in the lesson's guide (up to 14 per lesson) opened from its guide button. Checks: it opens (as a window or as pieces), the problem's values are loaded (text check, plus screenshots for graphical tools such as jug, measuring with units, objects and ten frame pieces), the close X is on screen, 💬 is in the title bar and X closes it. Also: fraction bars 5/5 and fraction circles 4/4 draw the blue whole ring; a floating tool drag moves it without resizing; a docked tool drag keeps its size; 2 docked tools with the guide at side, top and bottom, before and after A+ x4 (X on screen, not under the guide or toolbar); the zoomed problem is not under the guide or a tool. Tool 💬 opens the dialog showing the problem and the tool, and the POST to /api/feedback (intercepted) has problem, problemLabel, tool and toolCfg. The slide 💬 works too.
5. Pen: a mouse stroke plus synthetic `pointerType` touch and pen strokes are recorded; the canvas has `touch-action: none`.
6. Print: the checklist opens on screen and "Open in new tab" builds the document. The "Everything" preset with teacher wording as Cards and as Table includes the student pages, the Extra Practice pages and the teacher wording.
7. Extra check, all 935 lessons: every number in a slide's Guide D source note still shows in the on-screen guide.

## Defects found and fixed (shared player code: the whole sample was re-tested afterwards)
1. **Guide steps lost numbers** (`player/nav.js` stepsOf). The step splitter cut at every "N. ", so a number ending a sentence disappeared. For example "1. Start at 16. 2. Jump 4 to 20." showed as "Start at", "2. Jump 4 to". This hit 15 of the 35 sampled lessons (and the printed teacher wording, which uses the same code). Fix: it now finds 1., 2., 3. in order, and a `<li>` loses only its own leading number (so "84. Circle False." keeps its 84). After the fix, 0 numbers are lost across all 935 lessons.
2. **You Do pop-up cut off the bottom of the problem** (`player/player.css`). The prompt's top margin collapsed through `.ypi`, so `fitPop` measured 34 px too little. For example, the last "16 + 6 = [ ]" in g1-add-across-a-10 was cut off at 1366x768. Fix: `#ydpop .ypi{display:flow-root}`.
3. **Dragging a docked tool resized it** (`player/dock.js` undock). Dragging a tool out of the column made it jump to its full natural size (for example 560x139 became 1020x254). Fix: it keeps its column scale while floating.
4. **G2_Doubling_and_halving answer lines wrapped** ("Half of / 8 = [ ]" in half-width cells, and "Half of / 60 =" over 3 lines in extra.html). The frames now read "Halve 8 = [ ]", "Halve 18 =", "Halve 6 =", "Halve 4 =", "Halve 60 =", "Halve [ ] = 10" and "Halve 10 =", each on one line (the same height as "Double 4 = [ ]"). Re-rendered; the gate (check + fractions) returns no reasons.

Re-rendered: G2_Doubling_and_halving only (lessons/index.json restored, not committed).

## Passed with no defect
No clipping, broken images or console errors on any slide of the 35 lessons, at either size, in any guide position. There was always exactly one guide. The You Do pop-ups fit after fix 2. Docked and floating close X stayed on screen, including with A+ and the guide at the top or bottom. Tool 💬 and slide 💬 record the problem and the tool. The whole ring shows at b/b. The pen works with mouse, touch and pen pointers. Print (one part, and Everything as Cards or Table) works. "Expand all" works.

## Not fixed (content gaps for the content QA waves; full list in player_qa_27nov_content_gaps.md)
- **319 lessons have no per-box warm-up notes** (`L["warm4_guides"]` missing: the warm-up shows the one shared note). In the sample: k-count-in-10s, k-number-bonds-to-10, g2-hundreds-tens-and-ones, g2-measure-in-centimetres-and-millimetres, g2-compare-angles, g3-equivalent-fractions-on-a-number-line, g3-add-two-or-more-fractions, g3-tenths-as-fractions.
- **136 lessons (G1 31, G2 56, G3 49) have no Visual / concrete support cards** on their problems. 81 lessons have problems with no tools (g3-add-two-or-more-fractions has no tools at all). These match the 26 Nov additions that the qw-wave reviewers add lesson by lesson (QA3.md).
- Not defects: ten frame, counter and cube pieces sit on the slide with no window, so they have no 💬 (they are draggable pieces, not tool windows; in the sheet view they open in a window with 💬). Dot paper toggles the background. A floating tool dragged past the left edge is clamped back on screen, as intended.

Scripts used (not committed): qa.js (slides, guides, tools, feedback, pen, print), deep.js (dock with guide positions, A+, docked drag, zoom hole, You Do pop-up), gtext.js (guide keeps every number).

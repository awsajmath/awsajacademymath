# Grade 2 picture audit: status

Report: `handoff/picture-audit/G2.md`. Branch: `picture-audit-g2`. Report only: no site files changed.

## Progress

- Lessons done: **149 of 149** (55 before this pass, 94 in this pass).
- Lessons left: 0.
- Whole grade: Total faults logged: **684** (wrong 11, misleading 235, cosmetic 438). Hand rows: 139.
- This pass: 223 faults (wrong 1, misleading 85, cosmetic 137).
- This pass by fault type: details do not match 52, unclear or too small 48, answer boxes or tiles 44, layout or choices 43, cut off or overlap 28, picture not matching words 4, unfinished or missing picture 3, wrong or unclear count 1.

## Screenshots and examples

- Example crops: `handoff/picture-audit/examples/g2/` (13 images, listed in its README.md).
- Full capture screenshots were kept outside the repo (agent scratchpad) and are not committed.

## Questions for Tim

1. Word problems and equations with only a squared work grid and no answer box (about 30 lessons). Should every one get digit boxes plus the unit? Recommendation: yes, on sheet, extra and slide, using the same digit box component.
2. Slide choices shown as plain text, and slide fractions that lose their bar ("1 2 of 84"). Recommendation: fix both in the slide renderer together with the lettered choice layout (option 5), since one component draws them.
3. Small pictures in big empty cards (rulers, scales, clocks, jugs, number lines). Recommendation: one generator rule, the picture fills at least 80% of the card width; check the measurement and time lessons first, where the size stops a child reading the scale.
4. Interpret pictograms: the "half star" on the slides is drawn whole, which makes the counts wrong. Recommendation: fix first (only "wrong" fault in the lessons), use the sheet's half-star drawing.
5. Record the measurement data in a table: tables say "cm" in an inches lesson. Recommendation: change the headers to "Length (in)" unless centimeters were meant.
6. No writing access cards that split "a half" / "a row" into an "a" card. Recommendation: one card per answer phrase.

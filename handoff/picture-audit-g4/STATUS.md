# G4 picture audit: status

Branch `picture-audit-g4`. Report: `handoff/picture-audit/G4.md`. Report only: no lesson, slide, sheet or assessment file was changed.

## Done

- Assessments and keys: all done (earlier pass).
- Lessons: 150 of 150 checked. Pass 2 (this agent) checked 72 lessons; the rest were covered by the earlier slices (listed in the report under "Lessons checked").

## Left

- Nothing: every G4 lesson is checked.

## Counts

- Whole grade: 385 rows: wrong 11, misleading 117, cosmetic 257.
- Pass 2 rows: 104 of these rows: wrong 3, misleading 30, cosmetic 71.

| Fault type | Rows |
|---|---|
| answer box too small, missing or not matching the answer | 112 |
| cut off or overlapping | 80 |
| picture looks unfinished or too small | 64 |
| other | 60 |
| picture not matching the words | 52 |
| details that do not match (labels, arrowheads, scale) | 11 |
| wrong or unclear count | 6 |
| **Total** | 385 |

## Screenshots and examples

- Example crops: `handoff/picture-audit/examples/g4/` (12 files, listed in its README.md).
- Earlier evidence screenshots: `handoff/picture-audit/g4/` (2 files).
- Capture PNGs stay outside the repo (scratch only).

## Questions for Tim

- Slide fractions lose their bars in some lessons ("3 10 = [ ]", "1 5 = [ ]%", "[ ] [ ] [ ]" for a mixed number), while the sheets are right. Should the fix go into the slide renderer once (same fraction component as the sheet)? Recommendation: yes; it makes two exit tickets unanswerable (logged as wrong).
- "Write <, > or =" prompts lose "<, >" on slides in several lessons ("Write or =.", "Write ."). Same root as the "&lt;" answer bug logged earlier? Recommendation: fix the escaping once in the slide generator and re-check all G4 compare prompts.
- The green answer banner on slides often covers the last prompt line, answer boxes or the bottom of the picture (one pass 2 global row with the slide list). Recommendation: give the banner its own band below the content on every slide, one change in the slide generator.
- Slide choices are often printed as one plain line ("True False", "2 4 5 7", "3 kg 2,800 g") while the sheet has boxes. Recommendation: use the lettered choice boxes from the stacking mockups on slides too; the cases where it changes the meaning are logged as misleading rows.
- Digit-box answer slots for ordering and "Is it prime?" items give the answer away by their shape or count. Recommendation: same number of boxes in every slot (some stay empty), as part of the digit box component.

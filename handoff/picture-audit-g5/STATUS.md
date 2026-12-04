# G5 picture audit: status

Report: `handoff/picture-audit/G5.md`. Branch: `picture-audit-g5`. Report only: no lesson, slide, sheet or assessment file was changed.

## Done

Assessments and keys: done (section 1 of the report).

Lessons: 135 of 135 checked by eye (all slides with answers shown, every sheet and Extra Practice page).

## Left

All lessons checked.

## Counts (whole grade)

| Severity | Assessments | Lessons | Total |
|---|---|---|---|
| wrong | 1 | 10 | 11 |
| misleading | 14 | 139 | 153 |
| cosmetic | 28 | 114 | 142 |
| all | 43 | 263 | 306 |

| Fault type | Assessments | Lessons | Total |
|---|---|---|---|
| Cut off | 0 | 50 | 50 |
| Box not matching answer | 5 | 33 | 38 |
| Overlap | 12 | 24 | 36 |
| Too small | 8 | 26 | 34 |
| Layout (choices) | 0 | 33 | 33 |
| Picture not matching words | 2 | 29 | 31 |
| Answer box missing | 2 | 23 | 25 |
| Layout | 0 | 17 | 17 |
| Answer wrong | 0 | 9 | 9 |
| Label unclear | 1 | 6 | 7 |
| Stacked choices | 5 | 1 | 6 |
| Arrows wrong | 1 | 3 | 4 |
| Answer box too small | 1 | 3 | 4 |
| Picture unfinished or broken | 1 | 2 | 3 |
| Wrong or unclear count | 2 | 1 | 3 |
| Value between gridlines | 1 | 1 | 2 |
| Not to scale | 0 | 2 | 2 |
| Wrap | 1 | 0 | 1 |
| Key format | 1 | 0 | 1 |

## Screenshots and examples

- Assessment screenshots: `handoff/picture-audit/g5/`.
- Example crops: `handoff/picture-audit/examples/g5/` (list in its README.md): 01-function-machine-undo-arrow.png, 02-answer-shows-gt-code.png, 03-missing-less-than-choice.png, 04-fractions-lose-their-bar.png, 05-5020000-two-zeros.png, 06-l-shape-stacked-labels.png, 07-machines-cut-off.png, 08-statements-run-together.png, 09-tiny-coordinate-grid.png, 10-kim-boxes-lead-to-wrong-answer.png, 11-digit-boxes-for-a-sign.png, 12-assessment-measurement-wrong-picture.png, 13-assessment-split-prism-broken.png, 14-assessment-protractor-overlap.png.
- Lesson captures were made in a scratch folder and are not in the repo.

## Questions for Tim

1. The green answer pill on the slides often sits over the last line of the problem (Appendix B lists the slides). Should it get its own row under the problem? Recommendation: yes, one fixed place under the problem on every slide, so the problem stays readable when the answer shows.
2. Function machine "work backwards" arrows (1-step and 2-step function machine lessons, and the G5_OA_2 assessment) never reach the Input box. Recommendation: draw the undo path as its own reversed machine row (Output, inverse box, value box, Input), with each arrow ending on a box.
3. Lesson sheets have no answer box on the Warm-up and Check computation cards (grid only). Recommendation: add the same digit boxes as the slide, so every problem has its answer in the same place.
4. Slide choices print as one run of plain text, while the sheet shows cards; in about 25 lessons this hides where one choice ends. Recommendation: fix this in the slide generator once (lettered list, option 5), not lesson by lesson.
5. Several answers are wrong in the text itself and are quick fixes before the bigger re-render: "&lt;" / "&gt;" codes in 11 lessons, fractions without their bar in 2 lessons, broken 1/1,000 in 2 lessons, the 5,020,000 question, the missing < choice, the Kim and sign boxes. Recommendation: fix these "wrong" rows first, as one small batch.

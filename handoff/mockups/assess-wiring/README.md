# Assessment wiring mockups (13 Dec 2026)

Mockups only: no site file (index.html, assess.js, pathway.js) was changed. Each PNG shows Before (today) on the left and After (proposed) on the right, with a "What changes" list.
Rendered with WeasyPrint and pdftoppm at 192 dpi (2x, the same as deviceScaleFactor 2), because this session had no Chromium. "Before" is redrawn from the site's own CSS and code, not a live screenshot. Sources and build scripts are in src/ (brief: src/BRIEF.md).

## Pacing timeline (index.html)
1. `1-timeline-glance-before-after.png`: At a glance grid, G5 D3 Fractions. Domain exam Pre (day 1) and Post (end), unit Pre on day 2, a Weekly quiz row, Placement check only in the first block that uses a strand.
2. `2-timeline-weeks-before-after.png`: week list. Domain exam pre card, unit pre with Part 1 and Part 2, end-of-week quiz cards, unit STOP, domain exam post card.
3. `3-timeline-when-box-before-after.png`: the "When to give the assessments" box, new order for both pathways.
4. Where the weekly quiz sits (question for Tim): `4a-weekly-quiz-option-card.png` (Option A, card at the end of each week, recommended) and `4b-weekly-quiz-option-rail.png` (Option B, button on the week rail).

## Strand ladder page (pathway.js)
5. `5-pathway-placement-before-after.png`: Strand assessment becomes the Placement check, once per strand, with the placement rule.
6. `6-pathway-rung-before-after.png`: G3 rung. Step check Before, review-day quiz per week, After A, After B for students who missed, exit bar and tally sheet.
7. `7-pathway-g4-two-checks-before-after.png`: G4 rung of Fractions, Decimals and Percentages with both step checks (Fractions; Decimals and Percents). Needs a pathway.js change: the Decimals and Percents files are filed under the strand id decimals-percents, so today they never show.
8. How the three step check forms show (question for Tim): `8a-step-check-option-split.png` (Option A, Before at top, After A and After B in the STOP card, recommended) and `8b-step-check-option-strip.png` (Option B, all three in one strip at the top).

## Questions for Tim, one at a time
1. Where the weekly quiz sits on the timeline (4a or 4b).
2. How the step check forms show on a rung (8a or 8b), and whether G4/G5 keep the two-part layout of mockup 7.
3. The rest of mockups 1, 2, 3, 5, 6 as drawn (domain exam cards, unit pre on day 2, placement check once per strand).
4. Later, after the domain exams are live: retire the UK termly and end-of-year papers K-5 (decision 7)?

## Decisions from Tim

- Dec 13: weekly quiz spot on the pacing timeline is **Option A**, a yellow "Weekly quiz" card as the last item of each week (after the STOP card when a unit ends that week), with buttons for the quiz, slides, key and key slides. Mockup: handoff/mockups/decisions/1a-weekly-quiz-card.png. Not wired yet: index.html waits for the other wiring answers.
- Dec 13: results. Paper for now; teachers keep the results themselves. The site keeps no scores and only marks each assessment "Given" (on this device). Google Forms are not used yet; if and when they are, their results are exported to a spreadsheet, and the "Given" row could later get a link to that sheet. Mockup: handoff/mockups/decisions/6-assessment-results-options-v2.png.
- Dec 13: My Teaching is to be removed when the wiring is built. It is replaced by the daily panel (the progress overview) and by the interactive progress on each pathway and its overview summary; "Assessments this week" goes there, not on My Teaching (mockup 4b is dropped).
- Dec 13 16:00: Weekly quiz card color is **yellow** (Tim). Yellow also means "this week", so the quiz card must be told apart by the words "Weekly quiz" and the Q badge, never by color alone. The style guide line (SPED_ELL_DECISIONS.md, unit color) is overridden by this pick.
- Dec 13 16:37: **v4 approved** (Tim, "these look good"): decisions/4-daily-panel-assessments-before-after-v4.png, 5a-pathway-progress-before-after-v4.png, 5b-pathway-overview-summary-before-after-v4.png. Weekly quiz is a box in the lesson row (strand color, black circled Q); "class" is "instructional group" with the group's name on each Today card; quiz rows in "Assessments this week" keep a light yellow tint. Group names Falcons and Oryx are placeholders. Wiring not built yet: waits on the quiz deploy format and the 3 off-pacing unit assessments.
- Dec 13 16:38: weekly quizzes deploy as **one PDF per week** (student and key, about 1,500 files), not books (Tim). Each quiz row's Print / Key links point at that week's own PDF. A separate bundling PR frees about 8,400 deploy files; PR 81 merges only after that PR is on main. Wiring still waits on the 3 off-pacing unit assessments.

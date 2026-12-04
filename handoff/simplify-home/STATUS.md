# simplify-home: STATUS

Brief: `handoff/subsessions/simplify-home.md`. Tim's decisions: `handoff/SPED_ELL_DECISIONS.md`, "Simplify" items 1, 4, 5 and 10.

## How it is built
- New code lives in `home/home.js` and `home/home.css` (loaded by `index.html` right after `lessons/tests/assess.js`). The app code in `index.html` changed only in 3 small places: the home page renders `AwsajHome.ClassCard`; `MaGradeLessons` listens for the class pacing; the pacing tabs became `AwsajHome.PaceChip`.
- Setup: `localStorage["awsaj_class"]` = `{grade, pace, iv: {strand, rung, pace, start}, assess: {strand, unit, intervention, quiz, ccss}}`. The grade-level pacing is also written to `awsajAssess:pace`, which the lesson list and the assessment strips already read.
- Setup link: `index.html#setup&grade=G3&pace=Priority&strand=counting-place-value&rung=G1&ivpace=Essential&start=W13&assess=strand,unit,intervention,quiz`. No logins, no student data. Opened on a device with no setup, it is used at once (with a note); on a device with a different setup, the home page asks "Use it" or "Keep mine". It also works when pasted into a tab already on the site.

## Steps
1. **Class setup (item 10): done.** My class panel (grade, grade level pacing, intervention strand, rung, pacing and start week, 5 assessment switches, Copy my setup link). Home shows a short "Set up my class" card when there is no setup. Lesson lists show "pacing: Priority · 28 lessons · change"; the pacing tabs are gone.
2. **Today + This week (item 1): done.** Home opens on Today: a card per pathway the class has (grade level, and intervention when a strand is set), today's lesson, one big Teach button, "Choose another lesson" small, and This week (the week's lessons; tap one to put it on the card for the day). "Today" comes from the pacing calendar (`PACING.weekDates`, the same week as the lesson list's "This week"); the week's lessons are spread over its school days in order. On a weekend it shows "This week starts Sunday 6 December" and the week's first lesson. Intervention: the rung's core steps for the pacing, 2 a week from the start week (see question 2).
3. **Assessments (item 5): done.** Under the Today cards, "This week · W14": the week's assessments by day, only the types switched on in My class, for both pathways: the name, the type in small gray, and Print plus Key (papers) or Print plus Slides (weekly quizzes, in the paper player: `lessons/paper/?src=<quiz json>`, Print is its `&print=sheet.html` view). "Assessment calendar" opens the whole year by week (this week marked, opens there, Print button). Days follow the lesson list: strand assessment and unit pre-assessment on the day the unit's first lesson falls, post-assessment on its last lesson's day, the CCSS domain assessment and weekly quizzes on the week's last day. Strand assessment forms alternate A, B per strand. Intervention: strand assessment and rung pre-assessment on the start week's first day, a rung quiz each rung week, rung post-assessment at the end of the last rung week. Reads `lessons/tests/assess.js` (not changed) and the quiz list `lessons/tests/quiz-cpv-list/index.json` (`QUIZ_LISTS` in home.js: add each strand's list as it is built).
4. Print pack (item 4): module drafted (`home/pack.js`, pdf-lib 1.17.1 vendored in `home/vendor/`), not wired yet.

## Tests (after step 3)
- menus_test 110 passed, 0 failed.
- lessonlist_test 2879 passed, 0 failed (it now sets the pacing through the chip and My class, since the tabs are gone).
- home_test (new, `lessons/_kit/handoff/team/tests/home_test.js`) 66 passed, 0 failed.

## Screenshots (1366 x 768)
- `handoff/simplify-home/1-home-no-setup.png`
- `handoff/simplify-home/1-setup-panel.png`, `1-setup-panel-link.png`
- `handoff/simplify-home/1-home-with-setup.png`
- `handoff/simplify-home/1-lesson-list-pacing-chip.png`
- `handoff/simplify-home/1-link-restored.png`
- `handoff/simplify-home/2-today.png`, `2-today-intervention.png` (Tuesday 8 December, Week 13)
- `handoff/simplify-home/3-this-week-assessments.png`, `3-assessment-calendar.png` (Tuesday 15 December, Week 14)

## Questions for Tim (each with my recommendation)
1. The mockup `10-pacing-setting.png` is not in `handoff/simplify/`, so My class follows the site's existing side panel (like My settings). Recommendation: keep it.
2. Intervention pathway "today": there is no rung calendar. I count rung weeks from the week the group started (set in My class) at 2 lessons a week, the pace the weekly quiz pilot used. Recommendation: keep 2 a week until Tim sets a rung calendar.
3. The weekly quiz and the CCSS domain assessment are placed on the week's last day (Thursday). Recommendation: keep; the quiz reviews the week.
4. Strand assessment for the grade level pathway shows the form to use (A, then B, alternating per strand), with Print and Key for that form only. Recommendation: keep (WHEN in assess.js says to alternate).

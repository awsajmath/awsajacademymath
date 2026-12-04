# simplify-home: STATUS

Brief: `handoff/subsessions/simplify-home.md`. Tim's decisions: `handoff/SPED_ELL_DECISIONS.md`, "Simplify" items 1, 4, 5 and 10.

## How it is built
- New code lives in `home/home.js` and `home/home.css` (loaded by `index.html` right after `lessons/tests/assess.js`). The app code in `index.html` changed only in 3 small places: the home page renders `AwsajHome.ClassCard`; `MaGradeLessons` listens for the class pacing; the pacing tabs became `AwsajHome.PaceChip`.
- Setup: `localStorage["awsaj_class"]` = `{grade, pace, iv: {strand, rung, pace, start}, assess: {strand, unit, intervention, quiz, ccss}}`. The grade-level pacing is also written to `awsajAssess:pace`, which the lesson list and the assessment strips already read.
- Setup link: `index.html#setup&grade=G3&pace=Priority&strand=counting-place-value&rung=G1&ivpace=Essential&start=W13&assess=strand,unit,intervention,quiz`. No logins, no student data. Opened on a device with no setup, it is used at once (with a note); on a device with a different setup, the home page asks "Use it" or "Keep mine". It also works when pasted into a tab already on the site.

## Steps
1. **Class setup (item 10): done.** My class panel (grade, grade level pacing, intervention strand, rung, pacing and start week, 5 assessment switches, Copy my setup link). Home shows a short "Set up my class" card when there is no setup. Lesson lists show "pacing: Priority · 28 lessons · change"; the pacing tabs are gone.
2. **Today + This week (item 1): done.** Home opens on Today: a card per pathway the class has (grade level, and intervention when a strand is set), today's lesson, one big Teach button, "Choose another lesson" small, and This week (the week's lessons; tap one to put it on the card for the day). "Today" comes from the pacing calendar (`PACING.weekDates`, the same week as the lesson list's "This week"); the week's lessons are spread over its school days in order. On a weekend it shows "This week starts Sunday 6 December" and the week's first lesson. Intervention: the rung's core steps for the pacing, 2 a week from the start week (see question 2).
3. Assessments (item 5): to do.
4. Print pack (item 4): module drafted (`home/pack.js`, pdf-lib 1.17.1 vendored in `home/vendor/`), not wired yet.

## Tests (after step 2)
- menus_test 110 passed, 0 failed.
- lessonlist_test 2879 passed, 0 failed (it now sets the pacing through the chip and My class, since the tabs are gone).
- home_test (new, `lessons/_kit/handoff/team/tests/home_test.js`) 51 passed, 0 failed.

## Screenshots (1366 x 768)
- `handoff/simplify-home/1-home-no-setup.png`
- `handoff/simplify-home/1-setup-panel.png`, `1-setup-panel-link.png`
- `handoff/simplify-home/1-home-with-setup.png`
- `handoff/simplify-home/1-lesson-list-pacing-chip.png`
- `handoff/simplify-home/1-link-restored.png`
- `handoff/simplify-home/2-today.png`, `2-today-intervention.png` (Tuesday 8 December, Week 13)

## Questions for Tim (each with my recommendation)
1. The mockup `10-pacing-setting.png` is not in `handoff/simplify/`, so My class follows the site's existing side panel (like My settings). Recommendation: keep it.
2. Intervention pathway "today": there is no rung calendar. I count rung weeks from the week the group started (set in My class) at 2 lessons a week, the pace the weekly quiz pilot used. Recommendation: keep 2 a week until Tim sets a rung calendar.

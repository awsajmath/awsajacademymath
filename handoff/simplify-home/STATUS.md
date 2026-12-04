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
4. **Print pack (item 4): done.** Each Today card has "Print today's pack": the 5 parts as big tick boxes (Warm-up, Sheet, Exit ticket, Homework, Extra Practice), set once and changeable right there (remembered on this device, `awsajPack:parts`, the same on both cards), "Print 3 parts" makes ONE PDF in the browser and opens it in a new tab; "Print this week's pack (4 lessons)" uses the same parts for every lesson of the week. `home/pack.js` merges the lesson PDFs with pdf-lib 1.17.1, vendored in `home/vendor/` (MIT license file there), loaded only when a pack is built, by a URL relative to pack.js (works under a GitHub Pages subpath, no CDN). Parts: Warm-up = the sheet's warm-up page (or `lessons/<slug>/warmup.pdf` when it exists); Sheet = the other sheet pages (the exit ticket is covered when Exit ticket is not ticked); Exit ticket = on the sheet, or cut onto its own page when Sheet is not ticked (from the lesson's `sheetMap`); Homework = `lessons/<slug>/homework.pdf` (none yet); Extra Practice = `extra.pdf`. Missing parts are listed in a note and the rest still prints.

## Tests (all 4 steps, main merged in)
- menus_test 110 passed, 0 failed.
- lessonlist_test 2879 passed, 0 failed (it now sets the pacing through the chip and My class, and checks rows have Teach / Parts / Group).
- home_test (new, `lessons/_kit/handoff/team/tests/home_test.js`) 144 passed, 0 failed.

## Screenshots (1366 x 768)
- `handoff/simplify-home/1-home-no-setup.png`
- `handoff/simplify-home/1-setup-panel.png`, `1-setup-panel-link.png`
- `handoff/simplify-home/1-home-with-setup.png`
- `handoff/simplify-home/1-lesson-list-pacing-chip.png`
- `handoff/simplify-home/1-link-restored.png`
- `handoff/simplify-home/2-today.png`, `2-today-intervention.png` (Tuesday 15 December, Week 14)
- `handoff/simplify-home/3-this-week-assessments.png`, `3-assessment-calendar.png` (Tuesday 15 December, Week 14)
- `handoff/simplify-home/4-print-pack.png`, `4-today-pack-pdf-pages.png` (the 5 pages of today's pack PDF)

## Questions for Tim (each with my recommendation)
1. The mockup `10-pacing-setting.png` is not in `handoff/simplify/`, so My class follows the site's existing side panel (like My settings). Recommendation: keep it.
2. Intervention pathway "today": there is no Intervention calendar. I count Intervention weeks from the week the group started (set in My class) at 2 lessons a week (coordinator: keep this until Tim sets a calendar).
3. The weekly quiz and the CCSS domain assessment are placed on the week's last day (Thursday). Recommendation: keep; the quiz reviews the week.
4. Strand assessment for the grade level pathway shows the form to use (A, then B, alternating per strand), with Print and Key for that form only. Recommendation: keep (WHEN in assess.js says to alternate).
5. (Answered: Homework now comes from the homework papers, ticked by default.) Earlier: no lesson had a homework PDF yet (the warm-up and homework papers are HTML pilots on `warmup-audit`), so Homework is off by default and, when ticked, the pack says "Homework (no homework PDF yet)" and prints the rest. The mockup had Homework ticked. Recommendation: tick it by default once `lessons/<slug>/homework.pdf` exists; pack.js picks those files up by itself.

## Coordinator follow-ups (4 Dec)
- Visible "rung" renamed: "Grade 1 Intervention", "Intervention week 2 of 6", "Intervention pre-assessment" / "post-assessment"; My class says "Level" with "Grade N Intervention" options. The setup link key is now `level=` (`rung=` still read).
- One week label everywhere: "Week 14" on the Today heading, the lesson pill ("Week 14 · lesson 2 of 4") and "This week · Week 14" on the assessments. (The earlier W13 and W14 screenshots were different days, 8 and 15 December.)
- "Groups in my class" (ELL, Tier 2-3) in My class: `awsaj_class.groups` = `["ell", "tier23"]` (agreed with simplify-player), in the setup link as `&groups=ell,tier23`. `index.html#setup` opens My class (the lesson Guide's "change" link).
- Mockup 10 is now on main: the panel follows its idea (set once, "pacing: Standard · change" chip on the lesson list).

- Homework in the pack (coordinator, 4 Dec): from the homework papers on main (`lessons/papers/<slug>/parts.json`, `homework-core.json`, `homework-support.json`; 147 lessons). The paper player's print view loads in a hidden frame and each page is drawn into the same PDF (fonts inlined), so the pack stays one PDF. Core always; Support too when My class has Tier 2-3. Homework is ticked by default; a lesson with no homework paper is listed in the note. Picture: `handoff/simplify-home/4-homework-in-pack.png`. Found in the paper itself (not the pack): G3 Round to the nearest 10 homework Core Q13 "What time is it?" draws the half-shaded bars over the choices, and Q11 "What number is the arrow on?" has no number line (for papers-in-player).

- Teach and Parts (Tim, 4 Dec, SPED_ELL_DECISIONS "Teach and Parts buttons"): on the Today card (big, side by side), on every This week chip, on every lesson row of the grade lesson lists and on the Intervention ladder rows: Teach (the slides at once) and Parts. Sheet, Slides and Print on the rows are gone; Group stays. Parts is a pop-up: Warm-up, Lesson, Exit ticket, Homework, Practice, and Assessment when the class has one that day; each with Slides, PDF and Print.
  - Warm-up: the warm-up paper from `lessons/papers/<slug>/parts.json` (player, its print view; PDF drawn by the pack), else the lesson's warm-up slide and sheet page. The print pack's Warm-up now also uses the warm-up paper when there is one.
  - Lesson: the slides; PDF and Print are the sheet's I Do, We Do, You Do pages. Exit ticket: the slide where the Exit section starts (`#slide=N&slides`, checked to land on it); PDF and Print cut from the sheet.
  - Homework: the homework paper (Core; PDF adds Support for a Tier 2-3 class). Practice: Extra Practice (`#extra`, `extra.pdf`, printed in place). A part that is not there shows "coming".
  - The Today card also shows the day's assessments with Print and Key or Slides.
  - Screenshots: `5-today-teach-parts.png`, `5-parts-today.png` (pop-up on the Today card), `5-today-day-assessment.png`, `5-lesson-rows-teach-parts.png`, `5-parts-lesson-row.png` (pop-up on a lesson row).
6. When a lesson has a warm-up paper, the pack and Parts use it in place of the sheet's warm-up page, so that page's "Check: what do I already know?" is not printed. Recommendation: fine, the warm-up paper replaces that page.

## The teacher's place (Tim, 4 Dec, "When a class falls behind")
- Each pathway keeps the last lesson this teacher taught on this device: `awsaj_class.taught.grade` and `.iv` = `{wk, j, n, path}` (its week, its place j of n in the week's list, its folder); in the setup link as `&tg=W14.2.5.g3-round-to-the-nearest-100` and `&ti=...`. No mark yet: Today follows the calendar.
- A lesson is marked taught by "Mark taught" on the Today card, or by pressing Teach there and reaching the Exit part (the player keeps each lesson's slide as `lesson:<id>:pos`; when the teacher comes back, a slide at or past the Exit section marks it). A mark never moves back by itself.
- Today = the next lesson in the class's pathway and pacing (the year's lessons in order, as the lesson list has them). The card says "On track with the calendar", "N lessons ahead of the calendar" (nothing more), or a button "N lessons behind the calendar" that opens Ways to catch up: (a) Safe to combine or skip: the lessons behind that the next shorter pacing leaves out; (b) Switch to Priority (from Standard; to Essential from Priority); (c) Jump to the calendar lesson.
- This week (chips, print pack) is the week of Today's lesson; the chips tag it "next" and the calendar's lesson "calendar". The assessments list follows each pathway's week; behind the calendar, assessments the calendar has reached show "due".
- Switching pacing keeps the mark (the same lesson, or the same place in its week). It does not always shrink the gap at once: in G3 Week 14, 2 behind on Standard is still 2 behind on Priority, because Priority's Weeks 13 and 14 hold the same lessons; Priority gains over the next weeks.
- Screenshots: `6-on-track.png`, `6-two-behind-suggestions.png`, `6-after-switch-priority.png`.

## Intervention group line (Tim, 4 Dec: B2, built)
- My class: "I teach" (Grade level / Grade level with an intervention group / Intervention only). For the middle one, each strand gets a start level (Grade level, or a Grade N Intervention below the class grade, "from the pre-assessment") and "Include prerequisite lessons". Saved in `awsaj_class` (`teach`, `ivg`) and the setup link (`&teach=group&ivg=counting-place-value:G2:0`).
- Today, above the grade level card, when Today's grade lesson is in a unit whose strand has a start level: one line, "Grade 2 Intervention: day 4 of 6. Assessment Tue 15 Dec. Back with the class Wed 16 Dec.", and a dot per day (done filled, today ringed, assessment day red, a gap between levels).
- The plan: the unit's intervention days (`intervention_units.json` "days"), spread over the unit's lesson dates on the class's pacing, the last on the unit's last day. From the start level: each lesson takes `days_per_step` days (core, plus optional with prerequisites on), then the level's assessment, then the next level, until the days run out (the rest continues in the strand's next unit) or the group reaches the class's grade (back with the class). A level that would end on the last day gives a day to its assessment.
- Behind ("Group lesson done" counts the group's days; nothing marked follows the calendar): "N days behind" opens one suggestion (leave out an optional lesson, else two lessons in one day) with Do that, Move up (or Back with the class now), and "We are on day N"; the levels on one small line.
- The lesson's paperclip (the pacing guide's own clip, `ResBadge`, by the lesson's block and step, so it follows the lesson) sits after the title on Today.
- Screenshots: `7-group-on-track.png`, `7-group-behind-tapped.png`, `7-group-assessment-day.png`, `7-my-class-group.png`.

## Left
- Nothing from the brief. When the warm-up and homework papers are published as `lessons/<slug>/warmup.pdf` and `homework.pdf`, the pack uses them with no code change. When weekly quizzes for other strands are built, add their list to `QUIZ_LISTS` in `home/home.js`.

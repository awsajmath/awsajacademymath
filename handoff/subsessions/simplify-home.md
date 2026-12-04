# Sub-session brief: simplify-home (branch simplify-home)

Goal: cut cognitive load on the home app. Tim's decisions are in handoff/SPED_ELL_DECISIONS.md, section "Simplify", items 1, 4, 5 and 10. The mockups are in handoff/simplify/ (01-today.png, 04-print-pack.png, 05-assessment-week.png, 10-pacing-setting.png).

## Build, in this order, one commit and push per step
1. **Class setup (item 10):** a "My class" setup: grade, pacing per pathway (grade-level pathway and intervention pathway), and which assessments are included (strand, unit, intervention, weekly quiz, CCSS domain). Saved on the device (localStorage) with a "Copy my setup link" that restores it on another device (setup in the URL hash; no logins, no student data). Lesson lists then show the class's pacing with a small "pacing: Standard · change" chip; the pacing tabs go.
2. **Today + This week (item 1):** home opens on Today (today's lesson, one big Teach button, "Choose another lesson" small) and This week (the week's lessons), for BOTH pathways the teacher set up. Work out "today" from the pacing calendar the site already has (week numbers like W13 "This week"). A teacher with no setup sees a short setup card first.
3. **Assessments (item 5):** in This week, a list by day of only the included assessment types: name, small gray type, Print plus Key or Slides. Plus an "Assessment calendar" page with the whole year by week. Weekly quizzes open in the paper player (lessons/paper/?src=<quiz json>); coordinate with the papers-in-player session (branch assessment-player), which owns lessons/tests/assess.js and the quiz JSON.
4. **Print pack (item 4):** "Print today's pack" on the Today card: one PDF of the chosen parts (warm-up, sheet, exit ticket, homework, Extra Practice), with the parts set once and changeable right there (remembered). "Print this week's pack" uses the same setting. Merge PDFs in the browser (e.g. pdf-lib, vendored, no CDN at run time) or open one print view; check that it works on GitHub Pages.

## Owners to avoid
- assessment-player owns lessons/tests/assess.js/css, lessons/paper/ and quiz files. Merge origin/assessment-player when it lands.
- Do not touch lessons/player, lesson folders, generators.
- index.html: keep edits to the app code and the data block's structure as small as possible; us-titles-wording just changed titles and lookups there (on main).

## Tests
menus_test 0 failed, lessonlist_test 0 failed (includes dark mode contrast >= 4.5), plus a new home test for setup, link restore, Today, This week, assessments list and print pack. Screenshots at 1366x768 per step in handoff/simplify-home/. Report to the coordinator after each step with screenshots.

## Read first (on main of timjmills/awsajacademymath)
handoff/MASTER_PROMPT.md (sections 2 to 4 are the rules, site layout and tests), handoff/DESIGN.md, handoff/DESIGN_RULES.md, handoff/SPED_ELL_DECISIONS.md, handoff/WHO_IS_DOING_WHAT.md.

## Rules (never break)
- You are a sub-session of the coordinator session (third account). The first and second accounts are stopped; you own your branch now.
- GitHub only. No Cloudflare, no wrangler, never touch awsaj-math-tracker-api, never print tokens.
- Push to YOUR branch only (named below). Never push to main, never merge to main, no PRs. The coordinator merges.
- Stage files by explicit path, never `git add -A`. About 199 files show CRLF-only changes: never commit that noise. Never commit lessons/index.json.
- No student data: SAMPLE-0001 fixtures only.
- Visible wording: "assessment" never "test"; "instructional assistant" never "TA"; Standard, Priority, Essential; US spelling; no em dashes.
- Don't touch lessons/tests/strand-measurement. Never commit K5 Learning reference art; hands only from handoff/mockups/hands/hands.js.
- Before changing what something looks like in a new way, make 3 mockups and stop for Tim's choice. Fixes that follow an existing DESIGN_RULES decision don't need mockups.
- Tests: serve the repo root with `python3 -m http.server <free port>`; `node lessons/_kit/handoff/team/tests/menus_test.js <port>` must show 0 failed, plus the suites for what you changed. Afterwards `git checkout -- lessons/_kit/handoff/team/qa` (or delete new files there).
- Commit and push after every finished step (Tim switches accounts at any time). Merge origin/main into your branch first, and again before you finish.
- Screenshots: 1366 x 768 for player pages; check each against DESIGN_RULES yourself first. Put them in handoff/<your-branch>/ and commit them.
- Keep handoff/<your-branch>/STATUS.md up to date: done, left, test results, screenshot paths, questions for Tim (each with your recommendation).
- If you need a decision from Tim, write it in STATUS.md, push, and finish your turn with the question; don't guess on design.

## When done
Final reply: 5 short lines (what's done, tests, screenshot paths, what's left, questions for Tim).

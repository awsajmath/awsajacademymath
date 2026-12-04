# Sub-session brief: simplify-player (branch simplify-player)

Goal: cut cognitive load in the lesson player. Tim's decisions are in handoff/SPED_ELL_DECISIONS.md, section "Simplify", items 2, 3, 6 and 9. The before/after mockups are in handoff/simplify/ (02-guide*.png, 03-toolbar.png, 06-lesson-shape.png, 09-stems.png).

## Build, in this order, one commit and push per step
1. **Toolbar (item 3):** 7 big labeled buttons (Back, Next, Pen, Eraser, Show answer, Tools, More). More opens a grouped menu (Writing, Lesson, Other) with every other button. A teacher can pin any More item onto the bar (localStorage); "Reset" restores the 7. Keep every existing button's function and keyboard shortcut. Nothing cut off at 1366 px.
2. **Guide (item 2):** per slide show SAY (one sentence), ASK (one question), LOOK FOR (the right answer and the common mistake), then a "More" fold with everything else. An options menu lets a teacher pin any section to always show (e.g. Best tools); remembered on the device. Derive SAY/ASK/LOOK FOR from the guide data the player already has (Point, Say, question, Students say, Watch for). Where a slide has no question, build ASK from its steps. Report how many slides lack each line.
3. **Stems (item 9):** a small "I can" line under the slide title (the lesson's own "I can") and a "Say it" strip at the bottom (general stem "I know ___ because ___." plus this problem's stem from the ELL box). Same place and style in every grade. A "Stems" item in More hides or shows it (remembered). The strip must not shrink the problem below the slide-fill rule (large and centered).
4. **Part bar (item 6): WAIT.** Tim is choosing between 3 mockups. Do not build it until the coordinator sends the choice.

## Owners to avoid
- tools-frame owns lessons/player/tk/ and the tool tab in the Guide panel; merge origin/tools-frame often and keep its Guide tab row (Guide, Additional supports, Contents, tool).
- slide-fill-fixes owns the slide fill scaling in player.js fillSlide.
- Do not touch lesson folders, generators, assessments or index.html.

## Tests
menus_test 0 failed, lessonlist_test, guide_tabs_test, aplus_test, pl1_player_test (no new fails vs main), nopencil_test. Add a test file for the new toolbar, Guide lines, pins and stems. Before/after screenshots at 1366x768 (PK4 and G3) for each step, in handoff/simplify-player/. Report to the coordinator after each step with screenshots.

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

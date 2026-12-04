# Job: finish the touch-first tool frame (branch: tools-frame)
Check out branch `tools-frame` (its last commit is unreviewed WIP from the stopped second account) and merge origin/main into it. Read handoff/TOOLS_PLAN.md (Tim's 10 answers) and the tools section of handoff/DESIGN.md.

Goal: the shared touch-first tool frame in lessons/player/tk/ (tk.js, tk.css), in usage order: fraction bar first, then the top 5 tools. Bottom bar: Load this problem (whole problem, answer hidden; the setting stays OFF), Show answer, Show steps (auto-loop about 1.5 s a step, Pause/Play, no loop with reduced motion), Start again, Feedback always visible; a settings gear (big panel) with the tool options, Undo, pen, A+/A-. The fraction bar shows two models (1/2 above tenths).
1. Review the WIP, fix it, finish the fraction bar and the top 5 tools.
2. Write lessons/_kit/handoff/team/tests/tools_touch_test.js; run it, menus_test, toolfb_test and tools_aplus_test (0 failed).
3. Also fix in the frame where cheap: tap bubbles covering Start again; Start again in the place value tools.
4. Screenshot the top tools at 1366 x 768 (normal and A+). Stop there: do not convert the rest of the tools until Tim approves the screenshots.
Note: branch assessment-player also edits lessons/player/; avoid touching player files outside tk/ unless you must, and list any you touched in STATUS.md.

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

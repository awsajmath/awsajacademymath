# Job: slide-size audit, REPORT ONLY (branch: slide-size-audit)
Tim, 4 Dec: "Many of the problems are small and don't take up the full space. Make them large and centered using the full space as a rule, unless we need to work things out, then give room for that. Audit problems on the slides for this." Read the new section "Slides: problems fill the space" at the end of handoff/DESIGN_RULES.md.
1. Create branch slide-size-audit from origin/main.
2. Write a Playwright checker (lessons/_kit/handoff/team/tests/slide_fill_audit.js) that opens every lesson's slides (lessons/<lesson>/index.html) at 1366 x 768 in the player and, for each slide, measures the bounding box of the problem content (text, pictures, answer boxes, choices) against the usable slide area under the bar. Flag a slide when the content covers less than about 45% of the usable width or height, or its center is far off the slide center. Note slides that have a room-to-work area (sheet-style blank space for working) so they are not counted as small. Also flag tiny text (under about 28 px on the 1366 slide) and tiny answer boxes.
3. Run it on every lesson (all grades). Output handoff/slide-size-audit/REPORT.md: counts by grade, part (Warm-up, Check, Learn, I Do, We Do, You Do, Exit, Extra Practice) and problem type; the worst 30 with screenshots in handoff/slide-size-audit/examples/; and which renderer code makes each kind (render_html.py functions), with a proposed fix per kind. Include G2 compare-numbers-to-1000 as a worked example.
4. REPORT ONLY: do not change lessons or renderers. Tim sees the report and examples first.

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

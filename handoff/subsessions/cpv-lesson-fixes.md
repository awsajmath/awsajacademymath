# Job: CPV lesson fixes rollout (branch: cpv-lesson-fixes)
Check out branch `cpv-lesson-fixes` (15 Grade 2 place value lessons done by a stopped helper; read handoff/cpv-lesson-fixes/STATUS.md) and merge origin/main into it. Tim approved the recipe on 4 Dec: see the "CPV lesson-fix recipe" entry in handoff/SPED_ELL_DECISIONS.md, and the audit findings in handoff/audits/ on branch audit-reports-4dec.
1. Fix the 4 older slide problems named in that decision, in the generator (not by hand), for these 15 lessons.
2. Run menus_test and pl1_player_test on the changed lessons (never run on the final state yet). 0 new failures (main has 13 known "tool feedback" fails in pl1_player_test; don't add to them).
3. Roll the recipe out to the other Counting and Place Value lessons, grade by grade (PK4, K, G1, G3, G4, G5, then the CPV intervention rungs). Push after each grade, with 2 or 3 before/after screenshot pairs per grade in handoff/cpv-lesson-fixes/<lesson>/ and a line in STATUS.md.
4. Don't change answer box styles (another branch does joined boxes), and don't touch warm-ups or homework (branch warmup-audit).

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

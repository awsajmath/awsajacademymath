# Job: finish the picture audits (branches: picture-audit-pk4, picture-audit-k, picture-audit-g1 ... picture-audit-g5)
These 7 branches hold by-eye reports (handoff/picture-audit/<GRADE>.md) of every picture's faults: wrong count, looks unfinished, arrowheads off line ends, cut off or overlapping. Assessments are done for every grade; the lessons are partly done (G3 only 14 lessons). Read handoff/PICTURE_AUDIT_PLAN.md first.
1. For each grade, merge origin/main into its branch, then finish the lesson audit: look at the rendered pictures (screenshot or render each, really look; don't guess from code). Push to that grade's branch after every batch of lessons.
2. REPORT ONLY: do not fix pictures (Tim wants a report before fixes).
3. When all 7 are done, make branch `picture-audit-all` from main with handoff/picture-audit/SUMMARY.md: counts by grade and fault type, plus about 10 example faults per grade with screenshot crops committed under handoff/picture-audit/examples/.
You may push to the 7 picture-audit-* branches and picture-audit-all (these are your branches). Work grade by grade; if you run short of time, finish fewer grades fully rather than all partly, and say so in STATUS.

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

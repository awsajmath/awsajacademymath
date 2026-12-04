# Job: paper-pilot + joined answer boxes everywhere (branch: paper-pilot)
Check out branch `paper-pilot` (it exists, unreviewed WIP from the stopped second account) and merge origin/main into it.

1. Review what paper-pilot has (per-digit answer boxes PK4/K 20 mm, G1/G2 15 mm, G3 to G5 12 mm, keys in red; option 5 lettered choices with room to work; hops variant 1b in pv_shift (_w07_g5.py); the approved hands as one shared module; one pilot lesson per grade in lessons/_pp/). Fix what's broken, test it, and screenshot one pilot page per grade.
2. Reconcile with branch `answer-boxes-joined` (finished, not merged): it applied Tim's joined dashed box (DESIGN_RULES section 1, Option 2) to existing digit strips. Paper-pilot's boxes must be the joined dashed style, not separate boxes. Read handoff/answer-boxes-joined/ on that branch.
3. Then job 1 of handoff/ORCHESTRATOR_PROMPT.md, on this branch, for the pilot lessons first: every number answer in a joined dashed box at the grade size, on slides and paper (Tim saw single wide boxes on the G4 place value pre-assessment; e.g. "Round 453 to the nearest 10" is still one wide box). Do NOT run a full render_site.py (it drifts content); use targeted changes as answer-boxes-joined did. Fix visible "Pre-test", "Unit test", "Strand test", "Rung test" wording on the papers in the same pass.
4. Stop after the pilot pages per grade are done and screenshotted. Do not roll out to all lessons until Tim approves (write that in STATUS.md).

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

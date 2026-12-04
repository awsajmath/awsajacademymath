# Job: assessment fixes (branch: audit-assessments)
Check out branch `audit-assessments` (last commit is unreviewed WIP from the stopped second account) and merge origin/main into it. Read handoff/mockups/audit/REPORT.md.
1. Review what's done (A1 to A6 done; G3 fractions re-rendered; key PDFs still to rebuild). Finish the remaining fixes from the report for lesson and unit assessments, rebuild key PDFs, and run `paper_cutouts.py <port> <folder>` after any assessment re-render.
2. Merge in branch `fix-answer-choices` (the 24 choice questions with no right option on the Google Form, audit 05; both touch lessons/tests/*/items.json). Resolve overlaps so each item has exactly one right option and the Form, key and paper agree. Write a small check that proves it for every items.json.
3. Then the site-wide wording pass outside lessons/tests/: visible "test" -> "assessment", "TA" -> "instructional assistant", UK -> US spelling, no em dashes. Leave file names, ids, URLs and code identifiers alone. Report counts first in STATUS.md, then do it.
4. Screenshot a before/after of 3 changed assessment pages.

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

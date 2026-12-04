# Job: fix the pictures (branch: picture-fixes)
Tim approved this on 4 Dec (see "Picture fixes" in handoff/SPED_ELL_DECISIONS.md). The audit is on branch picture-audit-all (handoff/picture-audit/SUMMARY.md) and the grade reports are on picture-audit-<grade> (handoff/picture-audit/<GRADE>.md). Tim's example of what's wrong: PK4 compare-mass, "Which is heavier?", with a bucket, a blank person in the middle and an unrecognizable blue blob.

Create branch `picture-fixes` from origin/main. Merge origin/cpv-lesson-fixes in first, and often: that session re-renders every lesson grade by grade (PK4 is done, K is in progress).

1. Re-rate every "can't tell what the object is" or unrecognizable drawing as MISLEADING.
2. **Order (Tim):** fix WRONG and MISLEADING pictures in EVERY grade first, PK4 to G5. Do cosmetic ones only after that, and only if there's usage left.
3. **Every picture must be clearly recognizable, named in the words, and show the math** (DESIGN_RULES "helps solve"):
   - heavier/lighter uses the two objects on a balance, or a child holding one in each hand, never a third figure between the choices;
   - objects sit in the pans;
   - counts are right;
   - nothing is cut off;
   - hands only from handoff/mockups/hands/hands.js.
4. Fix in the drawing code and defs (lessons/_kit/defs and the picture helpers), not by hand-editing pages. Re-render only the lessons you change, per lesson; never a full render_site.py. Keep main's content fixes, joined answer boxes and wording. Don't start a grade's lessons until cpv-lesson-fixes has pushed that grade (check its handoff/cpv-lesson-fixes/STATUS.md). Assessment pictures: re-make the PDFs and cut-outs (paper_cutouts.py) for any assessment you change.
5. Skip the shared patterns 1 to 5 in SUMMARY.md (other sessions are fixing those) and note that you skipped them.
6. After each grade: run menus_test plus checker_test and cards_test (0 failed). Add before/after screenshots of the 6 worst fixes to handoff/picture-fixes/, update STATUS.md and push. Reply in 5 lines, then go on to the next grade.
Don't touch lessons/player/, lessons/paper/, aplus.js, tk/, lessons/tests/strand-measurement or index.html.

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

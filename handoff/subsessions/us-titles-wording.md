# Job: US titles + builder wording + G1 letters (branch: us-titles-wording)
Create branch `us-titles-wording` from origin/main.
1. **Lesson titles to US spelling (Tim, 4 Dec).** About 384 places, for example "Recognise a half" becomes "Recognize a half" and "Conceptual subitising" becomes "Conceptual subitizing". The home app looks lessons up by title ("G1|recognise a half"), so rename everywhere in one coordinated change: the generators/defs, the lesson pages, the home app's lookup data and any other place a title is used as a key. Leave folder names, slugs and URLs alone. lessons/index.json is generated: change its generator or source, never commit the file itself. After the change, prove every lesson still opens from the home page (lessonlist_test.js and menus_test.js must show 0 failed) and that no title lookup breaks.
2. **Builder wording pass (Tim, 4 Dec).** Apply the same pass audit-assessments did to the built pages, this time to the lesson and assessment generators (lessons/_kit/defs, render_*.py and so on), so a re-render keeps it:
   - visible "test" (the noun) becomes "assessment", including "Unit test", "Pre-test" and "Post-test" in render_unit_test.py and render_rung_test.py;
   - "TA" becomes "instructional assistant";
   - US spelling;
   - no em dashes.
   KEEP the verb "test" (try or check, e.g. "Test each corner"): Tim said leave it. Re-render a sample of lessons and assessments and diff them: wording should be the only change. Don't re-render everything; list in STATUS.md what will pick up the change on the next render.
3. **G1 assessment, split question 8 (Tim, 4 Dec).** In part 2 the word choices are A, B, C, the same letters as the shapes above them. Number the shapes 1, 2, 3 in part 2, keep the choices A, B, C, then re-make the cut-outs (paper_cutouts.py) and check that the Form, key and paper agree (lessons/_kit/tests/check_choice_agree.py).
Screenshot before and after: the home grade list, one renamed lesson, the G1 question.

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

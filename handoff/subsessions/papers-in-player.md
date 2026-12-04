# Job: papers built in the player (branch: assessment-player)
Tim's separate session. It runs alongside the coordinator's sessions, so it must stay inside the files listed below.

Check out branch `assessment-player` and merge origin/main into it. Read handoff/assessment-player/STATUS.md, handoff/assessment-player/PAPER_ITEM_FORMAT.md, and in handoff/SPED_ELL_DECISIONS.md the sections "File limit", "Weekly quiz answers", "Paper player answers" and "One site for GitHub Pages and Cloudflare".

Why: GitHub Pages is at 0.963 of 1 GB, and the weekly-quiz pilot alone adds about 148 MB of HTML, PDF and PNG. Tim decided papers are built in the player from one small JSON each, and print on demand.

1. **Paper player fixes (Tim's answers):**
   - remove the read-aloud play button completely;
   - make the cut-out fallback load from `RAW_BASE` (`https://raw.githubusercontent.com/timjmills/awsajacademymath/main/`, as in lessons/_kit/publish.py);
   - keep two pills, "Slides" and "Key slides".
2. **Print on demand:** the paper player builds the printable student paper and key (one page, A4/Letter print CSS, joined digit boxes per DESIGN_RULES 1, red answers on the key) from the JSON, so Print or Save as PDF works with no committed PDF.
3. **Weekly quizzes, JSON only:** merge origin/weekly-quiz-pilot into this branch. Change `lessons/_kit/render_weekly_quiz.py` so each quiz writes one `awsaj-paper/1` JSON (plus `items.json` for the Google Forms) instead of HTML, PDF and cut-outs. Re-render only the `lessons/tests/quiz-cpv-*` folders, delete their old HTML, PDF and PNG files, and have the quiz list page open them in the paper player. Apply the "Weekly quiz answers" in SPED_ELL_DECISIONS.md.
4. **Size check:** `python3 lessons/_kit/publish.py --check` must pass, and report the before and after size in STATUS.md. You may only ADD entries to publish.py's EXCLUDE or INCLUDE lists.
5. Screenshots, 1366 x 768: a quiz in Slides, the same quiz in Key slides with Show steps, and the print preview of the paper and of the key.

## Stay inside these files (other sessions own the rest)
- Yours: `lessons/paper/`, `lessons/tests/assess.js`, `lessons/tests/assess.css`, `lessons/tests/quiz-cpv-*`, `lessons/_kit/render_weekly_quiz.py`, new test files, `handoff/assessment-player/`, and adding list entries in `lessons/_kit/publish.py`.
- `lessons/player/nav.js`: only the 2 lines this branch already has.
- DON'T TOUCH:
  - `lessons/player/` (anything else), `lessons/player/tk/` and `aplus.js` (tools-frame session);
  - `lessons/_kit/render_html.py` and lesson folders (cpv-lesson-fixes and us-titles-wording sessions);
  - existing `lessons/tests/<unit>` folders and `render_unit_test.py` / `render_rung_test.py` (paper-pilot and us-titles-wording sessions);
  - `index.html` and `lessons/index.json`.
- If you need a change outside your files, write it in STATUS.md under "Needs the coordinator" and carry on.

## Read first (on main of timjmills/awsajacademymath)
handoff/MASTER_PROMPT.md (sections 2 to 4 are the rules, site layout and tests), handoff/DESIGN.md, handoff/DESIGN_RULES.md, handoff/SPED_ELL_DECISIONS.md, handoff/WHO_IS_DOING_WHAT.md.

## Rules (never break)
- You are a separate session working alongside the coordinator session (third account). The coordinator merges your branch; you never push to main.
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

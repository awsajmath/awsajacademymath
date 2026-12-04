# Brief: alt-account work (Tim's other account; no school Drive)

Several long jobs that only ADD new files, so they never collide with the coordinator's sessions. One branch per job, each off origin/main. Tim's decisions: handoff/SPED_ELL_DECISIONS.md ("Regenerate and Practice pages", "Simplify"). Do the jobs in order; use background agents to run them in parallel where they touch different files. Commit and push after every step. Do not merge to main: the coordinator merges.

## Where you may write
- New files only, in: lessons/regen/ (job 1-3), lessons/guide3/ (job 4), handoff/regen-engine/, handoff/guide3/.
- You may EDIT only files your own earlier work created: lessons/regen/regen.js, regen_test.js, coverage.py, demo.html.
- Never edit: lessons/player, lesson folders, lessons/_kit generators, lessons/tests, index.html, publish.py. Read them as much as you like.

## Job 1: Tim's Regenerate answers (branch regen-engine-2)
1. Hide the Easier button on a problem that is already the easiest kind (no gray-out). Add to regen.js an API the player can call (e.g. `canEasier(problem)`), plus tests.
2. Counting pictures from the lessons' own objects (pencils, fish, apples ...): build a checked picture set in lessons/regen/pictures/ by reusing the drawing code the lessons already use (import or copy from the lesson picture library; read lessons/_kit to find it). Never use K5 Learning art; hands only from handoff/mockups/hands/hands.js. A picture sheet of every object for Tim to check (handoff/regen-engine/pictures-sheet.png). Wrong or unclear pictures are serious (Tim): each object must be recognizable at slide size.
3. Report-first audit of the 1,125 matches in coverage.py: for every matched problem, generate one regenerated problem and compare type, numbers range, picture and wording with the original. Write handoff/regen-engine/MATCH_AUDIT.md (counts, every wrong match with lesson and slide, the rule that caused it) BEFORE changing rules. Then fix the rules and re-run.

## Job 2: more CPV problem types (same branch)
Raise CPV coverage from 45%: true or false, Tiny's mistakes (spot and fix the error), matching, sorting, estimating. Word problems come from a checked bank: 12 to 15 hand-written versions per word-problem type, in lessons/regen/banks/<type>.json, with US names and contexts, no em dashes, numbers within the lesson's range. Every bank item has its answer and is checked by regen_test.js. Update coverage.py, REPORT.md and coverage.json with the new share per grade.

## Job 3: next strands (branch regen-strands)
Same engine, same rules, for Addition and Subtraction, then Multiplication and Division, then Fractions (strand lists in lessons/intervention/pathways.json). Per strand: generators, tests (0 failed at 60 runs), coverage numbers, demo screenshots. Answer boxes follow DESIGN_RULES (one joined box with dashed digit dividers; decimal answers get a blank circle between every pair of digit spaces; commas bold, at least 40% of digit height; ×/÷ by 10, 100, 1,000 use hops, never diagonal arrows).

## Job 4: Say / Ask / Look for for every slide (branch guide3)
Tim chose a 3-line Guide per slide: SAY (one sentence the teacher says), ASK (one question), LOOK FOR (the right answer, and the most common mistake). The simplify-player session builds the panel and can derive the lines automatically, but hand-written lines are better.
- Write lessons/guide3/<slug>.json for every lesson: `{"slug":..., "slides":[{"n":1,"say":"...","ask":"...","look_for":{"right":"...","mistake":"..."}}]}`, one entry per slide in the lesson's slide order (read lessons/<slug>/index.html and the lesson's existing guide data).
- Rules: SAY is one short sentence in the teacher's voice; ASK is one question; LOOK FOR names the exact answer and one real misconception for that problem. Grade-appropriate words (PK4/K very short), US spelling, no em dashes, "assessment" never "test", "instructional assistant" never "TA". Math must be right: write a checker (lessons/guide3/check_guide3.py) that confirms every LOOK FOR answer matches the slide's own answer where the slide has one.
- Start with PK4 and G3 (5 lessons each), send screenshots of the lines next to the slides, then do all grades with agents in parallel (one agent per grade).
- Tell the coordinator when PK4 and G3 are ready so simplify-player can read lessons/guide3/ first and fall back to its own derivation.

## Reporting
Each job writes STATUS.md in its handoff folder (done / left / tests / questions for Tim, with a recommendation each). Tim relays to the coordinator; there is no shared session link between accounts.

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

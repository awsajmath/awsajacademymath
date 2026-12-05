# Continue warm-ups and homework, grade by grade

Repo: github.com/timjmills/awsajacademymath. Work on branch `warmups-all` (merge `origin/main` into it first). Read `handoff/warmups-all/STATUS.md`, `handoff/warmups-all/FLUENCY_COVERAGE.md`, `handoff/warmups-all/MIXED_SKILLS.md`, `handoff/SPED_ELL_DECISIONS.md` and `handoff/assessment-player/papers-over-one-page.md` before you start.

## Goal
Every lesson (935) gets a Core and a Support warm-up and homework, built by the generator in `lessons/_kit/warmup/` and landed in `lessons/papers/<slug>/` with `parts.json`. Grade 2 is built. Do the rest ONE GRADE AT A TIME, and push to GitHub after each grade.

## Step 0: fix Grade 2 and land it
1. `git fetch origin && git checkout warmups-all && git merge origin/main`.
2. Run `python3 -m http.server 8979` from the repo root, then `NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/paper_player_test.js 8979`. It must be 112 passed, 0 failed. Today 3 fail: "slides: the clocks are the shared clock", "print: clocks at 4.5 cm or more", and the homework answer strip on g2-compare-numbers-to-1000. Fix the papers (use `clock_svg(h, m, size="4.5cm", key=...)` from `lessons/_kit/clock.py`), or update the test fixture only if the new paper is right.
3. Run the checks below, commit, push `warmups-all`.

## Then each grade, in this order: G3, G1, G4, G5, K, PK4
For each grade:
1. Build the 8 banks for that grade (real items, no pilot fallback).
2. Run: `verify` (0 failures), `check_choice_agree --papers` (0), `check_pages` (0 overflow, 0 cut), `land_papers --landed` (0 problems), and the drawing audit for that grade.
3. Run `NODE_PATH=$(npm root -g) node lessons/_kit/handoff/team/tests/papers_print_audit.js 8979`: 0 pictures over other content, 0 missing, 0 blank space, no page but the last more than 15% empty. Homework and warm-ups should be ONE page; list any that are not.
4. Run `menus_test.js 8979 --no-shots` (0 failed), `lessonlist_test.js 8979` (0 failed), `paper_player_test.js 8979` (0 failed), and `python3 lessons/_kit/publish.py --check` (must say OK).
5. Take screenshots of 2 lessons (Core and Support, warm-up and homework) into `handoff/warmups-all/screens/<grade>/`.
6. Update `handoff/warmups-all/STATUS.md` (done / not done / next), commit by explicit path, push `warmups-all`. Then start the next grade.

## Rules
- Fluency is interleaved and spaced, never blocked; about half facts, half rotating mental skills (Plenty in 20 forms). G2 starts the 2s, 5s and 10s; G3 the times tables with division within 100; G4 and G5 all 12x12; G5 all division facts written three ways.
- Homework sizes: Core 8 Facts + 3 This year + 3 Before, Support 6 + 3 + 2. PK4 and K (Tim, 5 Dec, so the paper fits ONE printed page): Core 5 + 3 + 1 = 9 questions, Support 2 + 3 + 2 = 7 (`fluency.HOME_SMALL`, `scheduler.n_before`; verify checks the counts).
- Clocks: the shared clock only, at least 4.5 cm on paper, hour hand blue and short, minute hand red and long; a key only on PK4 to G2 Support papers.
- Wording: "assessment" never "test"; "instructional assistant" never "TA"; US spelling; no em dashes; "Grade N Intervention", never "rung".
- Stage files by explicit path, never `git add -A`. Never commit `lessons/index.json`. Do not commit files that only changed line endings (CRLF).
- No student data (SAMPLE-0001 only). No Cloudflare deploys, never touch `awsaj-math-tracker-api`, never print tokens. No pull requests unless Tim asks.
- Don't touch `lessons/tests/strand-measurement`. Never commit K5 Learning art.
- Do not merge to `main` yourself: push `warmups-all`, and the coordinator merges after the tests pass and Tim sees the screenshots.

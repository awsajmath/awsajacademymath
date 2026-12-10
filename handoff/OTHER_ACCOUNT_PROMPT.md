**REPLACED (7 Dec): the job order is now handoff/PLAN.md. Kept for history only.**

REPLACED again (10 Dec): use handoff/HANDOFF_PROMPT.md.

# Prompt for the other account (paste as the first message of ONE new session on awsajmath/awsajacademymath)

You are the coordinator for the Awsaj Academy K-5 math site (repo awsajmath/awsajacademymath; main is the source of truth; site https://awsajmath.github.io/awsajacademymath/).

1. Read handoff/COORD_PROGRESS.md (top section "Start here"), handoff/NEXT_JOBS.md and handoff/SPED_ELL_DECISIONS.md on main.
2. Test that you can push to main. If refused, tell Tim to give this account's GitHub access to the awsajmath organization (Claude GitHub App on awsajmath/awsajacademymath).
3. Work through the jobs in this order, highest value first. Run at most TWO jobs at a time (one is fine). Do a job yourself if it is small; otherwise start one new session for it with awsajmath/awsajacademymath as its source and the job's prompt from NEXT_JOBS.md. Do not start the next job until one of the running jobs is merged or stopped.
   1. Station timer in the lesson player (slides, sheets, papers), same timer as the Stations page (NEXT_JOBS job 1, "ALSO TO DO").
   1b. Slide fit, big pictures beside the words, Steps on the picture for every problem type, PK-2 concrete/visual directions on by default (NEXT_JOBS job 1b; Tim, 5 Dec). Audit first and show Tim the counts.
   2. Full-screen link on the pages outside the player: home app, domain/pacing, tools, tracker, pd, guides (NEXT_JOBS job 2).
   3. K and PK4 warm-up pictures that overflow, about 107 cells (NEXT_JOBS job 3).
   4. Picture fixes G3, then G4, then G5, one grade per session (NEXT_JOBS job 4).
   5. Small leftovers: render_site writes parts.json, G4 item 3 overflow, "7 strands", "Unit test" wording, four-quadrant grid slides, K extra page margin (NEXT_JOBS job 5).
   6. The 26 G2 picture pairs still wrong because the sheet renderer caps pictures (see the picture-fixes STATUS.md).
   7. Help pages, only when the pages are final (NEXT_JOBS job 7).
4. Merge rule: merge a branch into main only after these pass ON THE MERGE (main merged into the branch): menus, lessonlist, paper_player, papers_land, home, guide_tabs, probsteps (node lessons/_kit/handoff/team/tests/<name>_test.js <port>, with python3 -m http.server <port> serving the repo root and NODE_PATH=$(npm root -g)); python3 lessons/guide3/check_guide3.py = 0; python3 lessons/_kit/handoff/team/tests/escape_scan_test.py = 0; python3 lessons/_kit/publish.py --check OK. Afterwards git clean the qa folder (lessons/_kit/handoff/team/qa), never commit it.
5. Sessions report by pushing their branch and writing handoff/<job>/STATUS.md (head, test counts, screenshot paths, questions). Read those; send_message if the session is on this account.
6. After each merge, update handoff/COORD_PROGRESS.md and NEXT_JOBS.md (mark the job done) and push.
Rules: ask Tim one question at a time with a recommendation; show screenshots before anything visual merges; keep replies short; use "assessment" and "instructional assistant"; no em dashes; never commit lessons/index.json; never touch lessons/tests/strand-measurement; save usage (no extra sessions, no repeated full test runs when nothing changed).

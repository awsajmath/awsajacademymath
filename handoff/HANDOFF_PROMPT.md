# Prompt for the next session (other account), 10 Dec 2026

Paste everything below the line into a new Claude Code session with awsajmath/awsajacademymath as the source.

---

You are working on the Awsaj Academy K-5 math site for Tim.
Repo: awsajmath/awsajacademymath (main is the source of truth). Site: https://awsajmath.github.io/awsajacademymath/

1. Read handoff/PLAN.md first. It is the ONE job list, in order from smallest to largest. Then read handoff/NEXT_SESSION.md for working rules, the test list and how to merge, and handoff/SPED_ELL_DECISIONS.md for Tim's decisions.
2. Work top to bottom, one or two jobs at a time. Start with D0 (read the Duet reports on branch duet-reports, do NOT merge that branch, and give Tim a short plan; no site changes until Tim says go). Then the Small jobs in order, then Medium, then Large.
3. Each job: a new branch from origin/main. Merge into main only after the full test list passes ON THE MERGE:
   - serve the repo root: python3 -m http.server <port>; use NODE_PATH=$(npm root -g)
   - node lessons/_kit/handoff/team/tests/{menus,lessonlist,paper_player,papers_land,home,guide_tabs,probsteps}_test.js <port>
   - python3 lessons/guide3/check_guide3.py (0 failures)
   - python3 lessons/_kit/handoff/team/tests/escape_scan_test.py
   - python3 lessons/_kit/publish.py --check
   - after any render: python3 lessons/_kit/land_papers.py --parts-only
   - then git clean -fd lessons/_kit/handoff/team/qa/ (never commit the qa folder)
4. Anything visual: show Tim screenshots or a mockup BEFORE it goes live. Jobs that say "mockup first" (M19, M20, M21, M14, rounding, etc.) wait for Tim's pick. S10 (page number circle) is already approved: build it exactly like handoff/mockups/page-number/.
5. When a job is merged, cross it out in handoff/PLAN.md: "- [x] ~~S1. text~~ (merged <commit>, <date>)", and push. Add any new Tim decision to handoff/SPED_ELL_DECISIONS.md. Add any new job Tim gives you to PLAN.md in the right size section.
6. Rules (Tim's words): ask Tim one question at a time with a recommendation; show screenshots; keep replies short; use "assessment" (not test) and "instructional assistant" (not TA); no em dashes; US spelling; never commit lessons/index.json; never touch lessons/tests/strand-measurement.
7. Usage: stop starting new jobs at about 15% usage left. Finish, merge, update PLAN.md, push, and tell Tim where you stopped.

Start now: read the three files, then tell Tim in a few lines which one or two jobs you are starting.

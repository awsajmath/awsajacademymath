# Plan: all open jobs, smallest first (7 Dec 2026)

This is the ONE job list. It replaces the order in NEXT_SESSION.md, NEXT_JOBS.md and OTHER_ACCOUNT_PROMPT.md; use NEXT_SESSION.md only for the details of each job, the working rules, the test list and how to merge.

How to run it:
- Go top to bottom. Run one or two jobs at a time; start the next when one is merged or stopped.
- Every job: its own branch from origin/main; merge only after the full test list in NEXT_SESSION.md passes ON THE MERGE; show Tim screenshots before anything visual goes live; write handoff/<job>/STATUS.md.
- Rules: never commit lessons/index.json; never touch lessons/tests/strand-measurement; "assessment" and "instructional assistant"; no em dashes; keep vocabulary lines like "Difference: take away."
- Usage: stop starting new jobs at about 15% usage left; finish, merge and update this file.
- When a job is merged, cross it out here, one by one: change "- [ ] S1. text" to "- [x] ~~S1. text~~ (merged <commit>, <date>)", then push.

## Small (minutes to an hour each)
- [ ] S1. Test branch `pen-rail-44` (44 px touch targets on the pen rail and panel row); show Tim; merge if he agrees.
- [ ] S2. Ask Tim: is the Feedback corner button OK on Learn slides (takes ~60 px) and on PDF-only sheet pages (sits over the header)? Fix if not.
- [ ] S3. K extra page `lessons/k-add-or-subtract-1-or-2/extra.html` page 1: card 2 runs past the right margin. Fix at the source, re-print.
- [ ] S4. G4 Multiplication and Division level post-assessment, item 3 (area model 31 x 12): the five-part joined answer runs past the page. Fix in paper-pilot's renderer, rebuild that assessment.
- [ ] S5. Warm-up boxes with small pictures (7 in the picfill sample).
- [ ] S6. Warm-up gear after the timer: Easier / Same / Harder / Print ("Only these problems" or "Fill the page", each with a key) / Lesson, plus tap-to-magnify. First check what the Options button already covers.

## Medium (a few hours each)
- [ ] M1. Answer keys re-render (mostly machine time): `tests/key_plan_scan.py` finds 303 of 642 keys with the taller title and 172 with blocks off the student plan; run `assessment_space.py --pdf` on each (~20 s each).
- [ ] M2. Fact routine "A1-class" (approved): whole class, optional 1-2 min timer, teacher marks each fact, 90% threshold changeable in Settings, class charts.
- [ ] M3. K/PK recheck (pictures and warm-up fit after all the picture work).
- [ ] M4. 35 G4 Guide lines.
- [ ] M5. Guide section pins.
- [ ] M6. Interactive strips.
- [ ] M7. G5 picture fixes (same route as G3/G4: source changes onto main, re-render, realign guide3) plus the shared picture patterns.
- [ ] M8. The 1d-2 Learn slides job.

## Large (a day or more each)
- [ ] L1. Word-problem bank G1-G5 (NEXT_SESSION job 2): by schema (Put together / Take away / Compare / Equal groups / Times as many), Qatari names and settings, Read, Circle, Draw, Write, Solve; connect to Regenerate and Practice. Can run alongside L2.
- [ ] L2. Regeneration coverage, number strands, 44% to 80%+ (NEXT_SESSION job 1, 4 agents, one per strand); fix the `{grade}`-only params gap; True/False follows the lesson's Yes/No wording.
- [ ] L3. Word problems for G1 and G3, the same rewrite as G2 (branch rewrite-wordprob was the model).
- [ ] L4. Regeneration coverage, other strands from near zero: measurement, geometry, time, money, statistics (NEXT_SESSION job 3).
- [ ] L5. Steps full pass, G1-G3 first, plus the new Steps models (NEXT_SESSION job 4). WAITS FOR TIM'S GO: ask first.
- [ ] L6. Help pages for each tool and page: last, when the pages are final.

## Needs Tim (no job until he decides)
- Ops-algebra review (handoff/ops-algebra-strand/review/review.pdf), then the strand items build.
- Printed steps key.
- Unite the Steps and Guide wording (how, to be discussed).
- Drive upload; Cloudflare token.

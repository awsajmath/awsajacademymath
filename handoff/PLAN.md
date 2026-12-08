# Plan: all open jobs, smallest first (7 Dec 2026)

This is the ONE job list. It replaces the order in NEXT_SESSION.md, NEXT_JOBS.md and OTHER_ACCOUNT_PROMPT.md; use NEXT_SESSION.md only for the details of each job, the working rules, the test list and how to merge.

How to run it:
- Go top to bottom. Run one or two jobs at a time; start the next when one is merged or stopped.
- Every job: its own branch from origin/main; merge only after the full test list in NEXT_SESSION.md passes ON THE MERGE; show Tim screenshots before anything visual goes live; write handoff/<job>/STATUS.md.
- Rules: never commit lessons/index.json; never touch lessons/tests/strand-measurement; "assessment" and "instructional assistant"; no em dashes; keep vocabulary lines like "Difference: take away."
- Usage: stop starting new jobs at about 15% usage left; finish, merge and update this file.
- When a job is merged, cross it out here, one by one: change "- [ ] S1. text" to "- [x] ~~S1. text~~ (merged <commit>, <date>)", then push.

## Small (minutes to an hour each)
- [ ] S0. FIRST: K-3 concrete/visual/abstract audit, report only (no site changes). Read the K, G1, G2 and G3 lessons (slides, guide SAY/ASK/LOOK, papers, Steps data) and write handoff/cpa-audit/REPORT.md for Tim: per grade and per domain/lesson type, which problems get concrete + visual + abstract and which get visual + abstract only (numbers too large or topic not suited), which manipulatives (simple objects found in most elementary schools, drawn style, plus printouts and cards reused across a whole unit or strand), where concrete stops being useful, how the added steps fit in front of the existing teacher wording (kept mostly as is, with a skip-to-abstract control), what each grade adds to the materials lists (M9: per lesson, per unit and per strand), how the Concrete on/off switch works (remembered per class; when off, the concrete step leaves the flow and shows as an extra support button on each problem) (the problems stay the same, only the approach changes), and your recommendation with examples (2 or 3 per grade). ALSO audit the EXISTING concrete/visual support button in the lessons: what it gives on each kind of problem (a picture, a manipulative, does it open a visual tool, which one, is it the same for every problem), how often it is there and how good it is; then recommend whether to keep it as it is, merge it into the new flow, or split it into separate Concrete and Visual supports, and how it fits the Concrete on/off switch. Then discuss with Tim before L6 starts. See L6 and SPED_ELL_DECISIONS.md "Concrete and visual in every K-3 problem".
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

- [ ] M9. Materials list for every lesson (Tim, 7 Dec): the specific materials the teacher must prepare (manipulatives with amounts per group, e.g. "base 10 rods: 10 per pair"; printed papers; tools; whiteboards). Built from the lesson's slides, guide, papers and tool data, checked by hand per grade. Also a materials list per unit and per strand (reused objects and printouts, so teachers prepare once). Shown near the front of the lesson: a "Materials" button on the Today screen lesson card and a pop-up at the start of the lesson (also on the lesson row and in the print pack). Ask Tim to pick the place from 2 or 3 quick mockups first.

- [ ] M10. 3D shape Steps (Tim, 8 Dec): "How many edges?" (triangular prism, a Before assessment, question 12) plays Steps on a number line (8 + 1 = 9) and ends with "Why? Point to the larger number", which does not match the problem. Pictures kept: handoff/steps-style/bad-3d-edges-steps.png and bad-3d-edges-card.png. Fix: a 3D counting model that draws the problem's OWN shape big and highlights one edge (or face, or vertex) per Next with a running count, hidden edges dashed and counted last, the total in the answer box, and a real Why ("Each edge is where 2 faces meet; a triangular prism has 3 + 3 + 3 = 9 edges"). Then scan every problem about faces, edges, vertices, sides or corners of 2D and 3D shapes (all grades, slides, papers and assessments) for the same mismatch and fix them all; also any Why line that does not fit its problem. If the shape pictures cannot be highlighted edge by edge, build a small set of 3D shape drawings (cube, cuboid, prisms, pyramids, cylinder, cone, sphere) with named edges.

## Large (a day or more each)
- [ ] L1. Word-problem bank G1-G5 (NEXT_SESSION job 2): by schema (Put together / Take away / Compare / Equal groups / Times as many), Qatari names and settings, Read, Circle, Draw, Write, Solve; connect to Regenerate and Practice. Can run alongside L2.
- [ ] L2. Regeneration coverage, number strands, 44% to 80%+ (NEXT_SESSION job 1, 4 agents, one per strand); fix the `{grade}`-only params gap; True/False follows the lesson's Yes/No wording.
- [ ] L3. Word problems for G1 and G3, the same rewrite as G2 (branch rewrite-wordprob was the model).
- [ ] L4. Regeneration coverage, other strands from near zero: measurement, geometry, time, money, statistics (NEXT_SESSION job 3).
- [ ] L5. Steps full pass on EVERY problem (all 935 lessons), G1-G3 first, plus the new Steps models (NEXT_SESSION job 4). Target look = Tim's model picture handoff/steps-style/model-we-find-why.png: a "We find:" goal line, numbered short steps (one per Next), stacked fractions, and a final "Why?" pill with a one-line explanation. Today (steps-audit sample of 161 lessons, 3,729 problems): 197 problems have no Steps at all, about 1,048 end in a form the "So ..." line cannot handle, some Steps draw a different picture from the card; models missing: bar model, skip counting facts, division (sharing, DMSB), fraction of an amount. For K-3, build the concrete, visual, abstract flow (L6) into the same pass after the S0 audit, so each problem is rebuilt once. WAITS FOR TIM'S GO: ask first.
- [ ] L6. K-3 concrete and visual support inside every problem (Tim, 7 Dec): for K, G1, G2 and G3 the concrete step (manipulatives: counters, cubes, base 10, ten frames, bead strings, fraction pieces) and the visual step (picture, bar model, number line) are part of the normal progression of EACH problem, not an extra support option: concrete, then pictorial, then abstract, in the slides, the Steps and the guide SAY/ASK/LOOK lines. Keep the existing teacher wording as it is for the most part; ADD the concrete and visual steps before the existing abstract/written step, so the default flow is concrete, then visual, then abstract/written. Teachers can skip straight to the abstract step (a clear skip control) if they want. Where a problem cannot sensibly be done with concrete materials (for example numbers too large, mostly in G2 and G3), the flow is visual, then abstract. FIRST STEP (before any mockup or build): audit the K-3 curriculum and write handoff/cpa-audit/REPORT.md for Tim with detailed guidance and an opinion per grade (K, G1, G2, G3): for each domain/lesson type, which problems get concrete + visual + abstract, which get visual + abstract only, which manipulatives, where the concrete step stops being useful (number size, topic), how it fits the existing slides, Steps and guide lines, and the materials it adds to M9. Tim will discuss it at length before anything is built. Then 2 or 3 mockups on one G1 and one G3 problem for Tim, then roll out grade by grade (K, G1, G2, G3). Links with M9 (the materials list must list what these steps use) and with L5 (Steps).
- [ ] L7. Help pages for each tool and page: last, when the pages are final.

## Needs Tim (no job until he decides)
- Ops-algebra review (handoff/ops-algebra-strand/review/review.pdf), then the strand items build.
- Printed steps key.
- Unite the Steps and Guide wording (how, to be discussed).
- Drive upload; Cloudflare token.

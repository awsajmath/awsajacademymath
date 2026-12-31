# Who is doing what (both accounts, read before starting work)

> **History since 31 Dec. What is done and open now: `handoff/WHERE_WE_ARE.md`.**

**New account? Start with `handoff/MASTER_PROMPT.md`.**

Updated 4 Dec by the first account. Edit this file when you take or finish something.

## Teacher leader PD (6 Dec, branch claude/leader-pd, session_013pHDnMrj23Qb5tfYK5RKST)
- pd/leaders/: the 45-minute interactive PD (missions + live site side by side; ?board = presenter screen). Look C "soft notebook" chosen by Tim.
- pd/guides/: 10 numbered reference guides (web + one-page A4 PDF + booklet), replacing quick guides a to g on the PD page.
  Rebuild: python3 pd/guides/build_guides.py && node pd/guides/render_pdfs.js; then python3 lessons/pd/build_pd.py.
- Also on the branch: full screen button lower left on every page and at the foot of the pen rail; sign-up (name + grades) and the site opening on Today.
- Open: rotation length conflict (12 min in lesson-flow.html and the Group planner, 15 in the stations timer); Intervention papers still print "Rung assessment".

## Third account (from 4 Dec, owns every branch below; the first and second accounts are stopped)
Session: claude/quirky-ptolemy-moam2v. Took over all unfinished branches from both accounts:
tools-frame, paper-pilot, audit-assessments, picture-audit-pk4/k/g1 to g5, warmup-audit, preskills-pilot,
regenerate-mockups, answer-boxes-joined, audit-reports-4dec, assessment-player, weekly-quiz-pilot,
cpv-lesson-fixes, fix-answer-choices. Tables above are history; this section is current.
- In progress (coordinator): Practice page mockup (5th part in the part switch, Recent practice pages).
- Sub-sessions started 4 Dec (briefs in handoff/subsessions/):
  - paper-pilot (+ joined answer boxes, job 1): session_013pHDnLusWSzzEaBohieenV
  - tools-frame: session_013pHDnPdFhyC1iDqyqTzWJi
  - audit-assessments (+ fix-answer-choices, wording pass): session_013pHDnPiTVTyVbhd9C7Xnvb
  - picture-audit-* (all 7 grades, then picture-audit-all summary): session_013pHDnM4DJcYiH5ifWqzeCt
  - cpv-lesson-fixes (rollout of the approved recipe): session_013pHDnMav1wtUnoFcyYNhhK
- Next wave (after one finishes): assessment-player, weekly-quiz-pilot, papers built in the player (file limit), Regenerate pilot.
  - slide-size-audit (report only, Tim's new "fill the slide" rule): session_013pHDnQAAaM6g7DsJWWxuf7
- FINAL JOB (Tim, 4 Dec, when everything is finished): save all the new resources and pathways to the school Google Drive (connector signed in as the school account), shared drive "Awsaj Elementary Curriclum Hub" > Math Curriculum PK-5 > White Rose Maths Primary (1bsCJFujsEghicw7Kk9D8a1KiaVdtqdtv). Tim chose to FIT INTO THE EXISTING folders: lessons go in **Lessons > Reception / Year 1..6 > the existing numbered Block folder (e.g. Year 3 > 01 Autumn Block 1 - Place value) > new 'NN Lesson' subfolder** (Warm-up, Lesson, Exit ticket, Homework PDFs and keys); assessments go in **Training > Assessments 2026-27** (1NubVVe8VchrcydTaoHEozRIeVobyWvFv; it already has an index sheet and a Forms folder); add two new top-level folders under White Rose Maths Primary: **Intervention pathway** (strand / rung) and **Weekly quizzes**. Existing folders allow adding children but not editing. Confirm the grade-to-Year mapping with Tim before uploading. Upload one file per call (file reference), in batches.
- Done 4 Dec: site works on GitHub Pages and Cloudflare (publish.py, _config.yml, .assetsignore). Tim to turn on Pages.
- Tim answered 21 open questions on 4 Dec: all in SPED_ELL_DECISIONS.md. Tool window: A, docked as a tab in the teacher wording panel (decided 4 Dec; mockup to confirm).
- us-titles-wording (session_013pHDnLBYZBJyVRUj2os8uE): US lesson titles, builder wording pass, G1 split Q8 shape numbers. Done, waiting for the coordinator to merge (see handoff/us-titles-wording/STATUS.md); menus_test and lessonlist_test not run yet (local server refused in that session). Merged on main 4 Dec: slide fill (slide-size-audit), audit-assessments + fix-answer-choices.
- papers-in-player (Tim's separate session, branch assessment-player): print on demand, weekly quizzes as JSON only. Brief: handoff/subsessions/papers-in-player.md.
- regen-engine (Tim's other account, branch regen-engine): Regenerate engine for CPV, new files in lessons/regen/ only. Brief: handoff/subsessions/regen-engine.md. (drive-export brief kept for later.)

## First account (helpers, GitHub branches only, no Cloudflare)
| Work | Branch | Notes |
|---|---|---|
| Preskills pilot, Counting and Place Value (units + rungs) | preskills-pilot | New files only; report in handoff/PRESKILLS_PILOT_REPORT.md |
| Weekly quiz pilot, Counting and Place Value (both pathways) | weekly-quiz-pilot | New folders only; report in handoff/WEEKLY_QUIZ_PILOT_REPORT.md |
| Report-only audits for decisions 6, 7, 8, 12 and 15 | audit-reports-4dec | Done; reports in handoff/audits/ |
| The 24 assessment questions with no right option on the Form | fix-answer-choices | May overlap audit-assessments |
| Counting and Place Value lesson fixes (plain English, partly worked step, practice, pictures, teacher wording) | cpv-lesson-fixes | |
| Warm-up and homework audit and design, fluency scope and sequence, mockups | warmup-audit | |
| Done 4 Dec: Measurement Form pictures re-cut; 1,329 missing build-kit files restored to main | main | |

## Strand rollout (new sessions Tim starts)
One session per strand, from `handoff/STRAND_ROLLOUT_PROMPTS.md`, on branch `strand-<slug>`.

## Second account (active again on 4 Dec: the picture audits and the hands swap, among others)
- tools-frame (gear, Show steps)
- paper-pilot (digit boxes)
- audit-assessments (key PDFs still to rebuild)
- checker-fixes: **merged to main 4 Dec (3613284bb)**
- the hands swap
- unit colors: **merged to main 4 Dec (e7fe1a4ca)**
- picture audits for all 7 grades
- Second account's handoff: branch `claude/keen-feynman-ve68yu`, files `handoff/README.md` (section "Move to another account"), `handoff/DESIGN.md` (every look decision: choices layout and work room, answer box sizes, hands approved, hops, tools with Feedback always visible) and `handoff/CONTINUE_PROMPT.md`. Its open branches hold unreviewed WIP: tools-frame, paper-pilot, audit-assessments, lesson-colors.

## Not yet owned (from SPED_ELL_DECISIONS.md)
- Step strip (6)
- Picture option from the start (8)
- Decision points after checks (10)
- Key word pictures (11)
- Plain-English rewrites (12)
- Layout fixes (13)
- "Helps solve" rule and Show steps everywhere (14)
- Answer-choice fixes (15)
- Read-aloud play button, quality voice or off (16)
- Regenerate and Practice pages

- Teacher wording for tools (goes with the tool frame branch), for Intervention rung lessons and for support options. Audit first: what exists, what's missing.

Start the fixes for 6, 7, 8, 12 and 15 after the audit reports land.

## Cloudflare
Deploys happen only when Tim asks. `handoff/deploy_main.sh` deploys GitHub main to awsaj-math (never the tracker). Last deploy: main 2515c6e4, version adab7e1d, 4 Dec.


## 4 Dec, later: coordinator session started
Tim opened a **coordinator session** from `handoff/ORCHESTRATOR_PROMPT.md`. It runs sub-sessions for:
1. the tool bar options;
2. the PK4 hand card;
3. the tool leftovers;
4. the CPV audit fixes;
5. the Regenerate pilot (after Tim picks);
6. the strand rollouts.

**The first account's main session starts no new jobs.** It only finishes and collects its running helpers:
- `answer-boxes-joined`
- `assessment-player`
- `regenerate-mockups`
- `weekly-quiz-pilot`
- `cpv-lesson-fixes`
- `fix-answer-choices`

It shows Tim their screenshots, then hands each branch to the coordinator to merge.

## 4 Dec, end: the first account has STOPPED all work
Tim moved all work to the new session. The first account's helpers were told to push their WIP with a `handoff/<branch>/STATUS.md` and stop:
- `assessment-player`
- `weekly-quiz-pilot`
- `cpv-lesson-fixes`
- `fix-answer-choices`

Finished branches: `warmup-audit`, `preskills-pilot`, `regenerate-mockups`, `answer-boxes-joined`, `audit-reports-4dec`. **The new session owns all of these.** See `handoff/MASTER_PROMPT.md` section 7.

- 4 Dec: us-titles-wording merged to main (6d97b6ed7). Follow-up branch wording-2 (UK words like "tick", assessment re-render wording) given to the same session. assessment-player blocked on dark-mode contrast (lessonlist 10 fails) and quiz slide size; fixes sent.
- 4 Dec: Tim asked for before/after mockups of 10 simplification ideas (Today button, 3-line Guide, 6-button toolbar, print pack, assessment week list, lesson part bar, one problem per slide, same pictures, stems on slide, pacing as class setting). Coordinator agents are making them.
- 4 Dec: regen-engine merged to main (new files in lessons/regen/ and handoff/regen-engine/; regen_test 0 failed). Player wiring not built yet.
- 4 Dec: drive-export merged to main (drive_export.py, drive_blocks.json, test, manifest; uploads nothing; 16 tests OK). Fix block names from Drive before the upload.
- 4 Dec: alt-account-2 stopped (see handoff/alt-account-2/CONTINUE.md on guide3). Taken over by coordinator sub-sessions on the same branches: guide3 (continue), regen-strands (continue), regen-engine-2 (continue). New branch lesson-errors fixes the lesson errors the guide agents found (not CPV lessons). The other account should not resume these branches.
- 4 Dec: ops-algebra-strand: DONE (Phase 2 on branch ops-algebra-strand, draft PR #21, not merged). Operations and Algebra lessons at the end of G2 to G5, 8th Intervention strand, assessments rebuilt. Open items for others: handoff/ops-algebra-strand/REPORT.md, 'Not done here'. It touches index.html, strand, intervention and lessons/tests data: other sessions must merge main after it lands.
- 4 Dec: guide3 merged to main (all 935 lessons).

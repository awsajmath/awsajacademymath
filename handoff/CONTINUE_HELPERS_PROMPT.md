# Prompt: continue the first account's helper work (9 branches)

**How to use it**
- Paste the text between the two lines into the new coordinator session, or into a fresh session started in Auto mode (never Plan) on `timjmills/awsajacademymath`, branch `main`.
- It sits alongside `handoff/MASTER_PROMPT.md`, which covers everything else. This prompt is only about the 9 branches the first account's helpers worked on. All of those helpers are **stopped**, and all their work is **committed and pushed**.

---

You are continuing 9 pieces of work that the first account's helpers left on GitHub branches. Their sessions are gone; only GitHub remains.

**Read first, on `main`:**
- `handoff/DESIGN_RULES.md`
- `handoff/SPED_ELL_DECISIONS.md`
- `handoff/PRESKILLS_PLAN.md`
- `handoff/REGENERATE_SPEC.md`
- `handoff/WHO_IS_DOING_WHAT.md`

**Then, for each branch,** `git fetch origin <branch>` and read its status file before touching it.

**Rules:**
- GitHub only: no Cloudflare and no wrangler.
- One sub-session or agent per branch, working on that branch.
- Only the coordinator merges to `main`, after `menus_test` shows 0 failed and Tim has seen the screenshots.
- Stage files by explicit path; no `lessons/index.json`.
- Wording: "assessment", not "test"; "instructional assistant", not "TA"; US spelling; no em dashes.
- Ask Tim one question at a time, each with your recommendation.

## The 9 branches

| # | Branch | State | Read | Next steps |
|---|---|---|---|---|
| 1 | `warmup-audit` | **Finished pilot.** Warm-up and Homework for all 147 CPV lessons (Core and Support, keys, teacher wording), fluency sequences for every grade, the engine in `lessons/_kit/warmup/`, player JSON, and the Option A lesson row mockup | `handoff/warmup-audit/REPORT.md` section 11 | Show Tim 3 or 4 pages and get his OK. Pull each lesson's own exit-ticket items into the review cards. Check the Fluency Bee steps against the decks. Merge. Then the other 6 strands. **Mind the file limit (below).** |
| 2 | `preskills-pilot` | **Finished pilot.** Short pre-assessments (PS1 to PS3, the "For the teacher" decision box, RC readiness checks for the first skill), the PK4 prerequisite links, G4.NBT.5, and 2 review lessons built with 21 specified | `handoff/PRESKILLS_PILOT_REPORT.md`, `handoff/preskills-pilot/walkthrough.html` | Tim checks the 9 PK4 links and G4.NBT.5's 2 steps. Build the 21 review lessons. Fill walkthrough step 6 with the weekly quiz. Merge. Then the other strands. |
| 3 | `regenerate-mockups` | **Finished mockups.** 13 screens. **Tim chose Placement A, the tiny corner button.** | `handoff/regenerate-mockups/README.md`, `REGENERATE_SPEC.md` (including the defaults at the end) | Build the working pilot on 3 CPV lessons, with a checker that runs thousands of generations with 0 failures. Then the whole CPV strand. |
| 4 | `answer-boxes-joined` | **Finished, but partial.** The joined dashed box is applied only to existing digit strips (445 pages, G2 to G5); PDFs re-printed, Form pictures re-cut | `handoff/answer-boxes-joined/` (report and before/after screenshots) | Merge. Then the **bigger job Tim wants:** EVERY number answer in a joined box at the grade size (PK4 and K 2.0 cm, G1 and G2 1.5 cm, G3 to G5 1.2 cm), slides and paper matching, with targeted edits rather than a full re-render (that drifts content). Coordinate with the other account's `paper-pilot`. Fix the "Pre-test", "Unit test" and similar wording in the same pass. |
| 5 | `assessment-player` | **Paper player built and tested** (83/83): any paper opens in the lesson player, one question per slide. The student view hides answers; the key view uses step-by-step Show steps. "Slides" and "Key slides" pills on the assessment pages. Item format: `PAPER_ITEM_FORMAT.md`. **The four-part lesson (Warm-up, Lesson, Exit ticket, Homework, Option A) exists only as mockups.** | `handoff/assessment-player/STATUS.md` (7 numbered steps and 4 questions for Tim) | Run `aplus_test` in full once (it was cut off). Make questions that fall back to a cut-out fill the slide. Then build the four-part navigation once `warmup-audit` is on main. |
| 6 | `weekly-quiz-pilot` | **Built.** 228 CPV weekly quizzes (162 grade level, one per pacing; 66 intervention), 1,512 questions, keys, Forms data, cut-outs; the quiz checks pass | `handoff/weekly-quiz-pilot/STATUS.md`, `handoff/WEEKLY_QUIZ_PILOT_REPORT.md` | Add the teal "Weekly quiz" strip and the forms-manifest entries. Output the player item format. Re-run the layout check on the first 144 quizzes (their results were lost). Get answers to Tim's 4 questions in STATUS.md. **It adds about 2,450 files.** |
| 7 | `fix-answer-choices` | **Fixes done, final re-render not.** All 24 broken assessment questions are fixed through `lessons/_kit/tests/choice_fixes.py`; checkbox items for "circle all"; mistake notes | `handoff/fix-answer-choices/STATUS.md` | Run `bash handoff/fix-answer-choices/scripts/full.sh` (server on 8984, about 20 minutes). Re-take and check the screenshots. Run `menus_test`. **Merge together with `audit-assessments`:** they share 16 folders, and STATUS.md has the merge plan. Must land before the Google Forms are built. |
| 8 | `cpv-lesson-fixes` | **Part done.** 15 Grade 2 place value lessons fixed (partly worked We Do 1, 3 ★ of one type, picture options, plain English, teacher wording), with before/after screenshots | `handoff/cpv-lesson-fixes/STATUS.md` | Run `menus_test` and `pl1_player_test` on the changed lessons (never run on the final state). Show Tim 2 or 3 before/after pairs. Then the other CPV grades and rungs with the same recipe, using the audit findings. |
| 9 | `audit-reports-4dec` | **Finished reports** (no fixes): `handoff/audits/` | n/a | Use them to drive branch 8 and the strand rollouts. |

## Before merging 1 and 6: the file limit
- Cloudflare stops a deploy at **19,000 files**. The site is about 15,900 today.
- The weekly quizzes add about 2,450 files, and the warm-up papers add more. The other 6 strands will not fit as they are.
- **Propose to Tim, before merging,** a way to stay under the limit. For example:
  - build papers on demand in the player from JSON, and keep only the JSON;
  - keep cut-outs out of the deploy;
  - zip the PDFs per unit.

## Order
1. Merge `fix-answer-choices` together with `audit-assessments`.
2. Merge `answer-boxes-joined`.
3. Finish `cpv-lesson-fixes`, then merge it.
4. Decide on the file limit with Tim.
5. Merge `warmup-audit`, then `weekly-quiz-pilot`, then `preskills-pilot`, then `assessment-player`.
6. Then the bigger jobs: every number answer in a joined box, the four-part lesson, and the Regenerate pilot.
7. Then the rollouts to the other 6 strands.

Log each merge in `handoff/WHO_IS_DOING_WHAT.md`.

---

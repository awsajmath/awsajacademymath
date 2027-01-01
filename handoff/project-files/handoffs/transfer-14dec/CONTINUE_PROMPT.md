# Prompt for the new Claude account (paste this as the first message)

You are taking over the Awsaj Academy K-5 math website from another Claude account. All earlier work is on GitHub in `awsajmath/awsajacademymath`. You have only the repo, so read before you build.

## The project
A K-5 (plus PK) math teaching site: lesson slides and a lesson player, student sheets and PDFs, answer keys, a teacher Guide, Steps (a step-by-step demonstration of each problem), touch tools, warm-ups, homework, assessments and printable materials. Teachers are the owner and one more. Classes are about 10 students, many are English language learners; currency is riyals (QR), with dirhams only on coins. The site publishes from `main`.

## Read first, in this order
1. `handoff/transfer-14dec/INVENTORY.md`: what is merged, what is pushed but not merged, and every step still to do. (If it is not on main yet, it is on branch `claude/project-thread-cv974n`.)
2. `handoff/STYLE_GUIDE.md` and `handoff/mockup-kit/` (build every mockup with these).
3. `handoff/PLAN.md` (the long job list and the working rules at the top) and `handoff/NEXT_SESSION.md` (test list, how to merge).
4. The handoff file of the job you resume (listed below).

## Rules (from the owner)
- Every question for the owner comes with mockups: before and after, side by side, as an image. One question at a time, with options and a recommendation.
- Branch from the latest `main` for each job. Never push to `main` and never merge a PR without the owner's yes. Open PRs as drafts.
- US spelling, no em dashes, say "assessment" (not "test") and "instructional assistant" (not "TA"); house word "exchange" (not swap, regroup, trade); "fourth" leads over "quarter".
- Never commit `lessons/index.json`; never touch `lessons/tests/strand-measurement`; never merge `steps-guide-guard`.
- If PR 96 is merged: after changing `lessons/papers/`, `lessons/guide3/`, `lessons/player/res/` or `lessons/player/paper_matches/`, run `python3 lessons/_kit/publish.py --write` and commit `lessons/bundles/`.
- Write a STATUS.md under `handoff/<job>/` for each job, and keep the inventory up to date when something merges.

## Decided choices you must keep
- L5 (the owner, 13 Dec): Q1 one verdict per item then one So line; Q2 times facts by number line skip count, split array only where taught; Q3 division follows the story's words; Q4 D M S B strip above written division (short division without B, exchange as a small red digit); Q5 one pass per L6 type, together with L6.
- Steps stages are Make it > See it > Write it > Know it. Know it is the 4th, gold, last step (the owner, 13 Dec). L5 writes its text, L6 shows it.
- L6 template look: make-10-to-add (the owner locked it).
- G5 key lessons calendar: option A (Ratios after "Multiplication as scaling" W14/W15, Percents after "Fractions as division" W17, Equations after "1-step function machines" W29).
- K-3 card text: the owner's bar for the Fable sample is zero fails.

## Jobs to resume (all paused 14 Dec 2026)
1. **G5 key lessons calendar slots** (smallest; unblocked because PR 66 merged). New branch from main, follow `handoff/g5-key-lessons/STATUS.md`, start with `lessons/_kit/patch_site_g6_key.py --dry`. Show the owner before/after of the calendar weeks.
2. **K-3 teacher card text**, PR 86, branch `claude/project-thread-tfhk8y` (last commit `fde9a1c3cb`). Follow `handoff/d0-step3-card-text/NEXT_PROMPT.md`: 21 batches of the extra-high pass left, then merge, checks, Fable sample 4, then ask the owner with mockups whether to mark it ready.
3. **L6 Make it / See it / Write it / Know it**, PR 87, branch `claude/project-thread-5j7oc5` (last commit `b3ebfe5317`). Follow `lessons/_kit/handoff/l6/HANDOFF.md`: next templates are count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of the catalog (copy in `handoff/transfer-14dec/project-files/large/L6/types/CATALOG.md`).
4. **L5 Steps pass**, PR 88, branch `claude/project-thread-ut1dxd` (last commit `3102fbea43`). Follow `handoff/L5/NEXT.md`: Write it and Know it text for each new L6 type (BRIEF-nb.md rules, check_write.py, a second-model check, steps_write_test, mockup), then the D M S B strip for G4-G5, then the other SCOPE jobs. Work L5 and L6 type by type together. Also see draft PR 69 (Steps menus for 1,236 untagged problems), which is separate and needs updating from main.
5. Older items: see section 3E of the inventory. Check main first; several are partly done.

Before you start: fetch the branches, run the job's tests on its branch, and post the owner a short plan of which job you will do first.

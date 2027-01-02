# Inventory: Awsaj Academy K-5 math site (handoff, 14 Dec 2026)

The owner stopped all work in the first account on 14 Dec 2026 and moved the project to another Claude account. Every branch below was checked on GitHub at the time of writing: nothing is left unpushed. `main` was at `858680844e`.

Repo: `awsajmath/awsajacademymath`. The site publishes from `main`.

## 1. Done and live (merged to main)

Most recent first. Older merges (PR 1 to 30) are in the GitHub history.

| PR | What | Merged |
|---|---|---|
| 95 | home_test: lesson rows start with the Taught button | 14 Dec |
| 94 | Domain panel: given ticks for strand, Pre, Post and domain exam | 14 Dec |
| 93 | L4 round 3: Regenerate for timetables, circle the time, heavier without a balance, last G5 double bars | 13 Dec |
| 92 | Class Progress page: classes saved in the browser, Progress page, Taught buttons | 13 Dec |
| 91 | Materials line: hand-check problems changed since 11 Dec | 13 Dec |
| 90 | Site style guide and mockup kit (handoff/STYLE_GUIDE.md, handoff/mockup-kit/) | 13 Dec |
| 89 | Short lesson: homework advice, groups, My setup, labeled packet, Extra practice sheet | 13 Dec |
| 85 | Job 3: 5 new tools (Sequence cards, Position scene, Write a number, Expression steps, Roman numerals) and 9 modes. Merged after PR 75, as planned. | 13 Dec |
| 84 | Class echo on the last step of Steps | 13 Dec |
| 83 | New G5 key lessons: percents, ratios, one-step equations | 13 Dec |
| 82 | Steps clarity: titles, big math, So sentence, parts light up | 13 Dec |
| 80 | Print menu: manipulatives from the printable materials library + kit link | 13 Dec |
| 79 | Lesson kit served on the live site (lessons/materials) | 13 Dec |
| 78 | Printable materials 16 and up + print menu switch-over to the library | 13 Dec |
| 77 | Slides / PDF switch moved to the left rail | 13 Dec |
| 76 | Black hover tips, title in gold | 13 Dec |
| 75 | Tools: Next step + Play steps, counting stick one by one, tools shrink with the panel | 13 Dec |
| 74, 33 | L2 + L4 Regenerate rounds 1-2 | 12-13 Dec |
| 73 | Area model division lessons (G4, G5) | 13 Dec |
| 72, 56 | Board fixes, M21 Board on the pen rail + Sides | 12-13 Dec |
| 67, 55 | M15 Where we are slide in every lesson | 12 Dec |
| 66 | L8 build 3: four new lessons + Short lesson in the player; locks the pacing | 13 Dec |
| 60, 37 | Answer boxes: word answers, remainder boxes, 193 wrong boxes fixed | 11 Dec |
| 59, 58, 57, 54, 52 | S2 pictures, PK warm-up letters, realistic builds part 1, currency in riyals, PDF overflow | 11 Dec |
| 51, 34 | Class echo and Tier 2-3 scripts | 11-12 Dec |
| 47, 46 | Centered short problems on PDFs; Stations timer | 13 Dec |
| 44, 43, 41, 39, 38 | M20 Resources button, M18 tool demos A and B, M19 print menu | 11-13 Dec |
| 42, 40, 36 | Printable materials top 15 + lesson kit, Materials line in the Guide, M9 materials lists | 11-13 Dec |
| 35 | M10 3D and 2D shape counting Steps | 11 Dec |
| 31 | Steps: keep every step, hide Steps that don't fit, whole answer, new look (M11, M12) | 13 Dec |
| 30, 29, 28, 27 | K/PK re-print, g4-factors slide 17, Learn picture block, tests | 11 Dec |

## 2. Pushed but not merged (open PRs)

All of these are saved on GitHub. None should be merged without the owner's yes (the owner).

### Active jobs from this project (paused 14 Dec)

| PR | Branch | Last commit | State | Handoff file on the branch |
|---|---|---|---|---|
| 86 K-3 teacher card text (D0 step 3) | `claude/project-thread-tfhk8y` | `fde9a1c3cb` | draft | `handoff/d0-step3-card-text/NEXT_PROMPT.md` |
| 88 L5 Steps pass: Write it and Know it (1,113 problems) | `claude/project-thread-ut1dxd` | `3102fbea43` | draft | `handoff/L5/NEXT.md`, `handoff/L5/DECISIONS.md` |
| 87 L6 Make it, See it, Write it, Know it | `claude/project-thread-5j7oc5` | `b3ebfe5317` | draft, mergeable | `lessons/_kit/handoff/l6/HANDOFF.md` |
| 69 L5 step 1: Steps menus for 1,236 untagged slide problems | `claude/project-thread-8q0x1t` | `ca30ba87d` | draft, 40 commits behind main | PR body |
| 61 Fix Say lines and Steps lines whose numbers don't match | `claude/project-thread-xaqckp` | `5651833ed` | ready, 342 commits behind main | PR body |

PR 88 already contains PR 87's commits up to `040fcc9cb4`. PR 69 is separate from 88.

### From the owner's project (same repo, other Claude project)

| PR | Branch | State |
|---|---|---|
| 96 Free 7,500 files under the Cloudflare limit: one data file per lesson | `claude/project-thread-skce7w` | draft, clean. After it merges, anyone who changes lesson papers, guide3, res or paper_matches must run `python3 lessons/_kit/publish.py --write` and commit `lessons/bundles/`. |
| 81 Rebuild all assessments from the locked pacing (WIP) | `claude/project-thread-edsmga` | draft, has conflicts |

### Old drafts (November and early December; probably stale, check before reusing)

PR 25 (pathways after the strand assessment), 20 (phase 4 lesson tests), 19 (unit tests K-G2), 18 (UI audit), 13 (clip QA), 12 (warm-up answers off the picture), 11 (hundreds bundle), 4 (re-render shard 0). Most target the old `drafts-w09` branch.

### Branch not to merge
`steps-guide-guard`: never merge (decided earlier; it showed answers from another problem).

## 3. Still to do

### A. K-3 teacher card text (PR 86, D0 step 3)
Done: full sweep (10,461 of 12,507 cards changed), answer pass (4,764 cards), reused-card pass (454 per-slide versions); checks match main. Fable samples: 18 fails, then 3, then 5 of 60 (all 5 on question slides).
Left:
1. Run the 21 remaining batches (15, 16, 17 and 20 to 37) of the 38-batch extra-high pass on question-slide cards. The 17 finished batches are in `handoff/d0-step3-card-text/sweep/final/`, not merged yet.
2. Merge all 38 batches plus the 5 sample-3 fixes, rebuild, run the checks.
3. Compare browser test failures with main.
4. Fable sample 4. The owner's bar: no fails.
5. Update NOTE.md and the PR body; tell the L6 job.
6. Ask the owner (one decision card, with mockups) whether to mark PR 86 ready and tell the owner. Nothing has gone to the owner yet.
Scripts in `handoff/d0-step3-card-text/sweep/` use `/tmp/s3` and `/tmp/w`; NEXT_PROMPT.md explains how to restore them.

### B. L5 full Steps pass (PR 88)
Done: Write it data in `lessons/steps-write/<slug>.json` (goal, steps, why, plus say and answer for Know it) for 1,113 problems in 50 lessons: make-10 (70), times tables and arrays (29 lessons K-G3, 652), number bonds (18 lessons K-G2, 391). Opus drafted, Fable checked. probsteps.js reads this data first. Tests pass (probsteps 279/0, probsteps2 74/0, probsteps3 66/0, fractions 9/0, guidefit 140/0, cpa 32/0, steps_write 7825/0).
Decisions the owner made (13 Dec, `handoff/L5/DECISIONS.md`):
- Q1 several answers: one check and one verdict per item, then one So line listing each answer by its sentence; the picture rings each answer.
- Q2 times facts 0-12: number line skip count (one numbered jump per group) on Warm-up and Check facts; split array only in lessons that teach the split.
- Q3 division: follow the story's words ("shared equally into n" deals onto n plates; "n in each" rings groups of n; a bare fact counts up in n).
- Q4 written division: D M S B strip (letter, word, sign) above the method, one move per step; short division uses the strip without B, exchange as a small red digit.
- Q5 K-G3: one pass per L6 type; L6 adds Make it and See it, L5 rewrites Write it, goal and Why on the same problems.
- Know it is the 4th step (gold, last). L5 writes its text, L6 shows it.
Left: (1) remaining L6 types in L6's catalog order, same pipeline: BRIEF-nb.md rules, `check_write.py`, Fable QC, steps_write_test, mockup; (2) Q4 D M S B strip for G4-G5; (3) the rest of the SCOPE.md jobs (untagged problems, generic Why and goal lines, So lines the builder can't handle); (4) the "Step x of N" overlap on multi-part problems; (5) merge only after the owner's yes. 59 card issues for the card sweep are in `handoff/L5/CARD-NOTES.txt`.

### C. L6 Make it, See it, Write it, Know it (PR 87)
Done: slide chips Make it > See it > Write it > Know it, Exit pill, the stage hook in probsteps.js (Make/See before Write; chips in the Steps head so Make it can be skipped), Know it as the gold last step (reads L5's write.say/.answer, falls back to the number sentence in words, shrinks to fit), and 3 type templates checked by Fable: make-10-to-add (the owner locked it as the template look), times-table-array, number-bonds. cpa_test 32/0.
Left: (1) templates for the remaining 75 catalog types, in order: count-sequence, shapes-2d, fraction-of-shape, add-sub-one-place, rounding, time-durations, fraction-of-set, count-money, then the rest of `types/CATALOG.md`. Each needs a Fable check at medium effort, before/after images and a `types/<type>.md` list for L5. (2) G4/G5 rules: place value counters at any size; always Make it for graphs, equations, conversions and angles. (3) Merge PR 87 and L5's branch only with the owner's yes.

### D. G5 key lessons: calendar slots (PR 83 merged)
The three lessons are live but not yet in the calendar. The blocker (PR 66, pacing lock) merged on 13 Dec, so this can start now as a new small PR.
The owner chose option A: each lesson goes right after the lesson it builds on. Ratios after "Multiplication as scaling" (W14/W15), Percents after "Fractions as division" (W17), Equations after "1-step function machines" (W29).
Steps (full detail in `handoff/g5-key-lessons/STATUS.md` on main): run `lessons/_kit/patch_site_g6_key.py --dry` then for real (check the ratio lesson's unit, now "Awsaj supplement lessons"); fill where_we_are (slide 4 Before/Next); `patch_site_lessons.py` for READY links; re-run warm-up papers for the slotted weeks; `build_lesson_res.js` (server on port 8811); add to `home/sequence.json` if it lists lessons.

### E. Older open items from handoff/PLAN.md
Still unchecked there: D0-1b (guide steps guard, never merge steps-guide-guard), D0-2 light-touch wording, S4 area-model layout (approved mockup handoff/mockups/area-model/columns.png), S5 warm-up pictures (option B), S6 (built, waiting for the owner to agree), S7 no tooltips, S8 tool button bar, S17 Steps fixes, S18 standing rule, M2 fact routine, M3 K/PK recheck, M8 Learn slides, M16 money columns, M17 part-whole tool, plus the large jobs. Several are partly done by later PRs (for example M11 by PR 31, M15 by PR 55/67, M19/M20 by PR 39/44, M10 by PR 35): check main before starting. Also: about 136 huge-build steps to reword (list in `handoff/transfer-14dec/project-files/handoffs/very-large-amounts-136.md`), PR 61 needs a rebase onto main.

## 4. Files outside the repo
Copied into `handoff/transfer-14dec/project-files/` (text only, about 450 KB): L5 DECISIONS, SCOPE and scan tools; L5 write-it briefs and notes; L6 SCOPE, G45_SCOPE, types/CATALOG.md and .json, type lists; old handoff notes; currency list; M18 notes; Say-line table; realistic-builds list and rewrite script; G5 screenshot scripts.

Not copied (images and drafts, about 200 MB; they stay in the first account's project folder, and the important ones can be rebuilt from the scripts):
- Before/after mockups: answer-boxes/, currency/, g4-factors-fix/, g5-key-lessons/, job3-pdf-overflow/, job3-tools/ (incl. modes/), m-realistic-builds/, m10/, m15-mockups/, m16-printables/, m18/, mockups/, s11-mockups/, s2-pictures/, say-lines/.
- large/L5/mockups (Q1-Q5 pictures), large/L5/tag, large/L5/fix-fnmachine, large/L5/write-it drafts (final content is in PR 88).
- large/L6/build, large/L6/q, large/L6/types batch mockups and GIFs, L6.zip (52 MB).

# L6 + L5 types 11-20: brief for Tim's other account (19 Dec 2026)

You are continuing L6 and L5 on the Awsaj Academy K-5 math site (GitHub awsajmath/awsajacademymath, owner Tim; ELL and SPED students). Tim's main project builds CATALOG types 1-10 of this phase at the same time as you. You build types 11-20. Work only on your own two branches, listed below, so the two accounts never clash.

## Your 10 types (in this order, from lessons/_kit/handoff/l6/types/CATALOG.md)
| # | id | approx. problems |
|---|---|---|
| 11 | compare-small | 213 |
| 12 | equal-groups | 207 |
| 13 | add-sub-2-digit-no-exchange | 195 |
| 14 | measure-calculation | 185 |
| 15 | equivalent-fractions | 183 |
| 16 | column-subtract | 179 |
| 17 | add-2-digit-exchange | 172 |
| 18 | multiply-by-1-digit | 170 |
| 19 | subtract-2-digit-exchange | 168 |
| 20 | position-direction | 166 |

The main project does types 1-10 (do NOT build these): money-calculation, coordinates, add-sub-fractions, read-scales, bar-model-word-problem, missing-angles, measure-length, shapes-3d, pictogram-tally, identify-angles. The D M S B strip is also the main project's job.

## Your branches (made for you from the main project's L6 head)
- L6: `claude/l6-types-11-20` (your cpa_types.js blocks, lessons/_kit/handoff/l6/types/<type>.md, your STATUS rows).
- L5: `claude/l5-types-11-20` (your lessons/steps-write/** entries, your handoff/L5 notes). Merge your L6 branch into it before each L5 pass.
- Before each type: `git fetch origin main` and merge main into both branches. Never push to or merge into main. Never push to the main project's branches (`claude/project-thread-5j7oc5`, `claude/project-thread-ut1dxd`).

## How to avoid clashing with the main project
1. **cpa_types.js:** near the end (just above `/* ---- API */`) are two marker lines. Put every new `T.push` block of yours just ABOVE the line `/* ==== TYPES 11-20 ... ==== */` and BELOW the line `/* ==== TYPES 1-10 ... ==== */`. Never edit any block above the TYPES 1-10 line, and never edit the two marker lines. Templates run in file order, so types 1-10 get first pick.
2. **Claim only clean fits** for your own type. If a problem clearly belongs to one of types 1-10 (money, coordinates, fractions add/sub, scales, bar model word problems, angles, length, 3D shapes, pictograms/tallies), decline it even if your regex matches.
3. **steps-write:** one JSON file per lesson is shared. Add keys only for problems your templates claim; never change another type's entries. When you merge main and a lesson file conflicts, it is always "both added keys": merge by key (union of both sides; keep main's text for any key both sides changed).
4. **Shared docs:** add your own sections at the END of lessons/_kit/handoff/l6/STATUS.md and handoff/L5/STATUS.md, headed "(other account)". Don't rewrite earlier sections.
5. When a group is ready, Tim merges it. Whichever account goes live second merges main first, re-dumps all 19,798 problems and checks that no problem changed type except the ones it claims.

## Read first
1. handoff/L6-L5/RESTART_PROMPT.md (decisions, rules, pipeline, tests; all of it applies to you except the type list and branches).
2. handoff/L6-L5/TEAM_RULES.md (rules every helper agent gets; replace its worktree paths and branch names with yours).
3. lessons/_kit/handoff/l6/STATUS.md, lessons/_kit/handoff/l6/HANDOFF.md, a few done types in lessons/_kit/handoff/l6/types/ (make-10-to-add is the look; divide-by-1-digit and perimeter are good recent examples).
4. handoff/L5/STATUS.md (end sections), handoff/L5/DECISIONS.md, handoff/L5/WRITE_IT.md.
5. handoff/STYLE_GUIDE.md and handoff/mockup-kit/ (every mockup shown to Tim uses the site's style).
6. lessons/_kit/handoff/l6/scripts/tools/README.md (dump.js, render.js, chain.py, cw.py). Install once: `cd lessons/_kit/handoff/l6/scripts/tools && npm install` (never commit node_modules or package-lock.json).

## Pipeline per type
1. **L6 build (Opus helper, medium effort):** a new `T.push` block in your slot. Dump every grade one at a time (`node --max-old-space-size=7000 dump.js REPO '^g3-' OUT.json`), diff all 19,798 problems against a fresh "before" dump: only untyped problems may change. Render about 20 before/after mockups with render.js into your own project files folder. Write types/<type>.md and a STATUS row.
2. **Fable design check** (read-only report).
3. **L6 fixes**, re-dump, re-diff.
4. **L5 Write it (Opus helper, medium):** merge L6 into L5; write {goal, steps, why, say, answer} for every claimed problem in lessons/steps-write/<slug>.json (1-space JSON indent, UTF-8, no ASCII escapes), following the L6 steps and the card. Check with chain.py (4 known false positives in g1-fact-families-addition-and-subtraction-bonds-within-20), handoff/L5/check_write.py, a JSON parse, and `python3 lessons/_kit/publish.py --check`.
5. **Fable spot-check**, fixes, push both branches. Report both head commits and say whether anything is unpushed.
6. **Go-live:** Tim runs `node handoff/L6-L5/run_browser_tests.js` on your test commit and merges only on his yes.
Effort: start helpers at medium; step up to high or extra high only for a type whose quality falls short; never max.

## Tim's rules (all apply)
- Never push to or merge into main without Tim's yes.
- Questions to Tim come one at a time, as option cards with a recommendation, each with before/after mockups side by side in the site's style.
- Student-friendly and uncluttered: large visuals, short plain words, one idea per step, mathematically correct. Big blue circled problem numbers.
- US spelling, no em dashes. Say "exchange", never swap, regroup, trade, borrow or carry.
- No rhymes or jingles. Class echo: plain, at most 7 words a chunk.
- Never give the answer before the last step. Only the last step starts with "So".
- Currency is Qatari riyals: "riyals" in story text, "QR" only beside prices; dirhams (dh) are hundredths. Grade placement follows CCSS.
- Stages: Make it > See it > Write it > Know it (Know it gold, last). K-3 always get Make it. G4-G5 use place value counters at any size. Quick facts get See it + Write it only.
- No student or class data on the site. No pig-related words. Never guess a pronoun from a name. After every main merge, check no Write it entry uses a story name that is no longer on its card.
- Stay under the limits: 1 GB GitHub Pages and 19,000 Cloudflare files; warn Tim at 900 MB (`publish.py --check`).
- Do not touch: tk.js, tk.css, aplus.js, tips, assessments, pacing, short.js, Class Progress, Number Fluency/Fast facts, lessons/tests/strand-measurement, the steps-guide-guard branch (never merge it), lessons/player/probsteps.js (main project owns it in this phase). Never commit lessons/index.json, node_modules, package-lock.json or QA screenshots.
- Ask Tim for your budget before starting.

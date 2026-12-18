# Duet prompt: L6 + L5 Steps type passes (Awsaj Academy K-5 math)

Paste everything below the line into Claude Duet.

---

You are taking over L6 and L5 on the Awsaj Academy K-5 math website (GitHub repo awsajmath/awsajacademymath). The site is for ELL and SPED students. Tim owns the project. The work was paused on 18 Dec 2026 at about 05:25 UTC. Everything is pushed.

## Budget
You have **500 USD of credit** for L5 + L6. Before you start, plan the remaining types so the work fits that budget, doing the most used types first. Report how much you have spent at each go-live, and stop to ask Tim before you go over.

The last run's cost, as a guide: one type took about 45 to 60 minutes of Opus agent time for L6 and 45 to 60 minutes for L5. The review checks were short.

## What L6 and L5 are
Each problem's "Show me" Steps run in 4 stages:
1. Make it (hands-on, gold-green chip)
2. See it (its own SVG picture)
3. Write it (the number steps)
4. Know it (gold, last: a Class echo plus the answer sentence)

- **L6** (draft PR 87, branch `claude/project-thread-5j7oc5`, head **43e76d0c3e**): one type template per problem type in `lessons/player/cpa_types.js`. Each template gives Make it and See it for every problem of its type.
- **L5** (draft PR 88, branch `claude/project-thread-ut1dxd`, head **ef8e6788de**): Write it text in `lessons/steps-write/<slug>.json` ({goal, steps, why, say, answer}). Know it reads `say` and `answer`. The L5 branch merges the L6 branch before each type. It does not yet have L6 commit 43e76d0c3e (number-line-position).

## Read first (in the repo)
1. `handoff/L6-L5/RESTART_PROMPT.md`. It covers the method for one type, the DECIDED list and the RULES. Its "Done" table is out of date; use the table below instead.
2. `lessons/_kit/handoff/l6/STATUS.md` (L6 branch): the notes on each type and each design check, the counts, and the test notes.
3. `handoff/L5/STATUS.md` (L5 branch): what is done, "Found along the way", and Next.
4. `handoff/L5/DECISIONS.md`, `WRITE_IT.md`, `BRIEF-nb.md`, `BRIEF-know.md`, and the newest per-type briefs in `handoff/L5/briefs/`: count-money, powers-of-10, fraction-of-set, time-durations, rounding.
5. `handoff/STYLE_GUIDE.md`, `lessons/_kit/handoff/l6/HANDOFF.md`, `lessons/_kit/handoff/l6/types/CATALOG.md` (78 types) and `lessons/_kit/handoff/l6/scripts/tools/README.md`. The tools are dump.js, render.js, cw.py and chain.py; run `npm install` in that folder.

## Done (L6 problems typed / L5 entries)
| type | L6 | L5 |
|---|---|---|
| make-10-to-add, number-bonds, times-table-array | earlier | earlier |
| count-sequence, shapes-2d, fraction-of-shape | 14 Dec | 14 Dec |
| add-sub-one-place | 277, review fixes in | 347, review fixes in |
| quick-fact | 403, review fixes in | 368 |
| rounding | 323, review fixes in | 267, review fixes in |
| time-durations | 187, review fixes in | 308 |
| fraction-of-set | 293, review fixes in | 313 (82 changed to 10% parts) |
| count-money | 225 (incl. conversions) | 285 + 5 |
| powers-of-10 | 142 (incl. missing numbers) | 258 |
| number-line-position | 207 | **not done** |

Last full dump counts: times-table-array 1514, quick-fact 403, shapes-2d 350, rounding 323, fraction-of-set 293, count-sequence 278, add-sub-one-place 277, fraction-of-shape 275, count-money 225, number-line-position 207, time-durations 187, powers-of-10 142, number-bonds 121, make-10-to-add 45.

## Do first
1. Fetch. Merge the latest main into both branches, then merge L6 into L5. Stop and report any conflict you can't settle safely.
2. **Finish the open review fixes** (from the design check on 18 Dec; full details below):
   - count-money, 7 faults
   - powers-of-10, 7 faults plus the G1-G2 gate
3. Run design checks (none done yet) on:
   - number-line-position
   - the count-money conversions and the powers-of-10 missing-number kind
4. L5 Write it for number-line-position.
5. Then continue with the remaining types, most used first (catalog estimates):
   count-objects 377, factors-multiples-primes 368, convert-units 366, compare-measures 359, tens-ones 350, fraction-decimal-percent 350, compare-multi-digit 346, place-value-3-4-digit 331, divide-by-1-digit 331, perimeter 317, area-rectangles 295, decimal-place-value 290, tell-time 288, money-calculation 277, coordinates 276, add-sub-fractions 274, read-scales 266, bar-model-word-problem 261, missing-angles 234, measure-length 225, shapes-3d 224, pictogram-tally 223, identify-angles 214, compare-small 213, equal-groups 207, add-sub-2-digit-no-exchange 195, measure-calculation 185, equivalent-fractions 183, column-subtract 179, add-2-digit-exchange 172, multiply-by-1-digit 170, subtract-2-digit-exchange 168, position-direction 166, compare-fractions 165, ratio-proportion 162, add-sub-mixed 162, column-add 159, place-value-large 156, doubles-halves 154, teen-numbers 151, add-sub-decimals 151, share-group-divide 149, equation-balance 145, mixed-improper 144, expressions-order-ops 143, shape-patterns 138, add-within-20 138, fraction-number-line 136, function-machine-rule 135, negative-numbers 131, fraction-times-whole 116, volume 115, multiply-by-2-digit 105, subtract-within-20 97, mult-div-decimals 96, symmetry 93, tables-data 92, bar-chart 89, line-graph 81, times-as-many 77, divide-fractions 71, roman-numerals 57, pie-chart 47, measure-angles 37.
6. After all the types, build the D M S B strip (Divide, Multiply, Subtract, Bring down) above written division in G4-G5. Do not put it on area model division.

## Pipeline per type (what worked on 17-18 Dec)
Agents run at medium effort. Step up to high or extra high only if quality falls short. Never use max.
1. **L6 builder (Opus):**
   - Add the template to cpa_types.js.
   - Compare full dumps before and after, problem by problem. No problem may change type from another template.
   - Render about 20 before/after mockups and read them yourself.
   - Write `types/<type>.md` and the STATUS row.
   - Commit and push.
2. **Design check (Fable, read-only):** read every mockup and the code. Look for wrong math, answers given away, ELL/SPED wording, small, overlapping or cut-off pictures, mismatches with the lesson cards, and problems typed wrong or missed. The checks always found real faults, so do not skip this.
3. **L6 builder applies the fixes,** re-renders the mockups and confirms. This can be done in the same agent run as building the next type.
4. **L5 writer (Opus):**
   - Merge L6 into L5.
   - The problem list is the L6 list plus the non-quick problems of the type's core lessons.
   - Write a brief in `handoff/L5/briefs/<type>-BRIEF.md`.
   - Draft the entries. A script for the regular forms plus hand-writing for the rest works well.
   - Run check_write.py, cw.py and chain.py.
   - Self-QC every entry against its key.
   - Merge into steps-write without key clashes. Keep card or key faults as a "note" and in "Found along the way".
   - Run the tests, then commit and push.
5. **Fable spot-check** of about 50 L5 entries, then apply the fixes.

## Practical notes
- Run L6 and L5 in **separate worktrees**. Serve each on its own port, for example 8991 for L6 and 8992 for L5.
- Memory is tight. Run the full dump grade by grade, not all at once.
- Chromium and Playwright work. To screenshot the real player, load `?layout=aplus&bar=simple`.
- **Tests** are in `lessons/_kit/handoff/team/tests/`: cpa_test, probsteps, probsteps2, probsteps3, probsteps_guidefit, probsteps_fractions, rounding_steps, plus `lessons/tests/steps_write_test.js`.
  - Expected passes: cpa 32/32, probsteps 279/279, guidefit 140/140, fractions 9/9.
  - Known failures that were already there: on the L5 branch, probsteps 277/3, probsteps2 72/2, probsteps3 63/1; rounding_steps 301/10 to 304/311 (G3 paper, G4 assessment key, G4 one-number view); inverse 89/100; menus 76/85.
  - When a test pinned engine-built steps and a problem now opens from Write it, pin the exact new text. Do not loosen the check.
- **File ownership:** L5 owns probsteps.js and L6 owns cpa_types.js and cpa.js. Don't edit the other side's file in parallel.
- **Bundles:** main's `lessons/bundles` and `lessons/styles` are already out of date in `publish.py --check`. Run `python3 lessons/_kit/publish.py --write` and commit them only when lesson data that is bundled changes. steps-write is not bundled.
- **Untagged problems:** about 30 problems have entries but no Steps button yet (they wait on PR 69 tagging). They are listed in L5 STATUS.

## Open review fixes (do these first)
**count-money:**
1. "Use 3 coins" problems (g1-make-a-pound youdo-6, g3-pounds-tens-ones youdo-7): replace step 4 with "Count your coins. Too few? Exchange one coin for two smaller coins that make the same." For coins-only totals over 50 dh, step 2 is "Start with the biggest coin."
2. "Circle coins" problems (g1-choose-notes-and-coins exit-0, g2-pounds-and-pence wedo-3): use the card's own coins (cmFromPic), with step 1 "Look at the coins on the card. Take the same play coins."
3. g1-count-money-notes-and-coins ido-1: Make it step 5 is "Do the coins make 100 dh? Exchange 100 dh for a QR 1 note." See it step 2 is "100 dh is QR 1. Add it to the riyals."
4. cmRow and cmBar: at most 6 items per row (`W = per*gx + 60`), so the tilted note doesn't touch the edge and the labels stay readable.
5. Use a non-breaking space in cmLab, fmtDh and cmWord, so "QR 1" and "35 dh" never split across lines.
6. In g1-make-the-same-amount wedo-1, the tick label "QR 0" becomes "0".
7. g3-write-money-using-decimals youdo-5 gets a first step: "QR 6.46 is QR 6 and 46 dh."

Also from L5:
- The money regex skips a QR that comes before "and N dh" (g3-count-beyond-1 warm-2, g3-multiply-by-100 warm-2).
- The QR 1 note is missing in g3-equivalent-fractions-on-a-number-line warm-1.
- g3-write-money-using-decimals ido-0, wedo-0 and youdo-0 draw notes only, with no coins.

**powers-of-10:**
1. **This one leads to a wrong answer.** In ÷ problems that end in zeros (39,000 ÷ 100, 7,000 ÷ 100, 7,200 ÷ 10), the zeros that land at the ones place or above must move too. Also add "Write 0 in each empty place up to the ones."
2. Match the cards:
   - g3-divide-by-10 ido-0 counts tens: "Exchange each 100 for ten 10s. Count the tens."
   - g3-multiply-by-100 ido-0 counts the hundreds.
   - g3-divide-a-1-digit-number-by-10 ido-1 uses rows of ten 0.1.
   - g5 ido-0 uses the Gattegno chart.
   - Either branch on these phrasings or leave these problems out.
3. Multi-fact charts take their column range over all the facts.
4. The "2 places" label must not sit on the next step's text (H +18, or put it above the arc).
5. The "× 1,000" label is clipped. Counter labels need r 20, a minimum font of 11, and anchor W−24.
6. Charts with 2-3 columns get wider columns: `CW = max(108, min(170, 560/cols))`.
7. Split the Make it and See it steps to one idea each ("Write 32." / "Divide by 100. Each digit moves 2 places to the right.").
8. G1-G2: no place value counter shift chart. Use base ten (rods, flats) or leave them untyped. Only 2 rows are affected.

## Decisions taken on 17-18 Dec (keep them)
- Quick facts: start at the bigger number, unless the card names a start or "fill the first frame". The word is "bigger".
- Percents of an amount follow the cards: 10 parts of 10%, halves for 50%, quarters for 25% and 75%.
- Rounding Make it: a paper strip folded at halfway, in all grades (G4-G5 too, with "each mark is 1,000").
- One-line fraction facts in other units' Warm-ups keep their one-step bar.
- count-money includes conversions. powers-of-10 includes missing numbers. The G5 exponent lessons are untyped.
- number-line-position uses full mode in K-G3 (a change in cpa.js `pre()`).

## Questions to bring to Tim (one at a time, as a card with before/after mockups and a recommendation)
1. The Rounding mountain run (M14) still says a rhyme ("5 or more? Raise the score!"). Tim reversed rhymes on 11 Dec. Should it go?
2. Calendar and timetable problems, and 2-step fraction stories, are untyped. Should they get their own pass, or go to bar-model-word-problem?
3. g4-round-to-check-answers wedo-1: the card shows 30,000 + 7,000. The entry rounds both to the nearest 1,000 (31,000 + 7,000). Should the card change?
4. Missing-number wording: "Use the inverse: 140 ÷ 10" (L5) or "Undo × 10 with ÷ 10" (L6)?
5. About 115 core number-line problems (claims, circles, "closer to") are untyped. Leave them, or add a later kind?

## DECIDED (do not reopen)
- The stages are Make it > See it > Write it > Know it. Know it is gold and last.
- The L6 look is make-10-to-add.
- L5 Q1: one verdict per item, then one So line.
- L5 Q2: times facts by number line skip count, with a split array only where it was taught.
- L5 Q3: division follows the story's words (share = deal onto plates; "n fit in a box" = ring groups of n; bare fact = count up).
- K-3 always gets Make it. G4-G5 use place value counters at any size, and always Make it for graphs, equations, conversions and angles. Quick facts get See it + Write it only.
- Ship by problem type group: each group gets all 4 stages, then goes live only after Tim's yes, before the next group.
- Static only. Animation comes later, after all the static work, with a shared motion kit and one sample gif with its measured cost first.

## RULES
- Never push to or merge into main without Tim's yes. Work on the two branches, starting from the latest main, and pull main before each job.
- Any question to Tim (or Ana): before/after mockups side by side in the site's style (`handoff/STYLE_GUIDE.md`), one question at a time, as options with a recommendation. Show mockups before any question about building something new.
- Student-friendly and uncluttered: large visuals, short plain words, one idea per step, mathematically correct. Problems use big blue circled numbers.
- US spelling, no em dashes. Say "exchange", never swap, regroup, trade, borrow or carry.
- Class echo: plain, max 7 words a chunk, no rhymes or jingles.
- Currency is Qatari riyals: "riyals" in story text, "QR" only beside prices. Dirhams (dh) are hundredths. Grade placement follows CCSS.
- No student or class data on the site.
- Never give the answer before the last step. Only the last step starts with "So".
- **Do not touch:** tk.js, tk.css, aplus.js, tips, assessments, pacing, short.js, Class Progress, Number Fluency/Fast facts, lessons/tests/strand-measurement, and the steps-guide-guard branch (never merge it). Never commit lessons/index.json, node_modules, package-lock.json or QA screenshots.
- Push each type as soon as it is checked. In every report give both branch head commits and say whether anything is unpushed. Keep both STATUS.md files current.

## Mockups so far
Before/after PNGs for every type are in Tim's Awsaj Math project files under `wrm-l6-l5/mockups/<type>/`, and the first 3 sample sheets are in `l5-l6-samples/`. If Duet can't reach those files, regenerate the mockups with render.js.

Start by merging main into both branches, running the tests, and posting a short plan with the budget split.

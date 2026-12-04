# cpv-lesson-fixes: status (stopped 4 Dec by Tim's handoff)

The helper was stopped mid-run, before it could write this file; the first account wrote it from the branch history. All work is committed and pushed. Nothing went to main.

## Goal
Fix the Counting and Place Value (CPV) lessons to Tim's decisions (`SPED_ELL_DECISIONS.md` 6 to 16, `DESIGN_RULES.md`):
- plain-English word problems;
- a partly worked "We do" (We Do 1 has the first step done);
- at least 3 of one problem type in a row (marked ★);
- picture options from the start;
- teacher wording gaps filled;
- "TA" changed to "instructional assistant".

## Done: 15 Grade 2 place value lessons
Before and after screenshots of the slides and sheet are in `handoff/cpv-lesson-fixes/<lesson>/`:
- g2-represent-numbers-to-100
- g2-partition-numbers-to-100
- g2-number-line-to-100
- g2-hundreds
- g2-hundreds-tens-and-ones
- g2-count-in-50s
- g2-represent-numbers-to-1000
- g2-read-and-write-numbers-to-1000-in-words-numerals-and-expanded-form
- g2-partition-numbers-to-1000
- g2-flexible-partitioning-of-numbers-to-1000
- g2-find-1-10-or-100-more-or-less
- g2-compare-numbers-to-1000
- g2-order-numbers-to-1000
- g2-number-line-to-1000
- g2-estimate-on-a-number-line-to-1000

**Also on the branch:**
- `add_problem` and `move` keep the No-writing answer keys right.
- The slide notes read the renamed "Tier 2-3 access" label again; it had been lost on re-render since 29 Nov.
- A name was changed in one guide (Ron to Rami).

The diff from main: 190 files changed.

## Not done
1. **Tests were never run on the final state.** Serve the repo and run `menus_test.js` and `pl1_player_test.js` on the changed lessons. Main already has about 13 "tool feedback" failures in pl1; compare against main. Look at the after screenshots against DESIGN_RULES.
2. **The other CPV lessons:** PK4, K, G1, G3, G4 and G5, plus the rung lessons. Use the same recipe as the G2 commits.
3. **Coordinate with the audit findings** on `audit-reports-4dec` (`handoff/audits/`) and with the `warmup-audit` pilot, which will pull each lesson's exit-ticket items.
4. **The answer boxes** in these lessons are still the old style until the "every number answer in a joined box" job lands.

## Questions for Tim
- Look at 2 or 3 before/after pairs, for example g2-hundreds and g2-compare-numbers-to-1000, before rolling out.

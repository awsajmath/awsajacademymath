# Steps coverage count (Job 3)

## Tim's decisions, 8 Dec 2026, that touch this count

- The K-3 Steps become one problem script inside L6: the new Build (concrete) and See (visual) steps, lifted from the Concrete/visual card text, go in front of the existing steps, between the "We find" goal line and the Why. When the class or unit has Concrete off, the Build step moves to a support pill on the problem.
- Place value Steps use the word "exchange" (not swap, regroup or trade).
- The questions at the end of this report (Why as its own step, goal line form, fixing the two bugs first, worked-example runs, authored Why) are still open.

Report only. Nothing in the site was changed.

## The target look

Tim's model picture (handoff/steps-style/model-we-find-why.png) shows one Steps run for 1/3 + 1/6:

- A blue goal line at the top: "We find: 1/3 + 1/6", with the fractions stacked.
- Four short numbered steps, one action each ("Look at the denominators: 3 and 6.", "Split each third into 2 sixths.", "Write 1/3 = 2/6.", "Add the sixths: 2/6 + 1/6 = 3/6.").
- A last numbered step (5) on a gold band: a "Why?" pill and one sentence, "Point to the 2 sixths in 1 third."

## What the code does today

The Steps button and its run come from lessons/player/probsteps.js (batch 3, merged on main). A problem gets steps from, in order: the Regenerate engine rebuilding this exact problem, a matching warm-up or homework paper item, the guide's "How to do it" list, the problem itself (only number sequences and base-ten counting), and last a "Worked example like this one" (another problem of the same type).

- **Goal line:** `goalOf()` puts a goal line on every run. It uses the problem's own question ("We find: how many tally marks?"), its equation ("We find: 7 + 9 = ?"), "We decide: ..." for yes/no, true/false and <, > or =, or its first instruction ("We circle the longer pencil."). When none of these fit it writes "We find the missing number." or "We find the answer." A worked example always gets "We look at a worked example."
- **Why line:** `whyOf()` puts a "Why? Point to ..." pill on the last step of every run, chosen by the picture kind (for example "the 10 we made", "the ten we exchanged", "one group of 5"). The generic fallbacks are "the part of the picture that shows it" and "the step that found the answer". The Why also becomes the last step's ASK in the Guide. When the last step has no room, the pill is hidden (it still shows in the Guide).
- **Stacked fractions:** `stackFr()` stacks every a/b in the goal, steps and Why. In fraction lessons, "1 over 4" is rewritten as 1/4.
- **Differences from the model picture:** the Why is a pill inside the last step, not its own numbered step. The last step also gets a "So ..." line ("So 7 + 9 = 16."), which the model does not have (screenshots: handoff/steps-audit/shots/batch3/after-within-20-step3.png, after-tally-step4.png).

So today, every problem that has Steps also has a goal line and a Why. The real question is how good they are. That is what the tables below count.

## Coverage by grade (all 935 lessons)

How counted: a Python re-implementation of probsteps.js (where problems sit on the page, guide steps, paper match, engine match, own sequences and base-ten), plus the real `invertIn()` run in node against the Regenerate engine, to split engine problems into "own steps" and "worked example". Check: on the audit's 161-lesson sample my script finds the same 3,729 problems and 196 of the audit's 197 no-Steps problems. The one difference is a G2 word problem whose guide steps were added after the audit. **Sure** for the Steps and goal counts.

| Grade | Lessons | Problems | With Steps | Own steps (this problem) | Worked example only | No Steps |
|---|---|---|---|---|---|---|
| K | 119 | 2,773 | 2,669 | 2,616 | 53 | 104 |
| G1 | 128 | 3,013 | 2,884 | 2,820 | 64 | 129 |
| G2 | 149 | 3,510 | 3,279 | 3,182 | 97 | 231 |
| G3 | 144 | 3,416 | 3,216 | 3,179 | 37 | 200 |
| PK | 110 | 2,002 | 1,995 | 1,993 | 2 | 7 |
| G4 | 150 | 3,585 | 3,243 | 3,043 | 200 | 342 |
| G5 | 135 | 3,212 | 2,953 | 2,878 | 75 | 259 |
| **All** | **935** | **21,511** | **20,239 (94%)** | **19,711** | **528** | **1,272 (6%)** |

"No Steps" includes 17 problems with a Steps button whose engine fails to build anything (unsure; seen only in node). Almost all steps come from the guide's "How to do it" (in the audit sample, 2,650 of 2,808 runs). The engine rebuilds only 32 of the 577 problems that have no other source; the other 528 get a worked example.

### Goal line ("We find") by grade, problems with their own steps

| Grade | "We find:" + question or equation | "We decide:" | "We + instruction" | Generic ("the missing number", "the answer") |
|---|---|---|---|---|
| K | 772 (30%) | 297 | 1,162 | 385 (15%) |
| G1 | 1,054 (37%) | 266 | 1,085 | 415 (15%) |
| G2 | 1,310 (41%) | 281 | 1,017 | 574 (18%) |
| G3 | 1,209 (38%) | 254 | 1,030 | 686 (22%) |
| PK | 303 | 26 | 1,557 | 107 |
| G4 | 1,082 | 289 | 1,098 | 574 |
| G5 | 945 | 256 | 1,008 | 669 |

The 528 worked examples add "We look at a worked example." Only the first column matches the model's "We find:" form exactly. The "instruction" goals read like "We circle the longer pencil." They name the task but not what we find.

### Why line by grade (estimate, unsure)

The Why text depends on the picture kind, which only a browser can build. I took the picture kind of each sample problem from hits.csv (2,808 sample runs with a known kind) and grouped the Why text the code gives that kind:

- **A, names the method:** "the 10 we made", "the ten we exchanged", "one jump of 5", "one group", "one row", "the halfway number", "the hour hand".
- **B, a fixed phrase that often does not fit:** "the tens" on every place value or base-ten run (also for hundreds), "one group" on counter runs, "the right answer" on choice runs, "the last one we counted".
- **C, generic:** "the part of the picture that shows it", "the step that found the answer".
- **X:** a worked example's Why, which is about another problem.

| Grade | A method | B fixed | C generic | X example |
|---|---|---|---|---|
| K | 42% | 14% | 41% | 3% |
| G1 | 51% | 20% | 29% | 1% |
| G2 | 51% | 22% | 24% | 3% |
| G3 | 40% | 26% | 32% | 2% |
| PK | 6% | 6% | 88% | 1% |
| G4 | 47% | 28% | 20% | 5% |
| G5 | 42% | 33% | 24% | 2% |

Problems with both a goal in their own words and a type A Why (rough, unsure): K about 940, G1 about 1,230, G2 about 1,330, G3 about 1,000. That is about a third of K-G3 problems close to the model picture.

## Compared with the steps audit

| Measure | Audit (161 lessons, 3,729 problems) | Today, same 161 lessons | Today, all 935 lessons |
|---|---|---|---|
| No Steps | 197 | 196 | 1,272 (5.9%) |
| Runs with a goal line | 3,532 (batch 3) | same | 20,239 (all runs) |
| Runs with a Why pill | 0 in batch 2, all in batch 3 | same | 20,239 (all runs) |
| Last step in a form the "So ..." line cannot handle | 1,045 (batch 3; 1,048 in batch 2) | not re-run (needs a browser) | about 6,000 if the sample rate (30%) holds (unsure) |

What changed since:
- Batch 3 made the goal line and Why pill house style on every run, so "has a We find and a Why" is now 100% of runs. The gap is quality, not presence.
- The G2 word-problem rewrite (commit 0290707fa) added an authored "Why? Point to ..." as the last guide step in 88 G2 problems (for example Solve two-step word problems identifying both operations, lessons/g2-solve-two-step-word-problems-identifying-both-operations, You Do 3: "Why? Point to Kim's longer bar."). The code then adds its own Why pill too, so these runs may show two Why lines (unsure, not seen in a browser).
- lessons/player/probsteps_report.py no longer runs: it stops with KeyError 'warm' because regen_matches.json now has warm-up matches. handoff/player-requests/probsteps_missing.md is out of date (2,225 missing; today 1,272).

## Two bugs found while counting

1. **Guide steps the parser misses (342 problems with no Steps, K 33, G1 47, G2 49, G3 48).** The guide has numbered steps in one paragraph, but a step ends in a number ("... 5 − 0 = 5. 2. Tens: ..."). The parser in `guideSteps()` uses the space before "2." for the "5." and loses step 2. Example: Add and subtract 10s (lessons/g1-add-and-subtract-10s, You Do 1). A small parser fix would give these problems Steps with no new writing.
2. **A number dropped from the problem's words (about 2,564 problems, unsure).** `textOf()` removes "list numbers" such as "1.", so "Find 10 less and 10 more than 45." becomes "... more than" in the Steps problem line and the goal (10 more, 10 less, lessons/g1-10-more-10-less, I Do 2). It also blocks engine and paper matches. 222 of the no-Steps problems are affected. The count is every 1-2 digit number followed by ". ", so a few may be real list numbers.

## Kinds of problems with no Steps

Grouped by keywords in the problem's words (first match wins, so groups are rough). "Parser miss" means numbered guide steps exist (bug 1).

| Kind | All grades | K-G3 | Parser miss (all) | Example (K-G3) |
|---|---|---|---|---|
| Calculation: equation, missing number, word problem | 317 | 120 | 72 | Efficient multiplication (lessons/g3-efficient-multiplication, Check 7) "2 × □ = 8"; Add and subtract 10s (lessons/g1-add-and-subtract-10s, You Do 1) |
| Reasoning: true/false, yes/no, "Is ... correct?", explain | 170 | 83 | 54 | Count in 10s (lessons/k-count-in-10s, Extra Practice 5) "Will Sam say 26?"; Count faces on 3D shapes (lessons/g1-count-faces-on-3d-shapes, We Do 1) |
| Shape properties, drawing, perimeter on a shape | 162 | 110 | 36 | Count edges on 3D shapes (lessons/g1-count-edges-on-3d-shapes, Extra Practice 1); What is perimeter? (lessons/g2-what-is-perimeter, We Do 2) |
| Fractions of a shape or amount, part-whole | 130 | 74 | 29 | Reasoning with fractions of an amount (lessons/g2-reasoning-with-fractions-of-an-amount, Check 6); Convert improper fractions to mixed numbers (lessons/g3-convert-improper-fractions-to-mixed-numbers, Check 7) |
| Place value: tens and ones, digits, number line | 107 | 63 | 38 | Compare numbers (lessons/g1-compare-numbers, Check 5) "45 = □ tens □ ones"; Add two numbers (across a 100) (lessons/g2-add-two-numbers-across-a-100, Check 6) |
| Sort, match, order, compare | 66 | 40 | 24 | Introduce parts and wholes (lessons/k-introduce-parts-and-wholes, We Do 3) "Sort: fruit and not fruit." |
| Picture or open task, no numbers in the words | 57 | 32 | 23 | Doubling and halving (lessons/g2-doubling-and-halving, We Do 4) "Which picture shows doubling?" |
| Count objects in a picture | 55 | 35 | 9 | Tens to 100 (lessons/k-tens-to-100, I Do 1) "Count the straws."; Odd and even numbers (lessons/g2-odd-and-even-numbers, Check 7) |
| Measurement: reading scales and rulers | 54 | 39 | 9 | Measure length in centimetres (lessons/k-measure-length-in-centimetres, Exit 1); Measure in meters and centimeters (lessons/g2-measure-in-metres-and-centimetres, Exit 1) |
| Money and coins | 29 | 22 | 6 | Count in coins (dirhams) (lessons/k-count-in-coins, Extra Practice 4); Multiply by 4 (lessons/g2-multiply-by-4, We Do 3) |
| Patterns and skip counting | 26 | 17 | 7 | Count in 3s (lessons/g1-count-in-3s, You Do 1) "Count the counters in 3s."; Count beyond 1 (lessons/g3-count-beyond-1, Exit 1) |
| Data: tables and charts | 21 | 4 | 7 | Tens to 100 (lessons/k-tens-to-100, Extra Practice 7) "Complete the table." |
| "Time" words (mostly false matches) | 61 | 17 | 28 | No K-G3 clock-reading problem lacks Steps |

## Kinds of problems with a weak Why or the wrong model

Every run has a Why, but these kinds get type B, C or X (sample counts from hits.csv, batch 3):

- **Pictures with no model of their own (845 sample runs, "the part of the picture that shows it"):** shapes, choosing an object, measuring with a ruler. Example: Doubles (lessons/k-doubles, Warm-up 2) "Circle the square."; Measure in centimetres and millimetres (lessons/g2-measure-in-centimetres-and-millimetres, I Do 3).
- **Division with remainders, related calculations, × 10 shifts, coordinates (eq, shift, plane: 67 runs, "the step that found the answer"):** Divide a 3-digit number by a 1-digit number (lessons/g3-divide-a-3-digit-number-by-a-1-digit-number, We Do 3); Related calculations (lessons/g2-related-calculations, Exit 2). There is no sharing, remainder or DMSB model yet.
- **Place value and base-ten (296 runs, always "the tens"):** wrong for hundreds or ones problems. Example: Partition numbers to 1,000 (lessons/g3-partition-numbers-to-1000, Extra Practice 1).
- **Counters used for anything (265 runs, "one group"):** Compare mass (lessons/g2-compare-mass, Warm-up 4) "1 yard = □ feet" draws counters.
- **Bar model word problems (65 runs drawing jumps, counters or groups instead):** Four operations with mass (lessons/g1-four-operations-with-mass, I Do 1, Exit 1, Exit 2). The Why points to a jump or a group, not to the bar.
- **Shape and color patterns (29 runs):** no pattern model, generic Why.
- **Worked examples (528 site-wide):** the goal says "We look at a worked example." and the Why is about another problem.

## What this means for L5 and L6

L5 does not need to add a goal line or a Why pill: they are already on every run. The work is (1) fix the two small bugs (guide parser, dropped numbers). This gives about 340 problems Steps and correct words to about 2,500 more, with no writing. (2) Write guide steps for the roughly 930 problems that have none, K-G3 first (about 450). Shape properties, reasoning (true/false), fractions of a shape and reading scales are the biggest groups. (3) Build the missing models (bar model, skip counting and arrays, sharing and DMSB, fraction of a shape or amount, patterns), so that about a third of runs get a Why that names the method instead of "the part of the picture" or "the tens". (4) Decide the house form: the model picture has the Why as its own numbered step and no "So ..." line, and today's runs have both a "So ..." line and a pill. For L6, the concrete and visual steps would go in front of these runs. The goal line should stay first and the Why last, so the K-G3 runs grow in the middle. It makes sense to fix each problem's steps and Why in the same pass that adds the concrete step, so each problem is rebuilt once.

## Open questions for Tim

1. Should the Why be its own numbered last step (as in the model picture), or stay a pill inside the last step? And should the "So ..." line stay?
2. Is "We + instruction" ("We circle the longer pencil.") an acceptable goal line, or must every goal start "We find:" or "We decide:"?
3. Fix the guide parser and the dropped-number bug first, before the L5 pass? (Small code fixes, about 340 problems gain Steps.)
4. For the 528 worked-example runs, is a worked example of another problem acceptable, or should those problems get their own guide steps?
5. For the 88 G2 word problems with an authored "Why?" step, should the authored Why replace the code's Why pill?

## Method

- Read: handoff/steps-style/model-we-find-why.png, lessons/player/PROBSTEPS.md, lessons/player/probsteps.js (places, textOf, guideSteps, papers, ownSrc, resolve, goalOf, whyOf, soOf, stackFr, invertIn), lessons/player/regenbtns.js (where engine matches sit), lessons/player/probsteps_report.py, handoff/steps-audit/AUDIT.md, STATUS.md, MODELS.md (skimmed), hits.csv, the batch 3 screenshots, handoff/PLAN.md (L5, L6).
- Counted with my own scripts in /tmp/w/scratch/j3 (scan.py: Python and BeautifulSoup re-implementation over all 935 lessons in lessons/index.json; inv.js: probsteps.js `invertIn()` run in node against lessons/regen engine files on the 577 engine-only problems, read only). Checked against the audit sample: 3,729 of 3,729 problems found, 196 of 197 no-Steps problems matched.
- Sure: problem, Steps, source and goal counts. Unsure: Why quality (from the picture kinds in the sample, not the whole site), the "both" estimates, the "So ..." estimate, the dropped-number count, the double-Why on 88 G2 problems, and the 17 empty-button problems. Kinds of no-Steps problems were grouped by keyword and spot-read (about 70 problems read by hand).
- No browser was run and nothing in the repo was changed.

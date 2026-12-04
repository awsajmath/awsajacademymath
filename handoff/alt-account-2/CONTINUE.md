# alt-account-2: where the work stopped (4 Dec), and how to continue

The brief is `handoff/subsessions/alt-account-2.md` on main. Work stopped at about 75% of this account's usage. Everything is pushed to three branches; nothing is merged to main.

| Job | Branch | STATUS file |
|---|---|---|
| 1 and 2: Regenerate engine round 2, plus more CPV types and word-problem banks | `regen-engine-2` | `handoff/regen-engine/STATUS.md` |
| 3: Regenerate strands (Addition and Subtraction, Multiplication and Division, Fractions) | `regen-strands` | `handoff/regen-strands/STATUS.md` |
| 4: The 3-line Guide (SAY / ASK / LOOK FOR) for every slide | `guide3` | `handoff/guide3/STATUS.md` |

Each STATUS file says what is done, what is half-done and the next steps. Read those first. This note adds Tim's decisions and how the work was split.

## Tim's decisions this session (4 Dec)
- **Names and settings:** Qatar names and contexts, with US spelling.
- **Fraction answer box:** stacked boxes. A numerator joined box, a thick fraction bar and a denominator joined box, centered. A mixed number has its whole-number box to the left. See `handoff/regen-strands/mockups/fraction-box-1.png` on `regen-strands`.
- **Guide pilot (PK4 and G3):** approved as is ("they look great"). Finish all grades in the same format.
- **Guide, Extra Practice slides that repeat a We Do problem:** reuse that We Do slide's lines word for word (the coordinator chose this; Tim can change it).
- **Guide, multi-problem slides:** LOOK FOR lists every answer with its number ("1: 28 · 2: 69"), with one mistake line. Title and Learn slides give a good reply and the main misconception.
- **Multiplication, find all the factors:** G3 and G4 have one box per factor. G5 asks for factor pairs, laid out so the box count does not reveal how many factors there are.
- **Multiplication, remainders:** the answer is only written like "6 r 3".
- **Multiplication, column key for × a 2-digit number:** show both partial-product rows and the total, in red.
- **From the first phase** (`handoff/TIM_ANSWERS_REGEN_DRIVE.md`):
  - hide Easier on the easiest problems;
  - counting pictures use the lessons' own objects;
  - trust the matching rules, with an audit;
  - say "Grade N Intervention".

## How the work was split (one agent per piece, all running in parallel)
- **regen-engine-2:** one agent for Jobs 1 and 2. It used `Regen.register(type, def)` and `Regen.kit`, so new types live in their own files.
- **regen-strands:** one agent per strand: `lessons/regen/strands/addsub.js`, `multdiv.js` and `fractions.js`. Each has its own `_test.js` and `_rules.json`. The Addition and Subtraction agent owns the shared pieces: `strands_test.js`, `demo_strands.html` and the coverage count.
- **guide3:** one agent per grade (KG, G1, G2, G4, G5), and two each for PK4 and G3 (split alphabetically). They write only `lessons/guide3/<slug>.json` and their own STATUS section, and run `python3 lessons/guide3/check_guide3.py --grade <g>` before each push. Only one owner changes the checker.

## Guide progress when work stopped
Checked on origin/guide3: 739 of 935 lessons are done (15,460 slides). The checker reports 1 failure, and it is deliberate: the wrong lesson key on G4 decimals, listed below.

| Grade | Done | Left (listed in that grade's STATUS section) |
|---|---|---|
| PK4 | 88 of 110 | part A: 8 (pk-even-and-odd-sharing to pk-explore-mapping); part B: 14 (pk-rotate-shapes onward) |
| K | 119 of 119 | none |
| G1 | 124 of 128 | 4 |
| G2 | 129 of 149 | 20 (g2-subtract-two-numbers-across-a-100 onward) |
| G3 | 67 of 144 | part A: 37 (g3-count-beyond-1 to g3-identify-angles); part B: 40 (g3-patterns-on-the-multiplication-table onward) |
| G4 | 105 of 150 | 45 |
| G5 | 107 of 135 | 28 (g5-round-any-integer onward) |

## Open items to pick up
1. **Guide:** finish the lessons each grade's STATUS section lists as left. `python3 lessons/guide3/check_guide3.py --coverage` shows what is done per grade. Then do a human read of a sample of the KG lines; KG was drafted by script and then fixed by hand.
2. **Strands:** finish whatever is half-done in `handoff/regen-strands/STATUS.md`, including:
   - **Done:** Addition and Subtraction (9 types, 35% coverage), Multiplication and Division (15 types, 26%) and Fractions (28 types, 43%). The full strands checker at 60 runs gives 56,475 problems with 0 failed. The coverage crash and the demo-fit fixes are done.
   - **Left:**
     - G5 factor pairs, and the column key with partial products, with their checks and screenshots;
     - `regen.js` `canHarder` and `finish()` should use `meta.answerText`;
     - `addsub_compare` G1 needs an Easier step;
     - more coverage in every strand.
   - Fractions is done: 28 types, 0 failed, and 43% coverage. Its open demo issues are for the shared-demo owner:
     - "order the fractions" answers should stack, not sit in one row;
     - long decimal problems with no picture run off the card.
   - Two questions for Tim, with their recommendations:
     - The answer key should use `meta.answerText`, so a mixed number reads "2 3/4", not "2/3/4". The coordinator thinks this is a bug and should just be fixed.
     - Add percentages only when the lessons have them.
3. **Jobs 1 and 2:** see `handoff/regen-engine/STATUS.md`.
   - **Job 1 is done.** Easier is hidden on the easiest problems, and there are 26 counting objects drawn with the lessons' own code.
   - **The match audit** is in `handoff/regen-engine/MATCH_AUDIT.md`. After the rule fixes: 992 matched, 0 of the wrong type and 51 out of range.
   - **Still to do:**
     - Re-run coverage.json and REPORT.md.
     - Job 2 has no code yet. It needs true or false, Tiny's mistakes, matching, sorting, estimating and the story banks.
     - Then menus_test, screenshots and a merge of main.
   - **Questions for Tim (the agent recommends yes to each):**
     - Should rounding draw a number line, like the lessons do?
     - Should there be a "circle the answer" form for the 120 problems that ask students to circle or point?
     - Should pom-poms, beads and the other missing objects be drawn first? They appear in 51 counting problems.
4. **Not ours, passed to the coordinator:** slide answer boxes should have one digit space per digit (joined box) and the sentence should stay on one line, e.g. G3 Round to the nearest 10, We Do 2: "78 is between [7|0] and [8|0]. 78 rounds to [8|0]." The slide builder (`lessons/_kit/render_html.py`) is on branch `cpv-lesson-fixes`, so the fix belongs there.
5. **Notes found on the way:**
   - `lessons/index.json` slide counts are out of date for 55 KG lessons.
   - Many slides use non-Qatar names (Jack, Max, Ron, Teddy, Annie). Renaming them is a separate job in the lesson generators.
   - Lesson errors found by the G2 guide agent (not fixed; the guide follows the correct math):
     - `g2-fractions-and-scales` slide 14, problem 3: a stray "Choose liter." in the answer.
     - `g2-number-line-to-100` slide 22: says 27 is "a little before halfway" between 20 and 30; it is past halfway.
     - `g2-read-time-on-a-digital-clock` slide 3, box 2: the answer is just "20".
   - **Lesson errors found by the G4 guide agent:**
     - The key on `g4-decimals-up-to-2-decimal-places` slide 12 says b) 5.3; the right answer is c) 0.53. The fix belongs in `lessons/_kit/defs/g4_decimals_up_to_2_decimal_places.py` line 56. Until then, the guide checker shows this 1 failure on purpose.
     - The notes on `g4-measure-angles-up-to-180` slide 13 say "(test question)".
   - **Lesson errors found by the G1 guide agent:**
     - `g1-find-three-quarters`, We Do 4 and its Extra copy: the choices are lettered A to D, but the answer says "b) 6".
     - `g1-recognise-tens-and-ones`, Extra 7: "Tiny says the number is 14", but the answer is 86.
     - `g1-measure-in-centimetres` measures with cubes.
     - Some slugs say dollars or pounds, but the slides use riyals.
   - **Possible lesson errors found by the G3 guide agent:** on `g3-patterns-on-the-multiplication-table`, slide 12 ("circle every 12") leaves out 2 × 6, and slide 19 ("circle every 24") leaves out 3 × 8. Check whether the chart is cut short before changing anything.
   - **Multiplication and Division, still to do from Tim's answers:**
     - G5 factor pairs. The runner rejects blank boxes, so it needs a runner change or a "write 0 in rows you do not need" layout.
     - The red partial-product rows on the 2-digit column key. The demo needs a key picture.
     - Checks for both, and the 2 screenshots re-shot.
   - PK4 slides that say "dice" (pk-find-1-2-and-3, pk-find-6-7-and-8, pk-play-with-and-build-doubles); the guide says "dots" or "dot card".
   - `g3-add-two-4-digit-numbers-*` lessons are taught as 3-digit addition.
   - Checker limit: a LOOK FOR line may only use numbers from the slide's answer, so sign-only answers (">. <.") cannot name the numbers compared.
   - Give each agent its own scratch folder as well as its own branch.
   - Agents sharing one checkout must each use their own local branch name (e.g. `g3a-guide3`), never a shared `work` branch: one agent's `checkout -B work` moved another's HEAD.
   - `git pull --rebase` silently drops a merge of origin/main. On `guide3`, after merging main, push without rebasing.

## Prompt for the new session
> Read handoff/alt-account-2/CONTINUE.md on branch guide3 (the same file is on regen-engine-2 and regen-strands) of timjmills/awsajacademymath, then the three STATUS files it lists. Continue the 4 jobs of handoff/subsessions/alt-account-2.md from where they stopped, on the same branches, using background agents in parallel, one per strand and one per grade, as the note describes. Commit and push after every step. Never merge to main. Update each STATUS.md. Follow every rule in the brief.

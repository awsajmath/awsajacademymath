# Steps audit (job 1c): status

Branch: `steps-audit` (from origin/main 6e5fdaab3). Owner of the Steps content and the Steps view; the Steps /
Regenerate / Practice buttons are left to `slide-fit-3`.

## Done

- Audit of the 14-point checklist (NEXT_JOBS 1c), before and after, on a stratified sample of 161 lessons
  (every 6th lesson per grade, plus Tim's lessons). Counts in `AUDIT.md`, every hit in `hits.csv`.
- Tim's three examples fixed (G3 Represent numbers to 1,000): Warm-up 2 "Count in 5s. 35, 40, 45, □" starts at 35 and
  hops + 5 one per Next; Check 6 "4 hundreds = □" counts one big style-A flat per Next to 400; I Do 1 "Count the candies"
  counts the card's own jars one by one and never shows the answer early; no □ by "is" (the slide's own answer box,
  filled in green at the end). Before and after screenshots in `shots/` (deviceScaleFactor 2).
- Picture sheets per grade in `sheets/` (every step of one sample problem per kind of Steps picture).
- `probsteps_test.js` extended with the Steps rules (Tim's three examples step by step, then every problem in that
  lesson: no □, every step changes the picture, the box fills at the end, number line ticks labelled).

- Batch 2 (6 Dec): Tim's models drawn on the problem's own picture (same size?, rows and columns, tally with a big
  running number, same amount, compare amounts with units, choose an answer), 4 + 4 + 4 on one line, bridging only
  where taught, new arrows, the picture filling the area, no bar across the drawing; the main idea (a goal line, and a
  "So ..." line answering in the problem's own words); one sentence per line. Checks 15 to 23 added to the audit; the
  model checklists are in `MODELS.md`. Counts for main, batch 1 and batch 2 on the same sample in `AUDIT.md`
  ("Batch 2"); every hit (all 23 checks, main and batch 2) in `hits.csv`; screenshots in `shots/batch2/`.

- Batch 3 (6 Dec): Tim's teaching answers (larger number first, skip counting for facts, jump and groups of, no Not
  this step, the equation as one word), the house style on every run (goal line, Why pill, stacked fractions), number
  lines over a context range, column atoms with the exchange, the lesson's own model, and the step column that keeps
  the goal and the current step in view. Counts in `AUDIT.md` ("Batch 3"), screenshots in `shots/batch3/`.

## Next (job 1c-2)

- The full audit of all 935 lessons, by grade, then fixes by type, biggest first: check 16 (a step names a number the
  picture does not show), check 21 (the card has a picture, Steps draw another kind), check 22 (answers the "So ..."
  builder does not handle yet), placeholders (check 20).
- Models still to build: the bar model for word problems (check 18), multiplication facts by skip counting and the
  area model, division (sharing, remainder, DMSB), fractions of a shape and of an amount (MODELS.md).
- The full pass, grades 1 to 3 first, when the coordinator says go.

## Left (with reasons; see AUDIT.md "What is left")

- Problems with no Steps button: their guide has no numbered steps and the engine cannot rebuild them from the slide
  words (no numbers in the words, or a picture-only problem). Needs steps written in the guide.
- Lesson steps that add two hops in one step (bridging through 10: "58 + 2 = 60, 60 + 3 = 63" in one guide step).
  The step words do both; splitting needs the guide steps split.
- Number lines whose answer is not a landing ("How many tens from 250 to 300?": the answer is the number of jumps), or
  that work in small numbers for a big-number problem ("2 + 5 = 7, so 700 mL").
- Shape and colour patterns (check 9): no pattern model yet (a ring per repeat, predict, fill).
- Problems that fall back to a worked example of another problem because neither the engine nor the guide has steps
  for them, and the problem is not a sequence or base-ten count.

## How to run the audit

    python3 -m http.server 9041   # at the repo root
    node handoff/steps-audit/tools/audit.js 9041 out.jsonl 3 [lesson regex]   # BEFORE=<dir with old probsteps.js/css> for main

The audit scripts are in `handoff/steps-audit/tools/` (run them from the repo root).

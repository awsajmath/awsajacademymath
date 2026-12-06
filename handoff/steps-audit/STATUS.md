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

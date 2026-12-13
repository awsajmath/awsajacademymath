# L5 Write it data (13 Dec 2026)

The rewritten Write it steps, goal and Why for a problem live in `lessons/steps-write/<slug>.json`:

    { "<problem id>": { "goal": "We find: 8 + 5 = ?", "steps": ["8 needs 2 to make 10.", ..., "So 8 + 5 = 13."], "why": "We made 10 first. 10 and 3 make 13." } }

- probsteps.js reads it first (source "write"), before the engine, paper and guide steps. Its goal and Why replace the built ones, and its last step is the So line (no So builder on top).
- The numbers check that hides another problem's steps does not hide these (they are checked by hand against the slide card); a problem that would have failed it is listed in `AwsajSteps` state `S.writeOdd` for QC.
- L6's Make it and See it steps (cpa.js) run in front of these, unchanged.
- Rules: DECISIONS.md (Q1 one verdict per item, Q2 times facts on a number line, Q3 follow the story's words, Q4 D M S B strip, Q5 one pass per L6 type).
- Test: `node lessons/_kit/handoff/team/tests/steps_write_test.js PORT`.

Done: make-10-to-add (L6 type 1): g1-add-by-making-10, g1-add-across-a-10, g1-subtract-across-10 (70 problems; 4 of them in g1-add-across-a-10 get their Steps button from draft PR 69).
Next types (L6 order): times-table-array, count-sequence, number-bonds.

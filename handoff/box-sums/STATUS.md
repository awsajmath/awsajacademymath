# Answer boxes that made a false number sentence (22 Dec)

**Fault.** Boxes such as "[ ] + [ ] = [ ]" were filled one place off: 6 + 1 showed "1 + 7 = 7". Found in k-addition-problems
(10 places), then in lessons and assessments of every grade K to 5, their printed answer keys and the on-screen quiz answers.

**Cause.** `render_sheet2.annotate_answers` took the numbers printed in the question out of the answer, then filled the
boxes by place. `magic.js` (Show answer, Magic answer) had the same rule.

**Fix.**
- `lessons/_kit/fix_box_sums.py` corrects the built pages, key notes and `items.json` (tables FIXES and ITEMS); `--check` lists
  any page whose filled boxes make a false number sentence (0 now; exit 1 if any).
- `render_sheet2._true_answers` and `magic.js` `badLines`: a filled number sentence must be true, else the boxes stay plain.
- PDFs of the 96 changed pages re-printed with WeasyPrint 70.0; page counts unchanged; every changed spot looked at.

**Still open.** Boxes that hold a wrong number but are not a plain number sentence, about 130 found by a rough scan (some
are false alarms). Examples: a mixed number in one box ("[4] inches" for 2 3/4), a unit-fraction product ("1/2 x 1/3 = [6]"),
"Area = [6], Perimeter = [6]" (24 and 20), "[1] thirds = 1 whole" (3). They need a check problem by problem.

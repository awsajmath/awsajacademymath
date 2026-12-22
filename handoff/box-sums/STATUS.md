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

**Second pass (22 Dec, same day): boxes with some other wrong answer.** The rough scan said about 130; reading every box
that a sum cannot prove (about 2,100) found many more. A box held a number of the question where the answer is a sign, a word,
a letter, a fraction, a negative number, an expression, a number with its unit, or another number.
- `lessons/_kit/box_words.tsv` (lessons) and `box_words_tests.tsv` (quizzes, tests, keys): one row a kind of question, old
  boxes and right boxes. `lessons/_kit/fix_box_words.py` applies them; `--check` must say 0.
- Cause fixed in `render_sheet2.annotate_answers` (a sign, a name or a rule gives a plain box), and `render_site.py` runs the
  table on every page it builds. New lessons: read the filled boxes once, add a row when one is wrong.
- Steps window: `probsteps.js` fills several boxes only when the answer has one part for each box; else they stay empty.
- All changed sheets, Extra Practice, tests and keys printed again; page counts unchanged. Changed slides measured and looked at.

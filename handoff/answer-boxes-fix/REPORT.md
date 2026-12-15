# Wrong answer boxes on slides (Ana, 11 Dec)

Scanner: `python3 -I lessons/_kit/check_answer_boxes.py` (report) / `--fix` (rewrite). It checks every joined answer box (`data-an`) on every slide of all 935 lessons, including warm-up / check cells and the "answers" list slides:

- **SUM**: a line that is a plain sum (`3 × [ ] = 12`, `23 ÷ 5 = [ ] r [ ]`, `18 is [ ] times as many as 6`) is worked out; a false line gets the value that makes it true, when that value is in the slide's Answer.
- **MATCH**: the line is found word for word in the slide's own Answer (`72 mm = [ ] cm [ ] mm` in "72 mm = 7 cm 2 mm"); only used when it is found once and, for a sum, the new values make it true.
- **HAND**: the slides on Ana's list (d0/slide-issues-found.md) that the rules could not settle, checked one by one (table `HAND` in the script).

Result: **193 boxes fixed in 77 lessons** (list: `fixed.tsv`). Running the scanner again finds no MATCH or SUM left.

## Still to check (not changed)
- `still-to-check.tsv`: 28 lines the scanner thinks are false but could not fix safely (partition lines split over 2 lines, negative numbers, decimals by 100).
- From Ana's list, these need the slide WORDS changed, not just a number, so they wait for a yes:
  - word answers in a number box: g2-recognise-and-describe-3d-shapes 15 ("squares"), g3-compare-amounts-of-money 11 (letters B, D, A, C), g4-compare-calculations 23 ("less"), g4-understand-and-use-degrees 23 ("full"), g4-numbers-to-10000 25 ("hundreds");
  - mixed numbers in a whole-number box: g4-multi-step-word-problems-divide-and-interpret-the-remainder 10 and 16 ("2 and 1 half pizzas");
  - g2-solve-one-step-word-problems-using-bar-models 18 (the bar labels hold 28, 63, 28).
- Ana's list also has notes/teaching-point and wording faults (swap/exchange, titles): not answer boxes, not part of this job.
